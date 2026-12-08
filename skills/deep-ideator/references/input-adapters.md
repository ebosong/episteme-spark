# Input Adapters & Front-Loaded Literature Scouting

Read silently in Stage 0. Any research topic, phrase, material, or draft idea is processed directly without asking the user to classify inputs or fill out a questionnaire.
Domain, Keywords, and Paper operate as composable internal parsing lenses; the default execution completes in one pass targeting five distinct blueprints plus a comparison table.

## Domain | Field or Open Problem

Applies when the user provides a research area, practical bottleneck, or unexplained phenomenon.
Establish domain boundaries, target outcomes, prevailing explanatory frameworks, and observed failure modes.
For wide topics, silently compare plausible research cuts (e.g., representational identifiability vs. belief revision after environmental change), commit to one cut, and state its scope and rationale transparently in the shared overview—never silently collapsing an entire field into one popular model.
Treat mainstream approaches as unverified background until supported by retrieved or supplied materials.
Produce an internal intake summary: target object, unit of analysis, real-world outcome, provisional focus, available materials, and critical unknowns.

## Keywords | Single and Multi-Concept Inputs

### Single Keyword

Start by stating the term's operational meaning rather than jumping straight to applications.
Define two boundary cases: what observation counts as an instance of the concept, and what superficially similar phenomenon does not belong.
Strip away its habitual carrier and check where the underlying relation still holds; stay within the native discipline when cross-domain migration adds no predictive leverage.
Probe independently whether changing scale, observer, carrier, or task reverses the concept's function (e.g., defining "negative space" operationally as task-relevant unoccupied structure and comparing position vs. total area before inventing new module names).

### Multi-Keyword Collision

Fill four fields independently for each keyword before naming any combination:

| Field | Requirement |
| --- | --- |
| Relational Structure | Which entities interact via what regulation, constraint, flow, or information coupling |
| Intervention Lever | What concrete operation perturbs the relation and what measurable quantity responds |
| Validity Conditions | Which conditions belong to the core definition vs. habitual application settings |
| Non-Transferable Elements | Which properties, timescales, or causal mechanisms cannot carry over to the other side |

Identify the genuine connection type: shared relational structure, conflicting objectives, complementary evidence, or no defensible link.
A shared relation alone is insufficient; specify what new discriminating prediction emerges from combining both sides.
"Use term A as a tool for term B" is merely a routine application—keep searching for a researchable relational question.
When no sound link exists, propose an explicit bridging subproblem or separate the two inquiries instead of forcing an artificial synthesis.
Stage 1D determines cross-domain value autonomously; activate P5 and load the atlas only when distant structural mapping is warranted. Multi-keyword input does not imply P5.
Biological terms and computational mechanisms never map word-for-word: cellular selection, immune tolerance, and parameter updates differ in entities, timescales, and causal dynamics.

## Paper | Manuscripts, Abstracts, and Method Materials

Begin with a strict material inventory distinguishing full text, abstract, user excerpts, accessible links, and inaccessible sections.
When a link is readable, inspect core definitions, methodology, and limitations first; when only an abstract is supplied, explicitly respect the information boundary.
Restate the paper as `claim -> evidence form -> necessary premises -> scope limitations`.
Identify 2–3 load-bearing premises while separating three provenance states:

- **Explicit**: Conditions stated directly in the supplied text, citing sentence, section, or page.
- **Inferred**: Candidate premises deduced from visible mechanisms, stating the exact reasoning.
- **Unknown**: Details requiring full text, supplementary material, or author clarification.

Never supply missing randomization, sample sizes, measurement error, or parameter choices on an author's behalf, and never declare omitted abstract details to be missing experiments.
Hard-core vs. protective-belt layering is an analytical lens of the current run, not a philosophical stance attributed to the authors.
With multiple papers, compare how each defines the same construct, what evidence supports it, and where conditions intersect or conflict.
Output an intake summary: visible claims, reading depth, premise statuses, unread parts, and specific relations worth challenging.

## Silent Fusion of Existing Ideas & Mixed Materials

When the user supplies an existing method or rough idea, restate its concrete operations and place it into Column A as a baseline to surpass; retain practical utility while requiring a new proposition and evidence for originality.
When papers and keywords arrive together, let Paper govern evidentiary bounds while Keywords propose relational connections.
When a domain and a keyword arrive together, let Domain set scope while the single-keyword lens interrogates the concept.
Record missing timeline, hardware, or domain background as unknown and proceed with minimal `[Assumed]` markers and conditional branches—never pausing to ask questions.
For ultra-brief or ambiguous inputs, declare a sensible provisional focus in the final overview; when primary materials are absent, deliver conditional blueprints without pretending empirical support exists.
When a file or link cannot be read, proceed from visible text, log the reading boundary, and note the minimal missing evidence rather than halting.
Inherit constraints from prior turns directly; never assume ungranted data access, ethics approval, or equipment.
Disambiguate polysemous terms explicitly and preserve clinical, institutional, or normative evidence standards where relevant.

## Intake Completion Criterion

The reader should immediately see what is being investigated, what supplied materials actually support, which connections remain hypothetical, and what scope this run adopts. This summary feeds Stage 1 anatomy and never certifies novelty.

## Step 0B | Frontier Literature Scouting

Immediately after silent scoping—and before Stage 2 exploration—execute front-loaded scouting with no user switch required.
Decompose the object, core mechanism, and realistic conditions into 2–3 targeted query groups: one precise topic query, one mechanistic synonym query, and one competing-explanation or boundary query.
For non-English inputs, preserve native terminology while crafting precise English database queries; the script does not translate, so the agent handles semantic translation.
For multi-keyword inputs, clarify each side before querying their relational bridge rather than searching only a concatenated title.
For paper inputs, search newer follow-ups, competing mechanisms, and alternative definitions of the same problem; a seed paper may be older if its year is clearly noted.

