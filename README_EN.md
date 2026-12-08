# Episteme-Spark

[中文](README.md) · [Methodology](docs/methodology.md) · [Skill Entry](skills/deep-ideator/SKILL.md)

---

## What It Is

**Episteme-Spark** is an open-source research and technical ideation skill (`deep-ideator`) built around deep First Principles Thinking and autonomous cross-disciplinary reasoning.

It works across all disciplines with zero mode selection and zero mid-run pauses. Pass in a research field, keywords, an existing rough idea, or paper abstracts, and it runs an uninterrupted pipeline to deliver **5 distinct, falsifiable Idea Blueprints** plus a one-page comparison table.

---

## Why This Design

Ideating with general-purpose AI routinely falls into three traps:

1. **Incremental Engineering Patches**: AI defaults to high-probability tropes—adding weights, swapping backbones, or combining buzzwords—without advancing the underlying concept.
2. **Re-inventing Textbook Wheels**: When pushed for "first principles," AI often strips away modern real-world conditions and re-derives decades-old idealized textbook results as if they were new.
3. **Defensive Hygiene Bias**: Once rigor and short-term testability are emphasized, AI gravitates toward narrow exception handling (anti-jitter, rollback, contamination fixes, cache protection) instead of raising the field's core capability ceiling.

`deep-ideator` is built on **"aggressive ambition in exploration, strict honesty in falsification"**: constraints and reviewer anxiety are vaulted during exploration to target main-path capability ceilings and elegant core primitives, then rigorously stress-tested and grounded in the final stage.

---

## Principles & Standards

### Five-Stage Cognitive Workflow

```mermaid
flowchart LR
    S0["Stage 0: Silently parse input & vault constraints"] --> S1["Stage 1: Two columns · L1-L5 · Main-path ceiling · Frontier anchors"]
    S1 --> R{"Stage 1D: Autonomous cross-domain judgment"}
    R -->|High or local value| X["Read 12-domain atlas · pick 1-3 distant anchors"]
    R -->|Disciplinary deepening| D["Deepen native concepts & mechanisms"]
    X --> S2["Stage 2: O1-O4 offensive engines x P1-P5 pathways · 7-10 prototypes"]
    D --> S2
    S2 --> S3["Stage 3: Select 5 · offensive ratio · style diversity · review"]
    S3 --> S4["Stage 4: Prior-art pivot · S1-S6 · 4 value axes · 7-day probe"]
```

### Core Principles

- **Five-Level First Principles (`L1–L5`) + Contemporary Frontier Anchors (`FA`)**
  - Moves past surface components (`L1`) to hard core vs. protective belt (`L2`), operational re-definition (`L3`), class-wide principle boundaries (`L4`), and anomaly-driven abduction (`L5`).
  - Retains 1–2 irreducible contemporary frontier conditions (`FA`) verified by a **deletion test**: if removing `FA` collapses the claim into known classical results, that core serves only as calibration.
- **Four Offensive Breakthrough Engines (`O1–O4`)**
  - Paired orthogonally with five equal pathways (`P1` conceptual re-definition, `P2` anomaly abduction, `P3` principle limits, `P4` problem/carrier redesign, `P5` cross-domain structural integration) to attack main-path ceilings:
    - `O1` **Unifying Core Primitive**: replace fragmented manual modules with one clean mathematical, physical, or computational primitive;
    - `O2` **Capability Ceiling Jump**: unlock task regimes impossible under current paradigms;
    - `O3` **Liability-to-Superpower Inversion**: turn forgetting, noise, slip, or tight capacity into engines of abstraction or discovery instead of patching them;
    - `O4` **New Scaling Axis**: identify dimensions along which performance compounds with interaction, experience, or test-time compute.
- **Autonomous Cross-Domain Judgment × 12-Domain Atlas**
  - Stage 1D explicitly chooses **high-value cross-domain work**, **local cross-domain opportunity**, or **disciplinary deepening**—never forcing cross-disciplinary gimmicks.
  - When bridging adds real predictive power, it consults the [12-category × 12-motif atlas](skills/deep-ideator/references/cross-domain-atlas.md) spanning formal, physical, life, ecological, neural/cognitive, medical, economic/game, social/legal, engineering/design, linguistic, historical/philosophical, and artistic/aesthetic structures, stating source relation, target operation, emergent prediction, and failure boundary.
- **Decoupling Ambition from First-Week Verification**
  - Explicitly separates **North-Star Ambition** (the ultimate capability unlocked) from the **7-Day Heartbeat Probe** (testing the single most crucial feasibility jump in week one), preventing short-term testability from shrinking the research question into a minor patch.

### Hard Quality Standards

1. **Two-Column Anti-Pseudo-Novelty**: Explicitly names conventional patches and purely defensive hygiene fixes (Column A) alongside known classical bedrock (Column B) as fair baselines; rebranding or re-deriving them is prohibited.
2. **Offensive Portfolio & Epistemic Diversity**: Out of 5 final blueprints, **at least 3 must be offensive** (at most 1 defensive direction, which must uncover a root mechanism rather than add status flags). The 5 directions normally span **at least 3 of 4 primary epistemic styles** (formal theory, physical/system mechanism, empirical/causal, conceptual/carrier reconstruction; at least 2 under strictly theoretical scopes).
3. **Four Value Axes & `S1–S6` Epistemic Stress Tests**: Grounds value across Conceptual Shift, Explanatory & Predictive Power, Structural Generality, and Frontier Leverage & Testability; audits precedent/pivot (`S1`), pseudo-depth/relapse (`S2`), cross-domain emergence (`S3`), discrimination (`S4`), hidden premises & boundaries (`S5`), and edge-preserving downscaling (`S6`).
4. **Prior-Art Pivot & Honest Falsification**: Substantial overlap triggers one grounded round of **Collision-to-Pivot** based on real paper premises; offline runs stay explicitly unverified and never fabricate citations. Every blueprint specifies a discriminating signature prediction (`Sig`) and pre-committed `Go / No-Go / Inconclusive` criteria.

---

## How to Use

### 1. Install the Skill

Clone the repository and copy the entire `skills/deep-ideator/` directory into your agent client's skills folder (do not copy `SKILL.md` alone):

```bash
git clone https://github.com/ebosong/episteme-spark.git
cd episteme-spark

# Choose one target directory:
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
# Choose one target path: '.codex/skills' | '.claude/skills' | '.cursor/skills' | '.gemini/config/skills' | './.agents/skills'
$sparkParent = Join-Path $env:USERPROFILE '.codex/skills'
New-Item -ItemType Directory -Path $sparkParent -Force | Out-Null
Copy-Item -LiteralPath './skills/deep-ideator' -Destination (Join-Path $sparkParent 'deep-ideator') -Recurse
```

### 2. Invoke Directly

Call `$deep-ideator` in Codex, `/deep-ideator` in Claude Code, or name `deep-ideator` in any compatible host with any input to receive 5 blueprints and a comparison table in one turn:

```text
# A domain or open problem
Use deep-ideator: memory operators in embodied manipulation

# Single or multiple keywords
Use deep-ideator: active immune tolerance and continual learning in foundation models

# A paper abstract or rough idea
Use deep-ideator on this abstract: "..."
```
