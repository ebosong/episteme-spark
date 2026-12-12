# Episteme-Spark

[中文](README.md) · [Methodology](docs/methodology.md) · [Skill Specification](skills/deep-ideator/SKILL.md)

---

## Overview

**Episteme-Spark** is an open-source research ideation skill (`deep-ideator`) grounded in layered First Principles analysis, front-loaded literature gap synthesis, autonomous cross-disciplinary structural mapping, and top-venue reviewer reality safeguards.

Designed to be discipline-agnostic and interaction-free, it requires no mode switches or preliminary questionnaires. Given a research domain, concept keywords, a preliminary proposal, or paper abstracts, the workflow executes recent-literature scouting, cross-paper structural gap extraction, conceptual anatomy, autonomous cross-domain routing, and epistemic stress testing in a single pass—delivering **5 distinct, falsifiable Idea Blueprints** alongside a comparative synthesis table.

---

## Motivation

When general-purpose large language models are prompted to generate scientific or technical research proposals, outputs systematically exhibit four recurring failure modes:

1. **Incremental Patch Bias**: Models default to high-probability conventions within existing literature—appending auxiliary modules, reweighting objectives, or concatenating trending terminology—without advancing the underlying conceptual structure.
2. **Rediscovery of Classical Idealizations**: When instructed to reason from "first principles," models frequently strip away irreducible contemporary conditions, collapsing live research problems into idealized formulations solved decades ago.
3. **Defensive Exception-Handling Bias**: When rigor and short-term feasibility are emphasized, ideation disproportionately gravitates toward local error containment (anti-jitter, rollback, contamination guards, cache protection) rather than reformulating core primitives to raise the field's capability ceiling.
4. **Academic Toy & Buzzword Bias**: Without reality-grounding safeguards, proposals frequently disguise thin ideas under cross-domain jargon, rely on unscalable bespoke structures that contravene contemporary data and compute scaling, overlook confounding noise in proxy signals, depend on contrived scenarios or strawman baselines, or reduce continuous complex systems into coarse discrete toy theorems proving truisms.

To counter these biases, `deep-ideator` adopts the principle of **"ambitious capability construction during exploration, strict evidence- and reality-gated falsification during convergence"**: recent literature anchors the problem boundary upfront, resource and reviewer anxiety are vaulted while targeting main-path primitives, and surviving hypotheses pass five reviewer-grade safeguards, bounded prior-art pivoting, and minimal falsification design.

---

## Methodology & Evaluation Standards

### Five-Stage Cognitive & Falsification Workflow

```mermaid
flowchart LR
    S0["Stage 0: Silent input parsing & constraint vault"] --> L["Step 0B: Recent literature scouting · Cross-paper structural gaps"]
    L --> S1["Stage 1: Two-column suppression · L1-L5 anatomy · Ceiling · Frontier anchors"]
    S1 --> R{"Stage 1D: Autonomous cross-domain routing"}
    R -->|High or local value| X["Consult 12-domain atlas · Select 1-3 distant relational anchors"]
    R -->|Disciplinary deepening| D["Deepen native concepts & internal mechanisms"]
    X --> S2["Stage 2: O1-O4 offensive engines x P1-P5 pathways · 7-10 prototypes"]
    D --> S2
    S2 --> S3["Stage 3: Select 5 · Offensive ratio · Diversity · Naked-idea & reviewer vetoes"]
    S3 --> S4["Stage 4: Mechanism-level pivot · S1-S6 · 4 value axes · 7-day heartbeat probe"]
```

### Core Principles

- **Front-Loaded Structural Gap Synthesis (Stage 0B)**
  - Formulates targeted multilingual queries and retrieves 6–12 representative works from the past 1–2 years via a zero-dependency scholarly helper (combining OpenAlex and arXiv, with optional PubMed support) and host search tools.
  - Rather than converting routine author-stated limitations (e.g., dataset scale or runtime overhead) into incremental patches, the workflow extracts three structural cross-paper gaps: **shared unquestioned premises** (feeding `L2/L3`), **collective main-path capability ceilings** (feeding frontier anchors and `O1–O4`), and **inter-study tensions or anomalies** (feeding `L5`). In offline environments, it transparently records `[Offline — No Front-Loaded Scouting]` and proceeds without fabricating citations.
- **Five-Level First Principles (`L1–L5`) & Contemporary Frontier Anchors (`FA`)**
  - Progresses from observed variables (`L1`, entry only) to separating a research program's hard core from its protective belt (`L2`, Lakatos), interrogating operational definitions (`L3`), elevating constructive heuristics to class-wide principle boundaries (`L4`, Einstein), and formulating abductive hypotheses with novel predictions from anomalies (`L5`, Peirce).
  - Retains 1–2 irreducible contemporary conditions (`FA`) validated by a **deletion test**: if removing `FA` reduces a claim to known classical results, that core is treated strictly as calibration rather than frontier novelty.
- **Four Offensive Engines (`O1–O4`) & Five Equal Pathways (`P1–P5`)**
  - Operates orthogonally across five equal pathways (`P1` conceptual re-definition, `P2` anomaly abduction, `P3` principle boundaries, `P4` problem/carrier redesign, `P5` cross-domain structural integration) using four capability-oriented engines:
    - `O1` **Unifying Core Primitive**: replace fragmented heuristics with a single scalable mathematical, physical, or computational primitive;
    - `O2` **Capability Ceiling Expansion**: unlock task regimes unattainable under current paradigms;
    - `O3` **Liability-to-Mechanism Inversion**: repurpose forgetting, noise, slip, or capacity limits into mechanisms for abstraction or active identification;
    - `O4` **New Scaling Axis**: identify variables along which capability compounds with interaction, coverage, or test-time compute.
