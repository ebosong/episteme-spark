#!/usr/bin/env python3
"""Offline package checks. Python 3.9+, standard library, no file mutations.

CLEAN_ROOM detects specified text residues; it cannot establish authorship,
copyright independence, research novelty, or the truth of a scientific claim.
The metadata reader supports the flat string-only YAML used by this package.
"""

import ast
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit


SKILL_DIR = Path("skills/deep-ideator")
SUPPORT = (
    "references/input-adapters.md",
    "references/first-principles-depth.md",
    "references/cognitive-pathways.md",
    "references/cross-domain-atlas.md",
    "references/stress-test-and-grounding.md",
    "resources/idea-blueprint-template.md",
    "examples/showcase-cases.md",
)
REQUIRED = ("LICENSE", "README.md", "README_EN.md", "docs/methodology.md") + tuple(
    (SKILL_DIR / item).as_posix()
    for item in ("SKILL.md", *SUPPORT, "scripts/validate_skill.py", "scripts/fetch_literature.py")
)
SECTIONS = (
    "Core Philosophy", "Hard Guardrails", "Universal Input Handling",
    "5-Stage Cognitive Workflow", "Output Contract", "Reference Map",
)

# Only this constant's AST span is excluded from self-scanning.
RULES = {
    "residues": (
        r"supervisor[-_\s]*skills", r"hkustdial", r"yuyu\s+luo", r"骆昱宇",
        r"cc[-\s]*by[-\s]*nc[-\s]*sa", r"\b(?:higher|faster|stronger|cheaper|broader)\b",
        r"fatal[-_\s]*flaws", r"\bF(?:1[01]|[1-9])\b", r"沙漏(?:周期)?表",
        r"strong\s+accept", r"reject\s+and\s+pivot",
        r"first[-_]principles[-_]idea[-_]generator",
    ),
    "unfinished": r"\b(?:TODO|FIXME|TBD)\b|待填写|在此填写|<placeholder>|<[A-Z][A-Z_ ]{1,40}>",
    "windows": r"[A-Za-z]:\\|\\\\[A-Za-z0-9_.-]+\\|(?:references|resources|scripts|examples|docs)\\|(?:[\w.-]+\\)+[\w.-]+\.(?:md|py|txt|json)\b",
    "owner_fields": "Copyright (c) <YEAR> <COPYRIGHT HOLDER>",
    "source_option": r"(?<![\w-])--source[ \t]+auto\b",
    "han": (r"[\u2e80-\u2fdf\u3005\u3007\u3021-\u3029\u3038-\u303b\u31c0-\u31ef"
            r"\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U0002ffff\U00030000-\U00033fff]"),
    "retired_interaction": r"\b(?:Auto|Upgrade)\b|\bCheckpoint\s*1\b|Three First-Class Inputs & Modes|普通模式",
}


def metadata(document):
    lines = document.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("metadata must begin at the first line")
    try:
        stop = lines.index("---", 1)
    except ValueError as error:
        raise ValueError("metadata closing delimiter is absent") from error
    values = {}
    position = 1
    while position < stop:
        row = lines[position]
        if not row.strip() or row.startswith("#"):
            position += 1
            continue
        field = re.fullmatch(r"([a-z][a-z_-]*):[ ]*(.*)", row)
        if not field or "\t" in row:
            raise ValueError(f"unsupported metadata syntax at line {position + 1}")
        key, value = field.groups()
        if key in values:
            raise ValueError(f"duplicate metadata field: {key}")
        position += 1
        if value in (">-", ">", "|-", "|"):
            parts = []
            while position < stop and lines[position].startswith("  "):
                part = lines[position][2:]
                if part.startswith(" ") or "\t" in part:
                    raise ValueError("block values must have exactly two-space indentation")
                parts.append(part)
                position += 1
            value = (" " if value.startswith(">") else "\n").join(parts)
        elif value.startswith('"'):
            value = json.loads(value)
        elif value.startswith("'"):
            if not re.fullmatch(r"'(?:[^']|'')*'", value):
                raise ValueError("invalid quoted metadata")
            value = value[1:-1].replace("''", "'")
        elif not value or re.search(r":\s|\s#|^[\[\]{}&*!>|@`%?:,\-]", value):
            raise ValueError("ambiguous metadata value; use a quoted string")
        elif value.lower() in ("null", "true", "false", "yes", "no", "on", "off", "~"):
            raise ValueError("metadata values must be strings")
        elif re.fullmatch(r"[-+]?\d+(?:\.\d+)?", value):
            raise ValueError("numeric metadata must be explicitly quoted")
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"empty or non-string field: {key}")
        values[key] = value
    return values, lines[stop + 1:]


