# Episteme-Spark

**A research ideation skill built around deep first principles and optional cross-domain reasoning.**

[中文](README.md) · [Methodology](docs/methodology.md) · [Instructions](skills/deep-ideator/SKILL.md)

`deep-ideator` accepts a research area, concept keywords, or papers. It produces research blueprints that identify a substantive claim, retain real-world conditions, compare alternative explanations, and specify a falsification plan.

| Common failure | Required response |
| --- | --- |
| Incremental modules presented as conceptual progress | Name conventional solutions before changing the underlying question |
| A frontier problem reduced to a solved idealization | Preserve one or two frontier anchors and test their removal |
| Keywords combined by naming a new module | Extract each relation independently and test the proposed bridge |
| Similar prior work followed only by a disclaimer | Revise one supported assumption in a bounded collision-to-pivot round |
| An experiment plan without a discriminating prediction | Specify both executable operations and a signature prediction |

## Start here

```bash
git clone https://github.com/ebosong/episteme-spark.git
cd episteme-spark
python skills/deep-ideator/scripts/validate_skill.py
```

Validation requires Python 3.9+ and no third-party packages. It does not generate ideas; the host agent reads the skill and performs the workflow.

To try it without installation, ask an agent working in this repository:

```text
Read skills/deep-ideator/SKILL.md and the relevant linked references.
Use Auto mode to explore algorithmic governance and public trust.
Label missing context as assumptions. Search actual prior work when tools are
available; otherwise keep novelty explicitly unverified.
```

## Three first-class inputs

### Domain or open problem

```text
Use deep-ideator to explore degradation at solid-state battery interfaces.
Offer possible scopes before committing to one material or method.
I have six months, public data, existing measurement records, and modeling skills.
Prepare the two-column register, operational definitions, and frontier anchors.
Pause at Checkpoint 1 so I can select the most useful impasse.
```

The adapter makes the selected scope explicit instead of silently replacing a broad area with a popular implementation.

### Single or multiple keywords

```text
Use deep-ideator. Keywords: active immune tolerance + continual learning
in foundation models. Auto mode, offline for this run.
Describe both relational structures before proposing a bridge.
Identify a new discriminating prediction and where the biological analogy fails.
Do not attach a biological name to an otherwise unchanged module.
```

A single keyword such as “negative space” starts with an operational definition, a boundary example, and a change of context or carrier. An unrelated discipline is not required.

### Papers or abstracts

```text
Use deep-ideator on the materials-science abstract I will provide.
Separate explicit statements, inferred assumptions, and unknown details.
Examine whether mass loss and structural degradation have been operationalized
as the same thing. Do not invent sample sizes, instruments, or unreported controls.
Auto mode: return three directions and a first-week verification plan.
```

The skill can use one to three full papers, excerpts, abstracts, or links. An abstract's silence is not proof that the authors omitted an experiment.

## Interaction modes

Ordinary use pauses after Stage 1 at **Checkpoint 1**. The user selects the question worth pursuing.

**Auto** runs through the checkpoint only when explicitly requested. Missing context is marked `[Assumed — 请按需修正]`; it never implies that data access or experiment approval already exists.

**Upgrade** treats an existing proposal as a baseline to surpass. It can be combined with any input type and with Auto. The method may survive as a useful application even if its novelty claim does not.

## Architecture

```mermaid
flowchart LR
    A["Stage 0: adapt input and record constraints"] --> B["Stage 1: two columns, L1-L5, frontier anchors"]
    B --> C{"Checkpoint 1: selection or Auto?"}
    C -->|Yes| D["Stage 2: generate and explore"]
    C -->|No| U["Wait for user selection"]
    U --> D
    D --> E["Stage 3: diversify and deepen"]
    E --> F["Stage 4: evidence, S1-S6, four axes, kill test"]
```

The five levels move from observed components to basic commitments, operational definitions, class-wide constraints, and abductive explanations with additional predictions.

Five equal pathways support conceptual revision, anomaly explanation, principled limits, problem/carrier redesign, and optional structural integration. The atlas contains twelve knowledge categories with six relational prototypes each, indexed by twelve motifs. It is loaded only when relevant.

Three final directions should span at least two primary epistemic styles: formal theory, physical/system mechanism, empirical/causal investigation, or conceptual/carrier reconstruction. This does not require multiple disciplines. A request for one direction remains a request for one direction.

## What a blueprint contains

1. The changed question, conventional baselines, known foundations, and retained frontier anchors.
2. Variables, relations, mechanism, and unresolved bridge; a mapping only when actually used.
3. A signature prediction, abbreviated **Sig**, contrasting the proposal with a named alternative.
4. Relevant value axes and the concrete findings of S1-S6.
5. A minimal test setting, available resources, and unresolved dependencies.
6. A seven-day plan with Go, No-Go, and Inconclusive conditions.

