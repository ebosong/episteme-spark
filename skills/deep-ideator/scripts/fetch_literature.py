#!/usr/bin/env python3
"""Keyless literature metadata scouting; Python 3.9+ standard library only.

Date window: January 1 of current_year-years+1 through today, inclusive.
Repeated --query groups are searched separately. --source auto uses OpenAlex and arXiv.
stdout is one compact JSON object; service failures never produce a traceback.
Returned abstracts are metadata evidence, not a claim to have read full papers.
"""

import argparse
import datetime as dt
import email.utils
import html
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET


SOURCE_OPTION, DEFAULT_SOURCE = "--source auto".split()
OPENALEX = "https://api.openalex.org/works"
ARXIV = "https://export.arxiv.org/api/query"
PUBMED = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
USER_AGENT = "EpistemeSparkLiterature/1.0 (+https://github.com/ebosong/episteme-spark)"
MAX_BYTES = 8 * 1024 * 1024
NS = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}


class SourceFailure(Exception):
    """A bounded, safe-to-report service failure."""


class Client:
    def __init__(self, timeout=12):
        self.timeout = timeout
        self.last_request = {}

    def get(self, endpoint, parameters, json_response=False):
        host = urllib.parse.urlsplit(endpoint).hostname
        interval = 3.1 if host == "export.arxiv.org" else 0.35
        url = endpoint + "?" + urllib.parse.urlencode(parameters)
        for attempt in range(2):
            delay = interval - (time.monotonic() - self.last_request.get(host, -100))
            if delay > 0:
                time.sleep(delay)
            self.last_request[host] = time.monotonic()
            request = urllib.request.Request(url, headers={
                "User-Agent": USER_AGENT,
                "Accept": "application/json" if json_response else "application/atom+xml,application/xml,text/xml",
            })
            try:
                with urllib.request.urlopen(request, timeout=self.timeout) as response:
                    payload = response.read(MAX_BYTES + 1)
                if len(payload) > MAX_BYTES:
                    raise SourceFailure("response_too_large")
                return json.loads(payload) if json_response else ET.fromstring(payload)
            except urllib.error.HTTPError as error:
                code = error.code
                retry_after = error.headers.get("Retry-After", "") if error.headers else ""
                error.close()
                delay = retry_delay(retry_after)
                if attempt == 0 and code in (429, 500, 502, 503, 504) and delay <= 5:
                    time.sleep(delay)
                    continue
                reason = "rate_limited" if code == 429 else "http_error"
                raise SourceFailure(f"{reason}_{code}") from None
            except (urllib.error.URLError, OSError, TimeoutError):
                raise SourceFailure("network_unavailable_or_timeout") from None
            except (ValueError, UnicodeError, ET.ParseError):
                raise SourceFailure("invalid_response") from None
        raise SourceFailure("request_failed")


def retry_delay(header):
    if not header:
        return 1.0
    try:
        return max(0.0, float(header))
    except ValueError:
        try:
            value = email.utils.parsedate_to_datetime(header)
            return max(0.0, (value - dt.datetime.now(dt.timezone.utc)).total_seconds())
        except (ValueError, TypeError, OverflowError):
            return 6.0  # Do not immediately retry an uninterpretable rate-limit instruction.


def clean(value):
    return " ".join(html.unescape(str(value or "")).split())


def doi_key(value):
    value = clean(value).lower()
    value = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", value)
    return value if value.startswith("10.") and "/" in value else ""


def title_key(value):
    return "".join(c for c in unicodedata.normalize("NFKC", value).casefold() if c.isalnum())


def restore_abstract(index):
    if not isinstance(index, dict):
        return ""
    words = {}
    for token, positions in index.items():
        if not isinstance(token, str) or not isinstance(positions, list):
            continue
        for position in positions:
            if isinstance(position, int) and not isinstance(position, bool) and 0 <= position < 100000:
                words.setdefault(position, token)
    return clean(" ".join(words[position] for position in sorted(words)))


def xml_text(node):
    return clean("".join(node.itertext())) if node is not None else ""


def paper(title, authors, year, venue, abstract, url, source, query, date="", doi=""):
    date = clean(date) or (str(year) if isinstance(year, int) and not isinstance(year, bool) else "")
    return {"title": clean(title), "authors": [clean(a) for a in authors if clean(a)],
            "year": year, "source": clean(venue), "abstract": clean(abstract),
            "url": url or "", "data_source": source, "doi": doi_key(doi),
            "publication_date": date, "matched_queries": [query],
            "reading_depth": "abstract" if clean(abstract) else "metadata_only"}


