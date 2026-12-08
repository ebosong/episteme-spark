# Episteme-Spark

[English](README_EN.md) · [方法论详述](docs/methodology.md) · [Skill 入口](skills/deep-ideator/SKILL.md)

---

## 这是什么

**Episteme-Spark** 是一个基于深度第一性原理与自主跨学科思维的开源 Idea 生成 Skill（`deep-ideator`）。

它不限学科、不分模式、不在中途停下追问。只要输入一个领域、几个关键词、已有想法或论文摘要，就会单轮完成深层原理剖析、自主跨学科路由与压力测试，直接输出 **5 个差异化、可证伪的新颖研究蓝图** 与一页横向对比表。

---

## 为什么要这么做

用通用 AI 构思科研或技术 Idea 时，通常会卡在三个死穴里：

1. **局部工程补丁**：默认吐出最高概率的常规套路——加权重、换骨干、把两个热门词拼成标题，看似稳妥，实际毫无概念推进。
2. **重造经典教材轮子**：一要求“第一性原理”，AI 又常把当代真实难题抽干成几十年前的理想化玩具题，把教科书定理重推一遍当作原创。
3. **防御性擦屁股偏置**：一旦强调严谨和短期可验证，AI 就习惯专挑边角料异常处理（防抖、防误触、防污染、防缓存冲掉），结构工整却格局狭小，不敢去碰决定领域上限的主干原语。

`deep-ideator` 的核心哲学是**“发散极度进攻，证伪极度诚实”**：在构思期把预算焦虑和审稿腔调封存起来，全力瞄准主干能力天花板与优雅新原语；在收敛期再用严格先例核查与最小证伪实验冷静检验。

---

## 原理与标准

### 五阶段认知工作流

```mermaid
flowchart LR
    S0["Stage 0：静默解析输入 · 封存约束"] --> S1["Stage 1：双栏抑制 · L1–L5 · 主干天花板 · 前沿锚"]
    S1 --> R{"Stage 1D：自主跨学科判断"}
    R -->|高价值 / 局部可跨界| X["按需读 12 门类图谱 · 选 1–3 远缘锚点"]
    R -->|更适合单学科深潜| D["深耕本学科概念与机制"]
    X --> S2["Stage 2：O1–O4 进攻引擎 × P1–P5 通路 · 7–10 原型"]
    D --> S2
    S2 --> S3["Stage 3：精选 5 项 · 进攻配比 · 风格多样性 · 组会"]
    S3 --> S4["Stage 4：查新反击 · S1–S6 · 四轴价值 · 7 天心跳探针"]
```

### 核心原理

- **五层深度第一性原理（L1–L5）+ 当代前沿锚（FA）**
  - `L1` 现象与要素分解（仅作起点）→ `L2` 剥离保护带定位硬核承诺 → `L3` 审讯核心概念的操作定义 → `L4` 从局部构造跃升至整类系统的原理边界 → `L5` 围绕反常现象做溯因猜想并推出新预言。
  - 抽象时强制保留 1–2 条当代真实前沿不可约条件（FA），并执行**删除检验**：删掉 FA 后若退回已知经典结论，则仅作校准，不得冒充前沿新意。
- **四大进攻性破局引擎（O1–O4）**
  - 与五条平等创新通路（`P1` 概念重定义 / `P2` 反常溯因 / `P3` 极限原理 / `P4` 问题与载体重构 / `P5` 远缘结构整合）正交配合，主动攻击主干能力天花板：
    - `O1` **优雅核心原语统一**：用单一简洁原语取代多个繁琐手工模块；
    - `O2` **能力上限跃迁**：解锁现有范式原本无法完成的新任务形态；
    - `O3` **缺陷反转为超能力**：不修补遗忘、噪声、滑落或受限容量，而是将其转化为新能力引擎；
    - `O4` **新扩展轴与涌现杠杆**：寻找随交互、经验或测试时计算增长而持续变强的新维度。