### Script Execution & Data Interpretation

From the repository root run `python skills/deep-ideator/scripts/fetch_literature.py --query "robot manipulation memory" --query "tactile memory control" --limit 12`.
In an installed skill directory, invoke that directory's actual `scripts/fetch_literature.py` path; never write temporary search files into the skill directory.
`--query` accepts repeated or multiple quoted strings; defaults are `--years 2`, `--limit 10`, and `--source auto` (merging OpenAlex and arXiv), with single-source options `--source openalex`, `--source arxiv`, and `--source pubmed`.
Plain phrases work directly; boolean AND/OR expressions are interpreted by the upstream service, and database-specific syntax should be used only with the matching source.
The year window uses the local clock: `--years 2` spans January 1 of the previous year through today, excluding future dates; the JSON `window` field reports exact bounds.
Keyless access suits small-scale queries allowed by upstream services; on rate limits, never demand user API keys—switch to available host search tools or degrade cleanly.
The script enforces per-request timeouts, at most one short retry, inter-source throttling, and response-size caps; PubMed queries IDs first and fetches abstracts next.
OpenAlex inverted-index abstracts are reconstructed in token order; missing abstracts stay empty with `metadata_only` and are never guessed.
Fields `title`, `authors`, `year`, `source`, `abstract`, `url`, and `data_source` report verified bibliographic details; `doi`, dates, `matched_queries`, and `data_sources` support deduplication.
Status `ok` means results returned; `empty` means requests succeeded with zero hits; `partial` means some sources failed while usable records remain; `offline` means all sources failed with `papers: []`.
Continue cleanly on `partial` while noting missing sources; never mislabel `empty` as network failure or silently widen the year window.
Failure reasons include rate limits, rejections, timeouts, or parse errors—do not equate `offline` literally with physical disconnection.

### Selecting 6–12 Representative Recent Works

Target the past 1–2 years; select by relevance, recency, and methodological diversity rather than citation count alone.
The script deduplicates by title and DOI, yet near-identical titles or renamed versions still require inspection.
Returned entries are a candidate pool, not an exhaustive systematic review; supplement missing abstracts or off-topic hits with host search tools when available.
Never count a preprint and its published version as two independent items; reserve slots for distinct competing approaches.
Across multiple query passes, deduplicate globally and record actual queries, date window, and source successes/failures.
When genuinely relevant works number fewer than 6, report the real count and coverage gap rather than padding with off-topic papers.
Focus close reading on definitions, mechanisms, and limitations; never treat promotional abstract claims as community-verified facts.

### Reading Depth & Evidence Ledger

Assign each selected paper an `R` ID recording verified title, authors, year, venue, URL, and actual reading depth (title / abstract / text excerpt).
Titles support only topical placement; abstracts support explicit author summaries; body premises and experimental details require reading the relevant passage.
An abstract omitting a limitation does not mean the authors ignored it; never fabricate missing fields, and state which version is cited when preprints and journal editions differ.
Receiving an abstract from a script never equates to full-paper comprehension—evaluate what each record actually supports.

### Anti-Trivial-Limitation Filter: Three Cross-Paper Structural Gap Classes

1. **Shared Unquestioned Premises**: Compare operational definitions and method assumptions across at least two independent works; separate explicit statements from inferences, supply a counterexample and scope, and route directly into L2/L3.
2. **Collective Main-Path Capability Ceilings**: Under comparable tasks, observability, and budgets, identify capabilities or scaling bottlenecks that multiple recent routes collectively fail to support; route into Main-Path Ceiling, FA1–FA2, and O1–O4 (label as working hypotheses if no shared benchmark exists).
3. **Inter-Study Tensions, Contradictions, or Anomalies**: Rule out differences in tasks, scales, metrics, datasets, or premises first, then articulate competing explanations and a discriminating observable; route into L5 without mislabeling incomparable setups as contradictions.

Polite boilerplate limitations ("small dataset", "slow runtime", "future multimodal extension") never become research questions directly; ask what shared definition, identifiability limit, or main-path ceiling lies beneath.
Three sentences in one paper do not make a cross-paper pattern; record support/insufficiency per gap class and mark unsupported classes as unconfirmed instead of inventing consensus.
Synthesize 2–4 cross-paper questions `U` using: `gap class -> structural question -> supporting R & reading depth -> competing explanation / gap -> L/O/FA destination`.
Enter representative recent routes into Column A as precedent baselines without disparaging recent work—what is blocked is rebranding those routes as new contributions.
Every subsequent prototype `I` notes which `U` it addresses and which condition of `R` it transcends; map final Idea IDs back to `U` to close the `literature -> gap -> principle -> blueprint` loop.
Stage 4 reuses already-read materials for targeted mechanism-level checks and one Collision-to-Pivot round without repeating broad topic sweeps.

### Continuing Offline Without Friction

If the user forbids network access, issue no requests. If the script fails, try available host search tools; if both are unavailable, mark `[Offline — No Front-Loaded Scouting]`, provide 2–3 recommended queries, and run Stages 1–4 uninterrupted.
Preserve user-supplied materials while distinguishing material analysis from fresh field scouting; never present inferred gaps as retrieved literature findings.
In the opening overview, list 5–8 retrieved representative works and 2–4 `U` items mapped to Ideas (or actual counts if fewer); offline runs replace the table cleanly with status, queries, and boundaries.