def openalex(query, start, end, count, client):
    result = client.get(OPENALEX, {
        "search": query, "filter": f"from_publication_date:{start},to_publication_date:{end}",
        "sort": "relevance_score:desc,publication_date:desc", "per-page": count,
        "select": "id,doi,title,authorships,publication_year,publication_date,primary_location,abstract_inverted_index",
    }, json_response=True)
    if not isinstance(result, dict) or not isinstance(result.get("results"), list):
        raise SourceFailure("invalid_openalex_result")
    papers = []
    for work in result["results"]:
        location = work.get("primary_location") or {}
        source = location.get("source") or {}
        authors = [(entry.get("author") or {}).get("display_name", "") for entry in work.get("authorships", [])]
        papers.append(paper(work.get("title"), authors, work.get("publication_year"),
                            source.get("display_name", ""), restore_abstract(work.get("abstract_inverted_index")),
                            location.get("landing_page_url") or work.get("doi") or work.get("id"),
                            "openalex", query, work.get("publication_date", ""), work.get("doi", "")))
    return papers


def arxiv_expression(query):
    # Preserve explicitly fielded arXiv syntax. Ordinary phrases search each term in title/abstract.
    if re.search(r"\b(?:all|ti|au|abs|cat|id):", query):
        return query
    tokens = re.findall(r'"[^"]+"|\(|\)|\bANDNOT\b|\bAND\b|\bOR\b|[^\s()]+', query)
    pieces, previous_term = [], False
    for token in tokens:
        if token in ("AND", "OR", "ANDNOT"):
            pieces.append(token)
            previous_term = False
        elif token == "(":
            if previous_term:
                pieces.append("AND")
            pieces.append(token)
            previous_term = False
        elif token == ")":
            pieces.append(token)
            previous_term = True
        else:
            if previous_term:
                pieces.append("AND")
            escaped = token if token.startswith('"') else '"' + token.replace('"', "") + '"'
            pieces.append(f"(ti:{escaped} OR abs:{escaped})")
            previous_term = True
    return " ".join(pieces)


def arxiv(query, start, end, count, client):
    date_clause = f"submittedDate:[{start.replace('-', '')}0000 TO {end.replace('-', '')}2359]"
    feed = client.get(ARXIV, {"search_query": f"({arxiv_expression(query)}) AND {date_clause}",
                            "start": 0, "max_results": count, "sortBy": "submittedDate", "sortOrder": "descending"})
    if feed.tag != "{" + NS["a"] + "}feed":
        raise SourceFailure("invalid_arxiv_feed")
    papers = []
    for entry in feed.findall("a:entry", NS):
        identity = entry.findtext("a:id", "", NS)
        if "/api/errors" in identity:
            raise SourceFailure("arxiv_query_error")
        date = entry.findtext("a:published", "", NS)[:10]
        year = int(date[:4]) if date[:4].isdigit() else None
        title = entry.findtext("a:title", "", NS)
        if clean(title).lower().startswith("withdrawn"):
            continue
        authors = [author.findtext("a:name", "", NS) for author in entry.findall("a:author", NS)]
        url = next((link.get("href") for link in entry.findall("a:link", NS)
                    if link.get("rel") == "alternate"), identity)
        url = url.replace("http://arxiv.org/", "https://arxiv.org/")
        papers.append(paper(title, authors, year, "arXiv", entry.findtext("a:summary", "", NS),
                            url, "arxiv", query, date, entry.findtext("x:doi", "", NS)))
    return papers


