# Episteme-Spark

**基于深度第一性原理与跨学科认知架构的开源 Idea 生成 Skill。**

[English](README_EN.md) · [方法说明](docs/methodology.md) · [Skill 入口](skills/deep-ideator/SKILL.md)

`deep-ideator` 接收领域、关键词或论文，把模糊兴趣转化为有前沿条件、竞争解释和检验路径的研究蓝图。它可以留在单一学科，也可以在确有关系可迁移时跨域探索。

| 常见停滞 | 本项目要求的转变 |
| --- | --- |
| 给熟悉方法增加模块或权重 | 先列普通解法，再判断问题定义和机制是否需要改变 |
| 将现实问题抽成经典理想题 | 明示经典基底，保留一至两项真实前沿条件 |
| 多关键词只是名称相加 | 分别抽取关系，找可介入的连接及不对应处 |
| 发现相近论文后只说有风险 | 用原文前提做一次收紧命题的反击 |
| 七天计划只有实现和测量 | 同时规定操作步骤、签名预言与停止条件 |

## 快速开始

```bash
git clone https://github.com/ebosong/episteme-spark.git
cd episteme-spark
python skills/deep-ideator/scripts/validate_skill.py
```

Python 3.9 或更新版本；脚本不需要第三方依赖。Python 只负责校验，Idea 由读取 skill 的 Agent 生成。

也可以在本仓库作为工作区时直接说：

```text
读取 skills/deep-ideator/SKILL.md，按需读取它链接的参考资料。
以 Auto 模式，为“算法治理与公共信任”生成三个研究方向。
所有缺失背景标为 Assumed；有检索能力时核对前作，否则明确保留未核验状态。
```

## 三种输入，三种起步方式

### 领域 / 开放问题

```text
使用 deep-ideator，研究固态电池界面退化。
先给可选切口，不要直接替我选定某种材料或方法。
周期六个月，可用公开资料与现有表征记录，擅长物理建模。
请完成双栏清单、概念解剖与前沿锚，在 Checkpoint 1 等我选择。
```

### 单关键词 / 多关键词碰撞

```text
使用 deep-ideator，关键词：免疫系统的主动耐受 + 大模型持续学习。
Auto，一次跑完；本次离线。
分别解释两侧的关系与介入方式，再寻找结构连接。
不要把生物名称贴到现成模块上；必须给映射断裂点和能区分解释的新预言。
```

单关键词也可以独立深入，例如“负空间”：先定义其作用与边界，再改变位置、载体或观察者，不必额外添加学科。

### 论文 / 摘要

```text
使用 deep-ideator，分析我接下来粘贴的材料科学论文摘要。
只把摘要明确说出的内容当作作者主张；其他条件标推断或未知。
请分开“质量变化”和“结构降解”的操作定义，提出需要查正文的前提。
Auto，给三个方向及首周检验；不要补造样本量、仪器或作者没有写出的控制实验。
```

可以输入一至三篇全文、摘录或链接。只有摘要时，不把摘要缺项直接判成作者的方法缺陷。

## 模式与交互

**普通模式**在 Stage 1 后暂停，让用户选择最值得追问的僵局。已有选择会被承接，不要求重复确认。

**Auto** 只在明确要求直接跑完时启用，缺失信息标 `[Assumed — 请按需修正]`。Auto 不跳过证据检查，也不等于授权运行实验。

**Upgrade** 用于已有但不够深入的想法：把原方案保留为待超越的基准，再审讯概念和机制。它可叠加任一入口与 Auto。

## 工作流

```mermaid
flowchart LR
    A["Stage 0：输入适配与条件记录"] --> B["Stage 1：双栏、L1–L5、前沿锚"]
    B --> C{"Checkpoint 1：已选择或 Auto？"}
    C -->|是| D["Stage 2：生成与探索"]
    C -->|否| U["等待用户选择"]
    U --> D
    D --> E["Stage 3：风格检查与组会"]
    E --> F["Stage 4：S1–S6、四轴与七天检验"]
```

L1 描述现象；L2 分离基本承诺与辅助解释；L3 检验操作定义；L4 提出一类系统的边界；L5 用反常产生解释并推出新预测。

P1 概念重定义、P2 反常解释、P3 原理边界、P4 任务与载体改变、P5 结构整合是平等通路。图谱包含十二门类、每类六项关系原型，以及十二个母题，只在需要时读取。

三个最终方向至少涵盖两种主要证据风格：理论、机制、实证或重构。该要求不等于来自不同学科；用户只要一个方向时不会被扩成三项。

## 收敛结果是什么

每个 Idea Blueprint 包含六部分：

1. 问题变化与前沿锚，说明新增内容超出哪项已知结论。
2. 原理、变量、机制和未解决桥接；需要时给结构映射。
3. 签名预言 Sig：新主张与指定竞争解释给出什么不同结果。
4. 四轴价值与 S1–S6 的具体发现，而非笼统总分。
5. 最小验证载体、工时和真实依赖。
6. 七天操作与 Go / No-Go / Inconclusive。