def prose_only(document):
    result, active = [], None
    for line in document.splitlines():
        fence = re.match(r"^\s{0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            marker, rest = fence.groups()
            if active is None:
                active = marker
                continue
            if marker[0] == active[0] and len(marker) >= len(active) and not rest.strip():
                active = None
                continue
        if active is None:
            result.append(line)
    if active:
        raise ValueError("unclosed Markdown code fence")
    return "\n".join(result)


def link_targets(document):
    prose = prose_only(document)
    definitions = {
        key.strip().casefold(): target.strip()
        for key, target in re.findall(r"^\s{0,3}\[([^\]\n]+)\]:\s*(.+)$", prose, re.M)
    }
    for text, key in re.findall(r"\[([^\]\n]+)\]\[([^\]\n]*)\]", prose):
        if (key or text).strip().casefold() not in definitions:
            raise ValueError("unresolved reference-style Markdown link")
    targets = list(definitions.values()) + re.findall(r"\[[^\]\n]*\]\(([^\n]+?)\)", prose)
    normalized = []
    for item in targets:
        match = re.fullmatch(r'''(?:<([^>]+)>|(\S+?))(?:\s+["'].*["'])?''', item)
        if not match:
            raise ValueError(f"unsupported Markdown destination: {item}")
        normalized.append(match.group(1) or match.group(2))
    return normalized


def destination(root, owner, target):
    if "\\" in target or re.match(r"^[A-Za-z]:", target):
        raise ValueError(f"nonportable link: {target}")
    url = urlsplit(target)
    if url.scheme or url.netloc:
        if url.scheme not in ("https", "http", "mailto"):
            raise ValueError(f"unsupported external link: {target}")
        return None
    raw = unquote(url.path)
    if not raw:
        return None
    relative = Path(raw)
    if relative.is_absolute() or "\\" in raw:
        raise ValueError(f"absolute or escaped local link: {target}")
    resolved = (owner.parent / relative).resolve()
    if not resolved.is_relative_to(root) or not resolved.is_file():
        raise ValueError(f"broken or escaping link: {target}")
    return resolved.relative_to(root).as_posix()


def omit_own_rule_constant(source):
    nodes = ast.parse(source).body
    assignments = [node for node in nodes if isinstance(node, ast.Assign)
                   and any(isinstance(t, ast.Name) and t.id == "RULES" for t in node.targets)]
    if len(assignments) != 1:
        raise ValueError("expected a single literal scan-rule constant")
    node = assignments[0]
    ast.literal_eval(node.value)
    rows = source.splitlines(True)
    rows[node.lineno - 1:node.end_lineno] = ["\n"] * (node.end_lineno - node.lineno + 1)
    return "".join(rows)


def review_requirements(stages, depth, pathways, stress, template):
    """Keep each rule and its decision criteria in the section where they apply."""
    problems = []

    def require(document, start, end, *phrases):
        section = document.partition(start)[2].partition(end)[0]
        missing = [phrase for phrase in phrases if phrase.casefold() not in section.casefold()]
        if missing:
            problems.append(f"{start}: missing {', '.join(missing)}")

    naked = "Naked-Idea Test"
    scale = "Scalability / Bitter-Lesson Check"
    signal = "Signal-to-Confounder Audit"
    review = "One-Line Reviewer Kill Test & Hard-Part Confrontation"
    vetoes = (review, "Anti-Contrived-Toy Check", "Anti-Strawman & Hard-Part Check")
    theory = "Toy-Theorem Fallacy"
    styles = ("No theory quota", "Mechanistic / Empirical / Reconstructive",
              "nontrivial algorithm", "training dynamics", "counterintuitive boundary")

    one, two, three, four = stages
    require(one, "**Main-Path Ceiling Inquiry**", "**Five-Level", scale, "abundant data",
            "indispensable physical constraint", "reject a main path")
    require(one, "**Relational Signature", "**Dynamic Mental", "abundant resource", "scarce supervision")
    require(two, "**O1 Unifying", "**O2 ", scale, "manual work")
    require(three, "Selection, Style Diversity", "Continue with cognitive", naked, "before ranking",
            "one plain sentence", "reject and replace", "controllers", "heuristics")
    require(three, "**Epistemic Diversity**", "**Offensive Portfolio", *styles)
    require(three, "**Fracture Lens**", "**Simulation Lens**", signal, "each proxy",
            "two most damaging", "decision time", "rebuild or reject")
    require(three, "**Simulation Lens**", "These lenses", *vetoes, "hardest step", "reject")
    require(four, "- [ ] S2:", "\n", naked, theory, "reject")
    require(four, "- [ ] S4:", "\n", review, "both vetoes")
    require(four, "- [ ] S5:", "\n", scale, signal, "two controls per proxy")

    require(depth, "## Main-Path Ceiling", "## L1", scale, "compute", "physical constraint")
    require(depth, "## Relational Signature", "## Dynamic", "scarce calibration", "saturation")
    require(pathways, "### O1 |", "### O2 |", scale, "same compute", "physical constraint")
    require(pathways, "## Naked-Idea Test", "\n## ", "one plain sentence", "reject and replace",
            "common sense", "controllers", "heuristics", "toy")
    require(pathways, "## Epistemic Style", "\n## ", theory, *styles)
    require(pathways, "**Fracture Lens**", "**Simulation Lens**", signal, "two most damaging",
            "observable separation", "rebuild or reject")
    require(pathways, "## Three-Lens", "\n## ", *vetoes, "ordinary task", "bottleneck", "reject")
    require(stress, "## S2 |", "\n## ", naked, "one plain sentence", "reject and replace", theory,
            "continuous", "training dynamics", "nontrivial algorithm", "counterintuitive boundary")
    require(stress, "## S4 |", "\n## ", *vetoes, "strongest practical alternative",
            "credible baseline", "hardest step", "reject")
    require(stress, "## S5 |", "\n## ", scale, "physical constraint", signal, "two most damaging",
            "observable control", "decision time", "rebuild or reject")
    require(template, "### 2. ", "### 3. ", naked, "one plain sentence")
    require(template, "### 4. ", "### 5. ", "one sentence", "strongest practical alternative",
            "hardest step", "two most damaging", "control for each")
    return problems


def validate(root):
    root = root.resolve()
    reports, text_files = [], {}

    def add(label, problems, message):
        reports.append(("FAIL" if problems else "PASS", label, "; ".join(problems) or message))

    problems = []
    for name in REQUIRED:
        file = root / name
        if not file.is_file() or not file.resolve().is_relative_to(root):
            problems.append(f"missing or unsafe file: {name}")
            continue
        try:
            body = file.read_text(encoding="utf-8")
            if not body.strip() or body.startswith("\ufeff") or "\ufffd" in body:
                raise ValueError("empty content, BOM, or replacement character")
            text_files[name] = body
        except (OSError, UnicodeError, ValueError) as error:
            problems.append(f"{name}: {error}")
    add("FILES", problems, "14 required UTF-8 files present; 10 belong to the skill")

    main_name = (SKILL_DIR / "SKILL.md").as_posix()
    main = text_files.get(main_name, "")
    problems = []
    body_lines = []
    try:
        fields, body_lines = metadata(main)
        if set(fields) != {"name", "description", "license"}:
            problems.append("metadata must contain name, description, license only")
        if fields.get("name") != "deep-ideator" or not re.fullmatch(r"[a-z0-9-]{1,64}", fields.get("name", "")):
            problems.append("invalid skill name")
        description = fields.get("description", "")
        if not 1 <= len(description) <= 1024:
            problems.append("description length must be 1-1024 characters")
        if re.match(r"^(?:I\b|You\b|We\b|My\b|Our\b|Your\b|我|你|您)", description, re.I):
            problems.append("description must use third-person wording")
        if fields.get("license") != "MIT":
            problems.append("metadata license must be MIT")
    except (ValueError, TypeError) as error:
        problems.append(str(error))
    add("FRONTMATTER", problems, "name, description and MIT metadata accepted")

    problems = []
    total = len(main.splitlines())
    if not 280 <= total <= 400:
        problems.append("SKILL.md must have 280-400 lines")
    if len(body_lines) < 280:
        problems.append("instruction body must have at least 280 lines")
    paper_lines = len(text_files.get("docs/methodology.md", "").splitlines())
    if not 150 <= paper_lines <= 250:
        problems.append("methodology must have 150-250 lines")
    add("LENGTH", problems, f"SKILL {total} lines; body {len(body_lines)}; methodology {paper_lines}")
    if 400 < total < 500:
        reports.append(("WARN", "LENGTH_TARGET", "SKILL exceeds the 400-line target"))

    problems = []
    if re.findall(r"^### Stage ([0-4]) \|", main, re.M) != list("01234"):
        problems.append("Stage 0-4 headings missing or out of order")
    for title in SECTIONS:
        if f"## {title}" not in main.splitlines():
            problems.append(f"missing section: {title}")
    guardrails = main.partition("## Hard Guardrails")[2].partition("\n## ")[0]
    if re.findall(r"^([1-8])\. ", guardrails, re.M) != list("12345678"):
        problems.append("expected eight guardrails")
    if "Respond in the user's language by default" not in main:
        problems.append("missing default response language rule")
    for name in ("README.md", "README_EN.md"):
        if len(re.findall(r"^## ", text_files.get(name, ""), re.M)) != 4:
            problems.append(f"{name} needs four sections")
    add("WORKFLOW", problems, "five stages, eight guardrails and output contract present")

    problems, direct = [], set()
    for name, body in text_files.items():
        if not name.endswith(".md"):
            continue
        try:
            for target in link_targets(body):
                local = destination(root, root / name, target)
                if local is None:
                    continue
                if name == main_name:
                    expected = {(SKILL_DIR / item).as_posix() for item in (*SUPPORT, "scripts/fetch_literature.py")}
                    if local not in expected or len(Path(unquote(urlsplit(target).path)).parts) != 2:
                        problems.append(f"main reference is not a direct helper: {target}")
                    direct.add(local)
                elif name.startswith(SKILL_DIR.as_posix() + "/"):
                    problems.append(f"helper introduces a second required local hop: {name}")
        except ValueError as error:
            problems.append(f"{name}: {error}")
    for item in (*SUPPORT, "scripts/fetch_literature.py"):
        if (SKILL_DIR / item).as_posix() not in direct:
            problems.append(f"helper not linked by main: {item}")
    add("LINKS", problems, "seven direct references plus literature script; all project links resolve")

    clean, unfinished, paths, retired = [], [], [], []
    scanned = skill_docs = 0
    validator_name = (SKILL_DIR / "scripts/validate_skill.py").as_posix()
    for file in sorted(root.rglob("*")):
        if ".git" in file.parts or "__pycache__" in file.parts or file.suffix.lower() not in (".md", ".py"):
            continue
        relative = file.relative_to(root).as_posix()
        try:
            if not file.resolve().is_relative_to(root):
                raise ValueError("file escapes project")
            content = file.read_text(encoding="utf-8")
            if relative == validator_name:
                content = omit_own_rule_constant(content)
            scanned += 1
            markdown = file.suffix.lower() == ".md"
            skill_doc = markdown and file.is_relative_to(root / SKILL_DIR)
            if skill_doc:
                skill_docs += 1
            for number, row in enumerate(content.splitlines(), 1):
                location = f"{relative}:{number}"
                if any(re.search(pattern, row, re.I) for pattern in RULES["residues"]):
                    clean.append(f"prohibited residue at {location}")
                if re.search(RULES["unfinished"], row, re.I):
                    unfinished.append(f"unfinished marker at {location}")
                if skill_doc and re.search(RULES["han"], row):
                    clean.append(f"Han character at {location}")
                if markdown and re.search(RULES["windows"], row):
                    paths.append(f"Windows path at {location}")
                # A data-source CLI value is unrelated to the removed user-facing interaction switch.
                interaction_row = re.sub(RULES["source_option"], "--source default", row)
                if re.search(RULES["retired_interaction"], interaction_row, re.I):
                    retired.append(f"obsolete user-facing interaction at {location}")
        except (OSError, UnicodeError, ValueError, SyntaxError) as error:
            clean.append(f"scan failed for {relative}: {error}")
    if skill_docs != 1 + len(SUPPORT):
        clean.append(f"expected eight skill Markdown files, found {skill_docs}")
    add("CLEAN_ROOM", clean, f"{scanned} Markdown/Python files scanned; {skill_docs} skill Markdown files free of Han characters; only own rule constant excluded")
    add("COMPLETENESS", unfinished, "no unfinished authoring markers")
    add("PATH_STYLE", paths, "Markdown paths use forward slashes")
    add("NO_MODE_SWITCHES", retired, "Markdown and Python have no retired mode switches or intermediate selection gate")

    problems = []
    def stage_body(number):
        fragment = main.partition(f"### Stage {number} |")[2]
        return fragment.split("\n### Stage ", 1)[0].split("\n## ", 1)[0]
    route = stage_body(1).partition("**1D | Autonomous Cross-Domain Judgment & Routing**")[2]
    scouting = stage_body(0).partition("**Step 0B |")[2]
    for phrase in ("Frontier Literature Scouting", "scripts/fetch_literature.py", "shared unquestioned premises",
                   "collective main-path capability ceilings", "inter-study tensions", "Anti-trivial-limitation",
                   "[Offline — No Front-Loaded Scouting]"):
        if phrase not in scouting:
            problems.append(f"missing Stage 0B requirement: {phrase}")
    for label in ("High-Value Cross-Domain", "Local Cross-Domain Opportunity", "Disciplinary Deepening"):
        if label not in route:
            problems.append(f"missing Stage 1D routing decision: {label}")
    if "(references/cross-domain-atlas.md)" not in route:
        problems.append("Stage 1D must directly route suitable cases to the atlas")
    if not re.search(r"7[–-]10\s+distinct", stage_body(2)):
        problems.append("Stage 2 must specify 7-10 prototypes")
    third = stage_body(3)
    for expression in (r"select\s+\*\*5\s+directions\*\*", r"at least 3 primary styles", r"strictly theoretical.*?at least 2 styles"):
        if not re.search(expression, third, re.I):
            problems.append("Stage 3 needs five directions and explicit general/theory style coverage")
    fourth = stage_body(4)
    if "Checked Replacements" not in fourth or "fewer than five" not in fourth:
        problems.append("Stage 4 must support checked replacements and honest shortfalls")
    contract = main.partition("## Output Contract")[2].partition("\n## ")[0]
    if "[Assumed]" not in main or "mid-run questioning" not in contract:
        problems.append("universal input contract must state assumptions and no intermediate questions")
    template = text_files.get((SKILL_DIR / "resources/idea-blueprint-template.md").as_posix(), "")
    for phrase in ("Idea 1", "Idea 5", "Shared Overview", "ID / Title", "Primary Style & Pathway",
                   "Cross-Domain & Source", "Core Research Bet", "First-Week Cost", "Suggested Priority",
                   "Stance", "North-Star Ambition", "7-Day Heartbeat Probe",
                   "Frontier Literature Scouting & Structural Gaps", "Cross-Paper Structural Questions",
                   "[Offline — No Front-Loaded Scouting]"):
        if phrase not in template:
            problems.append(f"missing compact output field: {phrase}")
    philosophy = main.partition("## Core Philosophy")[2].partition("\n## ")[0]
    if "Aggressive ambition in exploration, strict honesty in falsification" not in philosophy or "main-path capability ceilings" not in philosophy:
        problems.append("core philosophy must pair capability ambition with honest falsification")
    if "purely defensive hygiene patches" not in guardrails or "status flags" not in guardrails:
        problems.append("guardrails must reject purely defensive patches as core contributions")
    for phrase in ("Edge-Case Hygiene", "Main-Path Ceiling", "core operational primitive or representation"):
        if phrase not in stage_body(1):
            problems.append(f"missing main-path ceiling question: {phrase}")
    if re.findall(r"^- \*\*O([1-4])\s", stage_body(2), re.M) != list("1234"):
        problems.append("Stage 2 must define O1-O4 offensive engines")
    for pattern in (r"at least 3 must be offensive", r"at most 1 may be defensive", r"root mechanism", r"strict binary stance"):
        if not re.search(pattern, third, re.I):
            problems.append("Stage 3 must enforce offensive/defensive counts and mechanism-only defense")
    for phrase in ("North-Star Ambition", "7-Day Heartbeat Probe", "never shrink the research problem", "offensive ratio"):
        if phrase not in fourth:
            problems.append(f"missing ambition/probe separation: {phrase}")
    add("UNIVERSAL_DELIVERY", problems, "five blueprints, offensive portfolio, O1-O4 and ambition/heartbeat contract present")

    problems = []
    helper_path = root / SKILL_DIR / "scripts/fetch_literature.py"
    helper = text_files.get((SKILL_DIR / "scripts/fetch_literature.py").as_posix(), "")
    allowed = {"argparse", "datetime", "email", "html", "json", "re", "sys", "time", "unicodedata", "urllib", "xml"}
    try:
        parsed = ast.parse(helper)
        imports = set()
        for node in ast.walk(parsed):
            if isinstance(node, ast.Import):
                imports.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                imports.add((node.module or "").split(".")[0])
        if imports - allowed:
            problems.append("literature helper imports modules outside its declared standard-library set")
        options = {argument.value for node in ast.walk(parsed)
                   if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                   and node.func.attr == "add_argument"
                   for argument in node.args if isinstance(argument, ast.Constant)
                   and isinstance(argument.value, str)}
        for option in ("--query", "--years", "--limit", "--source"):
            if option not in options:
                problems.append(f"literature parser does not declare {option}")
        result = subprocess.run([sys.executable, "-I", "-B", str(helper_path), "--help"],
                                cwd=root, capture_output=True, encoding="utf-8", errors="replace", timeout=10)
        if result.returncode != 0:
            problems.append("literature CLI --help did not exit successfully")
        for option in ("--query", "--years", "--limit", "--source", "openalex", "arxiv", "pubmed"):
            if option not in result.stdout:
                problems.append(f"missing literature CLI option: {option}")
    except (SyntaxError, OSError, subprocess.TimeoutExpired) as error:
        problems.append(f"literature helper syntax/help failed: {type(error).__name__}")
    add("LITERATURE_HELPER", problems, "standard-library syntax and offline CLI --help pass")

    problems = []
    def get(name):
        return text_files.get((SKILL_DIR / "references" / name).as_posix(), "")
    adapters = get("input-adapters.md")
    for name in ("Domain", "Keywords", "Paper"):
        if not re.search(rf"^## {name} \|", adapters, re.M):
            problems.append(f"missing adapter: {name}")
    for phrase in ("Step 0B", "Shared Unquestioned Premises", "Collective Main-Path Capability Ceilings",
                   "Inter-Study Tensions, Contradictions, or Anomalies", "Anti-Trivial-Limitation Filter"):
        if phrase not in adapters:
            problems.append(f"missing cross-paper extraction rule: {phrase}")
    for name, pattern, expected in (
        ("first-principles-depth.md", r"^## L([1-5]) \|", list("12345")),
        ("cognitive-pathways.md", r"^## P([1-5]) \|", list("12345")),
        ("cognitive-pathways.md", r"^### O([1-4]) \|", list("1234")),
        ("stress-test-and-grounding.md", r"^## S([1-6]) \|", list("123456")),
        ("stress-test-and-grounding.md", r"^### Axis ([1-4]) \|", list("1234")),
    ):
        if re.findall(pattern, get(name), re.M) != expected:
            problems.append(f"incomplete ordered definitions: {name}")
    problems.extend(review_requirements(
        (stage_body(1), stage_body(2), third, fourth), get("first-principles-depth.md"),
        get("cognitive-pathways.md"), get("stress-test-and-grounding.md"), template))
    add("FRAMEWORK", problems, "adapters, L1-L5, P1-P5, O1-O4, S1-S6, four axes and five reviewer safeguards found")

    problems = []
    atlas = get("cross-domain-atlas.md")
    if re.findall(r"^## (\d{2}) \|", atlas, re.M) != [f"{i:02d}" for i in range(1, 13)]:
        problems.append("expected categories 01-12")
    chunks = re.split(r"^## \d{2} \|[^\n]*\n", atlas, flags=re.M)[1:]
    for number, chunk in enumerate(chunks, 1):
        section = re.split(r"^## ", chunk, maxsplit=1, flags=re.M)[0]
        if not 6 <= len(re.findall(r"^- \*\*", section, re.M)) <= 8:
            problems.append(f"category {number:02d} needs 6-8 prototypes")
    rows = re.findall(r"^\| M(\d+) .*$", atlas, re.M)
    if rows != [str(i) for i in range(1, 13)]:
        problems.append("expected motif rows M1-M12")
    for row in re.findall(r"^\| M\d+ .*$", atlas, re.M):
        fields = row.split("|")
        codes = set(re.findall(r"\b(?:0[1-9]|1[0-2])\b", fields[2]))
        if not 3 <= len(codes) <= 5:
            problems.append("each motif must reference 3-5 different categories")
    add("ATLAS", problems, "12 categories with 6-8 prototypes each; 12 motif rows")

    license_text = text_files.get("LICENSE", "")
    problems = []
    for phrase in ("MIT License", RULES["owner_fields"],
                   "Permission is hereby granted, free of charge", 'THE SOFTWARE IS PROVIDED "AS IS"'):
        if phrase not in license_text:
            problems.append("MIT text or requested owner fields missing")
    add("LICENSE", problems, "MIT text retained with the two owner-supplied fields")
    return reports


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    root = Path(__file__).resolve().parents[3]
    reports = validate(root)
    for status, label, message in reports:
        print(f"[{status}] {label}: {message}")
    counts = {s: sum(item[0] == s for item in reports) for s in ("PASS", "WARN", "FAIL")}
    print("Summary: " + " ".join(f"{key}={value}" for key, value in counts.items()))
    print("Static checks do not certify originality, legal provenance, or research validity.")
    return int(bool(counts["FAIL"]))


if __name__ == "__main__":
    raise SystemExit(main())