- **Autonomous Cross-Domain Routing & 12-Domain Knowledge Atlas**
  - Stage 1D explicitly decides among **high-value cross-domain synthesis**, **local cross-domain opportunity**, and **disciplinary deepening**, avoiding forced interdisciplinary gimmicks.
  - When cross-domain transfer yields genuine predictive leverage, the workflow consults the [12-category × 12-motif atlas](skills/deep-ideator/references/cross-domain-atlas.md) (spanning formal, physical, life, ecological, neural/cognitive, medical, economic/game, social/legal, engineering/design, linguistic, historical/philosophical, and aesthetic domains), explicitly specifying source relation, target operational correspondence, emergent prediction, and mapping failure boundary.
- **Decoupling Research Ambition from Initial Verification**
  - Explicitly separates **North-Star Ambition** (the long-term capability or theoretical advance) from the **7-Day Heartbeat Probe** (the minimal crucial test of the core leap in week one), preventing short-term feasibility from shrinking the research problem into a minor patch.

### Evaluation & Falsification Standards

1. **Two-Column Baseline Suppression & Naked-Idea Test**: Explicitly records conventional incremental solutions and purely defensive fixes (Column A) alongside known classical foundations (Column B) as fair baselines. Before selection and at `S2`, every proposal is restated in one plain jargon-free sentence to reject buzzword-dressed truisms, relabeled heuristics, and contrived constructions.
2. **Offensive Portfolio, Flexible Epistemic Diversity & Anti-Toy-Theorem Gate**: Among the 5 final blueprints, **at least 3 must be offensive** (at most 1 defensive direction, which must address a root mechanism). Judged by primary claim and decisive evidence, the portfolio normally spans **at least 3 primary styles** (at least 2 for strictly theoretical scopes). Continuous complex systems may be covered cleanly by Mechanistic, Empirical, and Reconstructive directions without forcing a token theoretical card; formal theory enters only when it informs algorithm design, training dynamics, or consequential model boundaries—rejecting coarse discretizations that merely recover truisms.
3. **Four Value Axes & `S1–S6` Reality-Grounded Stress Tests**: Grounds scholarly value across Conceptual Shift, Explanatory & Predictive Power, Structural Generality, and Frontier Leverage & Testability (without fabricated acceptance scores), auditing precedent, depth, cross-domain emergence, discrimination, hidden premises, and downscaled validity:
   - **Anti-Contrived-Toy & Hard-Part Confrontation (`S4`)**: Confronts the most competitive practical alternative on ordinary tasks, rejects strawman baselines, and forbids hiding the field's core bottleneck inside an undefined module;
   - **Scalability & Signal-to-Confounder Audit (`S5`)**: Verifies compatibility with abundant contemporary data, compute, and representation scaling (requiring indispensable physical justification for scarce instrumentation) and demands observable separation controls for the **two leading task-irrelevant confounders** in every intermediate proxy signal.
4. **Collision-to-Pivot & Pre-Committed Falsification**: Stage 4 reuses the initial literature pool to perform mechanism-specific overlap checks; substantial overlap triggers one text-grounded **Collision-to-Pivot** refinement, while insufficient evidence is disclosed transparently. Every blueprint specifies a discriminating signature prediction (`Sig`) and pre-committed `Go / No-Go / Inconclusive` criteria.

---

## Installation & Usage

### 1. Install the Skill

Clone this repository and copy the entire `skills/deep-ideator/` directory into your agent host's skills folder (preserve all references and scripts; do not copy `SKILL.md` alone):

```bash
git clone https://github.com/ebosong/episteme-spark.git
cd episteme-spark

# Select the target directory for your client:
# Codex:       "$HOME/.codex/skills"         (or project-level .agents/skills)
# Claude Code: "$HOME/.claude/skills"
# Cursor:      "$HOME/.cursor/skills"
# Antigravity: "$HOME/.gemini/config/skills"
spark_parent="$HOME/.codex/skills"
mkdir -p "$spark_parent"
cp -R skills/deep-ideator "$spark_parent/deep-ideator"
```

Windows (PowerShell):

```powershell
# Target options: '.codex/skills' | '.claude/skills' | '.cursor/skills' | '.gemini/config/skills' | './.agents/skills'
$sparkParent = Join-Path $env:USERPROFILE '.codex/skills'
New-Item -ItemType Directory -Path $sparkParent -Force | Out-Null
Copy-Item -LiteralPath './skills/deep-ideator' -Destination (Join-Path $sparkParent 'deep-ideator') -Recurse
```

### 2. Invocation

Invoke `$deep-ideator` in Codex, `/deep-ideator` in Claude Code, or reference `deep-ideator` in any compatible host with any research input to generate the complete overview, 5 blueprints, and comparison table in a single turn:

```text
# Research domain or open problem
Use deep-ideator: physical interaction and generalization in VLA / Robot-Use

# Single or multiple concept keywords
Use deep-ideator: active immune tolerance and continual learning in foundation models

# Paper abstract or existing proposal
Use deep-ideator on this abstract: "..."
```

The bundled literature helper can also be invoked standalone (Python 3.9+ standard library only, no API key required; `--source auto` queries OpenAlex and arXiv, with `openalex`, `arxiv`, and `pubmed` selectable individually; degrades cleanly to `offline` status without network access):

```bash
python skills/deep-ideator/scripts/fetch_literature.py --query "embodied manipulation memory" --limit 6
python skills/deep-ideator/scripts/fetch_literature.py --query "immune tolerance" --query "regulatory immune memory" --years 2 --limit 10 --source pubmed
```

Released under the [MIT License](LICENSE).
