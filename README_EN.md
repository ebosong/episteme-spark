<div align="center">

# Episteme-Spark

**Any Input · Zero Modes · Zero Mid-Run Pauses · Autonomous First Principles & Cross-Domain Judgment · Five Novel Ideas in One Shot**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Skill: deep-ideator](https://img.shields.io/badge/Skill-deep--ideator-8A2BE2.svg)](skills/deep-ideator/SKILL.md)
[![Disciplines: All Fields](https://img.shields.io/badge/Disciplines-All%20Fields-00A86B.svg)](skills/deep-ideator/references/cross-domain-atlas.md)
[![Validator: Zero Dependencies](https://img.shields.io/badge/Validator-Python%20Stdlib-orange.svg)](skills/deep-ideator/scripts/validate_skill.py)

[中文](README.md) · [Methodology](docs/methodology.md) · [Skill Entry](skills/deep-ideator/SKILL.md) · [Showcases](skills/deep-ideator/examples/showcase-cases.md)

</div>

---

> **Epistēmē** (Greek: principled scientific knowledge) + **Spark** (breakthrough ignition)
>
> Drop in **a research area, keywords, a rough idea, or 1–3 papers/abstracts**. `deep-ideator` silently adapts without asking setup questions, dives into five-level First Principles, autonomously decides **whether and how** to bridge disciplines, and delivers **five distinct, falsifiable research blueprints + a one-page comparison table** in a single response.

---

## Why Episteme-Spark?

Brainstorming research or technical ideas with general-purpose AI routinely falls into two traps:

1. **Incremental Engineering Patches**: AI defaults to high-probability tropes—adding a weight, swapping a backbone, or pasting two buzzwords together—with zero conceptual progress.
2. **Re-inventing Textbook Wheels**: When pushed for "first principles," AI often strips away modern real-world conditions and re-derives solved classical idealizations as if they were original breakthroughs.

`deep-ideator` turns philosophy of science (Lakatos, Einstein, Peirce) and human creative cognition into a frictionless, five-stage ideation engine:

| Common AI Ideation Failure | How `deep-ideator` Fixes It |
| :--- | :--- |
| Incremental tweaks disguised as breakthroughs | **Two-Column Suppression**: explicitly names conventional patches (Column A) and known classical bedrock (Column B) as baselines, forbidding rebranding |
| Shallow cost-breakdown "first principles" | **L1–L5 Layered Anatomy**: probes hard core vs. protective belt, operational definitions, class-wide principle limits, and anomaly-driven abduction |
| Over-abstraction into solved toy problems | **Contemporary Frontier Anchors + Deletion Test**: retains 1–2 irreducible real-world conditions; removing them must not collapse back into Column B |
| Multi-keyword inputs reduced to `A + B` pasting | **Relational Extraction & Failure Boundaries**: extracts each side's relational structure independently and tests whether a bridge yields new predictions |
| Forced cross-disciplinary gimmicks | **Stage 1D Autonomous Cross-Domain Judgment**: explicitly decides whether and how to bridge disciplines; disciplinary deepening stands as an equal path |
| Prior-work overlap followed only by a disclaimer | **One-Round Collision-to-Pivot**: extracts two text-supported premises from real colliding papers and revises one to sharpen the frontier claim |
| Vague proposals with no kill condition | **Dual-Dimension 7-Day Falsification**: combines executable daily actions with a discriminating signature prediction (`Sig`) and `Go / No-Go / Inconclusive` |

---

## Architecture

```mermaid
flowchart LR
    S0["Stage 0: Silently interpret input & vault V"] --> S1["Stage 1: Two columns · L1-L5 · Frontier anchors"]
    S1 --> R{"Stage 1D: Autonomous cross-domain judgment"}
    R -->|High or local value| X["Read atlas · pick 1-3 distant relational anchors"]
    R -->|Disciplinary deepening| D["Develop native concepts & mechanisms"]
    X --> S2["Stage 2: Generate 7-10 distinct prototypes"]
    D --> S2
    S2 --> S3["Stage 3: Select 5 · >=3 primary styles · Sig"]
    S3 --> S4["Stage 4: Prior-art pivot · S1-S6 · replacements"]
    S4 --> O["One overview + 5 compact blueprints + comparison table"]
```

### Key Mechanisms

- **Five-Level First Principles (`L1–L5`)**: Phenomenon & variables (`L1`, entry only) → hard core vs. protective belt (`L2`) → operational re-definition (`L3`) → class-wide principle boundaries (`L4`) → anomaly-driven abductive hypotheses & new predictions (`L5`).
- **Autonomous Cross-Domain Routing × 12-Domain Knowledge Atlas**: Stage 1D explicitly chooses **high-value cross-domain work**, **local cross-domain opportunity**, or **disciplinary deepening**. When bridging adds real predictive power, it consults the [12-category × 12-motif atlas](skills/deep-ideator/references/cross-domain-atlas.md) spanning formal, physical, life, ecological, neural/cognitive, medical, economic/game, social/legal, engineering/design, linguistic, historical/philosophical, and artistic/aesthetic structures.
- **Epistemic Style Diversity**: The final **5 blueprints** span at least **3 of 4 primary styles** (formal theory, physical/system mechanism, empirical/causal, conceptual/carrier reconstruction; at least **2** under strictly theoretical scopes), judged by primary claim and decisive evidence.
- **Four Original Value Axes + `S1–S6` Stress Tests**: Grounds value across Conceptual Shift, Explanatory & Predictive Power, Structural Generality, and Frontier Leverage & Testability (no fabricated acceptance scores), audited by precedent/pivot (`S1`), depth/relapse (`S2`), cross-domain emergence (`S3`), discrimination (`S4`), hidden premises & boundaries (`S5`), and edge-preserving downscaling (`S6`).

---

## One Line In, Five Distinct Ideas Out

No switches to memorize and no mid-run questionnaires. Domain, Keywords, Papers, and existing ideas act as silent internal lenses; missing context is lightly marked `[Assumed]`:

```text
# A domain or open problem
Use deep-ideator: degradation at solid-state battery interfaces.

# Single or multiple keywords
Use deep-ideator: active immune tolerance and continual learning in foundation models.

# A paper abstract or existing rough idea
Use deep-ideator on this abstract: "A film loses mass more rapidly at high humidity; the abstract does not report thickness or moisture correction."
```

> **Minimal-Input Trial Highlight**: Given just a short phrase (*"finite memory in embodied navigation"*), `deep-ideator` ran end-to-end with zero questions, checked 2024–2026 literature for real Collision-to-Pivot refinement, judged disciplinary deepening more appropriate than decorative analogies, and delivered **5 distinct blueprints spanning all 4 primary epistemic styles** plus a prioritized 7-day execution table.

---

## Quick Install (Multi-Host Compatible)

> Note: Copy the **entire `skills/deep-ideator/` directory** (copying only `SKILL.md` leaves out its on-demand references).

### 1. Clone and Run the Zero-Dependency Validator
```bash
git clone https://github.com/ebosong/episteme-spark.git
cd episteme-spark
python skills/deep-ideator/scripts/validate_skill.py
```
> Requires Python 3.9+ with no third-party packages. The script runs 13 static structural and hygiene checks; ideas are generated by your host AI agent reading the skill.

### 2. Install into Your Agent Client

**macOS / Linux (Bash / Zsh)**
```bash
# Pick one target directory for your host client:
# Codex (user):       spark_parent="$HOME/.codex/skills"   # or project-level .agents/skills
# Claude Code (user): spark_parent="$HOME/.claude/skills"
# Cursor (user):      spark_parent="$HOME/.cursor/skills"
# Antigravity (user): spark_parent="$HOME/.gemini/config/skills"

spark_parent="$HOME/.codex/skills"
mkdir -p "$spark_parent"
cp -R skills/deep-ideator "$spark_parent/deep-ideator"
```

**Windows (PowerShell)**
```powershell
# Pick one target path:
# Codex: '.codex/skills' | Claude Code: '.claude/skills'
# Cursor: '.cursor/skills' | Antigravity: '.gemini/config/skills' | Project: './.agents/skills'
$sparkParent = Join-Path $env:USERPROFILE '.codex/skills'
New-Item -ItemType Directory -Path $sparkParent -Force | Out-Null
Copy-Item -LiteralPath './skills/deep-ideator' -Destination (Join-Path $sparkParent 'deep-ideator') -Recurse
```

- **Invocation**: `$deep-ideator` in Codex, `/deep-ideator` in Claude Code, or by naming `deep-ideator` in any compatible host.
- **Try Without Installing**: Open this repository as a workspace and ask your agent to read [skills/deep-ideator/SKILL.md](skills/deep-ideator/SKILL.md).
- Host documentation: [Codex](https://learn.chatgpt.com/docs/build-skills) · [Claude Code](https://code.claude.com/docs/en/skills) · [Cursor](https://cursor.com/docs/context/skills) · [Antigravity](https://antigravity.google/docs/skills/).

---

## What Each Response Delivers

1. **One Compact Overview**: scope & `[Assumed]` context, two-column baselines, L2–L5 insights, frontier anchors, and the explicit **Stage 1D cross-domain decision**.
2. **Five Compact Blueprints (`Idea 1–5`)**, each with six modules: changed question & frontier anchors · core mechanism (with a 4-step mapping & failure-boundary table only when cross-domain is used) · signature prediction `Sig` · value axes & `S1–S6` audit (including prior-art status and Collision-to-Pivot) · minimal test setting · 7-day falsification plan (`Go / No-Go / Inconclusive`).
3. **One-Page Comparison Table & Decision Log**: compares all five directions by style, pathway, cross-domain status, core bet, first-week cost, and suggested priority. Rejected candidates may be replaced from unused Stage 2 prototypes; if fewer than five survive, the shortfall is reported honestly rather than padding with blacklisted baselines.

---

## Repository Layout

```text
episteme-spark/
├── LICENSE                                         # MIT License
├── README.md                                       # Chinese README
├── README_EN.md                                    # English README (this file)
├── docs/
│   └── methodology.md                              # Methodology whitepaper
└── skills/
    └── deep-ideator/
        ├── SKILL.md                                # 5-stage uninterrupted cognitive workflow
        ├── references/
        │   ├── input-adapters.md                   # Silent Domain / Keywords / Paper lenses
        │   ├── first-principles-depth.md           # L1-L5, two-column register, frontier anchors
        │   ├── cognitive-pathways.md               # Autonomous routing, 5 pathways, diversity, lab review
        │   ├── cross-domain-atlas.md               # 12-domain x 12-motif atlas (loaded on demand)
        │   └── stress-test-and-grounding.md        # S1-S6, collision-to-pivot, 4 axes, 7-day protocol
        ├── resources/
        │   └── idea-blueprint-template.md          # Compact 5-blueprint & comparison template
        ├── examples/
        │   └── showcase-cases.md                   # Multi-input showcase examples
        └── scripts/
            └── validate_skill.py                   # Zero-dependency 13-check static validator
```

---

## Scope & License

- **Epistemic Honesty**: `deep-ideator` is a hypothesis and blueprint generator, not a substitute for experiments, formal proofs, or independent peer review. Offline runs carry `[未联网查重 — 拿到邻近文献后可触发 Collision-to-Pivot]` and never fabricate citations or results.
- **License**: Released under the [MIT License](LICENSE) (fill in your year and rights holder in `LICENSE` before publishing). Issues, cross-domain showcases, and PRs are welcome!
