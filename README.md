<div align="center">

# Episteme-Spark

**深入第一性原理与跨学科认知架构的开源 Idea 生成 Skill**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Skill: deep-ideator](https://img.shields.io/badge/Skill-deep--ideator-8A2BE2.svg)](skills/deep-ideator/SKILL.md)
[![Disciplines: All Fields](https://img.shields.io/badge/Disciplines-All%20Fields-00A86B.svg)](skills/deep-ideator/references/cross-domain-atlas.md)
[![Validator: Zero Dependencies](https://img.shields.io/badge/Validator-Python%20Stdlib-orange.svg)](skills/deep-ideator/scripts/validate_skill.py)

[English](README_EN.md) · [方法论白皮书](docs/methodology.md) · [Skill 主入口](skills/deep-ideator/SKILL.md) · [三入口示范案例](skills/deep-ideator/examples/showcase-cases.md)

</div>

---

> **Epistēmē**（希腊语：原理性真知）+ **Spark**（突破性火花）
>
> 输入**一个领域**、**一组关键词**，或 **1–3 篇论文/摘要**，`deep-ideator` 帮助你跳出常规微调与概念拼贴，系统生成具备**概念跃迁、原理深度、竞争预言与 7 天证伪路径**的原创研究蓝图。

---

## 为什么需要 Episteme-Spark？

用通用 AI 头脑风暴科研或技术选题时，极易掉进两个陷阱：

1. **局部工程补丁**：AI 默认吐出最高概率的常规套路——加个权重、换个骨干、把两个热门词拼成标题，看似稳妥，实则毫无概念推进。
2. **重造经典教材轮子**：硬逼 AI 讲“第一性原理”时，它又常把当代难题抽干成理想化玩具模型，把几十年前的教科书定理重推一遍当作原创。

`deep-ideator` 借鉴科学哲学（拉卡托斯、爱因斯坦、皮尔士）与人类创造力认知研究，用一套可复现的五阶段工作流打破这两类僵局：

| 常见 AI 选题困局 | `deep-ideator` 的核心解法 |
| :--- | :--- |
| 陷入常规套路、微调包装 | **双栏抑制清单**：先显式拉黑常规补丁（栏 A），再标出已知经典基底（栏 B），禁止改名冒充原创 |
| 第一性原理停留在浅层常识 | **L1–L5 五层深度解剖**：下潜至硬核/保护带、概念操作定义审讯、原理边界与反常溯因 |
| 过度抽象、脱离当代真实条件 | **当代前沿锚（Frontier Anchor）+ 删除检验**：抽象时强制保留 1–2 条当代不可约条件，删锚退回经典即打回 |
| 多关键词退化为 `A + B` 拼贴 | **关系抽取与断裂点分析**：分别剥离底层关系结构，只保留能长出新预言的真实连接与映射裂口 |
| 为跨学科而硬凑外部概念 | **5 条平等原生态通路**：单学科硬核深潜与远缘结构整合平等并列，**绝不强制每条都跨学科** |
| 撞车后只留一句“有风险” | **Collision-to-Pivot 撞车反击**：基于真实文献前提做一轮聚焦改写，明确差异边界；缺证则诚实止步 |
| 只有宏大构想、缺乏止损检验 | **双维度 7 天证伪蓝图**：同时规定首周实操步骤、区分新旧解释的签名预言 `Sig` 与 `Go / No-Go / Inconclusive` |

---

## 核心工作流

```mermaid
flowchart LR
    S0["Stage 0：三入口适配与约束封存"] --> S1["Stage 1：双栏抑制 · L1–L5 · 前沿锚"]
    S1 --> CP{"Checkpoint 1：选定僵局 / Auto?"}
    CP -->|等待确认| U["人类直觉校准"]
    U --> S2["Stage 2：无审稿发散 · 5 平等通路"]
    CP -->|已选定或 Auto| S2
    S2 --> S3["Stage 3：风格多样性 · 内部组会"]
    S3 --> S4["Stage 4：查新反击 · S1–S6 · 7天证伪"]
```

### 四大机制亮点

- **五层第一性原理（L1–L5）**
  - `L1` 现象与要素拆解（仅作入口）→ `L2` 硬核与保护带分离 → `L3` 核心概念操作定义审讯 → `L4` 原理边界与不可能性命题 → `L5` 反常驱动的溯因猜想与额外预言。
- **5 条平等创新通路 × 12 门类全人类知识图谱**
  - `P1` 概念重定义、`P2` 反常溯因、`P3` 极限原理、`P4` 问题与载体重构、`P5` 远缘结构整合。
  - [跨域图谱](skills/deep-ideator/references/cross-domain-atlas.md) 覆盖形式科学、物质、生命、生态、心智神经、医学、经济博弈、社会法政、工程设计、语言符号、历史哲学与艺术美学 **12 大门类**，配 **12 个无学科元结构母题（`M1–M12`）**，仅在激活 `P5` 时按需读取。
- **认识论风格多样性（拒绝单一画风坍缩）**
  - 最终保留的 3 个方向按**主要主张与决定性证据**至少覆盖两种风格（形式化理论 / 物理与系统机制 / 实证与因果机制 / 本体与载体重构），同一学科内部也可自然呈现不同风格。
- **4 轴原创价值坐标 + `S1–S6` 压力测试**
  - 围绕**概念跃迁、解释与预测张力、结构通用性、前沿杠杆与可检验性** 4 轴锚定价值（不输出虚构录用分）。
  - 执行 `S1` 先例查重与 1 轮撞车反击、`S2` 伪深度与回流、`S3` 真实跨界涌现、`S4` 可区分证伪、`S5` 隐含前提与硬边界、`S6` 锋芒保留降维。

---

## 三种输入，即开即用

`deep-ideator` 原生支持 **领域**、**关键词**、**论文** 三大入口，并可叠加 **普通模式**（在 Checkpoint 1 暂停与你对齐直觉）、**Auto**（一次性跑完，缺失条件标 `[Assumed — 请按需修正]`）与 **Upgrade**（对已有平庸想法升维重构）。

### 1. 输入一个领域 / 开放问题
```text
使用 deep-ideator，研究“固态电池界面退化”。
先给出可选切口，不要直接替我限定某一种材料或方法。
周期 6 个月，可用公开数据与现有表征记录，擅长物理建模。
请先完成双栏抑制清单、L1–L5 概念解剖与前沿锚，在 Checkpoint 1 等我选择。
```

### 2. 输入单关键词 / 多关键词碰撞
```text
使用 deep-ideator，关键词：免疫系统的主动耐受 + 大模型持续学习。
Auto 模式一次跑完。
请分别抽取两侧底层关系结构再寻找真实连接，拒绝表面贴标签；
给出映射断裂点、能区分新旧解释的签名预言，以及 7 天最小证伪方案。
```
> 单关键词同样适用（如 `关键词：负空间`、`关键词：主动遗忘`）：先做操作定义审讯与边界反例，再改变载体、尺度或观察者，不强行拼凑外部学科。

### 3. 输入 1–3 篇论文 / 摘要
```text
使用 deep-ideator，解剖我接下来粘贴的这篇论文摘要。
严格区分原文显式前提、推断前提与未知项，绝不补造正文未提及的实验细节。
请定位其硬核与脆弱前提，给出 3 个超越原论文的方向及首周最小证伪计划。
```

---

## 快速安装（多 Agent 平台通用）

> 提示：请复制**整个 `skills/deep-ideator/` 目录**（仅复制 `SKILL.md` 会缺少按需加载的参考库）。

### 1. 克隆并运行零依赖自检
```bash
git clone https://github.com/ebosong/episteme-spark.git
cd episteme-spark
python skills/deep-ideator/scripts/validate_skill.py
```
> 需 Python 3.9+，零第三方依赖。脚本仅校验仓库完整性与文本卫生，Idea 生成由读取本 Skill 的 AI Agent 完成。

### 2. 安装到你常用的 Agent 客户端

**macOS / Linux（Bash / Zsh）**
```bash
# 按需任选一个目标目录（避免同一客户端重复安装多个副本）：
# Codex 用户级：      spark_parent="$HOME/.codex/skills"   # 或项目级 .agents/skills
# Claude Code 用户级：spark_parent="$HOME/.claude/skills"
# Cursor 用户级：     spark_parent="$HOME/.cursor/skills"
# Antigravity 用户级：spark_parent="$HOME/.gemini/config/skills"

spark_parent="$HOME/.codex/skills"
mkdir -p "$spark_parent"
cp -R skills/deep-ideator "$spark_parent/deep-ideator"
```

**Windows（PowerShell）**
```powershell
# 按需替换目标路径：
# Codex: '.codex/skills' | Claude Code: '.claude/skills'
# Cursor: '.cursor/skills' | Antigravity: '.gemini/config/skills' | 项目级: './.agents/skills'
$sparkParent = Join-Path $env:USERPROFILE '.codex/skills'
New-Item -ItemType Directory -Path $sparkParent -Force | Out-Null
Copy-Item -LiteralPath './skills/deep-ideator' -Destination (Join-Path $sparkParent 'deep-ideator') -Recurse
```

- **触发方式**：在 Codex 中使用 `$deep-ideator`、在 Claude Code 中使用 `/deep-ideator`，或在任意支持的宿主中通过自然语言直接点名 `deep-ideator` / “用第一性原理生成科研 idea”。
- **免安装试用**：将本仓库直接作为工作区打开，让 Agent 读取 [skills/deep-ideator/SKILL.md](skills/deep-ideator/SKILL.md) 即可运行。
- 各平台技能发现路径参考：[Codex](https://learn.chatgpt.com/docs/build-skills) · [Claude Code](https://code.claude.com/docs/en/skills) · [Cursor](https://cursor.com/docs/context/skills) · [Antigravity](https://antigravity.google/docs/skills/)。

---

## 仓库结构

```text
episteme-spark/
├── LICENSE                                         # MIT 开源许可证
├── README.md                                       # 中文主页（当前文件）
├── README_EN.md                                    # English README
├── docs/
│   └── methodology.md                              # 面向人类读者的方法论白皮书
└── skills/
    └── deep-ideator/
        ├── SKILL.md                                # 五阶段核心认知状态机（一跳直达全部参考）
        ├── references/
        │   ├── input-adapters.md                   # 领域 / 关键词 / 论文三大入口解剖协议
        │   ├── first-principles-depth.md           # L1–L5 第一性原理、双栏抑制与前沿锚删除检验
        │   ├── cognitive-pathways.md               # 认知机制、5 平等通路、风格多样性与内部组会
        │   ├── cross-domain-atlas.md               # 12 大门类 × 12 元结构母题图谱（仅 P5 按需加载）
        │   └── stress-test-and-grounding.md        # S1–S6 压力测试、撞车反击、4 轴价值与 7 天证伪
        ├── resources/
        │   └── idea-blueprint-template.md          # 六模块 Idea Blueprint 输出模板
        ├── examples/
        │   └── showcase-cases.md                   # 领域 / 多关键词 / 论文三入口示范案例
        └── scripts/
            └── validate_skill.py                   # 零依赖离线校验与文本洁净度扫描脚本
```

---

## 交付产物一览

每次完整运行输出 **约 3 个差异化 Idea Blueprint**（用户指定数量时按需交付），每张蓝图包含 6 个模块：
1. **突破点与前沿锚**：越过的常规解、超出的经典基底，以及保留的当代前沿条件；
2. **核心原理与机制草图**：关键变量、作用关系与未解桥接（仅激活 `P5` 时附 4 步结构映射与断裂点）；
3. **签名预言 `Sig`**：新主张与具名竞争模型在何种操纵下给出可区分的不同结果；
4. **4 轴价值与 `S1–S6` 压力测试**：含真实查新状态（`[已联网初查]` 或 `[未联网查重 — 拿到邻近文献后可触发 Collision-to-Pivot]`）及撞车反击记录；
5. **最小验证载体与依赖**：资源受限时优先保留核心锋芒的降维方案；
6. **双维度 7 天证伪计划**：分日实操步骤 + 理论指纹检验 + 预设 `Go / No-Go / Inconclusive` 判据。

---

## 使用边界与开源协议

- **证据诚实原则**：本 Skill 是深度思维与假说构造引擎，不替代真实实验、数学证明与独立同行评审；离线模式下绝不虚构文献，一切待证命题均明确标注证据边界。
- **许可证**：本项目基于 [MIT License](LICENSE) 开源（分发前请在 `LICENSE` 中填写你的年份与版权所有者信息）。欢迎提 Issue、补充跨学科示范案例或提交 PR！
