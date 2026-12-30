# 因子挖掘研究全景：路线与阅读地图

因子挖掘的优化对象可以是单条表达式、整个因子池或下游组合。即使采用相同的候选生成器，入池条件、奖励定义与组合器也会改变搜索结果。以下按优化目标、反馈机制和评价协议比较各条路线。

<a id="reading-paths"></a>

## 研究问题与代表工作

| 研究主题 | 代表工作 | 比较维度 |
| --- | --- | --- |
| 公式搜索与池依赖奖励 | [Alpha101](../notes/cards/2016_Alpha101.md) → [AutoAlpha](../notes/cards/2020_AutoAlpha.md) → [AlphaGen](../notes/deep/2023_AlphaGen.md) | 从固定公式库到自动搜索，目标何时取决于当前池？ |
| 局部编辑的信用分配 | [AlphaForge](../notes/deep/2024_AlphaForge.md) → [AlphaG-OPD](../notes/cards/2026_AlphaG-OPD.md) → [AlphaResearch](../notes/deep/2026_AlphaResearch.md) | 真实评价用于拟合代理、比较动作，还是修订编辑规则？ |
| 同期解释与样本外预测 | [CAVB](../notes/cards/2025_CAVB.md) → [Spectral Peer Factors](../notes/cards/2026_SpectralPeerFactors.md) | 计算因子用到哪些同期收益？决策时哪些量已经可见？ |
| 因子准入与退出 | [FactorBench](../notes/deep/2026_FactorBench.md) → [DIVO-Factors](../notes/cards/2026_DIVO-Factors.md) → [入池与退出](factor_lifecycle.md) | 低相关、组合增量和退出后的扣费效果各需要什么对照？ |
| 搜索过程审计 | [QBX](../notes/deep/2026_QBX.md) → [Anchor Audit](../notes/deep/2026_AnchorAudit.md) → [EvoQuantLab](../notes/deep/2026_EvoQuantLab.md) | 程序合法性、数据时点与反复择优的风险分别如何检查？ |

## 1. 技术路线与演进

训练、算子与实验口径的详细比较分别见[训练机制](generator_training_with_ic.md)、[算子空间](operator_space.md)与[评估口径](evaluation_protocol.md)。

### 技术路线总览