四轴是概念跃迁、解释与预测张力、结构通用性、前沿杠杆与可检验性。每项展开最有关的两至四轴，不输出录用概率。

S1 检查先例；S2 检查伪深度与回流；S3 检查真实跨界结构；S4 检查可区分性；S5 检查前提与硬边界；S6 检查缩小后是否还保留问题锋芒。

高重合时只做一轮 Collision-to-Pivot：真实文献 → 两条有依据的前提 → 改写一条 → 保留前沿锚的新命题。证据不足就说明缺口，不凑论文。

离线标签是 `[未联网查重 — 拿到邻近文献后可触发 Collision-to-Pivot]`。实际检索后的 `[已联网初查]` 也不表示穷尽文献。

## 多平台安装

安装前在源码仓库运行完整校验，再复制整个 `skills/deep-ideator/`。只复制主文件会缺参考资料。校验脚本检查完整项目，因此安装后若只复制了 skill 子目录，应回源码目录执行仓库校验。

下面命令在仓库根目录使用。每个平台选择一个目标，避免同名多版本。

```bash
# Codex 用户目录；也可用项目级 .agents/skills
spark_parent="$HOME/.codex/skills"
# Claude Code：spark_parent="$HOME/.claude/skills"
# Cursor：spark_parent="$HOME/.cursor/skills"
# Antigravity：spark_parent="$HOME/.gemini/config/skills"

if [ -e "$spark_parent/deep-ideator" ]; then
  printf '%s\n' '目标已存在，请先比较或备份。' >&2
  exit 1
fi
mkdir -p "$spark_parent"
cp -R skills/deep-ideator "$spark_parent/deep-ideator"
```

项目安装可将目标设为当前项目的 `.agents/skills`。新版本 Codex 官方还列出 `~/.agents/skills/`；按客户端实际发现目录选择，不要复制到两个用户目录。[Codex 文档](https://learn.chatgpt.com/docs/build-skills)

PowerShell 用同样的目标选择：

```powershell
$sparkParent = Join-Path $env:USERPROFILE '.codex/skills'
# Claude Code: '.claude/skills'; Cursor: '.cursor/skills'
# Antigravity: '.gemini/config/skills'; 项目级: './.agents/skills'
$sparkTarget = Join-Path $sparkParent 'deep-ideator'
if (Test-Path -LiteralPath $sparkTarget) { throw '目标已存在，请先比较或备份。' }
New-Item -ItemType Directory -Path $sparkParent -Force | Out-Null
Copy-Item -LiteralPath './skills/deep-ideator' -Destination $sparkTarget -Recurse
```

Codex 可显式用 `$deep-ideator`，Claude Code 可按其技能命令机制用 `/deep-ideator`；其他宿主按技能选择器或自然语言点名。加载方式与网络工具由宿主决定。本项目采用可移植文件结构，不声称已经完成所有客户端的运行兼容认证。

发现目录依据：[Claude Code](https://code.claude.com/docs/en/skills)、[Cursor](https://cursor.com/docs/context/skills)、[Antigravity](https://antigravity.google/docs/skills/)。客户端变更后应以对应文档为准。

## 校验和文件说明

```bash
python skills/deep-ideator/scripts/validate_skill.py
```

该命令检查十三个交付文件、元数据、行数、七个一跳参考、框架编号、图谱、路径及正文残留。`CLEAN_ROOM` 对所有 Markdown/Python 文件扫描指定禁用痕迹，验证器仅豁免自己的一处规则常量。

成功要求 `FAIL=0`；交付版本也应当 `WARN=0`。主文件目标为280–400行，方法说明为150–250行。脚本只支持本项目使用的字符串型元数据，不是通用 YAML 解析器。

项目入口如下：

- [SKILL.md](skills/deep-ideator/SKILL.md)：五阶段执行流程。
- [输入适配](skills/deep-ideator/references/input-adapters.md)：三入口和混合材料。
- [原理深度](skills/deep-ideator/references/first-principles-depth.md)：L1–L5、双栏与 FA。
- [认知通路](skills/deep-ideator/references/cognitive-pathways.md)：七动作、五通路与风格。
- [跨域图谱](skills/deep-ideator/references/cross-domain-atlas.md)：按需检索关系。
- [压力与落地](skills/deep-ideator/references/stress-test-and-grounding.md)：S1–S6、四轴与首周设计。
- [输出蓝图](skills/deep-ideator/resources/idea-blueprint-template.md) 与 [三入口案例](skills/deep-ideator/examples/showcase-cases.md)。

## 局限与许可证

本项目按给定需求独立编写，运行不依赖其他技能包。`CLEAN_ROOM` 是文本卫生检查，不能证明作者未受任何既有知识影响，也不是版权、原创性或科研正确性的认证。

神经认知概念只用于组织工作；教学案例与合成摘要不是真实实验报告。理论命题需证明，经验假说需验证，专业结论需相应领域判断。

采用 [MIT License](LICENSE)。许可证保留两处所有者填写字段，发布者须填写真实年份和权利人；项目不会替你编造作者信息。保存许可证要求的声明后，可依许可条款使用、修改和分发，包括商业用途。