def parse_pubmed_date(node):
    if node is None:
        return None, ""
    year_text = node.findtext("Year", "") or node.findtext("MedlineDate", "")
    match = re.search(r"\b(\d{4})\b", year_text)
    if not match:
        return None, ""
    year = int(match.group(1))
    month = node.findtext("Month", "").strip()
    day = node.findtext("Day", "").strip()
    months = {name: index + 1 for index, name in enumerate(
        ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"))}
    if not month:
        return (None, "") if day else (year, str(year))
    month = int(month) if month.isdigit() else months.get(month[:3].title(), 0)
    try:
        if day and not day.isdigit():
            return None, ""
        dt.date(year, month, int(day) if day else 1)
    except ValueError:
        return None, ""
    date = f"{year:04d}-{month:02d}"
    return year, date + (f"-{int(day):02d}" if day.isdigit() else "")


def pubmed_date(article):
    # Electronic publication counts even when the assigned print issue is in a future year.
    candidates = [parse_pubmed_date(node) for node in article.findall("ArticleDate")
                  if node.get("DateType", "Electronic") == "Electronic"]
    candidates.append(parse_pubmed_date(article.find("Journal/JournalIssue/PubDate")))
    valid = [candidate for candidate in candidates if candidate[0] is not None]
    return min(valid, key=lambda value: value[1]) if valid else (None, "")


def pubmed(query, start, end, count, client):
    search = client.get(PUBMED + "esearch.fcgi", {
        "db": "pubmed", "term": query, "retmode": "json", "retmax": count,
        "sort": "pub date", "datetype": "pdat", "mindate": start.replace("-", "/"),
        "maxdate": end.replace("-", "/"), "tool": "episteme-spark",
    }, json_response=True)
    result = search.get("esearchresult", {}) if isinstance(search, dict) else {}
    if "error" in search or "ERROR" in result or not isinstance(result.get("idlist"), list):
        raise SourceFailure("invalid_pubmed_search")
    if not result["idlist"]:
        return []
    root = client.get(PUBMED + "efetch.fcgi", {"db": "pubmed", "id": ",".join(result["idlist"]),
                                               "retmode": "xml", "tool": "episteme-spark"})
    if root.tag != "PubmedArticleSet" or root.find("ERROR") is not None:
        raise SourceFailure("invalid_pubmed_articles")
    papers = []
    for record in root.findall("PubmedArticle"):
        article = record.find("MedlineCitation/Article")
        if article is None:
            continue
        pmid = record.findtext("MedlineCitation/PMID", "")
        if not pmid.isdigit():
            continue
        authors = [xml_text(a.find("CollectiveName")) or clean(
            a.findtext("ForeName", a.findtext("Initials", "")) + " " + a.findtext("LastName", ""))
            for a in article.findall("AuthorList/Author")]
        sections = [((part.get("Label") + ": ") if part.get("Label") else "") + xml_text(part)
                    for part in article.findall("Abstract/AbstractText")]
        doi = next((xml_text(n) for n in record.findall("PubmedData/ArticleIdList/ArticleId")
                    if n.get("IdType") == "doi"), "")
        year, date = pubmed_date(article)
        papers.append(paper(xml_text(article.find("ArticleTitle")), authors, year,
                            article.findtext("Journal/Title", "PubMed"), " ".join(sections),
                            f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", "pubmed", query, date, doi))
    return papers


def same_work(left, right):
    left_doi, right_doi = doi_key(left["doi"]), doi_key(right["doi"])
    if left_doi and left_doi == right_doi:
        return True
    title = title_key(left["title"])
    if not title or title != title_key(right["title"]):
        return False
    if left["url"] and left["url"] == right["url"] and not (left_doi and right_doi and left_doi != right_doi):
        return True
    if title in {"editorial", "introduction", "preface", "foreword", "correction", "erratum"}:
        return False
    left_authors = {title_key(author) for author in left["authors"]}
    right_authors = {title_key(author) for author in right["authors"]}
    return bool(left_authors & right_authors)


def merge_papers(records):
    groups = []
    for record in records:
        matches = [group for group in groups if any(same_work(record, item) for item in group)]
        combined = [record]
        for group in matches:
            combined.extend(group)
            groups.remove(group)
        groups.append(combined)
    merged = []
    for entries in groups:
        # Pick one consistent source record; never paste metadata from one version onto another abstract.
        best = max(entries, key=lambda p: (bool(p["abstract"]), p["publication_date"], len(p["abstract"])))
        result = dict(best)
        result["data_sources"] = sorted({p["data_source"] for p in entries})
        result["matched_queries"] = sorted({q for p in entries for q in p["matched_queries"]})
        result["urls"] = sorted({p["url"] for p in entries if p["url"]})
        merged.append(result)
    return sorted(merged, key=lambda p: (p["publication_date"], p["title"]), reverse=True)


def relevance(record, queries):
    """Prefer visible topic matches over newer but irrelevant full-text hits."""
    title = record["title"].casefold()
    visible = title + " " + record["abstract"].casefold()
    scores = []
    for query in queries:
        tokens = re.findall(r"[^\W_]+", query.casefold(), flags=re.UNICODE)
        tokens = [token for token in tokens if token not in {"and", "or", "not", "andnot", "all", "ti", "abs", "au", "cat"}]
        if tokens:
            scores.append((sum(token in visible for token in tokens) / len(tokens),
                           sum(token in title for token in tokens) / len(tokens)))
    return max(scores, default=(0.0, 0.0))


def scout(queries, years=2, limit=10, source=DEFAULT_SOURCE, timeout=12, today=None, client=None):
    today = today or dt.date.today()
    start, end = dt.date(today.year - years + 1, 1, 1).isoformat(), today.isoformat()
    query_value = queries[0] if len(queries) == 1 else queries
    base = {"query": query_value, "window": {"from": start, "to": end}, "papers": []}
    client = client or Client(timeout)
    names = ["openalex", "arxiv"] if source == DEFAULT_SOURCE else [source]
    fetchers = {"openalex": openalex, "arxiv": arxiv, "pubmed": pubmed}
    errors, completed, records = [], [], []
    per_request = min(100, max(20, limit * 3))
    for name in names:
        for query in queries:
            try:
                fetched = fetchers[name](query, start, end, per_request, client)
                for item in fetched:
                    year, date = item["year"], item["publication_date"]
                    if not item["title"] or not isinstance(year, int) or not today.year - years + 1 <= year <= today.year:
                        continue
                    if date and (date[:4] < start[:4] or date > end):
                        continue
                    if urllib.parse.urlsplit(item["url"]).scheme not in ("https", "http"):
                        continue
                    records.append(item)
                completed.append({"data_source": name, "query": query})
            except Exception as error:
                # Source adapters are a trust boundary: malformed remote data must not crash the CLI.
                reason = str(error) if isinstance(error, SourceFailure) else "invalid_source_payload"
                errors.append({"data_source": name, "query": query, "reason": reason})
                if reason.startswith(("rate_limited", "http_error_401", "http_error_403", "http_error_5", "network_")):
                    break  # Do not repeat a known blocked source for every query group.
    papers = sorted(merge_papers(records), key=lambda p: (relevance(p, queries)[0], p["publication_date"],
                                                       relevance(p, queries)[1]), reverse=True)[:limit]
    status = "partial" if errors and completed else "offline" if errors else "ok" if papers else "empty"
    output = {"status": status, **base, "papers": papers, "sources_completed": completed}
    if errors:
        output["errors"] = errors
        output["reason"] = "; ".join(f"{e['data_source']}: {e['reason']}" for e in errors)
    return output


def bounded_integer(low, high):
    def parse(value):
        try:
            number = int(value)
        except ValueError as error:
            raise argparse.ArgumentTypeError("expected an integer") from error
        if not low <= number <= high:
            raise argparse.ArgumentTypeError(f"expected {low}..{high}")
        return number
    return parse


def main(argv=None):
    parser = argparse.ArgumentParser(description="Scout recent literature without API keys; output compact JSON.")
    parser.add_argument("--query", required=True, action="append", nargs="+",
                        help='Search group(s); quote phrases, repeat --query for alternatives.')
    parser.add_argument("--years", type=bounded_integer(1, 50), default=2,
                        help="Calendar years including current year through today (default: 2).")
    parser.add_argument("--limit", type=bounded_integer(1, 100), default=10,
                        help="Global maximum after title/DOI deduplication (default: 10).")
    parser.add_argument("--source", choices=(DEFAULT_SOURCE, "openalex", "arxiv", "pubmed"), default=DEFAULT_SOURCE,
                        help=f"{SOURCE_OPTION} {DEFAULT_SOURCE} merges OpenAlex and arXiv. PubMed is opt-in.")
    parser.add_argument("--timeout", type=bounded_integer(1, 60), default=12,
                        help="Per-request timeout in seconds; at most one bounded HTTP retry.")
    args = parser.parse_args(argv)
    queries = list(dict.fromkeys(clean(query) for group in args.query for query in group if clean(query)))
    if not queries or len(queries) > 6 or any(len(query) > 1000 for query in queries):
        parser.error("provide 1-6 nonempty query groups of at most 1000 characters")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    try:
        output = scout(queries, args.years, args.limit, args.source, args.timeout)
    except Exception:
        output = {"status": "offline", "reason": "retrieval_unavailable",
                  "query": queries[0] if len(queries) == 1 else queries, "papers": []}
    print(json.dumps(output, ensure_ascii=False, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