The four axes concern conceptual shift, explanatory/predictive power, structural generality, and frontier leverage/testability. They are explained with evidence rather than aggregated into a score or publication probability.

The pressure tests address precedent (S1), superficial depth (S2), structural emergence (S3), discrimination (S4), assumptions and hard boundaries (S5), and preservation of the core question in a smaller test (S6).

When prior work substantially overlaps, **Collision-to-Pivot** allows one round: identify actual sources, extract two supported premises, revise one through conceptual analysis, and state the narrower claim and new prediction. Missing evidence is reported, not filled with invented premises.

Offline status is `[未联网查重 — 拿到邻近文献后可触发 Collision-to-Pivot]`. A real preliminary search uses `[已联网初查]`; neither status certifies novelty. User-supplied full texts can support a bounded comparison even without network access.

## Installation across hosts

Run full validation in the source repository first. Copy the entire `skills/deep-ideator/` folder, including references. The validator checks the whole repository; run it from the source checkout if only the skill folder was installed.

From the repository root, choose one destination:

```bash
# Codex user location; a project can instead use .agents/skills
spark_parent="$HOME/.codex/skills"
# Claude Code: spark_parent="$HOME/.claude/skills"
# Cursor: spark_parent="$HOME/.cursor/skills"
# Antigravity: spark_parent="$HOME/.gemini/config/skills"

if [ -e "$spark_parent/deep-ideator" ]; then
  printf '%s\n' 'Destination exists; compare or back it up first.' >&2
  exit 1
fi
mkdir -p "$spark_parent"
cp -R skills/deep-ideator "$spark_parent/deep-ideator"
```

Current Codex documentation also lists `~/.agents/skills/` for user discovery. Choose the path your client uses and avoid duplicate installations. Project discovery uses `.agents/skills/`. [Codex documentation](https://learn.chatgpt.com/docs/build-skills)

PowerShell installation uses the same choice of directory:

```powershell
$sparkParent = Join-Path $env:USERPROFILE '.codex/skills'
# Alternatives: '.claude/skills', '.cursor/skills', '.gemini/config/skills'
# Project scope: './.agents/skills'
$sparkTarget = Join-Path $sparkParent 'deep-ideator'
if (Test-Path -LiteralPath $sparkTarget) { throw 'Destination exists; compare or back it up first.' }
New-Item -ItemType Directory -Path $sparkParent -Force | Out-Null
Copy-Item -LiteralPath './skills/deep-ideator' -Destination $sparkTarget -Recurse
```

Invoke `$deep-ideator` in Codex or `/deep-ideator` through Claude Code's skill command mechanism. In other hosts, use their skill selector or explicit natural-language reference. Tool access and discovery are controlled by the host; portable packaging does not certify runtime behavior in every client.

Host references: [Claude Code](https://code.claude.com/docs/en/skills), [Cursor](https://cursor.com/docs/context/skills), [Antigravity](https://antigravity.google/docs/skills/).

## Validation and repository map

```bash
python skills/deep-ideator/scripts/validate_skill.py
```

The script checks thirteen deliverables, metadata, line counts, seven direct references, framework identifiers, atlas coverage, paths, and specified text residues. `CLEAN_ROOM` scans Markdown and Python, excluding only the validator's own literal rule constant.

Acceptance requires `FAIL=0`; release material should also have `WARN=0`. The main instruction target is 280-400 lines and the methodology document is 150-250 lines. Metadata parsing supports this package's flat string format, not arbitrary YAML.

- [Input adapters](skills/deep-ideator/references/input-adapters.md)
- [First-principles depth](skills/deep-ideator/references/first-principles-depth.md)
- [Cognitive pathways](skills/deep-ideator/references/cognitive-pathways.md)
- [Cross-domain atlas](skills/deep-ideator/references/cross-domain-atlas.md)
- [Stress tests and grounding](skills/deep-ideator/references/stress-test-and-grounding.md)
- [Blueprint](skills/deep-ideator/resources/idea-blueprint-template.md)
- [Three input showcases](skills/deep-ideator/examples/showcase-cases.md)

## Limits and license

The project is written as a standalone implementation of its supplied requirements and has no dependency on another skill package. Text-residue scanning cannot establish historical independence, legal provenance, scientific originality, or correctness.

Cognitive labels organize work; examples and synthetic abstracts are teaching materials, not reported discoveries. Claims still need appropriate proofs, observations, experiments, and independent scrutiny.

Distributed under the [MIT License](LICENSE). The two owner-supplied copyright fields are intentionally unfilled; the publisher must supply the real year and rights holder. Subject to the license terms, the material may be used, modified, and distributed, including commercially.
