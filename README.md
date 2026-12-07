<div align="center">

# Episteme-Spark

**任意输入 · 零模式 · 零中途暂停 · 自主第一性原理与跨学科判断 · 单轮直出 5 个新颖 Idea**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Skill: deep-ideator](https://img.shields.io/badge/Skill-deep--ideator-8A2BE2.svg)](skills/deep-ideator/SKILL.md)
[![Disciplines: All Fields](https://img.shields.io/badge/Disciplines-All%20Fields-00A86B.svg)](skills/deep-ideator/references/cross-domain-atlas.md)
[![Validator: Zero Dependencies](https://img.shields.io/badge/Validator-Python%20Stdlib-orange.svg)](skills/deep-ideator/scripts/validate_skill.py)

[English](README_EN.md) · [方法论白皮书](docs/methodology.md) · [Skill 主入口](skills/deep-ideator/SKILL.md) · [示范案例](skills/deep-ideator/examples/showcase-cases.md)

</div>

---

> **Epistēmē**（希腊语：原理性真知）+ **Spark**（突破性火花）
>
> 丢进**一句话主题、几个关键词、已有想法或论文摘要**，`deep-ideator` 静默适配、自主下潜第一性原理、自主判断是否需要交叉学科以及怎么交叉，**不停下追问、一步直出 5 个差异化研究蓝图 + 一页横向对比表**。

---

## 为什么需要 Episteme-Spark？

用通用 AI 头脑风暴科研或技术选题时，极易掉进两个陷阱：

1. **局部工程补丁**：AI 默认吐出最高概率的常规套路——加个权重、换个骨干、把两个热门词拼成标题，看似稳妥，实则毫无概念推进。
2. **重造经典教材轮子**：硬逼 AI 讲“第一性原理”时，它又常把当代难题抽干成理想化玩具模型，把几十年前的教科书定理重推一遍当作原创。

`deep-ideator` 借鉴科学哲学（拉卡托斯、爱因斯坦、皮尔士）与人类创造力认知研究，用一套零摩擦的五阶段流水线打破这两类僵局：

| 常见 AI 选题困局 | `deep-ideator` 的核心解法 |
| :--- | :--- |
| 陷入常规套路、微调包装 | **双栏抑制清单**：先显式拉黑常规补丁（栏 A），再标出已知经典基底（栏 B），禁止改名冒充原创 |
| 第一性原理停留在浅层常识 | **L1–L5 五层深度解剖**：下潜至硬核/保护带、概念操作定义审讯、原理边界与反常溯因 |
| 过度抽象、脱离当代真实条件 | **当代前沿锚（Frontier Anchor）+ 删除检验**：抽象时强制保留 1–2 条当代不可约条件，删锚退回经典即打回 |
| 多关键词退化为 `A + B` 拼贴 | **关系抽取与断裂点分析**：分别剥离底层关系结构，只保留能长出新预言的真实连接与映射裂口 |
| 为跨学科而硬凑外部概念 | **Stage 1D 自主跨学科判断**：显式裁断能否及如何交叉，单学科深潜与远缘整合平等并列 |
| 撞车后只留一句“有风险” | **Collision-to-Pivot 撞车反击**：基于真实文献前提做一轮聚焦改写，明确差异边界；缺证则诚实止步 |
| 只有宏大构想、缺乏止损检验 | **双维度 7 天证伪蓝图**：同时规定首周实操步骤、区分新旧解释的签名预言 `Sig` 与 `Go / No-Go / Inconclusive` |

---

## 核心工作流

```mermaid
flowchart LR
    S0["Stage 0：静默解析任意输入 · 封存 V"] --> S1["Stage 1：双栏 · L1–L5 · 前沿锚"]
    S1 --> R{"Stage 1D：自主跨学科判断"}
    R -->|高价值跨界或局部可跨界| X["按需读图谱 · 选 1–3 个远缘关系锚点"]
    R -->|更适合单学科深潜| D["深入本学科概念与机制"]
    X --> S2["Stage 2：生成 7–10 个不同原型"]
    D --> S2
    S2 --> S3["Stage 3：精选 5 项 · 至少 3 种主风格 · Sig"]
    S3 --> S4["Stage 4：查新反击 · S1–S6 · 必要补位"]
    S4 --> O["全景摘要 + 5 紧凑蓝图 + 横向对比表"]
```

### 四大机制亮点

- **五层第一性原理（L1–L5）**
  - `L1` 现象与要素拆解（仅作入口）→ `L2` 硬核与保护带分离 → `L3` 核心概念操作定义审讯 → `L4` 原理边界与不可能性命题 → `L5` 反常驱动的溯因猜想与额外预言。
- **自主跨学科判断 × 12 门类全人类知识图谱**
  - Stage 1D 公开给出三选一判断：**高价值跨界** / **局部可跨界** / **更适合单学科深潜**。
  - [跨域图谱](skills/deep-ideator/references/cross-domain-atlas.md) 覆盖形式科学、物质、生命、生态、心智神经、医学、经济博弈、社会法政、工程设计、语言符号、历史哲学与艺术美学 **12 大门类**，配 **12 个无学科元结构母题（`M1–M12`）**；仅在判定适合跨界时按需读取，给出“借什么关系 → 目标操作对应 → 映射断裂点”。
- **5 方向认识论风格多样性（拒绝同类堆叠）**
  - 最终 **5 个方向**原则上至少覆盖 **3 种主风格**（理论 / 机制 / 实证 / 重构；严格纯理论限定至少 **2 种**），按主要主张与决定性证据判定，同一学科内部亦可自然形成多元视角。
- **4 轴原创价值坐标 + `S1–S6` 压力测试**
  - 围绕**概念跃迁、解释与预测张力、结构通用性、前沿杠杆与可检验性** 4 轴锚定价值（不编造录用概率）。
  - 执行 `S1` 先例查重与 1 轮撞车反击、`S2` 伪深度与回流、`S3` 真实跨界涌现、`S4` 可区分证伪、`S5` 隐含前提与硬边界、`S6` 锋芒保留降维。

---

## 一句话输入，开箱直出 5 个 Idea

**无需选择模式，无需回答前置问卷。** 领域、关键词、论文与已有想法都是内部静默解析透镜；缺失条件轻标 `[Assumed]`，一轮直达完整蓝图：

```text
# 丢进一个领域或开放问题
使用 deep-ideator：固态电池界面退化。

# 丢进单关键词或多关键词碰撞
使用 deep-ideator：免疫耐受与大模型持续学习。

# 丢进论文摘要或已有想法
使用 deep-ideator，基于这段摘要生成研究方向：“一种薄膜在高湿度下质量下降更快，摘要未报告厚度与含水校正。”
```

> **极简输入实测效果**：仅输入 9 个字 `具身导航的有限记忆`，零追问直出完整报告——自动对照 2024–2026 前沿文献做撞车反击、自主判断“更适合单学科深潜”，并输出覆盖全部 **4 种主风格**的 5 个方向（延迟目标记忆下界、再观察机会耦合遗忘、硬删除后的记忆防误复活修订、无关地标的成组定位价值、存储与读取预算排序反转）及首周优先执行建议。

---

## 快速安装（多 Agent 平台通用）

> 提示：请复制**整个 `skills/deep-ideator/` 目录**（仅复制 `SKILL.md` 会缺少按需加载的参考库）。

### 1. 克隆并运行零依赖自检
```bash
git clone https://github.com/ebosong/episteme-spark.git
cd episteme-spark
python skills/deep-ideator/scripts/validate_skill.py
```
> 需 Python 3.9+，零第三方依赖。脚本校验 13 项静态完整性与洁净规则，Idea 由读取本 Skill 的 AI Agent 生成。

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

- **触发方式**：在 Codex 中使用 `$deep-ideator`、在 Claude Code 中使用 `/deep-ideator`，或在任意宿主中直接用自然语言点名 `deep-ideator`。
- **免安装试用**：将本仓库直接作为工作区打开，让 Agent 读取 [skills/deep-ideator/SKILL.md](skills/deep-ideator/SKILL.md) 即可。
- 平台发现路径参考：[Codex](https://learn.chatgpt.com/docs/build-skills) · [Claude Code](https://code.claude.com/docs/en/skills) · [Cursor](https://cursor.com/docs/context/skills) · [Antigravity](https://antigravity.google/docs/skills/)。

---

## 交付结构一览

单轮交付由三部分组成，信息高密度且避免冗长重复：

1. **一次全景解剖摘要**：本轮焦点与 `[Assumed]` 边界、双栏抑制清单（常规补丁 + 经典基底）、L2–L5 原理核心与前沿锚，以及 **Stage 1D 自主跨学科判断结论**。
2. **Idea 1 – Idea 5 紧凑蓝图**（每张 6 模块）：
   - 突破点与前沿锚 · 核心原理机制（跨域附 4 步映射与断裂点） · 签名预言 `Sig` · 4 轴价值与 `S1–S6` 压力测试（含查新与撞车反击） · 最小验证载体与依赖 · 双维度 7 天证伪计划（`Go / No-Go / Inconclusive`）。
3. **5 方案横向对比速查表 + 去留日志**：一页横向对比编号/标题、主风格与通路、是否跨域及源学科、核心突破赌注、首周验证成本与建议优先顺序；S1/S2/S5 淘汰项自动从备选原型补位，真实不足五项时宁缺毋滥、绝不用黑名单凑数。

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
        ├── SKILL.md                                # 五阶段零停顿核心状态机（一跳直达全部参考）
        ├── references/
        │   ├── input-adapters.md                   # 领域 / 关键词 / 论文静默解析透镜
        │   ├── first-principles-depth.md           # L1–L5 第一性原理、双栏抑制与前沿锚删除检验
        │   ├── cognitive-pathways.md               # 自主跨学科判断、5 平等通路、风格多样性与组会
        │   ├── cross-domain-atlas.md               # 12 大门类 × 12 元结构母题图谱（按需加载）
        │   └── stress-test-and-grounding.md        # S1–S6 压力测试、撞车反击、4 轴价值与 7 天证伪
        ├── resources/
        │   └── idea-blueprint-template.md          # 紧凑 5 蓝图与横向对比表输出模板
        ├── examples/
        │   └── showcase-cases.md                   # 多类型输入示范案例
        └── scripts/
            └── validate_skill.py                   # 零依赖 13 项静态校验与洁净度扫描脚本
```

---

## 使用边界与开源协议

- **证据诚实原则**：本 Skill 是深度思维与假说构造引擎，不替代真实实验、数学证明与独立同行评审；离线模式下统一标注 `[未联网查重 — 拿到邻近文献后可触发 Collision-to-Pivot]`，绝不虚构文献或实验结果。
- **许可证**：基于 [MIT License](LICENSE) 开源（分发前请在 `LICENSE` 中填写你的年份与版权所有者信息）。欢迎提 Issue、补充跨学科案例或提交 PR！