[索引路线](../INDEX.md#by-route)分别描述表达与候选来源、下游模块、评估任务和相邻方法，允许交叉。技术标签进一步说明算法。例如，遗传规划提出候选、语言模型调度预算，可以同时涉及公式搜索与研究流程。若语言模型只做复核，就不能据此认定公式由它生成。

| 方法类型 | 表达与候选来源 | 学习或选择依据 | 池与下游使用 |
| --- | --- | --- | --- |
| 人工公式库 | 人工定义公式，如 Alpha101 | 原论文的信号与持仓统计；后续研究可用其作固定参照 | 固定库不等于经过统一协议优化的组合 |
| GP / AutoML | 树或类型化程序；变异、交叉、层次扩展 | 候选 fitness、相似度与质量-多样性选择 | 搜索种群、交付池和组合使用集需区分 |
| RL 与树搜索 | RPN、寄存器程序或文法；策略采样与 MCTS | 组合贡献、终端或中间奖励；策略梯度或回报分布学习 | 池可参与奖励与状态，也可只作准入过滤 |
| GFlowNet | 逐步构造离散对象，如 AlphaSAGE 的部分公式 | 奖励比例分布目标与轨迹平衡约束 | 多模式采样不自动保证池内行为低相关 |
| 可微代理生成 | AlphaForge 从噪声生成公式表示 | Predictor 拟合真实 fitness，为 Generator 提供梯度 | 真实评价后入库，使用阶段动态筛选与拟合 |
| LLM / Agent | 提出假设、实现或改写公式、代码；也可只做评价与调度 | 提示反馈、记忆、演化选择或强化微调 | 池、轨迹与记忆承担不同角色，须逐篇区分 |
| 统计因子 | 核回归、分组动态模型或文本表示的谱分解 | 载荷拟合、模拟重构或留出公司的同期解释 | 依研究目的区分风险解释、预测和组合检验 |
| 神经因子 | 网络学习隐式信号、离散表示或条件载荷 | 收益预测、重构与去相关等目标，依论文而定 | 联合训练与分阶段组合均存在，不能一概视为端到端 |

### 三条演进主线

以下归纳三个相互关联的方向。年份标识代表工作的首次公开时间，用于定位脉络；这些方向并存，不表示旧方法已被替代。

**主线一：优化单位扩展到因子池与组合。** Alpha101（2016）提供固定人工库，AutoAlpha（2020）用层次化搜索提高候选发现效率，AlphaGen（2023）以更新因子池并重估权重后的组合 IC 作为终端奖励。RiskMiner（2024）在中间奖励中惩罚与池内因子的重复；AlphaForge（2024）将代理生成与动态组合分开；AlphaSAGE（2025）以奖励比例采样目标配合新颖性奖励。AlphaPareto（2026）把池编码进策略状态，AlphaPADI（2026）进一步以整个池为生成与偏好学习对象（见 2.2）。使用阶段则有 Alpha-R1 的启停筛选与 AlphaLedger 的扣费组合边际贡献账本（见 2.3）。当池影响候选奖励时，状态表示与目标变化需一起考虑。

**主线二：反馈进入不同层次的学习与记忆。** 离散公式的真实 IC 无法经 token 选择直接反传。RiskMiner 的中间评价、TLRS 的专家子序列塑形、QFR 的贪婪基线与信息比率、AlphaQCM 的累积回报分布方差，分别改变反馈密度、方差或探索。AlphaForge 训练可微 Predictor，其分数经 Gumbel-Softmax 近似回传到 Generator，真实 IC 仍在梯度路径之外（见 2.3）。LLM 工作中，Alpha-GPT 与 QuantaAlpha 利用提示和搜索反馈；QuantEvolver、AlphaPilot、AlphaDiverse 用强化微调更新模型参数，AlphaLedger 用在线策略蒸馏提供动作监督（见 2.9）；AlphaMemo 则更新编辑信用记忆，不训练策略参数。这些机制需按决策对象与总成本比较。

**主线三：评价覆盖选择过程与证据链。** 反复评价与择优会引入选择偏差，时间泄漏与结果留存又影响证据可信度。AlphaEval（2025）提出免回测的多维代理指标；FactorBench（2026）分因子、池和扣费组合三层评价；QBX（2026）将时间可用性检查、内容身份和试验记录前置（见 2.7、2.8）。Auditing LLM Alpha-Factor Mining 审视指标总体与留存偏差；EvoQuantLab 提出等预算置换的搜索赢家诊断，但其 v2 未给出完整置换配置与校准产物。相邻方法中，Publication Bias 在发表选择模型下估计收缩与方向错误风险，Sequential Cauchy 在分布与依赖假设下给出小显著性水平下的渐近强 FWER 保证。账本、搜索诊断与候选族推断的分工见[搜索规模与过拟合校正](search_multiplicity.md)。

### 搜索与使用的边界

| 环节 | 非 LLM 生成与组合中的例子 | LLM / Agent 中的例子 | 比较要点 |
| --- | --- | --- | --- |
| 输入与表示 | AlphaGen 的 RPN、Alpha2 的寄存器程序、AlphaCFG 的文法 | Alpha-GPT 的研究想法与字段检索、AlphaSchema 的交易语义计划 | 输入数据与约束是否相同；计划空间与实现空间分开说明 |
| 候选提议 | 策略逐步采样、MCTS 展开、GFlowNet 构造 | LLM 改写代码或思路树；AlphaSchema 在模型外采样计划 | 谁提出候选，谁只负责实现、评价或分配预算 |
| 评价与反馈 | AlphaGen 的组合奖励、RiskMiner 的中间评价、AlphaQCM 的探索奖励 | Hubble 的家族评分与检索、AlphaMemo 的编辑信用、QuantEvolver 的强化微调 | 评价对象、奖励依赖的状态、反馈是否写入参数 |
| 下游使用 | AlphaForge 的动态筛选与拟合、AlphaGAT 的图强化学习组合 | Alpha-R1 的因子启停、EFS 的稀疏组合 | 生成模块是否参与组合训练；使用原生还是共同组合器 |

神经表示与组合也可能分阶段学习。[AlphaGAT](../notes/deep/2025_AlphaGAT.md) 先监督训练因子表示，再训练组合策略；其算法不能概括为两个模块端到端联合优化。HRFT/IRFT 的高频风险因子、CAVB 的隐因子重构与收益预测，与日频公式 alpha 有不同对象与证据口径，比较前需明确这些边界。

## 2. 分组导读

以下各节围绕可比较的设计选择展开。同一工作可以跨组，阅读顺序不代表方法排名。

### 2.1 公式库、遗传规划与 AutoML 基线

[Alpha101](../notes/cards/2016_Alpha101.md) 提供固定的人工公式库。[AutoAlpha](../notes/cards/2020_AutoAlpha.md) 从低阶结构逐层扩展，兼顾质量与多样性。比较两者时，要区分初始可用公式、允许的算子和搜索中新增加的评价次数。已有公式作为搜索种子时，还可参考 [Warm Start GP](../notes/cards/2024_WarmStartGP.md)。

### 2.2 RL、结构化搜索与池生成

[AlphaGen](../notes/cards/2023_AlphaGen.md) 每次构造一条公式，让当前池决定奖励。[AlphaPareto](../notes/cards/2026_AlphaPareto.md) 进一步把池编码进策略状态。[AlphaPADI](../notes/deep/2026_AlphaPADI.md) 则在池上下文中改写叶、子树和整条公式，按池对偏好训练。三者都使用池信息，决策对象和学习信号各不相同。

若关心同一公式内部的搜索，可对照 [Alpha2](../notes/cards/2024_Alpha2.md) 的寄存器与维度约束、[AlphaSAGE](../notes/deep/2025_AlphaSAGE.md) 的结构编码和奖励比例采样。前者限制如何扩展，后者还规定希望覆盖哪些终端公式。

### 2.3 因子池、动态组合与筛选

[Alpha-R1](../notes/cards/2025_Alpha-R1.md) 根据市场状态决定因子启停，[AlphaForge](../notes/deep/2024_AlphaForge.md) 动态选取子集并拟合权重，[AlphaGAT](../notes/deep/2025_AlphaGAT.md) 在学习表示后训练组合策略。要把收益变化归给某个模块，需要固定候选库、使用窗口与费用，只改变待验证的环节。具体对照见[因子从入池到退出的证据](factor_lifecycle.md)。

### 2.4 LLM 驱动的因子生成

[Alpha-GPT](../notes/cards/2023_Alpha-GPT.md) 让语言模型参与研究想法、公式实现与复盘。[AlphaSchema](../notes/cards/2026_AlphaSchema.md) 在模型外搜索交易语义计划，模型只实现入选计划。[QuantaAlpha](../notes/cards/2026_QuantaAlpha.md) 将整条研究轨迹作为变异和交叉的对象。要分辨模型贡献，可以分别固定计划、搜索器和评价预算，观察同一阶段的输出。

### 2.5 LLM / Agent 的研究流程

[Alpha-GPT 2.0](../notes/cards/2024_Alpha-GPT2.md) 将人机协作从公式生成扩展到模型评估、组合构建与交易前风险过滤。文中用对话展示工具调用，未给出可与前作配对的绩效实验。

流程编排还决定下一次计算花在哪里。[RD-Agent(Q)](../notes/cards/2025_RD-Agent-Quant.md) 在因子与模型迭代间分配机会，[LineageEvo](../notes/cards/2026_LineageEvo.md) 按谱系质量与稀少度分配评价预算。[EvoQuantLab](../notes/deep/2026_EvoQuantLab.md) 的快速循环用遗传规划提出候选，外层诊断还可能改变评价协议。比较搜索成本时应把外层选择也计入。

### 2.6 表达空间扩展与风险因子生成

扩展输入与改变估计方法可以分开考察。[HRFT/IRFT](../notes/cards/2024_HRFT.md) 把连续常数引入高频风险因子公式，[TextToAlpha](../notes/cards/2025_TextToAlpha.md) 对披露文本打分。[Global Seasonality](../notes/cards/2026_GlobalSeasonality.md) 通过核回归估计市场特有的季节响应，属于统计因子构造。仅使用统计量评价已有公式或拟合组合权重时，分类仍取决于因子本身的生成机制。

**统计因子与神经因子的解释范围。** [核条件因子模型](../notes/deep/2026_KernelConditionalFactors.md)在给定公司特征后估计非线性载荷，模拟实验可直接比较无噪声收益的重构误差。[Spectral Peer Factors](../notes/cards/2026_SpectralPeerFactors.md)依据历史文本构造权重，再用其他公司的同期收益形成风险因子，评价留出公司的解释增量。[LEXICON](../notes/cards/2026_LEXICON.md)也用语言表示，但把命题与可观察市场状态绑定，分解未来收益预测分数。前两者归入统计因子表示，后者的载荷来自神经网络。三类证据分别对应重构、同期解释与前瞻预测。

### 2.7 基准与统一评测

[AlphaEval](../notes/cards/2025_AlphaEval.md) 以预测力、稳健性和多样性等指标评价产出。[FactorBench](../notes/deep/2026_FactorBench.md) 进一步检验统一组合规则下的扣费表现。[QBX Process](../notes/cards/2026_QBXProcess.md) 把比较对象扩展到相同词元预算下的失败尝试、有效候选和最终提名。具体单位与可比条件见[评估口径对照](evaluation_protocol.md)。

### 2.8 审计、复现与泄漏检查

[QBX](../notes/deep/2026_QBX.md) 在编译时检查字段与算子的时间可用性。[Anchor Audit](../notes/cards/2026_AnchorAudit.md) 进一步改变复权基准日，检查历史输入是否随未来公司行动变化。即使公式没有向前引用，仍需验证历史数据本身的构造。[QuantCrew](../notes/cards/2026_QuantCrew.md) 则展示复核时如何处理样本与协议不一致的情形。

### 2.9 LLM 挖掘的训练与经验复用

[AlphaMemo](../notes/cards/2026_AlphaMemo.md) 按父代质量分桶，用编辑结果相对同类父代的偏离更新记忆。[AlphaResearch](../notes/deep/2026_AlphaResearch.md) 在同一评价协议下比较父子得分，用成功和失败经验更新规则文档。比较两种方法，可对同一批父子编辑固定检索次数，分别采用分桶残差和逐对差值，检查经验能否迁移到未见的父代和后续市场。

[FactorLLM1.0](../notes/cards/2026_FactorLLM1.0.md) 用回测筛过的样本做监督微调，[CoCo-Alpha](../notes/deep/2026_CoCo-Alpha.md) 从生成轨迹提炼技能，再用蒸馏和策略优化训练。比较时要同时记录经验来源、参数更新方式和生成训练样本所需的评价预算，详见[生成器训练](generator_training_with_ic.md)。

### 2.10 相邻方法

[GFlowNet](../notes/cards/2021_GFlowNet.md) 的奖励比例采样可对照 AlphaSAGE 阅读。迁移到因子挖掘时，要重新检查奖励是否随因子池变化，以及能否从采样多样性推到信号互补性。直接借用、机制相似与迁移设想的证据见[相邻方法专题](adjacent/transferable_methods.md)。

### 2.11 过拟合控制与显著性检验

[EvoQuantLab](../notes/deep/2026_EvoQuantLab.md) 关注等预算搜索中的最高分，[Martingale-CEGAR](../notes/deep/2026_Martingale-CEGAR.md) 关注延迟反馈下的连续晋级。前者要重放产生赢家的选择过程，后者要核对逐步检验的条件与实际晋级数量。两种保证的对象和适用范围见[搜索规模与过拟合校正](search_multiplicity.md)。