- **自主跨学科判断 × 12 门类全人类知识图谱**
  - Stage 1D 显式裁断**高价值跨界**、**局部可跨界**或**更适合单学科深潜**，绝不强制每条都跨学科。
  - 确有跨界增量时，按需调用覆盖形式科学、物质、生命、生态、心智神经、医学、经济博弈、社会法政、工程设计、语言符号、历史哲学与艺术美学的 [12 门类 × 12 母题图谱](skills/deep-ideator/references/cross-domain-atlas.md)，写出“源关系 → 目标操作对应 → 新增预言 → 映射断裂点”。
- **终极野心与首周探针解绑**
  - 每个方案明确分开 **North-Star Ambition**（大命题成立后解锁的能力上限）与 **7-Day Heartbeat Probe**（第 1 周只测大命题最关键一跳的心跳信号），避免为了首周容易实现而把研究命题本身矮化成小补丁。

### 硬性质量标准

1. **双栏防伪创新**：先列出常规补丁与纯防御性擦屁股（栏 A）及已知经典理论基底（栏 B），二者可作公平基线，禁止换名包装或重推经典定理冒充原创。
2. **进攻配比与认识论风格多样性**：最终 5 个 Idea 中，**至少 3 项为进攻型**（纯防御型至多 1 项且须揭示根因机制，而非堆状态位补丁）；原则上覆盖**至少 3 种主风格**（理论 / 机制 / 实证 / 重构；严格纯理论至少 2 种），按主要主张与决定性证据判定。
3. **四轴价值与 `S1–S6` 认识论压力测试**：围绕**概念跃迁、解释与预测张力、结构通用性、前沿杠杆与可检验性** 4 轴锚定价值；逐项检验 `S1` 先例与撞车反击、`S2` 伪深度与回流、`S3` 跨界真涌现、`S4` 可区分证伪、`S5` 隐含前提与硬边界、`S6` 缩小载体后仍保锋芒。
4. **先例反击与诚实证伪**：查新发现高重合时，基于真实原文前提执行 1 轮 **Collision-to-Pivot** 收紧命题；离线无检索时明确标注未查重、绝不编造论文。每个 Idea 必须给出区分新旧模型的签名预言 `Sig` 及预设的 `Go / No-Go / Inconclusive` 判据。

---

## 怎么用

### 1. 安装 Skill

克隆仓库，将整个 `skills/deep-ideator/` 目录复制到你使用的 Agent 客户端技能目录（勿仅复制单个 `SKILL.md`）：

```bash
git clone https://github.com/ebosong/episteme-spark.git
cd episteme-spark

# 任选一个目标目录：
# Codex:       "$HOME/.codex/skills"         (或项目级 .agents/skills)
# Claude Code: "$HOME/.claude/skills"
# Cursor:      "$HOME/.cursor/skills"
# Antigravity: "$HOME/.gemini/config/skills"
spark_parent="$HOME/.codex/skills"
mkdir -p "$spark_parent"
cp -R skills/deep-ideator "$spark_parent/deep-ideator"
```

Windows（PowerShell）：

```powershell
# 替换目标路径：'.codex/skills' | '.claude/skills' | '.cursor/skills' | '.gemini/config/skills' | './.agents/skills'
$sparkParent = Join-Path $env:USERPROFILE '.codex/skills'
New-Item -ItemType Directory -Path $sparkParent -Force | Out-Null
Copy-Item -LiteralPath './skills/deep-ideator' -Destination (Join-Path $sparkParent 'deep-ideator') -Recurse
```

### 2. 直接触发

在 Codex 中使用 `$deep-ideator`、在 Claude Code 中使用 `/deep-ideator`，或在任意支持的客户端中直接点名 `deep-ideator`，丢入任意内容即可单轮获得 5 个蓝图与横向对比表：

```text
# 领域或开放问题
使用 deep-ideator：具身操作中的记忆算子

# 单关键词或多关键词碰撞
使用 deep-ideator：免疫耐受与大模型持续学习

# 论文摘要或已有想法
使用 deep-ideator，基于这段摘要生成研究方向：“……”
```
