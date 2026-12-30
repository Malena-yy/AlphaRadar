# 论文索引

> 问题编号的含义见 [README 的问题总表](README.md#因子挖掘面临的问题)与[问题与应对机制](topics/problems.md)，路线范围见[按路线列表](#by-route)。
>
> 问题分两级：“主要针对”是论文动机所在、主要贡献针对的问题（至多 3 个）；“顺带涉及”是论文中有对应机制、但不是主要贡献的问题。

共收录 106 篇论文，提供 106 篇速读卡、14 篇精读。精读论文同时附有速读卡。

查找论文：[精读目录](#deep-reads) · [总表](#all-papers) · [按问题](#by-problem) · [实验口径](#setups) · [按路线](#by-route)。

理解方法：[研究全景](topics/landscape.md) · [问题与应对机制](topics/problems.md) · [评估口径对照](topics/evaluation_protocol.md)；查看新工作与状态变化：[跟踪简报](digests/README.md)。

<a id="deep-reads"></a>

## 精读目录

| 精读 | 研究机制 | 概览 |
| --- | --- | --- |
| [Martingale-CEGAR](notes/deep/2026_Martingale-CEGAR.md) | 按收益标签结算时滞分流累积证据，区分候选的可撤销试用权重与正式晋级。 | [速读](notes/cards/2026_Martingale-CEGAR.md) |
| [Kernel Conditional Factors](notes/deep/2026_KernelConditionalFactors.md) | 在再生核希尔伯特空间估计特征到载荷的映射，同时学习因子和因子个数。 | [速读](notes/cards/2026_KernelConditionalFactors.md) |
| [CoCo-Alpha](notes/deep/2026_CoCo-Alpha.md) | 把交易反馈轨迹归纳成生成技能，用带技能上下文的自身模型提供逐词元监督，联合组相对策略更新。 | [速读](notes/cards/2026_CoCo-Alpha.md) |
| [AlphaResearch](notes/deep/2026_AlphaResearch.md) | 以父子因子平均 RankIC 绝对值之差评价局部编辑，将成功与失败经验归纳为改写规则。 | [速读](notes/cards/2026_AlphaResearch.md) |
| [AlphaCheck](notes/deep/2026_AlphaCheck.md) | 在共同评价器下比较三种搜索框架与简单调用，分离重复运行、因子顺序和后续时间窗口的影响。 | [速读](notes/cards/2026_AlphaCheck.md) |
| [Anchor Audit](notes/deep/2026_AnchorAudit.md) | 用类型规则检查公式对复权基准日是否不变，再固定因子池重设基准日，测量评价差异。 | [速读](notes/cards/2026_AnchorAudit.md) |
| [QBX](notes/deep/2026_QBX.md) | 面向 alpha 程序的编译器：以版本化模块注册表和整策略端口 DAG 定义可审计的候选空间，编译期检查类型与时间可用性，并以内容寻址支持增量求值、去重与试验计数。 | [速读](notes/cards/2026_QBX.md) |
| [FactorBench](notes/deep/2026_FactorBench.md) | 组合视角的挖掘基准：在共享数据与评估契约下，从因子、因子池到扣费组合三层，横向比较九种方法在五个股票市场产出的约五千个因子。 | [速读](notes/cards/2026_FactorBench.md) |
| [EvoQuantLab](notes/deep/2026_EvoQuantLab.md) | 免训练遗传规划内循环加诊断外循环：以等预算置换检验审计搜索多重性，并在样本外前冻结协议与准入因子。 | [速读](notes/cards/2026_EvoQuantLab.md) |
| [AlphaPADI](notes/deep/2026_AlphaPADI.md) | 以整个因子池为生成单元的层次化离散扩散：在池上下文中按叶、子树、整式三级改写公式，并用池级奖励的偏好学习训练生成器。 | [速读](notes/cards/2026_AlphaPADI.md) |
| [AlphaSAGE](notes/deep/2025_AlphaSAGE.md) | AST + RGCN 编码公式结构，GFlowNet 按多信号奖励成比例采样多样因子。 | [速读](notes/cards/2025_AlphaSAGE.md) |
| [AlphaGAT](notes/deep/2025_AlphaGAT.md) | CATimeMixer 生成神经 Alpha，再用 GAT + PPO 动态学习因子权重做组合选择。 | [速读](notes/cards/2025_AlphaGAT.md) |
| [AlphaForge](notes/deep/2024_AlphaForge.md) | 生成器-预测器挖掘因子，使用阶段按近期表现动态筛选并加权组合。 | [速读](notes/cards/2024_AlphaForge.md) |
| [AlphaGen](notes/deep/2023_AlphaGen.md) | 以 PPO 逐步生成 RPN 公式，用更新池并重估权重后的组合 IC 作为终端奖励。 | [速读](notes/cards/2023_AlphaGen.md) |

<a id="all-papers"></a>

## 1. 总表

按首次公开时间倒序。版本号链接至笔记所据原文，发表版和 SSRN 记录另列。

“问题”列先列主要针对的问题，括号内为顺带涉及的问题。

| 时间 | 工作 | 一句话 | 问题 | 路线 | 链接 |
| --- | --- | --- | --- | --- | --- |
| 2026-12 | **VolSDEFactor** | 按候选入池并重拟合后的波动率预测增益训练文法策略，公式用于参数化局部随机波动过程。 | P3 P4 | `formulaic` `pool-combination` | [arXiv](https://arxiv.org/abs/2612.03947) · [v1](https://arxiv.org/pdf/2612.03947v1) · [速读](notes/cards/2026_VolSDEFactor.md) |
| 2026-12 | **VariantTree** | 按后代改善概率与使用折扣选择父代，在同一程序树中联合优化代码变体与数值参数。 | P1 P3（P7） | `llm-formula` `formulaic` `pool-combination` | [arXiv](https://arxiv.org/abs/2612.33636) · [v1](https://arxiv.org/pdf/2612.33636v1) · [速读](notes/cards/2026_VariantTree.md) |
| 2026-12 | **Spectral Peer Factors** | 对上一年文本表示做最优传输与谱分解，无需历史收益即可构造共同风险因子的模拟组合。 | P2 | `statistical` `data-space` | [arXiv](https://arxiv.org/abs/2612.33508) · [v1](https://arxiv.org/pdf/2612.33508v1) · [代码](https://github.com/marcusinthesky/PricingPerspective) · [速读](notes/cards/2026_SpectralPeerFactors.md) |
| 2026-12 | **SWELL**（IAAI 2027（据 arXiv 版本说明）） | 用少量披露段落上的语言模型判断训练轻量分类器，在后续披露中持续构造公司特征。 | P2 P3 | `data-space` | [arXiv](https://arxiv.org/abs/2612.11667) · [v1](https://arxiv.org/pdf/2612.11667v1) · [速读](notes/cards/2026_SWELL.md) |
| 2026-12 | **QuantModelBench** | 冻结智能体提交的代码，在因子择时与多因子选股任务上逐月评价未来 12 期的泛化。 | P8 P10（P5） | `benchmark` `pool-combination` | [arXiv](https://arxiv.org/abs/2612.22068) · [v1](https://arxiv.org/pdf/2612.22068v1) · [速读](notes/cards/2026_QuantModelBench.md) |
| 2026-12 | **QuantCrew** | 分离实现、复核与裁决，样本或协议不匹配时保留未决结论，涵盖因子定价复现。 | P6 P10 | `auditing` `llm-agent` `benchmark` | [arXiv](https://arxiv.org/abs/2612.08834) · [v1](https://arxiv.org/pdf/2612.08834v1) · [速读](notes/cards/2026_QuantCrew.md) |
| 2026-12 | **QBX Process**（AAAI 2027 FinFM Workshop（据 arXiv，接收稿标题以 a Typed Research API 代替 QBX）） | 对齐加权词元预算，记录失败、重复、提名与重放，分别测试未来日期和未见股票。 | P3 P10（P5） | `benchmark` `auditing` `data-space` | [arXiv](https://arxiv.org/abs/2612.10760) · [v1](https://arxiv.org/pdf/2612.10760v1) · [速读](notes/cards/2026_QBXProcess.md) |
| 2026-12 | **Martingale-CEGAR** | 按收益标签结算时滞分流累积证据，区分候选的可撤销试用权重与正式晋级。 | P5 P6（P8） | `pool-combination` `auditing` | [arXiv](https://arxiv.org/abs/2612.26143) · [v1](https://arxiv.org/pdf/2612.26143v1) · [速读](notes/cards/2026_Martingale-CEGAR.md) · [精读](notes/deep/2026_Martingale-CEGAR.md) |
| 2026-12 | **LEXICON**（KDD 2027（据 arXiv，本文为扩展版）） | 用最优传输将语言锚点组合为因子，复用组合权重计算个股载荷并分解预测贡献。 | P2 | `neural` | [arXiv](https://arxiv.org/abs/2612.23417) · [v1](https://arxiv.org/pdf/2612.23417v1) · [代码](https://github.com/finxlab/lexicon) · [速读](notes/cards/2026_LEXICON.md) |
| 2026-12 | **Kernel Conditional Factors** | 在再生核希尔伯特空间估计特征到载荷的映射，同时学习因子和因子个数。 | P2 | `statistical` | [arXiv](https://arxiv.org/abs/2612.39817) · [v1](https://arxiv.org/pdf/2612.39817v1) · [速读](notes/cards/2026_KernelConditionalFactors.md) · [精读](notes/deep/2026_KernelConditionalFactors.md) |
| 2026-12 | **FinDO** | 把市场信息、假设、实验与决策写入按时点组织的对象体系，限定研究智能体可访问的信息和动作。 | P6 P10（P7） | `llm-agent` `auditing` `formulaic` `pool-combination` | [arXiv](https://arxiv.org/abs/2612.25869) · [v1](https://arxiv.org/pdf/2612.25869v1) · [速读](notes/cards/2026_FinDO.md) |
| 2026-12 | **FactorLLM1.0** | 以研报、因子库和回测筛过的蒸馏样本微调模型，分别评价知识、解释和独立及增量因子表现。 | P4 P10（P8） | `llm-formula` `benchmark` `pool-combination` | [arXiv](https://arxiv.org/abs/2612.41077) · [v1](https://arxiv.org/pdf/2612.41077v1) · [评测工具](https://github.com/alphaend-labs/factorllm-benchmark) · [速读](notes/cards/2026_FactorLLM1.0.md) |
| 2026-12 | **Economic Embeddings** | 以条件回答概率表示新闻经济属性，结合通用嵌入提取现金流与预期修正等信号，检查知识截止后表现。 | P2（P6） | `data-space` | [arXiv](https://arxiv.org/abs/2612.17923) · [v1](https://arxiv.org/pdf/2612.17923v1) · [速读](notes/cards/2026_EconomicEmbeddings.md) |
| 2026-12 | **DIVO-Factors**（PRICAI 2026（据 arXiv 接收说明）） | 为入选因子保存生成环境、动作和评价证据，跟踪跨期表现并按事件签名重放审计记录。 | P9 P10（P3） | `auditing` `pool-combination` | [arXiv](https://arxiv.org/abs/2612.21811) · [v1](https://arxiv.org/pdf/2612.21811v1) · [速读](notes/cards/2026_DIVO-Factors.md) |
| 2026-12 | **CoCo-Alpha** | 把交易反馈轨迹归纳成生成技能，用带技能上下文的自身模型提供逐词元监督，联合组相对策略更新。 | P4 | `llm-formula` `llm-agent` | [arXiv](https://arxiv.org/abs/2612.23219) · [v1](https://arxiv.org/pdf/2612.23219v1) · [速读](notes/cards/2026_CoCo-Alpha.md) · [精读](notes/deep/2026_CoCo-Alpha.md) |
| 2026-12 | **AlphaResearch** | 以父子因子平均 RankIC 绝对值之差评价局部编辑，将成功与失败经验归纳为改写规则。 | P1 P4 | `llm-formula` `llm-agent` | [arXiv](https://arxiv.org/abs/2612.30481) · [v1](https://arxiv.org/pdf/2612.30481v1) · [速读](notes/cards/2026_AlphaResearch.md) · [精读](notes/deep/2026_AlphaResearch.md) |
| 2026-12 | **AlphaCheck** | 在共同评价器下比较三种搜索框架与简单调用，分离重复运行、因子顺序和后续时间窗口的影响。 | P5 P10（P9） | `benchmark` `auditing` | [arXiv](https://arxiv.org/abs/2612.42080) · [v1](https://arxiv.org/pdf/2612.42080v1) · [代码](https://github.com/Sail-Lab-AI/alpha-check) · [速读](notes/cards/2026_AlphaCheck.md) · [精读](notes/deep/2026_AlphaCheck.md) |
| 2026-11 | **StockASkill** | 将 7+1 因子打分与约束优化、整手交易及本地截面筛选结合。 | P8（P3） | `pool-combination` | [arXiv](https://arxiv.org/abs/2611.09528) · [v1](https://arxiv.org/pdf/2611.09528v1) · [代码](https://github.com/axjing/stockaskill) · [速读](notes/cards/2026_StockASkill.md) |
| 2026-11 | **S2E-Search** | 依公告发布时间重建可用字段，编译带期间类型的表达式，在固定预算下分离配置与自适应调度的贡献。 | P6 P10（P3） | `formulaic` `llm-agent` `auditing` | [arXiv](https://arxiv.org/abs/2612.02480) · [v1](https://arxiv.org/pdf/2612.02480v1) · [速读](notes/cards/2026_S2E-Search.md) |
| 2026-11 | **Report2Alpha-Bench** | 智能体依据研报迭代生成因子，按开发期固定规则选低相关池，再用未来数据做风格调整后评价。 | P5 P10（P6 P7） | `benchmark` `llm-agent` `pool-combination` `llm-formula` | [arXiv](https://arxiv.org/abs/2611.27635) · [v1](https://arxiv.org/pdf/2611.27635v1) · [速读](notes/cards/2026_Report2Alpha-Bench.md) |
| 2026-11 | **Pooled Volatility Factors** | 把分组波动率自回归写成具有组别动态和个股载荷的因子模型，评价样本外最小方差组合。 | P8（P2） | `statistical` `pool-combination` | [arXiv](https://arxiv.org/abs/2611.23952) · [v1](https://arxiv.org/pdf/2611.23952v1) · [速读](notes/cards/2026_PooledVolatilityFactors.md) |
| 2026-11 | **Market-Specific Momentum** | 按市场和动量特征分别拟合核回归响应曲线，比较市场特有的非线性信号与全局模型。 | P2 | `statistical` | [arXiv](https://arxiv.org/abs/2611.15646) · [v1](https://arxiv.org/pdf/2611.15646v1) · [速读](notes/cards/2026_Market-SpecificMomentum.md) |
| 2026-11 | **MC-JEPA** | 训练时用其他股票未来目标嵌入构造留一市场条件，通过个股载荷学习敞口，推理时只用本股信息。 | P2 | `neural` `data-space` | [arXiv](https://arxiv.org/abs/2611.13572) · [v1](https://arxiv.org/pdf/2611.13572v1) · [代码](https://github.com/OpenFinMind/MC-JEPA) · [速读](notes/cards/2026_MC-JEPA.md) |
| 2026-11 | **LLM Trading Evidence Audit** | 预注册 91 篇交易与因子挖掘论文的编码规则，逐项核对测试窗口、成本和模型知识截止。 | P6 P10（P8） | `auditing` | [arXiv](https://arxiv.org/abs/2611.18934) · [v1](https://arxiv.org/pdf/2611.18934v1) · [代码](https://github.com/henryzhangpku/llm-trading-evidence-audit) · [速读](notes/cards/2026_LLMTradingEvidenceAudit.md) |
| 2026-11 | **KAPM** | 用两层 Kolmogorov–Arnold 网络先聚合公司特征为合成因子，再估计其与预期收益的非线性关系。 | P2 P7 | `neural` | [arXiv](https://arxiv.org/abs/2611.41373) · [v2](https://arxiv.org/pdf/2611.41373v2) · [速读](notes/cards/2026_KAPM.md) |
| 2026-11 | **Historical Visual Retrieval** | 把历史价格图编码为向量，用相似图形的后续收益构造可追溯到历史样本的截面信号。 | P2 | `neural` `data-space` | [arXiv](https://arxiv.org/abs/2611.23723) · [v1](https://arxiv.org/pdf/2611.23723v1) · [速读](notes/cards/2026_HistoricalVisualRetrieval.md) |
| 2026-11 | **Global Seasonality** | 按期货市场拟合非线性季节信号，滚动比较不同周期的换手与扣费组合贡献。 | P8 | `statistical` `pool-combination` | [arXiv](https://arxiv.org/abs/2611.15657) · [v1](https://arxiv.org/pdf/2611.15657v1) · [速读](notes/cards/2026_GlobalSeasonality.md) |
| 2026-11 | **GIDF** | 以去掉主特征模态后的收益关系构图，估计相互依赖的股票载荷，用单因子模型残差做统计套利。 | P2 | `neural` | [arXiv](https://arxiv.org/abs/2611.34209) · [v2](https://arxiv.org/pdf/2611.34209v2) · [速读](notes/cards/2026_GIDF.md) |
| 2026-11 | **FToken** | 将单个因子的全截面编码为一个词元，同时建模因子间与股票间关系，再合并两路预测。 | P2 | `neural` `pool-combination` | [arXiv](https://arxiv.org/abs/2611.30112) · [v1](https://arxiv.org/pdf/2611.30112v1) · [速读](notes/cards/2026_FToken.md) |
| 2026-11 | **CosmosAlpha** | 把已评价因子组织成生成、结构、相关三类边的图，按 Pareto 前沿选父并引导 LLM 改写公式。 | P1 P7（P3 P8） | `formulaic` `llm-formula` | [arXiv](https://arxiv.org/abs/2611.04555) · [v1](https://arxiv.org/pdf/2611.04555v1) · [v2](https://arxiv.org/pdf/2611.04555v2) · [代码](https://github.com/wzhmtldswz/CosmosAlpha) · [速读](notes/cards/2026_CosmosAlpha.md) |
| 2026-11 | **Boolean Factor Portfolios** | 把阈值持仓规则写成布尔函数，用 Walsh 分解拆出单信号和交互暴露并考察换手成本。 | P2 P8 | `pool-combination` `formulaic` | [arXiv](https://arxiv.org/abs/2611.09834) · [v1](https://arxiv.org/pdf/2611.09834v1) · [速读](notes/cards/2026_BooleanFactorPortfolios.md) |
| 2026-11 | **AutoAlphaBench** | 分别评估执行给定假设、限定方向、自主选题和参考前序提案，比较因子质量、多样性与组合表现。 | P7 P10（P8） | `benchmark` `llm-agent` `pool-combination` `llm-formula` | [arXiv](https://arxiv.org/abs/2611.37610) · [v2](https://arxiv.org/pdf/2611.37610v2) · [速读](notes/cards/2026_AutoAlphaBench.md) |
| 2026-11 | **Auto-Alpha** | 从研报提取假设，以测试驱动实现、语义与定量复核及人工准入维护因子库和经验库。 | P1 P10（P7） | `llm-agent` `llm-formula` `pool-combination` | [arXiv](https://arxiv.org/abs/2611.25732) · [v1](https://arxiv.org/pdf/2611.25732v1) · [速读](notes/cards/2026_Auto-Alpha.md) |
| 2026-11 | **Anchor Audit** | 用类型规则检查公式对复权基准日是否不变，再固定因子池重设基准日，测量评价差异。 | P6 P10 | `auditing` `formulaic` | [arXiv](https://arxiv.org/abs/2611.07751) · [v2](https://arxiv.org/pdf/2611.07751v2) · [速读](notes/cards/2026_AnchorAudit.md) · [精读](notes/deep/2026_AnchorAudit.md) |
| 2026-10 | **QBX**（ICAIF 2026） | 面向 alpha 程序的编译器：以版本化模块注册表和整策略端口 DAG 定义可审计的候选空间，编译期检查类型与时间可用性，并以内容寻址支持增量求值、去重与试验计数。 | P1 P6 P10（P2 P3 P5 P7） | `formulaic` `auditing` | [arXiv](https://arxiv.org/abs/2610.41689) · [v1](https://arxiv.org/html/2610.41689v1) · [发表版](https://doi.org/10.1145/3858063.3858768) · [速读](notes/cards/2026_QBX.md) · [精读](notes/deep/2026_QBX.md) |
| 2026-10 | **LineageEvo** | 以因子谱系为搜索单位：谱系内经验改写 LLM 变异先验，并按质量与稀少度分层分配评价预算。 | P1 P7（P3） | `llm-formula` | [arXiv](https://arxiv.org/abs/2610.29663) · [v1](https://arxiv.org/pdf/2610.29663v1) · [速读](notes/cards/2026_LineageEvo.md) |
| 2026-10 | **FactorBench** | 组合视角的挖掘基准：在共享数据与评估契约下，从因子、因子池到扣费组合三层，横向比较九种方法在五个股票市场产出的约五千个因子。 | P8 P10（P5 P7） | `pool-combination` `benchmark` | [arXiv](https://arxiv.org/abs/2610.06947) · [v1](https://arxiv.org/html/2610.06947v1) · [代码](https://github.com/ZhuoHan1998/FactorBench-Release) · [速读](notes/cards/2026_FactorBench.md) · [精读](notes/deep/2026_FactorBench.md) |
| 2026-10 | **EvoQuantLab** | 免训练遗传规划内循环加诊断外循环：以等预算置换检验审计搜索多重性，并在样本外前冻结协议与准入因子。 | P3 P5 P6（P1 P2 P7 P10） | `formulaic` `llm-agent` `pool-combination` | [arXiv](https://arxiv.org/abs/2610.17130) · [v2](https://arxiv.org/html/2610.17130v2) · [速读](notes/cards/2026_EvoQuantLab.md) · [精读](notes/deep/2026_EvoQuantLab.md) |
| 2026-10 | **Det-MASO** | 多智能体神经因子生成：对智能体间相关矩阵加可微行列式惩罚抑制同质化，并按市场状态聚类分配专精。 | P7 P9（P2 P8） | `neural` | [arXiv](https://arxiv.org/abs/2610.34936) · [v1](https://arxiv.org/pdf/2610.34936v1) · [SSRN](https://doi.org/10.2139/ssrn.6833493) · [速读](notes/cards/2026_Det-MASO.md) |
| 2026-10 | **Auditing LLM Alpha-Factor Mining**（ICAIF 2026 AI4F Workshop（非归档）） | 对一个已留存的 LLM 因子挖掘项目做三层审计：指标统计总体混用、按样本外结果筛选造成的留存偏差，以及对冻结表达式的全量再分析。 | P10（P6） | `auditing` | [arXiv](https://arxiv.org/abs/2610.29500) · [v1](https://arxiv.org/pdf/2610.29500v1) · [速读](notes/cards/2026_AuditingLLMAlpha.md) |
| 2026-10 | **AlphaRLM** | 用 DAPO 训练 LLM 从文献思路直接构造可执行符号因子，奖励为可执行有效性与池化分组收益极差。 | P1 P4（P3 P6 P8） | `formulaic` `llm-formula` | [arXiv](https://arxiv.org/abs/2610.14959) · [v3](https://arxiv.org/pdf/2610.14959v3) · [速读](notes/cards/2026_AlphaRLM.md) |
| 2026-10 | **AlphaPilot** | 用 GRPO 训练多轮调用评价工具的小型 LLM：按逐日市场描述提出 DSL 公式，依据真实评价与边际池贡献维护因子池。 | P4 P8 P9（P1 P3 P7） | `llm-agent` `pool-combination` `llm-formula` | [arXiv](https://arxiv.org/abs/2610.15488) · [v1](https://arxiv.org/pdf/2610.15488v1) · [速读](notes/cards/2026_AlphaPilot.md) |
| 2026-10 | **AlphaPADI** | 以整个因子池为生成单元的层次化离散扩散：在池上下文中按叶、子树、整式三级改写公式，并用池级奖励的偏好学习训练生成器。 | P4 P7 P8（P3） | `formulaic` `pool-combination` | [arXiv](https://arxiv.org/abs/2610.04959) · [v2](https://arxiv.org/html/2610.04959v2) · [速读](notes/cards/2026_AlphaPADI.md) · [精读](notes/deep/2026_AlphaPADI.md) |
| 2026-10 | **AlphaLedger** | 以扣费组合边际贡献为教师特权上下文做在线策略蒸馏，训练本地生成器并按市场状态动态定池与配权。 | P4 P8 P9（P1 P6） | `llm-agent` `pool-combination` `llm-formula` | [arXiv](https://arxiv.org/abs/2610.23744) · [v1](https://arxiv.org/pdf/2610.23744v1) · [速读](notes/cards/2026_AlphaLedger.md) |
| 2026-09 | **GoAnt** | 质量-多样性存档按无泄漏的执行画像组织小生境，在量价与订单簿数据上分配评价预算。 | P3 P7 P8（P5 P6 P10） | `formulaic` `llm-agent` `pool-combination` `data-space` | [arXiv](https://arxiv.org/abs/2609.08719) · [v2](https://arxiv.org/pdf/2609.08719v2) · [速读](notes/cards/2026_GoAnt.md) |
| 2026-09 | **AlphaRJM** | 把终端评价的奖励与结果写入事件驱动的持久记忆，并用动作条件 SDE 粒子回报评论家引导池依赖的公式搜索。 | P4（P5） | `formulaic` `pool-combination` | [arXiv](https://arxiv.org/abs/2609.08581) · [v1](https://arxiv.org/pdf/2609.08581v1) · [速读](notes/cards/2026_AlphaRJM.md) |
| 2026-09 | **AlphaPareto**（NeurIPS 2026） | 冻结 LLM 把当前因子池编码进 PPO 状态以缓解池依赖奖励的非平稳，并把 IC、稳定性、稳健性与多样性四维奖励标量化。 | P4 P5 P7 | `formulaic` `pool-combination` | [arXiv](https://arxiv.org/abs/2609.34188) · [v1](https://arxiv.org/pdf/2609.34188v1) · [代码](https://github.com/BiQiBaoWinner/AlphaPareto) · [速读](notes/cards/2026_AlphaPareto.md) |
| 2026-09 | **AlphaDiverse** | 从多样化的 API 研究轨迹构造 SFT 数据，再用兼顾预测增益与多样性的联合 GRPO 训练本地 Planner / Realizer，缓解研究路径坍缩。 | P4 P7（P1 P5 P6 P8） | `llm-formula` `pool-combination` | [arXiv](https://arxiv.org/abs/2609.29014) · [v1](https://arxiv.org/pdf/2609.29014v1) · [速读](notes/cards/2026_AlphaDiverse.md) |
| 2026-08 | **AutoScientist-Quant** | 把因子发现、库筛选与模型搜索交给同一预算控制器，并隔离反馈窗与测试窗以修正前视。 | P3 P6 P8（P5 P7 P10） | `llm-agent` `pool-combination` `llm-formula` | [arXiv](https://arxiv.org/abs/2608.28632) · [v2](https://arxiv.org/pdf/2608.28632v2) · [SSRN](https://doi.org/10.2139/ssrn.7300218) · [速读](notes/cards/2026_AutoScientist-Quant.md) |
| 2026-08 | **AlphaG-OPD** | 在 GFlowNet 公式搜索中用同前缀兄弟动作的配对终端评价做可靠性门控的局部蒸馏，固定评价预算下改进信用分配。 | P3 P4（P7） | `formulaic` | [arXiv](https://arxiv.org/abs/2608.01303) · [v1](https://arxiv.org/pdf/2608.01303v1) · [速读](notes/cards/2026_AlphaG-OPD.md) |
| 2026-08 | **AgonAlpha** | 在冻结的研究工件上做搜索，由独立上下文的审稿者重跑与否决，并以感知未决状态的 MCTS 分配平台评价预算。 | P3 P10（P2 P5 P7） | `llm-agent` `auditing` `llm-formula` | [arXiv](https://arxiv.org/abs/2608.11250) · [v1](https://arxiv.org/pdf/2608.11250v1) · [速读](notes/cards/2026_AgonAlpha.md) |
| 2026-07 | **X-Alpha** | 把研报抽象为可执行研究路径存入持久研究记忆，以跨周期记忆路由改写探索方向与搜索空间。 | P1 P7 P9（P2 P5 P6） | `llm-agent` `pool-combination` `llm-formula` | [arXiv](https://arxiv.org/abs/2607.08332) · [v3](https://arxiv.org/pdf/2607.08332v3) · [速读](notes/cards/2026_X-Alpha.md) |
| 2026-07 | **MAPLE** | 单个神经模型一次训练输出多个低相关 Alpha：统一预测头、极端秩加权列表损失与成对相关正则，各 Alpha 子组合等权聚合。 | P7（P8） | `neural` | [arXiv](https://arxiv.org/abs/2607.24131) · [v1](https://arxiv.org/pdf/2607.24131v1) · [速读](notes/cards/2026_MAPLE.md) |
| 2026-07 | **AlphaSeek**（ICIC 2026） | LLM 以研究轨迹为单位演化公式因子：方向自动生成、AST 去冗余，并在组合层自迭代。 | P1 P7 P8（P2 P5 P9） | `formulaic` `llm-formula` `pool-combination` | [arXiv](https://arxiv.org/abs/2608.13913) · [v1](https://arxiv.org/pdf/2608.13913v1) · [发表版](https://doi.org/10.1007/978-981-92-3400-4_22) · [速读](notes/cards/2026_AlphaSeek.md) |
| 2026-07 | **AlphaSchema** | 以五元交易语义计划为搜索对象，代理奖励模型与配额选择器在 LLM 之外分配评价预算，LLM 只把选中的计划实现为因子代码。 | P1 P3（P2 P6 P7） | `llm-formula` `pool-combination` | [arXiv](https://arxiv.org/abs/2607.26642) · [v1](https://arxiv.org/pdf/2607.26642v1) · [代码](https://github.com/JingyangYi/AlphaSchema) · [速读](notes/cards/2026_AlphaSchema.md) |
| 2026-06 | **Agora/SJS** | 多智能体在密封评估下联合搜索交易信号与评价协议的自演化研究环境。 | P5 P6 | `llm-agent` `llm-formula` | [arXiv](https://arxiv.org/abs/2606.29194) · [v1](https://arxiv.org/html/2606.29194v1) · [速读](notes/cards/2026_Agora-SJS.md) |
| 2026-05 | **QuantEvolver** | 用 RFT（GRPO + DiCo 奖励）把评价反馈写进轻量 LLM 参数，代替提示词循环。 | P3 P4 P7（P1） | `llm-agent` `llm-formula` `pool-combination` | [arXiv](https://arxiv.org/abs/2605.15412) · [v1](https://arxiv.org/html/2605.15412v1) · [框架](https://github.com/QuantLLM/QuantEvolver) · [速读](notes/cards/2026_QuantEvolver.md) |
| 2026-05 | **PRISM-VQ**（IJCAI 2026） | 用向量量化码本学离散隐因子、以码字路由生成动态载荷，并把先验因子直接纳入因子定价方程的选股模型。 | P2 P9（P5 P6 P8） | `neural` | [arXiv](https://arxiv.org/abs/2605.13407) · [v1](https://arxiv.org/pdf/2605.13407v1) · [发表版](https://doi.org/10.24963/ijcai.2026/492) · [代码](https://github.com/finxlab/PRISM-VQ) · [速读](notes/cards/2026_PRISM-VQ.md) |
| 2026-05 | **AlphaMemo** | 以父子 AST 差异为编辑单元、按父因子质量分桶校正残差信用，并加置信门与否决记忆的 LLM 因子挖掘智能体。 | P4 P5（P1 P7） | `llm-formula` `pool-combination` | [arXiv](https://arxiv.org/abs/2606.20625) · [v2](https://arxiv.org/pdf/2606.20625v2) · [代码](https://github.com/jarrettyu/alphamemo) · [速读](notes/cards/2026_AlphaMemo.md) |
| 2026-04 | **MarketSenseAI** | 对一个已部署的多智能体 LLM 选股系统做组合层验证：实时生成信号规避前视，用随机零分布检验组合是否胜过运气。 | P5 P6（P8） | `benchmark` `adjacent` | [arXiv](https://arxiv.org/abs/2604.17327) · [v1](https://arxiv.org/pdf/2604.17327v1) · [SSRN](https://doi.org/10.2139/ssrn.6607760) · [速读](notes/cards/2026_MarketSenseAI.md) |
| 2026-03 | **Hubble** | DSL / AST 安全沙箱加正负双通道 RAG 与因子家族感知评分，持久化全部诊断。 | P1 P7 P10（P8 P9） | `llm-formula` | [arXiv](https://arxiv.org/abs/2604.09601) · [v2](https://arxiv.org/html/2604.09601v2) · [速读](notes/cards/2026_Hubble.md) |
| 2026-03 | **FactorEngine**（ICDM 2026） | 图灵完备程序因子：LLM 演化宏观逻辑，贝叶斯优化微观参数，研报知识启动。 | P1 P2（P3 P6） | `llm-agent` `llm-formula` | [arXiv](https://arxiv.org/abs/2603.16365) · [v3](https://arxiv.org/html/2603.16365v3) · [速读](notes/cards/2026_FactorEngine.md) |
| 2026-03 | **AlphaLogics** | 多智能体把市场逻辑做成可编译的先验，内外双循环交替优化逻辑与 DSL 因子。 | P1 P2（P3 P6 P10） | `llm-formula` | [arXiv](https://arxiv.org/abs/2603.20247) · [v1](https://arxiv.org/pdf/2603.20247v1) · [速读](notes/cards/2026_AlphaLogics.md) |
| 2026-03 | **AgenticFactorInvesting** | 智能体闭环提出经济假设、生成公式并按固定闸门准入，再以线性与 LightGBM 聚合构建多空组合。 | P5 P8（P2 P6） | `llm-agent` `pool-combination` `llm-formula` | [arXiv](https://arxiv.org/abs/2603.14288) · [v2](https://arxiv.org/pdf/2603.14288v2) · [SSRN](https://doi.org/10.2139/ssrn.6416881) · [速读](notes/cards/2026_AgenticFactorInvesting.md) |
| 2026-02 | **QuantaAlpha** | 把 LLM 挖掘过程视为可演化轨迹，对高质量轨迹做局部变异与交叉。 | P2 P7 | `llm-formula` `pool-combination` | [arXiv](https://arxiv.org/abs/2602.07085) · [v3](https://arxiv.org/html/2602.07085v3) · [v4](https://arxiv.org/html/2602.07085v4) · [代码](https://github.com/QuantaAlpha/QuantaAlpha) · [速读](notes/cards/2026_QuantaAlpha.md) |
| 2026-02 | **FactorMiner**（KDD 2026（Vol. 2）） | 技能模块封装算子与评估协议，经验记忆记录应避开的高相关区域。 | P7（P3 P10） | `llm-formula` `pool-combination` | [arXiv](https://arxiv.org/abs/2602.14670) · [v2](https://arxiv.org/html/2602.14670v2) · [发表版](https://doi.org/10.1145/3770855.3818978) · [速读](notes/cards/2026_FactorMiner.md) |
| 2026-02 | **AlphaPROBE** | 在因子谱系有向无环图上检索父节点，沿演化路径有偏地生成新因子。 | P1 P7（P8） | `formulaic` `pool-combination` `llm-formula` | [arXiv](https://arxiv.org/abs/2602.11917) · [v1](https://arxiv.org/html/2602.11917v1) · [代码](https://github.com/gta0804/AlphaPROBE) · [速读](notes/cards/2026_AlphaPROBE.md) |
| 2026-01 | **Look-Ahead-Bench** | 在 LLM 交易智能体工作流中，用知识截止前后两个时期的超额收益落差衡量前视偏差，对比标准开源 LLM 与时点化模型。 | P6 | `benchmark` `adjacent` | [arXiv](https://arxiv.org/abs/2601.13770) · [v1](https://arxiv.org/pdf/2601.13770v1) · [代码](https://github.com/benstaf/lookaheadbench) · [速读](notes/cards/2026_Look-Ahead-Bench.md) |
| 2026-01 | **AlphaCFG** | 用面向 alpha 的上下文无关文法约束语法、语义与长度，在其上做 RL 与 MCTS 搜索。 | P1（P7） | `formulaic` | [arXiv](https://arxiv.org/abs/2601.22119) · [v1](https://arxiv.org/pdf/2601.22119v1) · [代码](https://github.com/HanYang544/AlphaCFG) · [速读](notes/cards/2026_AlphaCFG.md) |
| 2025-12 | **Alpha-R1** | 用 GRPO 训练 LLM 按市场状态推理因子启停，做因子筛选。 | P8 P9（P5 P6） | `llm-agent` `pool-combination` | [arXiv](https://arxiv.org/abs/2512.23515) · [v2](https://arxiv.org/html/2512.23515v2) · [代码](https://github.com/FinStep-AI/Alpha-R1) · [速读](notes/cards/2025_Alpha-R1.md) |
| 2025-11 | **CogAlpha**（ACL 2026（Volume 1: Long Papers）） | 七层 LLM 代理生成代码级 Alpha，经质量检查后做思考演化。 | P1 P2（P6） | `llm-formula` `pool-combination` | [arXiv](https://arxiv.org/abs/2511.18850) · [v4](https://arxiv.org/pdf/2511.18850v4) · [发表版](https://doi.org/10.18653/v1/2026.acl-long.538) · [提示词](https://github.com/OpenFinMind/CogAlpha_Prompt) · [速读](notes/cards/2025_CogAlpha.md) |
| 2025-10 | **TextToAlpha**（EMNLP 2026（Industry Track）） | LLM 抽取电话会指标、嵌入比对跨期变化，构成可解释的文本因子打分函数。 | P2 | `data-space` | [arXiv](https://arxiv.org/abs/2510.03195) · [v5](https://arxiv.org/pdf/2510.03195v5) · [发表版](https://doi.org/10.18653/2026.emnlp-industry.174) · [代码](https://github.com/JiH00nKw0n/Evolving-Signals-in-Corporate-Disclosures) · [速读](notes/cards/2025_TextToAlpha.md) |
| 2025-09 | **Tree-GRPO**（ICLR 2026） | 以智能体步骤为节点做树搜索采样，用树内与树间的组相对优势从结果奖励构造过程信号。 | P3 P4 | `adjacent` | [arXiv](https://arxiv.org/abs/2509.21240) · [v3](https://arxiv.org/pdf/2509.21240v3) · [代码](https://github.com/AMAP-ML/Tree-GRPO) · [速读](notes/cards/2025_Tree-GRPO.md) |
| 2025-09 | **AlphaSAGE**（ICLR 2026（Poster）） | AST + RGCN 编码公式结构，GFlowNet 按多信号奖励成比例采样多样因子。 | P4 P7 | `formulaic` `pool-combination` | [arXiv](https://arxiv.org/abs/2509.25055) · [v3](https://arxiv.org/html/2509.25055v3) · [代码](https://github.com/BerkinChen/AlphaSAGE) · [速读](notes/cards/2025_AlphaSAGE.md) · [精读](notes/deep/2025_AlphaSAGE.md) |
| 2025-08 | **TreEvo** | 把 LLM 的扁平思路改写为层次化思路树并在树上演化，扩大有效搜索空间、缓解位置偏差。 | P1 P3（P2 P7） | `llm-formula` | [arXiv](https://arxiv.org/abs/2508.16334) · [v2](https://arxiv.org/pdf/2508.16334v2) · [速读](notes/cards/2025_TreEvo.md) |
| 2025-08 | **AlphaEval**（KDD 2026） | 免回测、可并行的公式 Alpha 评估框架：从预测力、时间稳定性、扰动稳健性、金融逻辑与多样性五个维度评价挖掘出的因子集。 | P3 P10（P2 P7 P8） | `pool-combination` `benchmark` | [arXiv](https://arxiv.org/abs/2508.13174) · [v2](https://arxiv.org/pdf/2508.13174v2) · [发表版](https://doi.org/10.1145/3770855.3817727) · [代码](https://github.com/dhj74/AlphaEval) · [速读](notes/cards/2025_AlphaEval.md) |
| 2025-07 | **TLRS** | 以专家因子子序列匹配做轨迹级奖励塑形，并用奖励中心化稳定训练。 | P4 | `formulaic` | [arXiv](https://arxiv.org/abs/2507.20263) · [v1](https://arxiv.org/pdf/2507.20263v1) · [v2](https://arxiv.org/pdf/2507.20263v2) · [速读](notes/cards/2025_TLRS.md) |
| 2025-07 | **EFS** | LLM 演化可执行的资产打分因子，用于只选 Top-m 资产的稀疏组合。 | P8（P7） | `llm-agent` `pool-combination` `llm-formula` | [arXiv](https://arxiv.org/abs/2507.17211) · [v2](https://arxiv.org/html/2507.17211v2) · [速读](notes/cards/2025_EFS.md) |
| 2025-06 | **DeepMind AlphaEvolve** | 由 LLM 集成改写代码、自动评价器打分、程序库驱动演化的代码优化智能体；与 2021 年的因子挖掘论文 AlphaEvolve 无关。 | P1（P2 P3 P7） | `adjacent` | [arXiv](https://arxiv.org/abs/2506.13131) · [v1](https://arxiv.org/pdf/2506.13131v1) · [最小实现](https://github.com/google-deepmind/alphaevolve) · [速读](notes/cards/2025_DeepMind-AlphaEvolve.md) |
| 2025-05 | **RD-Agent(Q)**（NeurIPS 2025） | 多智能体分别迭代因子与模型，用 Thompson 采样调度二者的联合优化。 | P8（P7） | `llm-agent` `llm-formula` | [arXiv](https://arxiv.org/abs/2505.15155) · [v2](https://arxiv.org/pdf/2505.15155v2) · [代码](https://github.com/microsoft/RD-Agent) · [速读](notes/cards/2025_RD-Agent-Quant.md) |
| 2025-05 | **GiGPO**（NeurIPS 2025） | 多轮 LLM 智能体强化学习中，按回合与锚点状态两级分组估计相对优势，无需 critic 与额外 rollout。 | P4 | `adjacent` | [arXiv](https://arxiv.org/abs/2505.10978) · [v3](https://arxiv.org/pdf/2505.10978v3) · [代码](https://github.com/langfengQ/verl-agent) · [速读](notes/cards/2025_GiGPO.md) |
| 2025-05 | **AlphaQCM**（ICML 2025） | 以分位数条件矩（QCM）估计累积折扣回报的方差，用作探索奖励。 | P4 | `formulaic` `pool-combination` | [论文](https://proceedings.mlr.press/v267/zhu25ag.html) · [代码](https://github.com/ZhuZhouFan/AlphaQCM) · [速读](notes/cards/2025_AlphaQCM.md) |
| 2025-05 | **Alpha-Jungle**（AAAI 2026） | LLM 驱动的 MCTS 逐步精炼公式，多维评价并规避高频子树。 | P1 P7（P5 P8） | `llm-formula` | [arXiv](https://arxiv.org/abs/2505.11122) · [v3](https://arxiv.org/html/2505.11122v3) · [发表版](https://doi.org/10.1609/aaai.v40i2.37069) · [速读](notes/cards/2025_Alpha-Jungle.md) |
| 2025-02 | **AlphaAgent**（KDD 2025） | 多智能体闭环，以 AST 原创性、假设一致性与复杂度正则对抗因子衰减。 | P7 P9（P2 P5） | `llm-formula` | [arXiv](https://arxiv.org/abs/2502.16789) · [v2](https://arxiv.org/pdf/2502.16789v2) · [发表版](https://doi.org/10.1145/3711896.3736838) · [代码](https://github.com/RndmVariableQ/AlphaAgent) · [速读](notes/cards/2025_AlphaAgent.md) |
| 2025 | **CAVB**（IJCAI 2025（Main Track）） | 对抗变分贝叶斯学习共同隐因子，对比学习区分分位条件载荷，以历史因子均值预测收益。 | P2（P7） | `neural` | [论文](https://www.ijcai.org/proceedings/2025/842) · [IJCAI 2025 正式论文](https://www.ijcai.org/proceedings/2025/0842.pdf) · [Online Appendix](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5263270) · [发表版](https://doi.org/10.24963/ijcai.2025/842) · [速读](notes/cards/2025_CAVB.md) |
| 2025 | **AlphaGAT**（IJCAI 2025） | CATimeMixer 生成神经 Alpha，再用 GAT + PPO 动态学习因子权重做组合选择。 | P2 P8（P7） | `neural` `pool-combination` | [论文](https://www.ijcai.org/proceedings/2025/834) · [IJCAI 2025 正式论文](https://www.ijcai.org/proceedings/2025/0834.pdf) · [发表版](https://doi.org/10.24963/ijcai.2025/834) · [速读](notes/cards/2025_AlphaGAT.md) · [精读](notes/deep/2025_AlphaGAT.md) |
| 2024-12 | **Warm Start GP** | 用一条有效 alpha 的结构热启动遗传规划，只允许同结构受限交叉，在有限子空间内挖矿并增强原因子。 | P1 P7（P2 P3 P5） | `formulaic` | [arXiv](https://arxiv.org/abs/2412.00896) · [v1](https://arxiv.org/pdf/2412.00896v1) · [速读](notes/cards/2024_WarmStartGP.md) |
| 2024-09 | **QFR**（IEEE Transactions on Signal Processing 2025） | 用贪婪基线训练 REINFORCE 策略，组合 IC 的信息比率未超过动态门槛时扣减终端奖励。 | P4 P9 | `formulaic` | [arXiv](https://arxiv.org/abs/2409.05144) · [v3](https://arxiv.org/pdf/2409.05144v3) · [发表版](https://doi.org/10.1109/tsp.2025.3576781) · [速读](notes/cards/2024_QFR.md) |
| 2024-09 | **LLM Strategy Finding**（Findings of EMNLP 2025） | 从多模态财经材料抽取策略要素形成种子 Alpha，经多智能体评估后动态加权。 | P1 P8 | `llm-formula` `pool-combination` | [arXiv](https://arxiv.org/abs/2409.06289) · [v4](https://arxiv.org/html/2409.06289v4) · [发表版](https://doi.org/10.18653/v1/2025.findings-emnlp.1005) · [代码](https://github.com/kouzhizhuo/Automate-Strategy-Finding-with-LLM-in-Quant-investment) · [速读](notes/cards/2024_LLMStrategyFinding.md) |
| 2024-08 | **HRFT/IRFT**（WWW 2025（Industry Track）） | Transformer 以符号-数值混合词表端到端生成含常数的高频风险因子公式。 | P2 | `data-space` | [arXiv](https://arxiv.org/abs/2408.01271) · [v5](https://arxiv.org/pdf/2408.01271v5) · [发表版](https://doi.org/10.1145/3701716.3715235) · [代码](https://github.com/wencyxu/IRF-LLM-accepted-at-WWW25-) · [速读](notes/cards/2024_HRFT.md) |
| 2024-06 | **AlphaForge**（AAAI 2025） | 生成器-预测器挖掘因子，使用阶段按近期表现动态筛选并加权组合。 | P4 P8 P9（P3 P7） | `formulaic` `pool-combination` | [arXiv](https://arxiv.org/abs/2406.18394) · [v5](https://arxiv.org/html/2406.18394v5) · [发表版](https://doi.org/10.1609/aaai.v39i12.33365) · [代码](https://github.com/dulyhao/alphaforge) · [速读](notes/cards/2024_AlphaForge.md) · [精读](notes/deep/2024_AlphaForge.md) |
| 2024-06 | **Alpha2** | 把公式生成改为带寄存器的程序构造，搜索中做维度检查，由 RL 引导 MCTS。 | P1（P3 P7） | `formulaic` | [arXiv](https://arxiv.org/abs/2406.16505) · [v2](https://arxiv.org/pdf/2406.16505v2) · [伪代码](https://github.com/x35f/alpha2) · [速读](notes/cards/2024_Alpha2.md) |
| 2024-02 | **RiskMiner**（ICAIF 2024） | 风险偏好 MCTS：合法中间表达式即时奖励，并惩罚与已有因子的重复。 | P1 P4（P7 P8） | `formulaic` `pool-combination` | [arXiv](https://arxiv.org/abs/2402.07080) · [v2](https://arxiv.org/pdf/2402.07080v2) · [发表版](https://doi.org/10.1145/3677052.3698613) · [速读](notes/cards/2024_RiskMiner.md) |
| 2024-02 | **QuantAgent** | 内外双循环的自改进 LLM 智能体，持续积累交易信号知识库。 | P1（P4） | `llm-formula` | [arXiv](https://arxiv.org/abs/2402.03755) · [v1](https://arxiv.org/pdf/2402.03755v1) · [速读](notes/cards/2024_QuantAgent.md) |
| 2024-02 | **Alpha-GPT 2.0** | 把人在回路的 LLM 交互扩展到研究、建模、分析的完整量化研究流程。 | P1（P8） | `llm-formula` `llm-agent` | [arXiv](https://arxiv.org/abs/2402.09746) · [v1](https://arxiv.org/html/2402.09746v1) · [速读](notes/cards/2024_Alpha-GPT2.md) |
| 2024-01 | **Synergistic RL**（ICOIN 2024） | 在 AlphaGen 上扩展算子与长窗口，并用优质种子公式引导探索。 | P1（P7） | `formulaic` | [arXiv](https://arxiv.org/abs/2401.02710) · [v2](https://arxiv.org/pdf/2401.02710v2) · [发表版](https://doi.org/10.1109/icoin59985.2024.10572120) · [速读](notes/cards/2024_SynergisticRL.md) |
| 2023-07 | **Alpha-GPT**（EMNLP 2025（System Demonstrations）） | 人机交互的 LLM 因子挖掘：想法生成、公式实现与结果复盘，配合遗传规划搜索。 | P1（P2） | `llm-formula` | [arXiv](https://arxiv.org/abs/2308.00016) · [v2](https://arxiv.org/pdf/2308.00016v2) · [发表版](https://doi.org/10.18653/v1/2025.emnlp-demos.14) · [速读](notes/cards/2023_Alpha-GPT.md) |
| 2023-05 | **AlphaGen**（KDD 2023（ADS Track）） | 以 PPO 逐步生成 RPN 公式，用更新池并重估权重后的组合 IC 作为终端奖励。 | P7 P8（P1 P3） | `formulaic` `pool-combination` | [arXiv](https://arxiv.org/abs/2306.12964) · [v1](https://arxiv.org/pdf/2306.12964v1) · [发表版](https://doi.org/10.1145/3580305.3599831) · [代码](https://github.com/ICT-FinD-Lab/alphagen) · [速读](notes/cards/2023_AlphaGen.md) · [精读](notes/deep/2023_AlphaGen.md) |
| 2023-03 | **Sequential Cauchy**（Journal of Financial Econometrics 2025） | 对按 p 值排序的假设逐步做 Cauchy 组合检验，在分布假设下给出小显著性水平下的渐近强 FWER 保证。 | P5（P7 P10） | `adjacent` | [arXiv](https://arxiv.org/abs/2303.13406) · [v2](https://arxiv.org/pdf/2303.13406v2) · [发表版](https://doi.org/10.1093/jjfinec/nbaf020) · [速读](notes/cards/2023_SequentialCauchy.md) |
| 2022-09 | **Publication Bias**（Oxford Research Encyclopedia of Economics and Finance 2023） | 综述资产定价研究的发表偏差：四条元研究事实、经验贝叶斯收缩与 FDR 校正，并澄清样本外衰减等常见误读。 | P5（P9 P10） | `adjacent` | [arXiv](https://arxiv.org/abs/2209.13623) · [v3](https://arxiv.org/html/2209.13623v3) · [发表版](https://doi.org/10.1093/acrefore/9780190625979.013.888) · [复现实验](https://github.com/chenandrewy/PBR) · [速读](notes/cards/2022_PublicationBias.md) |
| 2022-01 | **Trajectory Balance**（NeurIPS 2022） | 提出轨迹平衡目标，在完整轨迹上约束 GFlowNet 流量一致，改进长序列的信用分配。 | P4（P7） | `adjacent` | [arXiv](https://arxiv.org/abs/2201.13259) · [v4](https://arxiv.org/pdf/2201.13259v4) · [发表版](https://doi.org/10.52202/068431-0431) · [代码](https://github.com/GFNOrg/gflownet/tree/trajectory_balance) · [速读](notes/cards/2022_TrajectoryBalance.md) |
| 2021-06 | **GFlowNet**（NeurIPS 2021） | 学习按奖励成比例采样离散对象的生成策略，用于生成多样的高奖励候选。 | P7（P3 P4） | `adjacent` | [arXiv](https://arxiv.org/abs/2106.04399) · [v2](https://arxiv.org/pdf/2106.04399v2) · [代码](https://github.com/GFNOrg/gflownet) · [速读](notes/cards/2021_GFlowNet.md) |
| 2021-03 | **AlphaEvolve**（SIGMOD 2021（Data Science and Engineering Track）） | AutoML 进化搜索，引入矩阵 / 向量算子与行业关系，并剪枝冗余表达式。 | P2 P7（P3） | `formulaic` | [arXiv](https://arxiv.org/abs/2103.16196) · [v2](https://arxiv.org/pdf/2103.16196v2) · [发表版](https://doi.org/10.1145/3448016.3457324) · [速读](notes/cards/2021_AlphaEvolve.md) |
| 2020-02 | **AutoAlpha** | 从低阶根基因逐层扩展的遗传规划，配合 PCA 近似的质量-多样性搜索。 | P1 P7（P3） | `formulaic` | [arXiv](https://arxiv.org/abs/2002.08245) · [v2](https://arxiv.org/pdf/2002.08245v2) · [速读](notes/cards/2020_AutoAlpha.md) |
| 2019-12 | **DSR**（ICLR 2021） | 用 RNN 自回归生成表达式，以风险寻求策略梯度只按高分位样本更新，用于符号回归。 | P4（P1） | `adjacent` | [arXiv](https://arxiv.org/abs/1912.04871) · [v4](https://arxiv.org/pdf/1912.04871v4) · [代码](https://github.com/dso-org/deep-symbolic-optimization) · [速读](notes/cards/2019_DSR.md) |
| 2016-01 | **Alpha101**（Wilmott Magazine 2016） | 公开 101 个实盘使用过的公式 Alpha，是后续自动挖掘的基础因子库与基准。 | — | `formulaic` | [arXiv](https://arxiv.org/abs/1601.00991) · [v3](https://arxiv.org/pdf/1601.00991v3) · [速读](notes/cards/2016_Alpha101.md) |

<a id="by-problem"></a>

## 2. 按问题

按首次公开时间倒序排列。工作名称链接到速读卡或原文。各问题的机制比较见[问题与应对机制](topics/problems.md)。

[P1 表达空间巨大，有效因子稀少](#p1) · [P2 表达能力与可解释性的权衡](#p2) · [P3 评价成本高](#p3) · [P4 学习信号稀疏、延迟且不可微](#p4) · [P5 低信噪比下的过拟合](#p5) · [P6 前视偏差与信息泄漏](#p6) · [P7 因子同质化与冗余](#p7) · [P8 挖掘目标与实际使用脱节](#p8) · [P9 非平稳与因子衰减](#p9) · [P10 评估口径不统一、难以复现](#p10)

<a id="p1"></a>

### P1 表达空间巨大，有效因子稀少（主要 28，涉及 8）

- 2026-12 [VariantTree](notes/cards/2026_VariantTree.md)（主要针对）：把后代改善概率与谱系状态纳入选父，并允许暂时被降权的父代恢复（第 3.2 节）。
- 2026-12 [AlphaResearch](notes/cards/2026_AlphaResearch.md)（主要针对）：以库内因子为起点局部改写，用已有成功和失败记录限定下一轮方向（第 4 节）。
- 2026-11 [CosmosAlpha](notes/cards/2026_CosmosAlpha.md)（主要针对）：繁殖力取子代对冻结质量档案的超体积增量，按最佳三次尝试求均值，不足补零（v1 式 15–16）。
- 2026-11 [Auto-Alpha](notes/cards/2026_Auto-Alpha.md)（主要针对）：从经济假设限定候选构造，结合测试反馈修订实现，并从历史经验继续选题（第 4.1–4.5 节）。
- 2026-10 [QBX](notes/cards/2026_QBX.md)（主要针对）：编译器准入与编译器闭合的图编辑动作，把候选限制在类型正确、无环、时间可用、可链接执行的程序空间内；另有只警告、不阻止准入的单位与量纲元数据检查，定位存量与流量混算等无意义运算（E16）。
- 2026-10 [LineageEvo](notes/cards/2026_LineageEvo.md)（主要针对）：生成前融合谱系与全局改写先验，引导后代选择算子和变换方向（式 11–13）。
- 2026-10 [EvoQuantLab](notes/cards/2026_EvoQuantLab.md)（顺带涉及）：类型化终端与算子限制合法树空间，知识提案验证后才可跨周期启用（原文第 3.1、3.3 节）。
- 2026-10 [AlphaRLM](notes/cards/2026_AlphaRLM.md)（主要针对）：以文献机制引导代理变量和算子选择，再检验表达式能否执行（第 3.2–3.3 节）。
- 2026-10 [AlphaPilot](notes/cards/2026_AlphaPilot.md)（顺带涉及）：从 20 条种子公式出发，限定表达式文法，复用近期失败反馈（表 14）。
- 2026-10 [AlphaLedger](notes/cards/2026_AlphaLedger.md)（顺带涉及）：类型化文法限制合法动作，经济意图约束数据族和持有期（附录 D）。
- 2026-09 [AlphaDiverse](notes/cards/2026_AlphaDiverse.md)（顺带涉及）：按计划限定可用特征和算子，依据校验反馈修复无效规格（第 2.1 节）。
- 2026-07 [X-Alpha](notes/cards/2026_X-Alpha.md)（主要针对）：依据研报可实现性和历史反馈限定搜索的机制与数据范围（第 3.1–3.2 节）。
- 2026-07 [AlphaSeek](notes/cards/2026_AlphaSeek.md)（主要针对）：沿轨迹复用已验证步骤，并行探索不同假设，再局部改写或跨方向重组（式 10–11）。
- 2026-07 [AlphaSchema](notes/cards/2026_AlphaSchema.md)（主要针对）：显式枚举交易语义维度，用已评价计划预测新组合的奖励（第 3 节）。
- 2026-05 [QuantEvolver](notes/cards/2026_QuantEvolver.md)（顺带涉及）：用因子 DSL 约束可生成的表达式，消融中去掉 DSL 后表现大幅下降。
- 2026-05 [AlphaMemo](notes/cards/2026_AlphaMemo.md)（顺带涉及）：按实际结构变化复用编辑经验，无效或重复提案占用预算但不更新编辑统计量（第 4.3 节、附录 C.5）。
- 2026-03 [Hubble](notes/cards/2026_Hubble.md)（主要针对）：通过受限公式语言和语法树检查过滤不合规候选（第 3.1 节）。
- 2026-03 [FactorEngine](notes/cards/2026_FactorEngine.md)（主要针对）：宏观逻辑演化与微观参数优化分离；从研报和专家因子抽取初始程序池。
- 2026-03 [AlphaLogics](notes/cards/2026_AlphaLogics.md)（主要针对）：在共同 DSL 内进一步用 Γ 缩小单条逻辑可生成的表达式集合。
- 2026-02 [AlphaPROBE](notes/cards/2026_AlphaPROBE.md)（主要针对）：按谱系检索父节点，将历次修改及其效果用于下一次公式生成。
- 2026-01 [AlphaCFG](notes/cards/2026_AlphaCFG.md)（主要针对）：面向 alpha 的上下文无关文法与语义、长度约束。
- 2025-11 [CogAlpha](notes/cards/2025_CogAlpha.md)（主要针对）：七层代理加自适应生成与多种改写模式，扩大有效搜索范围。
- 2025-08 [TreEvo](notes/cards/2025_TreEvo.md)（主要针对）：在不同层次选择变异位置，区分重新选题、局部改写与参数调整（第 3.3 节）。
- 2025-06 [DeepMind AlphaEvolve](notes/cards/2025_DeepMind-AlphaEvolve.md)（主要针对）：让模型根据历史程序和评价反馈定向修改代码，保留可复用的实现。
- 2025-05 [Alpha-Jungle](notes/cards/2025_Alpha-Jungle.md)（主要针对）：MCTS 显式复用已探索结构。
- 2024-12 [Warm Start GP](notes/cards/2024_WarmStartGP.md)（主要针对）：以已有公式的树结构限定搜索范围，在固定树形内调整节点内容（第 3.2–3.3 节）。
- 2024-09 [LLM Strategy Finding](notes/cards/2024_LLMStrategyFinding.md)（主要针对）：从文本、表格、图像材料中抽取种子因子，锚定搜索起点。
- 2024-06 [Alpha2](notes/cards/2024_Alpha2.md)（主要针对）：用寄存器状态及量纲约束限定候选指令，再由树搜索选择扩展方向（第 4.1–4.3 节）。
- 2024-02 [RiskMiner](notes/cards/2024_RiskMiner.md)（主要针对）：树搜索复用前缀统计量，策略网络引导后续探索（第 4.3 节）。
- 2024-02 [QuantAgent](notes/cards/2024_QuantAgent.md)（主要针对）：持续积累并检索的信号知识库。
- 2024-02 [Alpha-GPT 2.0](notes/cards/2024_Alpha-GPT2.md)（主要针对）：研究员想法贯穿研究、建模、分析全流程，作为搜索先验。
- 2024-01 [Synergistic RL](notes/cards/2024_SynergisticRL.md)（主要针对）：扩展算子集与长窗口以扩大搜索空间，并在经验回放中注入优质种子公式。
- 2023-07 [Alpha-GPT](notes/cards/2023_Alpha-GPT.md)（主要针对）：研究员想法与层次化字段检索。
- 2023-05 [AlphaGen](notes/cards/2023_AlphaGen.md)（顺带涉及）：按操作数和窗口约束屏蔽非法动作，表达式长度上限为 20 个词元（第 3.2 节、附录 C.1）。
- 2020-02 [AutoAlpha](notes/cards/2020_AutoAlpha.md)（主要针对）：从低阶到高阶的层次化搜索。
- 2019-12 [DSR](notes/cards/2019_DSR.md)（顺带涉及）：采样下一步前屏蔽违反结构先验的动作，减少无效表达式占用的评价预算。

<a id="p2"></a>

### P2 表达能力与可解释性的权衡（主要 22，涉及 15）

- 2026-12 [Spectral Peer Factors](notes/cards/2026_SpectralPeerFactors.md)（主要针对）：用带方向的组合权重区分共享话题中经济敞口相反的股票，并与主题及均值嵌入主成分比较（第 3 节、表 2）。
- 2026-12 [SWELL](notes/cards/2026_SWELL.md)（主要针对）：评分规则明确正例门槛，可回查高分原文。按公司分组交叉验证时，67 项条件中有 61 项的分类器优于向量余弦相似度，平均受试者工作特征曲线下面积分别为 0.86、0.76（表 1、结论）。
- 2026-12 [LEXICON](notes/cards/2026_LEXICON.md)（主要针对）：计算载荷与分解贡献时共用因子到语言锚点的权重，单列个股特异项（第 4 节）。
- 2026-12 [Kernel Conditional Factors](notes/cards/2026_KernelConditionalFactors.md)（主要针对）：以特征到载荷的函数保持条件因子结构，用核扩展非线性表达并由正则化控制因子数（第 1、4 节）。
- 2026-12 [Economic Embeddings](notes/cards/2026_EconomicEmbeddings.md)（主要针对）：问题区分主题、方向和信息新颖性，可将信号拆至现金流、预期修正等模块并逐项构造组合检验（表 2、图 5）。
- 2026-11 [Pooled Volatility Factors](notes/cards/2026_PooledVolatilityFactors.md)（顺带涉及）：把组内共享动态参数的模型写成具有个股载荷的动态因子模型，明确区分共享和保留的异质性（第 1.5 节）。
- 2026-11 [Market-Specific Momentum](notes/cards/2026_Market-SpecificMomentum.md)（主要针对）：保留可直接查验的单变量非线性曲线。动量特征绝对值至少为 3 时，全局线性与分市场核回归的组合年化市场平均净收益分别为 −8.60% 和 −1.75%（表 5）。
- 2026-11 [MC-JEPA](notes/cards/2026_MC-JEPA.md)（主要针对）：载荷提供可单独检验的风险暴露估计。把个股载荷投影到当日平均载荷上，再乘历史收盘价的变异系数，与未来 20 日市场贝塔的 RankIC 为 0.368（第 4.4 节）。
- 2026-11 [KAPM](notes/cards/2026_KAPM.md)（主要针对）：用线性近似替换已训练的样条函数，分别检验两层非线性的贡献。市值加权下，仅保留内层或外层非线性的八因子策略夏普比率分别为 1.19、1.25（表 8）。
- 2026-11 [Historical Visual Retrieval](notes/cards/2026_HistoricalVisualRetrieval.md)（主要针对）：编码器决定图形之间的距离，单次预测可分解为检索到的历史样本及其实际收益（式 1–8）。
- 2026-11 [GIDF](notes/cards/2026_GIDF.md)（主要针对）：将股票关系引入载荷估计，保留共同因子与个股残差的分解。与仅含自环的对照比较，五个入场阈值中有三个的夏普差值通过 5% 显著性检验（第 3.3 节、表 4）。
- 2026-11 [FToken](notes/cards/2026_FToken.md)（主要针对）：区分因子和股票两种注意力表示，比较单分支、同轴组合和双轴组合的预测误差与增量。结果支持分支互补，单用因子分支的 IC 低于股票分支（表 1、第 4.8 节）。
- 2026-11 [Boolean Factor Portfolios](notes/cards/2026_BooleanFactorPortfolios.md)（主要针对）：将逻辑规则转换为分阶交互组合，分辨由条件组合方式产生的暴露（第 3 节）。
- 2026-10 [QBX](notes/cards/2026_QBX.md)（顺带涉及）：以受限的登记词表换取可审计性，并实测这一限制的代价：只用类型化搜索的因子簿行为广度不足，LLM 提议的广度与 QBX 局部搜索的深度结合后可以弥补。
- 2026-10 [EvoQuantLab](notes/cards/2026_EvoQuantLab.md)（顺带涉及）：以分支消融、符号翻转、参与者互换和残差检验约束经济解释与增量（原文第 3.2 节、附录 D.2）。
- 2026-10 [Det-MASO](notes/cards/2026_Det-MASO.md)（顺带涉及）：训练后比较五个网络的 32 种子集，用 Shapley 交互指数描述互补和替代关系（第 3.2.7 节）。
- 2026-08 [AgonAlpha](notes/cards/2026_AgonAlpha.md)（顺带涉及）：审稿者核查表达式方向、算子语义和参数选择能否支持声称的机制（表 2、第 5.3 节）。
- 2026-07 [X-Alpha](notes/cards/2026_X-Alpha.md)（顺带涉及）：核对解释与代码的一致性，分别审查两者的金融逻辑（附录 F）。
- 2026-07 [AlphaSeek](notes/cards/2026_AlphaSeek.md)（顺带涉及）：分别核对假设与描述、描述与公式的一致性，未通过时重新生成（式 9）。
- 2026-07 [AlphaSchema](notes/cards/2026_AlphaSchema.md)（顺带涉及）：计划预先声明交易逻辑，代码注释须逐项对应五个语义维度（附录 D）。
- 2026-05 [PRISM-VQ](notes/cards/2026_PRISM-VQ.md)（主要针对）：保留载荷与因子的分项结构，用码字对应收益与先验收益的秩相关辅助解释。
- 2026-03 [FactorEngine](notes/cards/2026_FactorEngine.md)（主要针对）：把因子表示扩展为可执行程序，超出固定符号文法。
- 2026-03 [AlphaLogics](notes/cards/2026_AlphaLogics.md)（主要针对）：把解释对应到可检查的程序约束，检验能否从解释重建因子行为。
- 2026-03 [AgenticFactorInvesting](notes/cards/2026_AgenticFactorInvesting.md)（顺带涉及）：用符号公式表达假设，另列因子名称和经济解释（§6.5.2、Exhibit 15）。
- 2026-02 [QuantaAlpha](notes/cards/2026_QuantaAlpha.md)（主要针对）：从明确的符号规格编译代码，分别核查交易假设与公式、公式与实现的一致性（第 4.1 节）。
- 2025-11 [CogAlpha](notes/cards/2025_CogAlpha.md)（主要针对）：以代码而非受限 DSL 表示 Alpha，扩大表达空间。
- 2025-10 [TextToAlpha](notes/cards/2025_TextToAlpha.md)（主要针对）：保留业务限定词，用语义相似度识别改写，同时能追溯到哪些旧指标缺少对应项。
- 2025-08 [TreEvo](notes/cards/2025_TreEvo.md)（顺带涉及）：保留分层思路及对应代码，便于逐层检查金融意图和计算步骤（第 3.2 节、附录 G）。
- 2025-08 [AlphaEval](notes/cards/2025_AlphaEval.md)（顺带涉及）：用 LLM 评分的 Logic Score 度量表达式的金融逻辑与可解释性，并以人工专家排序检验其一致性，使不同范式在可解释性上可比。
- 2025-06 [DeepMind AlphaEvolve](notes/cards/2025_DeepMind-AlphaEvolve.md)（顺带涉及）：在固定接口内演化多个程序组件，保留可检查的代码与差异。
- 2025-02 [AlphaAgent](notes/cards/2025_AlphaAgent.md)（顺带涉及）：假设、描述、表达式之间的一致性校验。
- 2025 [CAVB](notes/cards/2025_CAVB.md)（主要针对）：用隐式后验增强共同隐因子的分布表达能力，同时保留“公司特征 → 条件载荷 × 共同因子”的资产定价结构；结构可解释不等于每个神经隐因子都能被命名或审计（第 1–2 节、式 2–8）。
- 2025 [AlphaGAT](notes/cards/2025_AlphaGAT.md)（主要针对）：神经网络直接输出 alpha。
- 2024-12 [Warm Start GP](notes/cards/2024_WarmStartGP.md)（顺带涉及）：保留可追溯至原公式的运算层次，同时放弃搜索其他树形的机会（第 3.3 节）。
- 2024-08 [HRFT/IRFT](notes/cards/2024_HRFT.md)（主要针对）：符号-数值混合词表生成含常数的公式。
- 2023-07 [Alpha-GPT](notes/cards/2023_Alpha-GPT.md)（顺带涉及）：把生成的公式反编译为自然语言解释，便于审计其声称的逻辑。
- 2021-03 [AlphaEvolve](notes/cards/2021_AlphaEvolve.md)（主要针对）：用显式指令表示跨股票关系、历史参数和当前预测之间的计算关系（第 4.1、5.4.2 节）。

<a id="p3"></a>

### P3 评价成本高（主要 14，涉及 20）

- 2026-12 [VolSDEFactor](notes/cards/2026_VolSDEFactor.md)（主要针对）：池满后固定其余参数逐项移除因子，按移除后得分选出 5 个替换位置，再分别重拟合试验池（第 3.3、4.1 节）。
- 2026-12 [VariantTree](notes/cards/2026_VariantTree.md)（主要针对）：将多种代码实现并入单次提案，在本地搜索分支和参数，减少逐个询问模型的需要（第 3 节）。
- 2026-12 [SWELL](notes/cards/2026_SWELL.md)（主要针对）：每个条件只在建模时调用大模型标注数百段，后续披露沿用分类器。节省的是文本判定开销，仍需计算新段落的向量（图 1、附录 C）。
- 2026-12 [QBX Process](notes/cards/2026_QBXProcess.md)（主要针对）：统计总处理器用时和每个不同预测所消耗的加权词元（表 4）。
- 2026-12 [DIVO-Factors](notes/cards/2026_DIVO-Factors.md)（顺带涉及）：在评价前拒绝重复指纹和违反指令的候选，按运行报告调用量（表 4）。
- 2026-11 [StockASkill](notes/cards/2026_StockASkill.md)（顺带涉及）：在同一工作站筛选 5,421 只 A 股，DuckDB 向量化计算耗时 0.38 秒，SQLite 配合 Python 循环耗时 28.45 秒（第 4.2、8.1 节，表 2）。
- 2026-11 [S2E-Search](notes/cards/2026_S2E-Search.md)（顺带涉及）：固定遗传规划评价次数，仅调整各阶段的选择，比较同等预算下的配置收益与自适应收益（第 4.3–4.4 节）。
- 2026-11 [CosmosAlpha](notes/cards/2026_CosmosAlpha.md)（顺带涉及）：依历史子代贡献分配扩展机会，失败与重复计入预算，修复不另占扩展次数（v1 附录 A.5）。
- 2026-10 [QBX](notes/cards/2026_QBX.md)（顺带涉及）：节点级内容地址只重算编辑影响的依赖锥；准入与去重是微秒级 CPU 开销，每次 LLM 调用可以扩展为大量合法候选。
- 2026-10 [LineageEvo](notes/cards/2026_LineageEvo.md)（顺带涉及）：按有效评价次数跟踪迄今验证期绝对 IC 最高的五个因子的均值（图 3、式 23）。
- 2026-10 [EvoQuantLab](notes/cards/2026_EvoQuantLab.md)（主要针对）：用 GP 承担候选级搜索，LLM 集中用于知识与周期诊断，减少部分调用和 token 开销（原文第 3.3–3.4、5.3 节）。
- 2026-10 [AlphaRLM](notes/cards/2026_AlphaRLM.md)（顺带涉及）：用 2018–2019 年子样本计算奖励，省去逐个因子拟合预测器和回测组合的开销（附录 A、D）。
- 2026-10 [AlphaPilot](notes/cards/2026_AlphaPilot.md)（顺带涉及）：用短期预测指标代理训练奖励，省去每条轨迹的完整回测（第 2.2 节）。
- 2026-10 [AlphaPADI](notes/cards/2026_AlphaPADI.md)（顺带涉及）：按不同规范式的首次提交计费，含失败提交，缓存命中免计。偏好学习复用已评分的池（第 3 节、附录 C.1.3）。
- 2026-09 [GoAnt](notes/cards/2026_GoAnt.md)（主要针对）：按搜索进展动态分配三类工作者的评价额度（表 4）。
- 2026-08 [AutoScientist-Quant](notes/cards/2026_AutoScientist-Quant.md)（主要针对）：按生成数扣减预算，逐轮调整分支规模并终止收益有限的方向（式 2–3）。
- 2026-08 [AlphaG-OPD](notes/cards/2026_AlphaG-OPD.md)（主要针对）：每组动作比较计入 12 次终端评分，即使放弃更新也计费，重用已接受的目标无需重新评价（附录 E）。
- 2026-08 [AgonAlpha](notes/cards/2026_AgonAlpha.md)（主要针对）：树搜索分配并行任务，分支内逐轮缩减要继续模拟的候选数（算法 1、图 3）。
- 2026-07 [AlphaSchema](notes/cards/2026_AlphaSchema.md)（主要针对）：先用代理模型预选，再分配有限的代码实现与回测名额（附录 A、E）。
- 2026-05 [QuantEvolver](notes/cards/2026_QuantEvolver.md)（主要针对）：用 RFT 把经验写入轻量模型参数，代替不断增长的提示词上下文。
- 2026-03 [FactorEngine](notes/cards/2026_FactorEngine.md)（顺带涉及）：微观参数用贝叶斯优化实例化，运行中不额外调用大模型。
- 2026-03 [AlphaLogics](notes/cards/2026_AlphaLogics.md)（顺带涉及）：内循环早停后返回该逻辑下的最佳验证结果，供外循环比较与修订。
- 2026-02 [FactorMiner](notes/cards/2026_FactorMiner.md)（顺带涉及）：先对子集求值，再把通过相关性检查的候选送往全量验证（算法 1）。
- 2025-09 [Tree-GRPO](notes/cards/2025_Tree-GRPO.md)（主要针对）：在已有交互记录上继续探索，省去共享前缀的重复生成与工具调用。
- 2025-08 [TreEvo](notes/cards/2025_TreEvo.md)（主要针对）：用语言模型引导候选生成，并在固定评价次数内按实测表现保留个体（第 3.4、4.1.2 节）。
- 2025-08 [AlphaEval](notes/cards/2025_AlphaEval.md)（主要针对）：五项指标都是可独立并行计算的信号矩阵函数，不需要按时间顺序推进、带仓位与现金状态的组合回测。
- 2025-06 [DeepMind AlphaEvolve](notes/cards/2025_DeepMind-AlphaEvolve.md)（顺带涉及）：按测试难度逐级淘汰，并异步调度候选生成和并行评价。
- 2024-12 [Warm Start GP](notes/cards/2024_WarmStartGP.md)（顺带涉及）：受限交叉与点变异限制树的增长，控制单个候选的计算规模（第 3.4 节）。
- 2024-06 [AlphaForge](notes/cards/2024_AlphaForge.md)（顺带涉及）：用可微预测器代替部分真实评价来引导生成。
- 2024-06 [Alpha2](notes/cards/2024_Alpha2.md)（顺带涉及）：扩展节点前排除量纲不合法的指令，减少无效程序求值（第 4.3.3 节）。
- 2023-05 [AlphaGen](notes/cards/2023_AlphaGen.md)（顺带涉及）：缓存单因子 IC 和因子间相关系数，权重迭代期间复用这些统计量（式 7、附录 B）。
- 2021-06 [GFlowNet](notes/cards/2021_GFlowNet.md)（顺带涉及）：代理模型承担大批量打分，再对小批候选做昂贵评价并更新代理。
- 2021-03 [AlphaEvolve](notes/cards/2021_AlphaEvolve.md)（顺带涉及）：通过依赖关系剪枝和指纹缓存，避免对重复程序重新求值（第 4.2 节）。
- 2020-02 [AutoAlpha](notes/cards/2020_AutoAlpha.md)（顺带涉及）：PCA 近似相似度降低去重成本。

<a id="p4"></a>

### P4 学习信号稀疏、延迟且不可微（主要 24，涉及 2）

- 2026-12 [VolSDEFactor](notes/cards/2026_VolSDEFactor.md)（主要针对）：池分数增量减去接纳门槛后缩放、截断，作为终局奖励，用近端策略优化（PPO）更新生成策略（式 9–12）。
- 2026-12 [FactorLLM1.0](notes/cards/2026_FactorLLM1.0.md)（主要针对）：将可执行性和回测筛选转化为样本保留条件，仅用通过检查的教师答案及推理轨迹做监督训练（式 7、第 3.2 节）。
- 2026-12 [CoCo-Alpha](notes/cards/2026_CoCo-Alpha.md)（主要针对）：从交互记录提取技能，用条件教师对本策略生成的词元提供密集反馈，另保留轨迹级奖励（第 3 节）。
- 2026-12 [AlphaResearch](notes/cards/2026_AlphaResearch.md)（主要针对）：以子代相对父代的质量变化为修改反馈，更新自然语言规则（式 10–16）。
- 2026-10 [AlphaRLM](notes/cards/2026_AlphaRLM.md)（主要针对）：按同一提示下各完整表达式的相对奖励训练生成策略（式 7–10）。
- 2026-10 [AlphaPilot](notes/cards/2026_AlphaPilot.md)（主要针对）：用组相对策略优化（GRPO）比较整条轨迹的终局奖励，更新生成策略（第 4.5 节）。
- 2026-10 [AlphaPADI](notes/cards/2026_AlphaPADI.md)（主要针对）：将完整池奖励转为成对偏好，以重建目标训练生成器，免去逐条分配奖励（第 4.3 节）。
- 2026-10 [AlphaLedger](notes/cards/2026_AlphaLedger.md)（主要针对）：教师将完整程序的组合贡献转为学生各前缀的动作分布（第 3.3 节）。
- 2026-09 [AlphaRJM](notes/cards/2026_AlphaRJM.md)（主要针对）：跨公式保存终端奖励与结果类别，按动作估计后续发现回报的分布。
- 2026-09 [AlphaPareto](notes/cards/2026_AlphaPareto.md)（主要针对）：把冻结 LLM 编码的当前因子池嵌入并入策略状态，让策略能感知池的组成；论文称这样把依赖因子池的非平稳 MDP 改写为增广状态下的平稳 MDP（第 3、4.1 节）。
- 2026-09 [AlphaDiverse](notes/cards/2026_AlphaDiverse.md)（主要针对）：规划器比较不同计划组合的平均效用，实现器在同一组计划和检索结果下比较不同实现（式 9）。
- 2026-08 [AlphaG-OPD](notes/cards/2026_AlphaG-OPD.md)（主要针对）：固定前缀和后缀比较可替换动作，只将一致性足够的局部偏好蒸馏给前向策略（第 3 节）。
- 2026-05 [QuantEvolver](notes/cards/2026_QuantEvolver.md)（主要针对）：组内相对优势更新。
- 2026-05 [AlphaMemo](notes/cards/2026_AlphaMemo.md)（主要针对）：用已执行的改写反馈更新编辑统计量，生成模型参数保持固定（算法 1）。
- 2025-09 [Tree-GRPO](notes/cards/2025_Tree-GRPO.md)（主要针对）：以同一棵树内的结果差异比较分支，叠加同题跨树优势以稳定估计。
- 2025-09 [AlphaSAGE](notes/cards/2025_AlphaSAGE.md)（主要针对）：预测性能、结构对齐与新颖性的多信号奖励加轨迹平衡。
- 2025-07 [TLRS](notes/cards/2025_TLRS.md)（主要针对）：专家子序列轨迹级塑形与奖励中心化。
- 2025-05 [GiGPO](notes/cards/2025_GiGPO.md)（主要针对）：在已采样轨迹中寻找重复状态，比较后续不同动作的折扣回报，将步骤优势与回合优势相加，无需增加采样或训练价值网络（第 4.2–4.3 节）。
- 2025-05 [AlphaQCM](notes/cards/2025_AlphaQCM.md)（主要针对）：奖励分布方差作为探索奖励。
- 2024-09 [QFR](notes/cards/2024_QFR.md)（主要针对）：用贪婪轨迹回报提供可直接计算的策略梯度基线。
- 2024-06 [AlphaForge](notes/cards/2024_AlphaForge.md)（主要针对）：以可微预测器近似真实 fitness，通过预测评分为生成器提供梯度信号。
- 2024-02 [RiskMiner](notes/cards/2024_RiskMiner.md)（主要针对）：在结束前对已能构成合法公式的状态给出即时奖励（式 5）。
- 2024-02 [QuantAgent](notes/cards/2024_QuantAgent.md)（顺带涉及）：外层循环以真实回测反馈驱动知识库更新，用于下一轮生成。
- 2022-01 [Trajectory Balance](notes/cards/2022_TrajectoryBalance.md)（主要针对）：用整条轨迹的对数流量残差更新沿途动作，终端奖励可直接影响序列开头。
- 2021-06 [GFlowNet](notes/cards/2021_GFlowNet.md)（顺带涉及）：把终端奖励作为边界条件，通过局部流守恒训练中间状态，无需对奖励求导。
- 2019-12 [DSR](notes/cards/2019_DSR.md)（主要针对）：将完整表达式的终端奖励超过分位门槛的幅度作为策略梯度权重。

<a id="p5"></a>

### P5 低信噪比下的过拟合（主要 11，涉及 16）

- 2026-12 [QuantModelBench](notes/cards/2026_QuantModelBench.md)（顺带涉及）：开发期与后续 12 个月隔离，程序提交后不再向智能体返回测试表现（第 4.1 节）。
- 2026-12 [QBX Process](notes/cards/2026_QBXProcess.md)（顺带涉及）：冻结候选后按时间分段和股票组别核验相对基线的增量，确认结果不反馈给搜索器（第 3.4 节）。
- 2026-12 [Martingale-CEGAR](notes/cards/2026_Martingale-CEGAR.md)（主要针对）：分别控制正式晋级的错误发现率与试用风险。对预设时点和个股，试用风险取无效试用规则的权重之和除以（1 + 累计正式晋级数）后的期望（第 3.3 节、式 14）。
- 2026-12 [AlphaCheck](notes/cards/2026_AlphaCheck.md)（主要针对）：以初始池和简单调用为参照，对照搜索加深时挖掘期与测试期表现（图 1、表 13）。
- 2026-11 [Report2Alpha-Bench](notes/cards/2026_Report2Alpha-Bench.md)（主要针对）：入池要求训练期年化夏普比率至少为 3，评分使用后续 485 个交易日（第 4.2 节、附录 B）。
- 2026-10 [QBX](notes/cards/2026_QBX.md)（顺带涉及）：以根身份去重的试验账本记录实际试验次数，为 deflated Sharpe 等多重检验校正提供分母；统计校正本身留作后续工作。
- 2026-10 [FactorBench](notes/cards/2026_FactorBench.md)（顺带涉及）：用训练期固定因子方向，比较同一批因子在训练、验证、测试期的 IC、RankIC、ICIR，并计算因子内配对的训练–测试退化量，保留样本外符号反转。
- 2026-10 [EvoQuantLab](notes/cards/2026_EvoQuantLab.md)（主要针对）：最差开发折适应度、复杂度约束与等预算零假设搜索诊断候选及搜索选择的过拟合（原文第 3.1、3.4 节）。
- 2026-09 [GoAnt](notes/cards/2026_GoAnt.md)（顺带涉及）：预先冻结质量下限，再检查信号方向与跨期稳定性（附录 A、表 S4）。
- 2026-09 [AlphaRJM](notes/cards/2026_AlphaRJM.md)（顺带涉及）：用估计回报的离散度调节探索，扩散过强时表现回落（图 2）。
- 2026-09 [AlphaPareto](notes/cards/2026_AlphaPareto.md)（主要针对）：把 RRE（排序的时间稳定性）与 PFS（扰动稳健性）写入奖励，用各目标最低水平约束代替只看样本内 IC，针对“高 IC 但波动大、对扰动脆弱、样本外失效”的因子池（第 3、4.2 节）。
- 2026-09 [AlphaDiverse](notes/cards/2026_AlphaDiverse.md)（顺带涉及）：以内层历史候选和噪声对照校准奖励，冻结因子与模型后再做外层评价（附录 B.2、C.1）。
- 2026-08 [AutoScientist-Quant](notes/cards/2026_AutoScientist-Quant.md)（顺带涉及）：候选筛选依据反馈期表现，限制反复择优对最终评价的干扰（第 1.2 节）。
- 2026-08 [AgonAlpha](notes/cards/2026_AgonAlpha.md)（顺带涉及）：检查是否反复调整同族公式或接近已提交结果，未做多重检验校正（表 2、第 6 节）。
- 2026-07 [X-Alpha](notes/cards/2026_X-Alpha.md)（顺带涉及）：按多个时间窗的表现筛选，并对复杂表达式折减评分（附录 G）。
- 2026-07 [AlphaSeek](notes/cards/2026_AlphaSeek.md)（顺带涉及）：惩罚过长的表达式、过多的自由参数和原始特征（式 5）。
- 2026-06 [Agora/SJS](notes/cards/2026_Agora-SJS.md)（主要针对）：最终评估数据对参与搜索的智能体保持密封。
- 2026-05 [PRISM-VQ](notes/cards/2026_PRISM-VQ.md)（顺带涉及）：以有限码本约束表示容量，辅以对比和重构损失。
- 2026-05 [AlphaMemo](notes/cards/2026_AlphaMemo.md)（主要针对）：按父因子质量分组估计编辑增益，压低样本少或贡献波动大的编辑权重（式 6、9）。
- 2026-04 [MarketSenseAI](notes/cards/2026_MarketSenseAI.md)（主要针对）：用同股票池、日期和持仓数的随机组合衡量选股结果的偶然性（第 3.1 节）。
- 2026-03 [AgenticFactorInvesting](notes/cards/2026_AgenticFactorInvesting.md)（主要针对）：要求 |t|>3.0，考察相对 FF5 等基准的边际信息，仅凭样本内数据晋升（§6.2–6.4）。
- 2025-12 [Alpha-R1](notes/cards/2025_Alpha-R1.md)（顺带涉及）：用 PSR、DSR、PBO 等多重检验校正评估筛选结果的显著性。
- 2025-05 [Alpha-Jungle](notes/cards/2025_Alpha-Jungle.md)（顺带涉及）：在评价中显式给过拟合风险打分。
- 2025-02 [AlphaAgent](notes/cards/2025_AlphaAgent.md)（顺带涉及）：AST 节点数、参数数、特征数正则。
- 2024-12 [Warm Start GP](notes/cards/2024_WarmStartGP.md)（顺带涉及）：固定结构限制拟合自由度，以挖掘期和后续时段的因子表现检验泛化（第 4.3 节）。
- 2023-03 [Sequential Cauchy](notes/cards/2023_SequentialCauchy.md)（主要针对）：对一批已确定假设的有效 p 值做联合校正，区分全局拒绝与单项发现。
- 2022-09 [Publication Bias](notes/cards/2022_PublicationBias.md)（主要针对）：原领域通过效应分布与发表选择模型估计收缩和 FDR；迁移到因子挖掘时，可研究候选选择造成的效应高估，但须重新定义效应、选择事件、依赖结构与识别假设，不能把自适应搜索产生的普通 t 值直接代入并视为有效校正（迁移分析，第 3 节）。

<a id="p6"></a>

### P6 前视偏差与信息泄漏（主要 12，涉及 15）

- 2026-12 [QuantCrew](notes/cards/2026_QuantCrew.md)（主要针对）：隔离预测标签，扰动未来观测并检查此前决策是否不变（第 3 节）。
- 2026-12 [Martingale-CEGAR](notes/cards/2026_Martingale-CEGAR.md)（主要针对）：按标签结算所需时滞将证据分流，逐日锁定结果并在五日边界提交（第 2 节）。
- 2026-12 [FinDO](notes/cards/2026_FinDO.md)（主要针对）：只允许查询当时已知且有效的版本，删除标签终点跨越样本切分边界的观测（第 3.3、4.2 节）。
- 2026-12 [Economic Embeddings](notes/cards/2026_EconomicEmbeddings.md)（顺带涉及）：匿名化输入，并剔除模型知识截止窗口内的新闻。以 2023 年 12 月为分界，RIE 等权组合费前夏普比率从 6.38 降至 3.73（第 3.8 节、表 22）。
- 2026-11 [S2E-Search](notes/cards/2026_S2E-Search.md)（主要针对）：按披露时间重建字段，编译和实证验证均受决策时点限制（表 1）。
- 2026-11 [Report2Alpha-Bench](notes/cards/2026_Report2Alpha-Bench.md)（顺带涉及）：成池后剔除使用未来信息或无法追溯的因子，空位不补（第 4.2 节、附录 D）。
- 2026-11 [LLM Trading Evidence Audit](notes/cards/2026_LLMTradingEvidenceAudit.md)（主要针对）：51 篇无法确认测试期完全晚于模型训练截止日期，其中 50 篇未报告截止后测试、实盘评估或时间一致模型等控制（第 3 节）。
- 2026-11 [Anchor Audit](notes/cards/2026_AnchorAudit.md)（主要针对）：按逐股价格与成交量的变换规则检查公式是否会依赖未来公司行动（第 4 节）。
- 2026-10 [QBX](notes/cards/2026_QBX.md)（主要针对）：时间可用性效应系统在编译期、加载数据之前拒绝登记契约可见的前视，同时允许发布时点早于索引的合法时点预测值。
- 2026-10 [EvoQuantLab](notes/cards/2026_EvoQuantLab.md)（主要针对）：前缀重放不变性、purged 开发折、OOS 隔离与 L5 冻结限制信息回流（原文第 3.1–3.2 节）。
- 2026-10 [Auditing LLM Alpha-Factor Mining](notes/cards/2026_AuditingLLMAlpha.md)（顺带涉及）：核查“OOS 验证集”的生成过程，发现留存目录写出前已按 OOS Sharpe 剔除非正结果，并提出在接触 OOS 之前冻结并哈希候选清单、只用 IS 数据筛选与去重、保留全部 OOS 结果与报错的干净评估协议。
- 2026-10 [AlphaRLM](notes/cards/2026_AlphaRLM.md)（顺带涉及）：禁用负滞后，追加未来数据后重算，原窗口因子值变化即拒绝（附录 B–C）。
- 2026-10 [AlphaLedger](notes/cards/2026_AlphaLedger.md)（顺带涉及）：教师只用截至 2024 年底到期的标签，调权只读取前一交易日已到期的收益（表 1）。
- 2026-09 [GoAnt](notes/cards/2026_GoAnt.md)（顺带涉及）：描述子不读取未来收益，标准化参数只在开发窗口估计（附录 E、F.1）。
- 2026-09 [AlphaDiverse](notes/cards/2026_AlphaDiverse.md)（顺带涉及）：只用信号日收盘时已有的信息，并按标签跨度清除跨越切分边界的样本（附录 C.1）。
- 2026-08 [AutoScientist-Quant](notes/cards/2026_AutoScientist-Quant.md)（主要针对）：分离反馈窗与测试窗，将信息指标限定在指定区间，并排除误用于模型评分的训练期样本（第 1.2–1.3 节）。
- 2026-07 [X-Alpha](notes/cards/2026_X-Alpha.md)（顺带涉及）：静态检查负移位等操作，再截断序列或扰动未来数据复验（附录 F）。
- 2026-07 [AlphaSchema](notes/cards/2026_AlphaSchema.md)（顺带涉及）：限制信号在当时可用的信息内计算，筛选因子和选择模型限于训练与验证窗口（附录 A、D）。
- 2026-06 [Agora/SJS](notes/cards/2026_Agora-SJS.md)（主要针对）：持有期评估数据不进入任何面向模型的输入。
- 2026-05 [PRISM-VQ](notes/cards/2026_PRISM-VQ.md)（顺带涉及）：使用当期指数成分，先验序列只取截至 t−1 的信息。
- 2026-04 [MarketSenseAI](notes/cards/2026_MarketSenseAI.md)（主要针对）：在观察日实时生成评级，减少事后补生成信号的风险（第 2 节）。
- 2026-03 [FactorEngine](notes/cards/2026_FactorEngine.md)（顺带涉及）：启动资料限定只用测试期之前发布的研报，控制知识泄漏。
- 2026-03 [AlphaLogics](notes/cards/2026_AlphaLogics.md)（顺带涉及）：选择、反馈与早停限于验证集，合并训练与验证数据重训后才做最终测试。
- 2026-03 [AgenticFactorInvesting](notes/cards/2026_AgenticFactorInvesting.md)（顺带涉及）：公式只用截至当日的输入，样本外冻结因子库和智能体状态（式 3.4–3.5、§6.4）。
- 2026-01 [Look-Ahead-Bench](notes/cards/2026_Look-Ahead-Bench.md)（主要针对）：以模型知识截止时间为界，比较训练窗口内与截止后两个时期的超额收益变化，并以截止时间早于两期的时点化模型和量化基线作对照，区分记忆与真实预测；文中的 alpha decay 指这一前视偏差信号，与因子随时间衰减不是同一概念。
- 2025-12 [Alpha-R1](notes/cards/2025_Alpha-R1.md)（顺带涉及）：用 point-in-time 成分、各模块数据截止表与前视内容审计控制泄漏。
- 2025-11 [CogAlpha](notes/cards/2025_CogAlpha.md)（顺带涉及）：多智能体质量检查器中包含时间泄漏检查。

<a id="p7"></a>

### P7 因子同质化与冗余（主要 25，涉及 27）

- 2026-12 [VariantTree](notes/cards/2026_VariantTree.md)（顺带涉及）：按得分顺序筛选并用绝对相关性排除与已保留因子重复的候选（第 4.4 节）。
- 2026-12 [FinDO](notes/cards/2026_FinDO.md)（顺带涉及）：按共享概念、字段、算子和公式家族对重复信号降权，并与相关性筛选比较（式 3、表 3）。
- 2026-11 [Report2Alpha-Bench](notes/cards/2026_Report2Alpha-Bench.md)（顺带涉及）：候选与各已选因子的训练期多头风格残差日收益的皮尔逊相关系数均须低于 0.6，比较时保留符号（附录 B.2）。
- 2026-11 [KAPM](notes/cards/2026_KAPM.md)（主要针对）：对 8 个因子的 255 个非空子集进行贝叶斯模型比较。排名最前的三个因子构成的模型后验概率最高，为 21.713%（表 3）。
- 2026-11 [CosmosAlpha](notes/cards/2026_CosmosAlpha.md)（主要针对）：以高质量参考集中近邻的结构和暴露距离衡量多样性，强负相关同样视为冗余（v1 附录 A.3–A.4）。
- 2026-11 [AutoAlphaBench](notes/cards/2026_AutoAlphaBench.md)（主要针对）：用因子收益的有效秩衡量多样性，与按提案名称统计的重复程度分开报告（第 3.3 节）。
- 2026-11 [Auto-Alpha](notes/cards/2026_Auto-Alpha.md)（顺带涉及）：结合已有因子检查相关性，最新一批采用低于 0.7 的筛选阈值（表 1）。
- 2026-10 [QBX](notes/cards/2026_QBX.md)（顺带涉及）：精确字符串、结构/规范化、审计重写饱和、面板外延等价四级身份阶梯识别别名与重复，并以行为生态位占用惩罚降低入选因子间的相关性。
- 2026-10 [LineageEvo](notes/cards/2026_LineageEvo.md)（主要针对）：按谱系选择父代，单一谱系在活跃种群中的占比不超过 40%，精英档案独立保留高分因子（附录 D）。
- 2026-10 [FactorBench](notes/cards/2026_FactorBench.md)（顺带涉及）：以截面 Spearman 相关度量方法内冗余、方法间收敛和对 Alpha101 的重复，并用 Pearson 相关做稳健性检验。
- 2026-10 [EvoQuantLab](notes/cards/2026_EvoQuantLab.md)（顺带涉及）：家族分层、定向移民和搜索期克隆替换维持结构多样性，最终另按持仓相关去冗余（原文第 3.3 节、附录 C.2）。
- 2026-10 [Det-MASO](notes/cards/2026_Det-MASO.md)（主要针对）：用行列式惩罚抑制多网络输出趋同，单步正则计算成本随股票数线性增长（式 10、表 3）。
- 2026-10 [AlphaPilot](notes/cards/2026_AlphaPilot.md)（顺带涉及）：以协方差谱的归一化熵奖励多样性，池满时检验替换冗余成员的增益（附录 A.1）。
- 2026-10 [AlphaPADI](notes/cards/2026_AlphaPADI.md)（主要针对）：对每一对成员先逐日取截面秩相关的绝对值，再按日平均。每个成员只对最相似邻居超过阈值的部分计平方惩罚（式 8）。
- 2026-09 [GoAnt](notes/cards/2026_GoAnt.md)（主要针对）：按执行与结构特征分区竞争，跨区重组，达标后才计入覆盖（第 3 节）。
- 2026-09 [AlphaPareto](notes/cards/2026_AlphaPareto.md)（主要针对）：以池内因子信号协方差特征值的归一化熵 DH 作为多样性奖励；prompt 也要求 LLM 识别池内表达式同质化和信息盲区（第 4.2.1 节、附录 B）。
- 2026-09 [AlphaDiverse](notes/cards/2026_AlphaDiverse.md)（主要针对）：选题约束机制覆盖，奖励降低重复预测变化的贡献，与参照因子的日截面相关绝对值的均值须不超过 0.90（式 8、表 9）。
- 2026-08 [AutoScientist-Quant](notes/cards/2026_AutoScientist-Quant.md)（顺带涉及）：在保留集和剔除集之间交换同族因子，检验成员替换对组合的影响（图 2）。
- 2026-08 [AlphaG-OPD](notes/cards/2026_AlphaG-OPD.md)（顺带涉及）：保留按奖励比例采样的全局目标，辅助学习只调整已访问状态中的合法动作分布（第 3 节）。
- 2026-08 [AgonAlpha](notes/cards/2026_AgonAlpha.md)（顺带涉及）：提议者在排序前剔除平台自相关指标超过 0.85 的候选（第 4.3 节）。
- 2026-07 [X-Alpha](notes/cards/2026_X-Alpha.md)（主要针对）：跨周期调整主题，周期内补充新种子，组合时限制信号相关性（第 3、4.1 节）。
- 2026-07 [MAPLE](notes/cards/2026_MAPLE.md)（主要针对）：多样性正则直接惩罚 Alpha 间成对绝对相关；论文还报告，加正则之前，统一预测头已把 Alpha 间平均相关从仅用股票内路径时的 0.998 降到 0.944（第 3.3 节、第 5.1 节表 3）。
- 2026-07 [AlphaSeek](notes/cards/2026_AlphaSeek.md)（主要针对）：用候选与库内公式的最大公共同构子树大小衡量结构相似度并施加惩罚（式 7–8）。
- 2026-07 [AlphaSchema](notes/cards/2026_AlphaSchema.md)（顺带涉及）：优先探索少见组合，按奖励排序入池时要求与已选因子的绝对相关低于 0.7（附录 A）。
- 2026-05 [QuantEvolver](notes/cards/2026_QuantEvolver.md)（主要针对）：多样性与互补性奖励。
- 2026-05 [AlphaMemo](notes/cards/2026_AlphaMemo.md)（顺带涉及）：准入要求信息系数均值与标准差之比（ICIR）的绝对值至少为 0.10，池内最大绝对相关不超过 0.70，反复失败会影响后续选择（式 3、11）。
- 2026-03 [Hubble](notes/cards/2026_Hubble.md)（主要针对）：结合拥挤度与相似度评分，最终前五名中每个家族最多占两席（第 3 节、表 1）。
- 2026-02 [QuantaAlpha](notes/cards/2026_QuantaAlpha.md)（主要针对）：从低相关种子展开多方向规划，在生成和筛选阶段分别检查结构与实际输出（第 4.1–4.2 节）。
- 2026-02 [FactorMiner](notes/cards/2026_FactorMiner.md)（主要针对）：用已有库和批内信号检查重复，将高相关结构写入后续检索的记忆（第 3.3–3.4 节）。
- 2026-02 [AlphaPROBE](notes/cards/2026_AlphaPROBE.md)（主要针对）：检索时同时考虑表达式结构、语义与求值结果的差异。
- 2026-01 [AlphaCFG](notes/cards/2026_AlphaCFG.md)（顺带涉及）：价值目标中加入与因子池的结构相似度惩罚，并处理同构表达式。
- 2025-09 [AlphaSAGE](notes/cards/2025_AlphaSAGE.md)（主要针对）：结构对齐与新颖性奖励下覆盖多个高奖励模式。
- 2025-08 [TreEvo](notes/cards/2025_TreEvo.md)（顺带涉及）：用新树变异引入不同思路，剪枝移除冗余或语义中性的分支（第 3.3 节）。
- 2025-08 [AlphaEval](notes/cards/2025_AlphaEval.md)（顺带涉及）：以协方差特征值熵 DE 度量因子集的多样性，信号越共线熵越低。
- 2025-07 [EFS](notes/cards/2025_EFS.md)（顺带涉及）：层次聚类去重与基于随机矩阵理论的去噪和软去重。
- 2025-06 [DeepMind AlphaEvolve](notes/cards/2025_DeepMind-AlphaEvolve.md)（顺带涉及）：程序库保留不同评价维度上的高分实现，为后续变异提供不同起点。
- 2025-05 [RD-Agent(Q)](notes/cards/2025_RD-Agent-Quant.md)（顺带涉及）：相关性去重。
- 2025-05 [Alpha-Jungle](notes/cards/2025_Alpha-Jungle.md)（主要针对）：高频子树规避。
- 2025-02 [AlphaAgent](notes/cards/2025_AlphaAgent.md)（主要针对）：AST 相似度。
- 2025 [CAVB](notes/cards/2025_CAVB.md)（顺带涉及）：通过分位多头间的对比学习避免不同载荷函数学成难以区分的表示；作用对象是载荷网络的分位表示，不是直接惩罚 K 个隐因子的相关性，也没有维护去冗余的公式因子池（第 2.2 节）。
- 2025 [AlphaGAT](notes/cards/2025_AlphaGAT.md)（顺带涉及）：Stage I 损失惩罚因子间协方差矩阵的非对角项。
- 2024-12 [Warm Start GP](notes/cards/2024_WarmStartGP.md)（主要针对）：使用不同起点，在各自种群更新时去重（算法 1、第 4.2 节）。
- 2024-06 [AlphaForge](notes/cards/2024_AlphaForge.md)（顺带涉及）：入库同时检查 IC、ICIR 和相关性阈值；生成器损失中的多样性项。
- 2024-06 [Alpha2](notes/cards/2024_Alpha2.md)（顺带涉及）：将候选与已挖因子的最大相关性写入评价分数（第 4.3.2 节）。
- 2024-02 [RiskMiner](notes/cards/2024_RiskMiner.md)（顺带涉及）：中间奖励扣减候选与已有因子的平均互相关项（式 5）。
- 2024-01 [Synergistic RL](notes/cards/2024_SynergisticRL.md)（顺带涉及）：扩大算子与窗口后组合中的因子相关性下降。
- 2023-05 [AlphaGen](notes/cards/2023_AlphaGen.md)（主要针对）：联合拟合权重决定保留对象，允许高相关但组合后互补的因子共存（算法 1、表 3）。
- 2023-03 [Sequential Cauchy](notes/cards/2023_SequentialCauchy.md)（顺带涉及）：检验统计量的依赖限制高维近似的适用范围，须与因子值或组合收益的相关性分开核对。
- 2022-01 [Trajectory Balance](notes/cards/2022_TrajectoryBalance.md)（顺带涉及）：约束通往同一终点的各条路径，使终点总概率与奖励成比例，支持多模式采样。
- 2021-06 [GFlowNet](notes/cards/2021_GFlowNet.md)（主要针对）：按对象奖励分配采样概率，保留多个高奖励模式，并校正构造路径数造成的偏重。
- 2021-03 [AlphaEvolve](notes/cards/2021_AlphaEvolve.md)（主要针对）：进化期间剔除与已选策略在验证期组合收益相关性高于 15% 的候选。该阈值保留了较强负相关的策略（第 5.4.1 节、表 2）。
- 2020-02 [AutoAlpha](notes/cards/2020_AutoAlpha.md)（主要针对）：质量-多样性搜索。

<a id="p8"></a>

### P8 挖掘目标与实际使用脱节（主要 20，涉及 17）

- 2026-12 [QuantModelBench](notes/cards/2026_QuantModelBench.md)（主要针对）：同时报告排序质量、扣费后收益、夏普比率和最大回撤，检验预测改善能否转化为组合表现（图 3）。
- 2026-12 [Martingale-CEGAR](notes/cards/2026_Martingale-CEGAR.md)（顺带涉及）：分开记录正式参与、试用参与、排序效果与扣费组合表现（表 5–6）。
- 2026-12 [FactorLLM1.0](notes/cards/2026_FactorLLM1.0.md)（顺带涉及）：对照单因子、全库及加入现有因子库后的指标，区分排序增益与组合收益（表 3–4）。
- 2026-11 [StockASkill](notes/cards/2026_StockASkill.md)（主要针对）：把回撤、整手及资金约束纳入组合求解和订单调整，另设 8% 跟踪止损（第 5 节，表 3）。
- 2026-11 [Pooled Volatility Factors](notes/cards/2026_PooledVolatilityFactors.md)（主要针对）：用组合波动率评价协方差预测，再对照个股风险排序和离散程度误差，解释为何整体尺度误差较小未必带来更低组合风险（表 1、8）。
- 2026-11 [LLM Trading Evidence Audit](notes/cards/2026_LLMTradingEvidenceAudit.md)（顺带涉及）：75 篇中 38 篇未扣费、30 篇使用固定费率、7 篇根据数据估计价差、冲击或借券成本（表 1）。
- 2026-11 [Global Seasonality](notes/cards/2026_GlobalSeasonality.md)（主要针对）：剔除高换手的星期因子后，按日历特征与期限的配对等权，分别比较扣除滑点和佣金前后的表现（第 3.6 节）。
- 2026-11 [CosmosAlpha](notes/cards/2026_CosmosAlpha.md)（顺带涉及）：质量兼顾 RankIC 均值绝对值、稳定性和方向对齐的前 20% 股票收益（v1 式 6、附录 B）。
- 2026-11 [Boolean Factor Portfolios](notes/cards/2026_BooleanFactorPortfolios.md)（主要针对）：将持续性与双边换手关联，分别测量单个交互组合的成本和加入组合后的增益（第 4、6.3、7.1 节）。
- 2026-11 [AutoAlphaBench](notes/cards/2026_AutoAlphaBench.md)（顺带涉及）：另按提交因子构建组合，检验超额收益、夏普比率与最大回撤（表 2）。
- 2026-10 [FactorBench](notes/cards/2026_FactorBench.md)（主要针对）：把交付的因子池经统一选因子、合成与组合构建，报告扣除交易成本（long–short 另计融券成本）后的 long-only 与 long–short 表现，并做成本、调仓频率和合成方式的敏感性分析。
- 2026-10 [Det-MASO](notes/cards/2026_Det-MASO.md)（顺带涉及）：训练目标含滚动组合夏普比率，测试另用预测值最高的 10% 股票构造多头组合（式 12、第 4.1.4 节）。
- 2026-10 [AlphaRLM](notes/cards/2026_AlphaRLM.md)（顺带涉及）：以分组收益极差识别非单调关系，再检验组合表现（附录 D.2）。
- 2026-10 [AlphaPilot](notes/cards/2026_AlphaPilot.md)（主要针对）：按池得分增量筛选，单因子 RankIC 更高的变体也可能因负贡献被拒（表 20）。
- 2026-10 [AlphaPADI](notes/cards/2026_AlphaPADI.md)（主要针对）：外层奖励取岭回归合成信号与目标的日度截面秩相关均值，训练时保留正负方向（式 8–9）。
- 2026-10 [AlphaLedger](notes/cards/2026_AlphaLedger.md)（主要针对）：以换入候选后的组合收益变化扣除替换成本，作为生成与筛选依据（式 4、第 3.4 节）。
- 2026-09 [GoAnt](notes/cards/2026_GoAnt.md)（主要针对）：换手参与分区，净收益与回撤用于后续准入检查（表 S4）。
- 2026-09 [AlphaDiverse](notes/cards/2026_AlphaDiverse.md)（顺带涉及）：用新因子组加入基准特征后对下游预测器的作用评价研究计划（式 7–8）。
- 2026-08 [AutoScientist-Quant](notes/cards/2026_AutoScientist-Quant.md)（主要针对）：将扣费组合表现纳入子集评分，继续搜索与因子库匹配的预测模型（第 2.3–2.4 节）。
- 2026-07 [MAPLE](notes/cards/2026_MAPLE.md)（顺带涉及）：极端秩加权损失把学习信号集中在只做多 top-k 组合实际使用的头部排名，相关惩罚取绝对值的理由也来自只做多约束；各 Alpha 先各自成组合再等权聚合（第 3.2–3.3 节、附录 A.4）。
- 2026-07 [AlphaSeek](notes/cards/2026_AlphaSeek.md)（主要针对）：在组合层依据收益与风险指标选择调权或调整预测模型（式 12–15）。
- 2026-05 [PRISM-VQ](notes/cards/2026_PRISM-VQ.md)（顺带涉及）：在限制每日替换只数的组合中检验费用与换手敏感性。
- 2026-04 [MarketSenseAI](notes/cards/2026_MarketSenseAI.md)（顺带涉及）：将强买入评级作为股票筛选条件，评价实际持有期内的组合表现（第 6 节）。
- 2026-03 [Hubble](notes/cards/2026_Hubble.md)（顺带涉及）：把高分组换手与多空收益差纳入评价，补充单因子预测指标（第 3.3 节）。
- 2026-03 [AgenticFactorInvesting](notes/cards/2026_AgenticFactorInvesting.md)（主要针对）：惩罚高换手与快速衰减，再用线性模型或 LightGBM 聚合信号（§5.2、§6.3）。
- 2026-02 [AlphaPROBE](notes/cards/2026_AlphaPROBE.md)（顺带涉及）：动态合成入选因子，按多头组合检验交易表现。
- 2025-12 [Alpha-R1](notes/cards/2025_Alpha-R1.md)（主要针对）：用 LLM 推理决定因子启停。
- 2025-08 [AlphaEval](notes/cards/2025_AlphaEval.md)（顺带涉及）：以相对秩熵 RRE 度量相邻期排序稳定性，并验证其与年化换手显著负相关，作为可交易性的免回测代理。
- 2025-07 [EFS](notes/cards/2025_EFS.md)（主要针对）：稀疏组合选股。
- 2025-05 [RD-Agent(Q)](notes/cards/2025_RD-Agent-Quant.md)（主要针对）：因子与模型联合优化。
- 2025-05 [Alpha-Jungle](notes/cards/2025_Alpha-Jungle.md)（顺带涉及）：把换手率纳入候选评分。
- 2025 [AlphaGAT](notes/cards/2025_AlphaGAT.md)（主要针对）：GAT-PPO 学习动态权重。
- 2024-09 [LLM Strategy Finding](notes/cards/2024_LLMStrategyFinding.md)（主要针对）：动态优化因子权重。
- 2024-06 [AlphaForge](notes/cards/2024_AlphaForge.md)（主要针对）：挖掘阶段扩大候选池，使用阶段再按近期表现动态选因子、动态加权。
- 2024-02 [RiskMiner](notes/cards/2024_RiskMiner.md)（顺带涉及）：以更新后的池内线性组合 IC 作为终端奖励（第 4.2 节、图 3）。
- 2024-02 [Alpha-GPT 2.0](notes/cards/2024_Alpha-GPT2.md)（顺带涉及）：新增组合构建与交易清单的风险过滤。
- 2023-05 [AlphaGen](notes/cards/2023_AlphaGen.md)（主要针对）：用更新后的组合 IC 评价生成策略，直接反馈下游线性模型的预测表现（算法 2）。

<a id="p9"></a>

### P9 非平稳与因子衰减（主要 10，涉及 4）

- 2026-12 [DIVO-Factors](notes/cards/2026_DIVO-Factors.md)（主要针对）：分时段、股票子集与期限复核已入选因子的表现变化（第 4–5 节）。
- 2026-12 [AlphaCheck](notes/cards/2026_AlphaCheck.md)（顺带涉及）：在后续 16 个月重评同一批池的表现，检查排名能否维持（表 6）。
- 2026-10 [Det-MASO](notes/cards/2026_Det-MASO.md)（主要针对）：训练时分配状态专长，推理时调度器直接根据市场特征更新权重（式 14、第 3.2.4 节）。
- 2026-10 [AlphaPilot](notes/cards/2026_AlphaPilot.md)（主要针对）：按每日市场描述重新搜索并更新保留池（第 5.1 节）。
- 2026-10 [AlphaLedger](notes/cards/2026_AlphaLedger.md)（主要针对）：动态更新股票资格与状态权重，每个因子至少保留等权份额的 70%（第 3.2、3.5 节）。
- 2026-07 [X-Alpha](notes/cards/2026_X-Alpha.md)（主要针对）：研究方向随反馈更新，组合模型按扩展历史滚动重估（附录 H、J）。
- 2026-07 [AlphaSeek](notes/cards/2026_AlphaSeek.md)（顺带涉及）：随新闻和文献更新研究方向，未直接测量已入选因子的衰减（第 1、3.2 节）。
- 2026-05 [PRISM-VQ](notes/cards/2026_PRISM-VQ.md)（主要针对）：截面原型变化可改变专家路由与个股载荷。
- 2026-03 [Hubble](notes/cards/2026_Hubble.md)（顺带涉及）：负向检索提示拥挤模板，固定选中公式后再考察跨期表现（第 3.2、4 节）。
- 2025-12 [Alpha-R1](notes/cards/2025_Alpha-R1.md)（主要针对）：根据市场状态推理因子启停。
- 2025-02 [AlphaAgent](notes/cards/2025_AlphaAgent.md)（主要针对）：把原创性约束写入生成目标以对抗衰减。
- 2024-09 [QFR](notes/cards/2024_QFR.md)（主要针对）：对组合 IC 的信息比率设置随训练进度提高的门槛。
- 2024-06 [AlphaForge](notes/cards/2024_AlphaForge.md)（主要针对）：滚动窗口动态选因子。
- 2022-09 [Publication Bias](notes/cards/2022_PublicationBias.md)（顺带涉及）：原领域结合收益自相关与样本外衰减曲线，区分发表偏差与期望收益变化；迁移时应分别考察短期选择效应和长期收益变化，不能将全部衰减归因于过拟合或拥挤（迁移分析，第 4.2 节）。

<a id="p10"></a>

### P10 评估口径不统一、难以复现（主要 19，涉及 7）

- 2026-12 [QuantModelBench](notes/cards/2026_QuantModelBench.md)（主要针对）：统一提交接口、滚动评估与组合规则，分别披露完成率和有效试验的金融指标（第 4 节、表 11）。
- 2026-12 [QuantCrew](notes/cards/2026_QuantCrew.md)（主要针对）：将论文主张绑定到实验规格与原文证据，核验时区分可比、近似和无法裁决的结果（第 3 节）。
- 2026-12 [QBX Process](notes/cards/2026_QBXProcess.md)（主要针对）：保存提名、重复和重放记录，分别报告同股跨期和跨股票泛化（表 1、6）。
- 2026-12 [FinDO](notes/cards/2026_FinDO.md)（主要针对）：用数据版本、实验、因子和决策之间的关系重建证据来源（第 3、6 节）。
- 2026-12 [FactorLLM1.0](notes/cards/2026_FactorLLM1.0.md)（主要针对）：分开评价公式匹配、解释、单因子表现、全库回测和相对 10 个随机种子均值基线的增量（第 4.1、4.3 节）。
- 2026-12 [DIVO-Factors](notes/cards/2026_DIVO-Factors.md)（主要针对）：将因子与生成环境、动作顺序及审计重放签名绑定（第 3.4 节）。
- 2026-12 [AlphaCheck](notes/cards/2026_AlphaCheck.md)（主要针对）：比较重复运行及同一因子池的输入顺序扰动，分开估计两种波动（表 2、12）。
- 2026-11 [S2E-Search](notes/cards/2026_S2E-Search.md)（主要针对）：固定证据来源与验证规则，记录配置、失败类型及数据来源供重放（第 4.5 节）。
- 2026-11 [Report2Alpha-Bench](notes/cards/2026_Report2Alpha-Bench.md)（主要针对）：统一回放交易、风格中性化和评分流程，对同批候选设置多种选择对照（第 4.1–4.2 节）。
- 2026-11 [LLM Trading Evidence Audit](notes/cards/2026_LLMTradingEvidenceAudit.md)（主要针对）：用同一规则核对时间窗口、资产数量、成本、试验次数及多重比较校正等披露（第 2 节）。
- 2026-11 [AutoAlphaBench](notes/cards/2026_AutoAlphaBench.md)（主要针对）：固定各设置下的任务接口与评分规则，给定假设与自主选题使用不同分数，仅比较各自的组内排名（第 3.2–3.3 节）。
- 2026-11 [Auto-Alpha](notes/cards/2026_Auto-Alpha.md)（主要针对）：保留假设、实现和测试记录，候选保存后再追加独立语义审核意见（第 4.3、4.6 节）。
- 2026-11 [Anchor Audit](notes/cards/2026_AnchorAudit.md)（主要针对）：固定因子池后成对重算，再与重新挖掘比较，区分数据表示与搜索路径的影响（第 7 节）。
- 2026-10 [QBX](notes/cards/2026_QBX.md)（主要针对）：携带证据的 IR、内容身份与试验账本统一留痕，并把多种挖掘器的适配器接入同一评估器、去重漏斗和选择协议。
- 2026-10 [FactorBench](notes/cards/2026_FactorBench.md)（主要针对）：共享数据、目标、切分与执行契约，用适配器接入各方法的官方实现，逐次记录上游提交、配置、预算、耗时与交付因子。
- 2026-10 [EvoQuantLab](notes/cards/2026_EvoQuantLab.md)（顺带涉及）：协议版本、内容哈希与追加式记录固定研究条件和补丁生效边界（原文附录 A、F）。
- 2026-10 [Auditing LLM Alpha-Factor Mining](notes/cards/2026_AuditingLLMAlpha.md)（主要针对）：逐项核对汇总指标所对应的统计总体与计数阶段，按全量队列记账并保留不可评分记录，公开实现的修正以版本化方式全部重算。
- 2026-09 [GoAnt](notes/cards/2026_GoAnt.md)（顺带涉及）：统一质量下限，按四类因子与五档换手构成的公共网格评价（附录 A、B）。
- 2026-08 [AutoScientist-Quant](notes/cards/2026_AutoScientist-Quant.md)（顺带涉及）：在修正后的统一切分与交易成本设定下重跑对照方法（第 1.3、3.3 节）。
- 2026-08 [AgonAlpha](notes/cards/2026_AgonAlpha.md)（主要针对）：保存提示、搜索决策、平台记录和审稿意见，按提交追溯评价过程（第 5.1、5.5 节）。
- 2026-03 [Hubble](notes/cards/2026_Hubble.md)（主要针对）：按候选记录相关性、收益差、换手率、覆盖率、复杂度及生成信息（第 3 节）。
- 2026-03 [AlphaLogics](notes/cards/2026_AlphaLogics.md)（顺带涉及）：统一股票池、切分、量价输入、组合和成本，智能体对照另设相同调用与候选上限。
- 2026-02 [FactorMiner](notes/cards/2026_FactorMiner.md)（顺带涉及）：用统一程序计算预测与冗余指标，记录每个候选的准入或拒绝理由（第 3.2、3.4 节）。
- 2025-08 [AlphaEval](notes/cards/2025_AlphaEval.md)（主要针对）：在同一平台、同一数据切分下用统一的多维指标评测八个挖掘模型，并开源实现与评估工具。
- 2023-03 [Sequential Cauchy](notes/cards/2023_SequentialCauchy.md)（顺带涉及）：给定同一族原始 p 值与名义水平，可由排序和后缀求和重算拒绝集，无需模拟临界值或估计相关矩阵。
- 2022-09 [Publication Bias](notes/cards/2022_PublicationBias.md)（顺带涉及）：原领域将原文报告值与统一复现值对照，区分实现、策略定义及显著性的差异；迁移到因子挖掘时，需要先对齐标签、切分、股票池与组合构造，再判断结果是否复现（迁移分析，第 2.1、4.4 节）。

<a id="setups"></a>

## 3. 实验口径

各篇论文实验设置的摘要；口径差异的比较见[评估口径](topics/evaluation_protocol.md)。

按市场排列。市场简称用于检索，各研究的成分时点与筛选规则可能不同。标签期限与持有期分别列明。“—”表示暂无可列信息。

| 工作 | 市场 / 股票池与频率 | 样本外区间或评价范围 | 标签与持有规则 | 交易成本 |
| --- | --- | --- | --- | --- |
| <a id="setup-spectral-peer-factors-2026"></a>[Spectral Peer Factors](notes/cards/2026_SpectralPeerFactors.md) | 100 只美国上市股票 · 日频 | 2019–2025 完整年份，按公司五折留出 | 当日收益解释，未设未来收益预测标签 | 不适用（同期风险解释） |
| <a id="setup-llm-trading-evidence-audit-2026"></a>[LLM Trading Evidence Audit](notes/cards/2026_LLMTradingEvidenceAudit.md) | 91 篇论文，其中 75 篇包含交易测试 · 文献审计，无统一交易频率 | 69 篇披露测试窗口，中位数 12 个月 | 主交易实验的证据披露与控制措施 | 区分未扣费、固定费率和基于数据估计成本 |
| <a id="setup-auditing-llm-alpha-2026"></a>[Auditing LLM Alpha-Factor Mining](notes/cards/2026_AuditingLLMAlpha.md) | A 股 40 只股票（BaoStock 便利样本） · 日频 | 2024 至 2025 | 5 日收益（复权收盘价 5 日变化） | 被审计记录的费用口径未明确 |
| <a id="setup-alphaeval-2025"></a>[AlphaEval](notes/cards/2025_AlphaEval.md) | A 股（Qlib）、S&P500 · 日频 | A 股 2021-01-01 至 2024-12-31；S&P 500 2017-01-01 至 2020-12-31 | ΔT 日远期收益（未指定时 ΔT=1，即次日收益） | 图 2 的组合未说明是否扣费 |
| <a id="setup-goant-2026"></a>[GoAnt](notes/cards/2026_GoAnt.md) | A 股（价格—成交量面板与订单簿 L2 快照，标的数与股票池未披露） · 日频（PV）与订单簿 L2 快照（快照频率未披露） | 开发窗口与更晚的锁定窗口，仅给数据区间 2023 至 2026，起止日期未披露 | 未来收益作为 RankIC 的标签（收益期限未披露）；另有执行感知净收益 | 有分类别的成本模型但未披露费率公式，仅给准入门限平均有效价差 ≤25 bps |
| <a id="setup-look-ahead-bench-2026"></a>[Look-Ahead-Bench](notes/cards/2026_Look-Ahead-Bench.md) | AAPL、MSFT、GOOGL、NVDA、TSLA（五只美股大盘科技股） · 日频（月度调仓） | 第一期 2021-04-01 至 2021-09-30；第二期 2024-07-01 至 2024-12-31 | 五只股票的目标权重（组合收益），持有 1 个月 | 组合回测未说明是否扣费 |
| <a id="setup-agora-sjs-2026"></a>[Agora/SJS](notes/cards/2026_Agora-SJS.md) | CSI1000 · 日频 | 2020-01 至 2025-12（测试段）；2026-01 至 2026-05（密封 holdout） | 5 日开盘到开盘收益 | 单边 9 bps（双边 0.04% 佣金 + 0.05% 印花税） |
| <a id="setup-synergisticrl-2024"></a>[Synergistic RL](notes/cards/2024_SynergisticRL.md) | CSI300 · 日频 | 2020-01-01 至 2021-12-31 | 20 日收益，多头策略最少持有 20 日 | 多头回测未说明是否扣费 |
| <a id="setup-alpha-jungle-2025"></a>[Alpha-Jungle](notes/cards/2025_Alpha-Jungle.md) | CSI300、CSI1000 · 日频 | 2021-01-01 至 2024-11-30 | 10 日与 30 日收益 | 每笔 0.15% |
| <a id="setup-alpharlm-2026"></a>[AlphaRLM](notes/cards/2026_AlphaRLM.md) | CSI300、CSI1000、S&P500 · 日频 | 2021-01-01 至 2024-12-30 | 次日可交易收益，下游按截面秩归一化（第 4.1 节、附录 F） | 开仓 0.05%、平仓 0.15%，最低 5 元 |
| <a id="setup-alphagen-2023"></a>[AlphaGen](notes/cards/2023_AlphaGen.md) | CSI300、CSI500 · 日频 | 2020-01-01 至 2021-12-31 | 收盘价 C[t+20]/C[t]−1，回测每日选 50 只、最多交易 5 只 | 多头回测未说明是否扣费 |
| <a id="setup-riskminer-2024"></a>[RiskMiner](notes/cards/2024_RiskMiner.md) | CSI300、CSI500 · 日频 | 2021-01-01 至 2022-12-31 | 5 日与 10 日收盘价收益，多头策略按 5 日信号每周调仓 | 多头回测未说明是否扣费 |
| <a id="setup-alpha2-2024"></a>[Alpha2](notes/cards/2024_Alpha2.md) | CSI300、CSI500 · 日频 | 2021-01-01 至 2023-12-31 | 20 日收益 | CSI300 回测未说明是否扣费 |
| <a id="setup-alphaforge-2024"></a>[AlphaForge](notes/cards/2024_AlphaForge.md) | CSI300、CSI500 · 日频 | 2018 至 2022，逐年测试并年度重训 | Ref(VWAP,-21)/Ref(VWAP,-1)-1（约 20 日 VWAP 收益） | 每日最多换 5 只（论文未给费率） |
| <a id="setup-factorengine-2026"></a>[FactorEngine](notes/cards/2026_FactorEngine.md) | CSI300、CSI500 · 日频 | 2017-01-01 至 2024-12-31 | 1、3、5、10 日远期收益（多滞后评价） | 佣金双边 1.5×10⁻⁴、卖出印花税 5×10⁻⁴、滑点 8×10⁻⁴ |
| <a id="setup-alphapilot-2026"></a>[AlphaPilot](notes/cards/2026_AlphaPilot.md) | CSI300、CSI500 · 日频 | 2025-07-11 至 2026-03-02（逐日推理） | 次日收益（IC/RankIC 用次日收益；训练奖励用 21 日与 63 日未来窗口） | 10 bps |
| <a id="setup-martingale-cegar-2026"></a>[Martingale-CEGAR](notes/cards/2026_Martingale-CEGAR.md) | CSI300、CSI500 · 逐日更新，每 5 个交易日决定晋级 | 2018 年至 2026-12-03 结算，2016–2017 年预热 | 5 日收益，另有逐日准入时钟 | 佣金 2.5 bp、过户费 0.1 bp、单边滑点 5 bp，卖出印花税按调整前后 10 / 5 bp |
| <a id="setup-varianttree-2026"></a>[VariantTree](notes/cards/2026_VariantTree.md) | CSI300、CSI500 · 日频 | 2017-01 至 2024-12，逐年滚动 | t+1 开盘至 t+2 开盘收益 | 单边佣金 1.5 bp，卖出印花税 5 bp，滑点 8 bp |
| <a id="setup-alphaprobe-2026"></a>[AlphaPROBE](notes/cards/2026_AlphaPROBE.md) | CSI300、CSI500、CSI1000 · 日频 | 2022-07-01 至 2025-06-30 | 20 日远期收益，多头持有 20 日 | 往返 0.1% |
| <a id="setup-alphasage-2025"></a>[AlphaSAGE](notes/cards/2025_AlphaSAGE.md) | CSI300、CSI500、CSI1000、S&P500 · 日频 | 中国市场 2022-01-01 至 2024-12-31；美国市场 2018-01-01 至 2020-12-31 | 标签期限未明确，CSI300/500 多头与 S&P500 多空均持有 20 日，CSI1000 未单列 | 组合回测未明确费率 |
| <a id="setup-alphag-opd-2026"></a>[AlphaG-OPD](notes/cards/2026_AlphaG-OPD.md) | CSI300、CSI500、CSI1000、S&P500 · 日频 | 中国 2022 至 2024；S&P 500 2018 至 2020 | 20 个交易日远期收益 Ref(close,-20)/close-1 | 组合回测未说明是否扣费 |
| <a id="setup-x-alpha-2026"></a>[X-Alpha](notes/cards/2026_X-Alpha.md) | CSI300、CSI500、CSI1000、S&P500、HSI90 · 日频 | 2022-01-01 至 2025-12-31 | 10 日与 30 日开盘到开盘收益 | 买入 0.026%、卖出 0.076%（含 0.05% 印花税）、每单最低 5 元 |
| <a id="setup-alphadiverse-2026"></a>[AlphaDiverse](notes/cards/2026_AlphaDiverse.md) | CSI300、CSI500、CSI1000、沪深 A 股全市场 · 日频、分钟级 | 2026-01 至 2026-08（外层，只评估一次；内层 2022-05 至 2025-12） | t+1 开盘至 t+2 开盘的超额收益 | 回测收益不扣交易成本（毛收益） |
| <a id="setup-alpharesearch-2026"></a>[AlphaResearch](notes/cards/2026_AlphaResearch.md) | CSI300、CSI500、CSI800 · 日频 | 2023-01-01 至 2026-10-31 | t+1 至 t+2 的收盘价收益 | 买卖各 0.05%，最低佣金 5，考虑涨跌停 |
| <a id="setup-volsdefactor-2026"></a>[VolSDEFactor](notes/cards/2026_VolSDEFactor.md) | CSI300、CSI500、CSI800、CSI1000 · 日频 | 2022–2024 年，2010–2019 年拟合，2020 年搜索，2021 年选池 | 未来 H 个交易日对数收益的样本标准差，正文未明确 H 的取值 | 不适用，仅评价波动率预测 |
| <a id="setup-autoscientist-quant-2026"></a>[AutoScientist-Quant](notes/cards/2026_AutoScientist-Quant.md) | CSI300、CSI500、CSI800、CSI1000、S&P500、NASDAQ100 · 日频 | 2023-06 至 2026-05 | 未来收益，期限未明确。持有得分前 50 只，每日最多替换 5 只 | 日频策略已扣费，费率未明确。A 股报告超额收益，美股报告绝对收益（第 3.2 节） |
| <a id="setup-alpharjm-2026"></a>[AlphaRJM](notes/cards/2026_AlphaRJM.md) | CSI300、CSI500、CSI800（CSI1000 为附录补充） · 日频 | 2022-01-01 至 2024-12-31 | 20 日收益（h=20；另有 h=42 长周期） | 累计净值未扣费（附录 D.2） |
| <a id="setup-rd-agent-quant-2025"></a>[RD-Agent(Q)](notes/cards/2025_RD-Agent-Quant.md) | CSI300、CSI500、NASDAQ100 · 日频 | CSI300 2017-01-01 至 2020-08-01；CSI500 与 NASDAQ100 2024-01-01 至 2025-06-30 | 次日收益 | 买入 0.05%、卖出 0.15%、每笔最低 5 元 |
| <a id="setup-maple-2026"></a>[MAPLE](notes/cards/2026_MAPLE.md) | CSI300、CSI500、NI225、S&P500（SP500） · 日频 | 2021 至 2024 | 5 日收益 | CSI300、CSI500 买入约 0.006%、卖出约 0.056%；NI225 双边 0.002%；SP500 约 0（附录 C.1 情景） |
| <a id="setup-alphapadi-2026"></a>[AlphaPADI](notes/cards/2026_AlphaPADI.md) | CSI300、CSI500、S&P500 · 日频 | 2023-01-01 至 2025-12-31 | 20 日收益 | 买入 0.05%（c_buy=0.0005）、卖出 0.15%（c_sell=0.0015） |
| <a id="setup-tlrs-2025"></a>[TLRS](notes/cards/2025_TLRS.md) | CSI300、CSI500、S&P500（SPX）、DJI、NDX（v2 表 V；CSI1000 仅训练对照） · 日频 | 2021-01-01 至 2024-01-01 | 未来 5 日收益 | 回测未明确费率 |
| <a id="setup-treevo-2025"></a>[TreEvo](notes/cards/2025_TreEvo.md) | CSI300、CSI500、S&P500（SPX）、NDX · 日频 | 2021-01-01 至 2024-01-01 | 5 日收益 | 累计收益未说明是否扣费 |
| <a id="setup-alphaqcm-2025"></a>[AlphaQCM](notes/cards/2025_AlphaQCM.md) | CSI300、CSI500、沪深全市场（Market）；附录另测 S&P500 · 以单日截面和多日滚动窗口计算因子（第 3.1 节） | 2021-01-01 至 2022-12-31 | 20 日未来收益 | 不适用，仅评价样本外 IC |
| <a id="setup-cosmosalpha-2026"></a>[CosmosAlpha](notes/cards/2026_CosmosAlpha.md) | CSI300、CSI500（时点成分） · 日频 | 2021-01-01 至 2025-12-31 | 次一交易日收盘对收盘收益 | 主表扣费前；v2 表 32 另测 CSI300 单边 0、5、10、20 bp |
| <a id="setup-qfr-2024"></a>[QFR](notes/cards/2024_QFR.md) | CSI300、CSI500（测试），训练另含 CSI1000、S&P500（SPX）、DJI、NDX · 日频 | 2021-01-01 至 2024-01-01 | 5 日收益 | v3 假设零滑点，未明确佣金及税费 |
| <a id="setup-anchor-audit-2026"></a>[Anchor Audit](notes/cards/2026_AnchorAudit.md) | CSI300、CSI500，另用 S&P500 审计复权漂移 · 日频 | 四个开发折（2015–2016、2017–2018、2019–2020、2021），2022–2024 和 2025–2026 为回顾窗口 | 收盘到收盘的未来 20 日收益，截止日前剔除跨界标签 | 主审计比较 IC，附录 S20 多头回测买入 5 bp、卖出 15 bp，另测零费率和双倍费率 |
| <a id="setup-alphapareto-2026"></a>[AlphaPareto](notes/cards/2026_AlphaPareto.md) | CSI300、CSI800、全市场（附录另测 S&P500） · 日频 | 2024-07-01 至 2025-06-30 | 20 日收益 | 单边 15 bp、最低 5 元（全市场月度调仓回测） |
| <a id="setup-alphacfg-2026"></a>[AlphaCFG](notes/cards/2026_AlphaCFG.md) | CSI300、S&P500 · 日频 | 2021-01-01 至 2024-12-31（2020 年数据按设计剔除） | 20 日远期收益（Ref(close,-20)/close-1） | 限制每日替换数量，未明确费率 |
| <a id="setup-det-maso-2026"></a>[Det-MASO](notes/cards/2026_Det-MASO.md) | CSI300、S&P500 · 日频 | 2024-03-01 至 2026-03-01 | 20 个交易日远期收益 | 毛收益，未扣交易成本 |
| <a id="setup-lexicon-2026"></a>[LEXICON](notes/cards/2026_LEXICON.md) | CSI300、S&P500 · 日频 | 2022–2024 | 未来 5 日收益 | 主表毛收益，附录 E 另测单边 5 bp 及中国市场佣金加印花税 |
| <a id="setup-prism-vq-2026"></a>[PRISM-VQ](notes/cards/2026_PRISM-VQ.md) | CSI300、S&P500（当期成分） · 日频 | 2022 至 2024（训练 2009–2019，验证 2020–2021） | 5 日远期收益（t+1 开盘至 t+5 收盘） | 买入 5 bp、卖出 15 bp（附录另扫六档） |
| <a id="setup-hrft-2024"></a>[HRFT/IRFT](notes/cards/2024_HRFT.md) | CSI300（HS300）、S&P500 · 1 分钟 | S&P500 2023-10-31 至 2023-12-29；HS300 2023-08-31 至 2023-10-31 | 一日远期已实现波动率 RV | 净值曲线未明确费用口径 |
| <a id="setup-cogalpha-2025"></a>[CogAlpha](notes/cards/2025_CogAlpha.md) | CSI300（主）、CSI500、S&P500、HSI、HSCI · 日频 | CSI300、CSI500 2021-01-01 至 2024-12-01；S&P500 2016-01-01 至 2020-12-01；HSI、HSCI 2021-01-01 至 2025-12-01 | 10 日收益（另用 30 日收益） | 开仓 0.05%、平仓 0.15%，最低 5 元 |
| <a id="setup-alphaschema-2026"></a>[AlphaSchema](notes/cards/2026_AlphaSchema.md) | CSI300（主）、CSI500（附录） · 日频 | 2023-01-01 至 2025-12-31 | 5 日前向 close-to-close 收益 | 买入 0.05%、卖出 0.15%，单笔最低 5，次日开盘成交，开启涨跌停过滤 |
| <a id="setup-quantaalpha-2026"></a>[QuantaAlpha](notes/cards/2026_QuantaAlpha.md) | CSI300（另在 CSI500、S&P500 做零样本迁移） · 日频 | 2022-01-01 至 2025-12-26 | 收盘价 C[t+2]/C[t+1]−1，回测按次日开盘成交 | 买入 0.05%、卖出 0.15% |
| <a id="setup-autoalpha-2020"></a>[AutoAlpha](notes/cards/2020_AutoAlpha.md) | CSI300（挖掘）、CSI800（回测） · 日频 | 2017-09-01 至 2019-07-31 | 1 日与 5 日收益 | 0.3%（未区分买卖） |
| <a id="setup-alphaseek-2026"></a>[AlphaSeek](notes/cards/2026_AlphaSeek.md) | CSI300（零样本迁移 CSI500） · 日频 | 2022-01-01 至 2025-12-26 | 次一交易日收益 | 未明确交易费用 |
| <a id="setup-divo-factors-2026"></a>[DIVO-Factors](notes/cards/2026_DIVO-Factors.md) | CSI300，另有跨股票池诊断 · 日频 | 2022-01-01 至 2025-12-26 | 未来 5 期收益 | 未据交易成本评价净收益 |
| <a id="setup-alphacheck-2026"></a>[AlphaCheck](notes/cards/2026_AlphaCheck.md) | CSI300，另测 CSI500、S&P500（后者报告 RankIC） · 日频 | 2022-07 至 2025-06，后续窗口 2025-07 至 2026-10 | 未来 20 个交易日收益 | 多头回测买卖各 5 bp，信号日收盘成交 |
| <a id="setup-factorminer-2026"></a>[FactorMiner](notes/cards/2026_FactorMiner.md) | CSI500、CSI1000、CSI300、Binance 64 个加密资产 · 10 分钟 | 2024 年选定 40 个因子，2025 年冻结检验。另测中证 500 的 110 因子库至 2026-03 | 同频非重叠的下一步收益比（10 分钟） | 组合诊断未给出扣费结果 |
| <a id="setup-alphaagent-2025"></a>[AlphaAgent](notes/cards/2025_AlphaAgent.md) | CSI500、S&P500 · 日频 | 2021-01 至 2024-12 | 次日收益 | CSI500 买入万 5、卖出万 15；S&P 500 仅卖出万 5 |
| <a id="setup-alphalogics-2026"></a>[AlphaLogics](notes/cards/2026_AlphaLogics.md) | CSI500、S&P500 · 日频 | 2021-01 至 2024-12 | IC 按次期收益算截面 Spearman 相关，LightGBM 训练标签未单列 | CSI500 买 0.0005、卖 0.0015；S&P500 仅卖 0.0005 |
| <a id="setup-lineageevo-2026"></a>[LineageEvo](notes/cards/2026_LineageEvo.md) | CSI500、S&P500 · 日频 | 2022-05-01 至 2026-04-30 | Ref($close,-2)/Ref($close,-1)-1（次一交易日收益） | 买入 0.15%、卖出 0.25%，单笔最低 5 |
| <a id="setup-evoquantlab-2026"></a>[EvoQuantLab](notes/cards/2026_EvoQuantLab.md) | CSI500、S&P500、Crypto（数字资产） · 日频（权益）；小时频（Crypto） | CSI500 2026-05-06 至 2026-08-17；S&P500 2026-05-01 至 2026-08-14；Crypto 2026-04-01 至 2026-06-09 | 次日截面收益（Crypto 为下一小时截面收益） | 权益回测为扣费前毛收益；Crypto 单边 5 bps，不含永续资金费 |
| <a id="setup-alphamemo-2026"></a>[AlphaMemo](notes/cards/2026_AlphaMemo.md) | CSI500、S&P500（Qlib） · 日频 | 2022-01 至 2025-12-26（验证 2021） | 20 日远期收益 | 毛收益，未扣交易成本 |
| <a id="setup-coco-alpha-2026"></a>[CoCo-Alpha](notes/cards/2026_CoCo-Alpha.md) | CSI500（主表） · 每 5 个交易日调仓 | 2024-02-01 至 2025-12-31 | 后续总收益，期限未披露 | 训练奖励的 IR 已扣费，费率与主表组合扣费口径未明确 |
| <a id="setup-qbx-2026"></a>[QBX](notes/cards/2026_QBX.md) | CSI500（主）、CSI300；机制实验用 AAPL · 日频（面板）；1 小时（AAPL 机制实验） | 2022-07 起（扩展数据至 2026-05） | 实测为 20 日远期收益，提示词写次日收益 | 不适用，主评价为预测相关性 |
| <a id="setup-alphaledger-2026"></a>[AlphaLedger](notes/cards/2026_AlphaLedger.md) | CSI500（统一账户比较）；EviPool 动态池（A 股全市场）；另列 CSI300、CSI1000 指数池 · 日频 | 2025-01-02 至 2026-07-31 | 20 日远期收益 | 买入 5 bps、卖出 15 bps |
| <a id="setup-alphagat-2025"></a>[AlphaGAT](notes/cards/2025_AlphaGAT.md) | DJIA、HSI、CSI100、CRYPTO · 输入窗口 30 期，未说明每期时长 | 股票市场 2022-01 至 2023-06；CRYPTO 2023-09 至 2024-04 | 资产价格变动真值 y_t（论文未给收益公式与预测期限） | 交易费率 0.25% |
| <a id="setup-efs-2025"></a>[EFS](notes/cards/2025_EFS.md) | FF25、FF32、FF49、FF100（Fama-French 组合）；US50、HSI45、CSI300 · 月度（FF）；日频（US50、HSI45、CSI300） | FF 1971-07 至 2023-05；US50 2019-01 至 2025-12；HSI45 2022-01 至 2025-03；CSI300 2022-01 至 2025-05 | 下一期收益（FF 为下月、日频市场池为次日），按 RankIC 评价 | 10 bp 单次交易（附录另做 0/5/10/20 bp 敏感性） |
| <a id="setup-alphaevolve-2021"></a>[AlphaEvolve](notes/cards/2021_AlphaEvolve.md) | NASDAQ（筛选后 1026 只） · 日频 | 2013 至 2017 年按 988/116/116 天切分，测试为最后 116 个交易日（未给具体日期） | 单日收益 (P_t − P_{t−1})/P_{t−1}，示例信号使用截至 t−1 的特征，成交时点未说明 | 多空组合未说明是否扣费 |
| <a id="setup-text-to-alpha-2025"></a>[TextToAlpha](notes/cards/2025_TextToAlpha.md) | S&P100 · 季度披露 × 月度收益 | 2010-01 至 2024-12（全样本，无样本外切分） | 次月股票收益 | 多空组合未说明是否扣费 |
| <a id="setup-factorbench-2026"></a>[FactorBench](notes/cards/2026_FactorBench.md) | S&P100、恒生指数、CSI300、FTSE100、Nikkei225 · 日频 | 2024-01 至 2025-10 | 20 日收益 | 每交易 1 美元 10 个基点 |
| <a id="setup-gidf-2026"></a>[GIDF](notes/cards/2026_GIDF.md) | S&P500 历史成分股 · 日频 | 2015–2024 年，五个两年测试窗口 | 拟合当日收益，按残差反转交易，损益从当日收盘计至次日收盘 | 主表为费前，敏感性分析按交易额收取 1、2、5 基点 |
| <a id="setup-pooled-volatility-factors-2026"></a>[Pooled Volatility Factors](notes/cards/2026_PooledVolatilityFactors.md) | S&P500 历史成分股 · 月度估计并调仓，按日收益评价 | 1990-01 至 2025-02，滚动 10 年估计 | 下一月个股已实现波动率及协方差，评价组合年化标准差 | 报告换手率，未扣除交易成本 |
| <a id="setup-alpha-r1-2025"></a>[Alpha-R1](notes/cards/2025_Alpha-R1.md) | S&P500、CSI300（另有 Russell2000、CSI1000 泛化检验） · 日频 | 2025-01-01 至 2025-12-31 | 5 日持有期收益 | 双边 10 bps |
| <a id="setup-marketsenseai-2026"></a>[MarketSenseAI](notes/cards/2026_MarketSenseAI.md) | S&P500（467 只固定队列）、S&P100（94 只固定队列） · 日频数据、月度观察与调仓 | S&P500：2024-09 至 2026-03；S&P100：2023-05 至 2026-03 | 一个月买入持有收益 | 毛收益，未扣交易成本 |
| <a id="setup-hubble-2026"></a>[Hubble](notes/cards/2026_Hubble.md) | S&P500（501 只） · 日频 | 2025-06-01 至 2026-03-13（发现期 2022-01-01 至 2025-05-31） | 前向 h 期收益（论文未给出 h 的具体取值） | 多空价差未扣交易成本 |
| <a id="setup-llmstrategyfinding-2024"></a>[LLM Strategy Finding](notes/cards/2024_LLMStrategyFinding.md) | SSE50、CSI300、S&P500 · 日频 | SSE50 2023-01 至 2024-01；CSI300、S&P500 为 2021-01 至 2023-06 的三段滚动测试（2021H1、2022H1、2023H1） | 未来收益（IC 为 alpha 值与未来收益的相关；论文未说明持有期） | 未给费率；以每日最多换 5 只、日换手上限约 38% 控制成本 |
| <a id="setup-agonalpha-2026"></a>[AgonAlpha](notes/cards/2026_AgonAlpha.md) | U.S. TOP3000（WorldQuant BRAIN，delay one） · 日频 | 2019-01-01 至 2023-12-31（平台评测窗口，全部提交进入样本外跟踪） | 平台综合评价分对应的截面 alpha 收益（论文未给收益公式与持有期） | 平台评分未明确费用口径 |
| <a id="setup-alpha101-2016"></a>[Alpha101](notes/cards/2016_Alpha101.md) | WorldQuant 自有数据，股票池未公开（论文未披露具体市场与股票范围） · 日频 | 无样本外切分；统计区间 2010-01-04 至 2013-12-31，1006 个交易日 | 无显式预测标签；alpha 直接给出内部持仓，按日频 P&L 统计，平均持有期 0.6–6.4 日 | 不计交易成本与价格冲击（表 1 注明） |
| <a id="setup-tree-grpo-2025"></a>[Tree-GRPO](notes/cards/2025_Tree-GRPO.md) | 不适用（11 个单跳/多跳问答与网页智能体数据集） · 不适用 | 不适用 | 不适用（答案精确匹配 EM；网页智能体用 F1） | 不适用，推理与网页任务 |
| <a id="setup-deepmind-alphaevolve-2025"></a>[DeepMind AlphaEvolve](notes/cards/2025_DeepMind-AlphaEvolve.md) | 不适用（数学构造问题、矩阵乘法算法、Google 计算栈工程任务） · 不适用 | 不适用 | 不适用（目标为算法正确性与指标改进，如矩阵乘法的秩、内核加速比） | 不适用，算法发现 |
| <a id="setup-qbx-process-2026"></a>[QBX Process](notes/cards/2026_QBXProcess.md) | 中国 A 股 14 只，研究 8 只，另 2 只仅确认、4 只仅最终测试 · 订单簿聚合为 10 秒柱 | 2024-10 至 2024-12 | t+10 秒至 t+40 秒的中间价对数收益，以基点计 | 不适用，仅评估秩相关 |
| <a id="setup-quantagent-2024"></a>[QuantAgent](notes/cards/2024_QuantAgent.md) | 中国 A 股 500 只股票 · 日频 | 2023 年实验，未划分独立样本外区间 | 未来收益（论文未说明持有期） | 未说明是否扣费 |
| <a id="setup-warmstartgp-2024"></a>[Warm Start GP](notes/cards/2024_WarmStartGP.md) | 中国 A 股全市场 · 日频 | 2022-01 至 2024-10（因子层）；组合层 2023-01 至 2024-10 | 5 日 VWAP 收益，VWAP[t+6]/VWAP[t+1]−1 | 0.6‰ |
| <a id="setup-mc-jepa-2026"></a>[MC-JEPA](notes/cards/2026_MC-JEPA.md) | 中国 A 股，组合回测使用沪深 300 历史成分股 · 1 分钟价量 | 2023-01 至 2025-12 | 未来 120 分钟、1 日、5 日和 20 日收益，以及市场贝塔、波动率与成交量等，组合持有 20 个交易日 | 按净交易额买入 5 基点、卖出 15 基点 |
| <a id="setup-alpha-gpt-2023"></a>[Alpha-GPT](notes/cards/2023_Alpha-GPT.md) | 中国与美国股票的日内量价数据（未给出具体股票池） · 日内 | 未明确 IC 实验的时间切分 | 未来收益（论文未说明持有期） | 表 5 未说明是否扣费 |
| <a id="setup-autoalphabench-2026"></a>[AutoAlphaBench](notes/cards/2026_AutoAlphaBench.md) | 以中证 1000 为组合参照，未明确股票池 · 日频及日内数据 | 组合评价为 2023-01 至 2026-09 | 封存期评价任务质量，另用因子收益衡量多样性。持有期限未明确 | 组合评价未说明是否扣费 |
| <a id="setup-global-seasonality-2026"></a>[Global Seasonality](notes/cards/2026_GlobalSeasonality.md) | 全球 50 个期货市场 · 日频，次日收盘执行 | 1995-01 至 2026-06，逐年扩展训练窗 | 未来 1、5、21、42、63、84、105 或 126 日的波动率调整收益，扣除市场漂移 | 按合约计滑点与佣金（表 A1） |
| <a id="setup-market-specific-momentum-2026"></a>[Market-Specific Momentum](notes/cards/2026_Market-SpecificMomentum.md) | 全球 50 个期货市场 · 日频，次日收盘执行 | 1995-01 至 2026-06，逐年扩展训练窗，训练与测试间隔 22 个交易日 | 未来 1、5 或 21 日的波动率调整收益 | 按合约计滑点与佣金（表 A1） |
| <a id="setup-findo-2026"></a>[FinDO](notes/cards/2026_FinDO.md) | 公式搜索用 20 只 A 股，组合验证用当期沪深 300 成分股 · 日频信号，另以约月频选股 | 公式评价 2025-01-02 至 2026-08-17，组合信号 2023-01-03 至 2024-12-26，均为回顾性实验 | 公式标签使用每只股票未来 20 个交易观测 | 组合单边佣金 3 个基点、滑点 5 个基点，卖出另收印花税 5 个基点 |
| <a id="setup-quantevolver-2026"></a>[QuantEvolver](notes/cards/2026_QuantEvolver.md) | 单资产 5 分钟方向预测（Benchmark A）、数字资产小时频截面（Benchmark B）、CSI300 ETF 成分股（Benchmark Γ） · 5 分钟、小时频、日频 | 多评价窗口，未给出统一测试区间 | 未来 5 分钟涨跌方向（A）；未来一小时的截面收益排名（B）；未来收益（Γ） | 多空检验未说明费用与资金费率 |
| <a id="setup-quantcrew-2026"></a>[QuantCrew](notes/cards/2026_QuantCrew.md) | 因子定价用 32 个组合，组合策略含纽约证券交易所 36 只股票样本 · 因子定价为月频 | 按复现对象分别确定，因子定价覆盖 606 个月 | 因子定价检验月度定价误差，各任务无统一预测标签 | 纽约证券交易所原始样本的策略对照不计交易成本 |
| <a id="setup-s2e-search-2026"></a>[S2E-Search](notes/cards/2026_S2E-Search.md) | 固定股票池，未明确市场 · 季度财报，日频评价 | 2022 年用于选择，2023 年用于时点对照，2024-01-02 至 2026-05-15 仅作探索 | 信号滞后 1 日，预测未来 5 日收益 | 多空收益未给出扣费口径 |
| <a id="setup-alpha-gpt2-2024"></a>[Alpha-GPT 2.0](notes/cards/2024_Alpha-GPT2.md) | 未报告实证样本 · 未报告数据频率 | 未报告实证结果 | 建模示例预测周收益，未给实证标签定义 | 不适用，未报告回测 |
| <a id="setup-kernel-conditional-factors-2026"></a>[Kernel Conditional Factors](notes/cards/2026_KernelConditionalFactors.md) | 模拟资产面板 · 不适用 | 模拟实验，无历史样本外窗口 | 含噪观测对应的无噪声收益 | 不适用 |
| <a id="setup-stockaskill-2026"></a>[StockASkill](notes/cards/2026_StockASkill.md) | 沪深 300 与中证 500 历史成分股，速度测试覆盖 5,421 只 A 股 · 日频，每 21 个交易日调仓 | 2018-01 至 2024-10 | 组合收益与回撤，RankIC 对应的收益期限未明确 | 往返 15 bp，含印花税 5 bp、佣金 2.5 bp、滑点 7.5 bp |
| <a id="setup-factorllm10-2026"></a>[FactorLLM1.0](notes/cards/2026_FactorLLM1.0.md) | 沪深 300（Qlib 公开数据） · 未说明回测频率 | 仅明确 LightGBM 训练期为 2016–2020 年，未明确回测区间 | 全库、相对 Alpha158 的单因子增量及独立因子评测均未明确收益期限 | 全库回测未说明是否扣费 |
| <a id="setup-report2alpha-bench-2026"></a>[Report2Alpha-Bench](notes/cards/2026_Report2Alpha-Bench.md) | 沪深 A 股可交易股票 · 日频、分钟等输入，日频评分 | 2024-01-02 至 2025-12-31，共 485 个交易日 | 风格调整后高分五组相对全部十组的日收益 | 主评分不计交易成本，附录 E.2 另测单边 10 个基点 |
| <a id="setup-auto-alpha-2026"></a>[Auto-Alpha](notes/cards/2026_Auto-Alpha.md) | 沪深 A 股，剔除 ST 及上市不足 60 日的股票 · 日频及日内数据，组合按周调仓 | 固定因子库历史回测 2020-01-02 至 2026-11-03，非独立样本外测试 | 信号日后第 1 日至第 2 日的成交量加权均价收益 | 买入 1、卖出 6 个基点，每只股票每个方向最低 5 元，另加单边 10 个基点滑点 |
| <a id="setup-ftoken-2026"></a>[FToken](notes/cards/2026_FToken.md) | 纳斯达克 1,026 只、纽约证交所 1,737 只、S&P500 中 474 只，固定股票池 · 日频 | 纳斯达克、纽约证交所为 2013–2017 年末段 237 个交易日，标普 500 为 2016–2022 年末段 352 个交易日 | 原始五特征任务为 1 日收益，Alpha158 任务为滞后 1 日的下一日收盘至收盘收益，按截面标准化 | 原始任务未扣费，Alpha158 主实验买卖各 5 基点 |
| <a id="setup-historical-visual-retrieval-2026"></a>[Historical Visual Retrieval](notes/cards/2026_HistoricalVisualRetrieval.md) | 纽约证交所、美国证券交易所、纳斯达克普通股 · 日频价量图，按周调仓 | 2001–2025 年 | 未来 5 个交易日收益，微调使用截面排名 | 市值高于纽约证交所第 80 百分位的股票单边 10 基点，其余单边 20 基点，多空两端含建仓 |
| <a id="setup-swell-2026"></a>[SWELL](notes/cards/2026_SWELL.md) | 美国S&P500 年报样本，484 个股票代码 · 年报段落，按月检验公司特征 | 按公司分组交叉验证，2020–2025 年回顾性检验，无独立样本外收益测试 | 段落是否满足评分条件，公司级得分与次月收益另作相关检验 | 不适用，评价分类与收益相关性 |
| <a id="setup-economic-embeddings-2026"></a>[Economic Embeddings](notes/cards/2026_EconomicEmbeddings.md) | 美国个股新闻与公司盈利公告 · 新闻按日，公告按事件 | 新闻 2004 年至 2026 年 3 月，盈利公告 2012 年 4 月至 2025 年 12 月 | 新闻预测下一开盘至再下一开盘收益，盈利公告预测公告日及次日累计异常收益 | 新闻等权指数衰减组合每 100% 换手收 10 或 20 基点，以纽约证交所市值第 20 百分位区分大、小股票 |
| <a id="setup-kapm-2026"></a>[KAPM](notes/cards/2026_KAPM.md) | 美国普通股，剔除市值低于纽约证交所第 20 百分位的股票 · 月频 | 1987–2023 年，逐年扩窗重估 | 下月个股收益 | 分组多空组合未明确费用口径 |
| <a id="setup-quantmodelbench-2026"></a>[QuantModelBench](notes/cards/2026_QuantModelBench.md) | 美国股票及 JKP 美国因子组合 · 月频，按月调仓 | 因子择时 7 个、选股 5 个锚点，各滚动测试后续 12 个月 | 因子组合或个股的下月超额收益 | 交易成本 10 个基点 |
| <a id="setup-boolean-factor-portfolios-2026"></a>[Boolean Factor Portfolios](notes/cards/2026_BooleanFactorPortfolios.md) | 美国非金融普通股（NYSE、AMEX、NASDAQ） · 月频 | 1973–2004 年估计权重，2005–2024 年样本外评价，单组合成本分析覆盖 1995–2024 年 | 下一月股票收益 | 按个股当月报价相对半价差中位数对每笔买卖计费 |
| <a id="setup-agentic-factor-investing-2026"></a>[AgenticFactorInvesting](notes/cards/2026_AgenticFactorInvesting.md) | 美股 CRSP（NYSE/AMEX/NASDAQ 普通股） · 日频 | 2021-01 至 2024-12（测试期冻结因子库） | 次日收益 | 单边 3 bps |
| <a id="setup-cavb-2025"></a>[CAVB](notes/cards/2025_CAVB.md) | 美股 NYSE、AMEX、NASDAQ；流动性筛选后的逐期股票数未披露 · 月频 | 2010 至 2022 年（由 1980 年起、20 年训练 + 10 年验证 + 1 年测试、13 次年度滚动推出） | 次月收益；模型以超额收益定义因子结构，正文未细化无风险收益处理 | 月度调仓 30 bps；未明确单边 / 双边与换手计费基数 |
| <a id="setup-sequential-cauchy-2023"></a>[Sequential Cauchy](notes/cards/2023_SequentialCauchy.md) | 美股三组各 100 个组合，另有 IXIC 与 SPY 高频样本（按 v2 第 4.2 节标记） · 月频；另 1 分钟 | 1963-07 至 2022-11 按 240 个月滚动，另有 1996–2020 年高频日内检验 | 组合定价截距与高频漂变爆发检验，无统一远期收益标签 | 不适用，多重检验 |
| <a id="setup-publication-bias-2022"></a>[Publication Bias](notes/cards/2022_PublicationBias.md) | 美股（207 个截面预测因子） · 月频 | 无统一样本外；另报告样本结束后 1–3 年与 10 年 | 按各原论文构造的多空组合原始收益及其均值的 t 统计量 | 不适用，发表选择与效应估计 |
| <a id="setup-gigpo-2025"></a>[GiGPO](notes/cards/2025_GiGPO.md) | 非金融：ALFWorld、WebShop、搜索增强问答（NQ、TriviaQA、PopQA、HotpotQA 等） · 不适用 | 交互任务报告 3 个种子均值。问答用 NQ 和 HotpotQA 训练，覆盖 7 个数据集（表 1–2） | 任务完成与否（ALFWorld、WebShop 成功率）与问答正确率 | 不适用，智能体与问答任务 |
| <a id="setup-dsr-2019"></a>[DSR](notes/cards/2019_DSR.md) | 非金融：Nguyen 符号回归基准（12 个表达式） · 不适用 | 各任务用测试集评价训练选出的表达式，另以符号等价判定是否恢复真式 | 拟合输入 X 到标量 y 的映射（符号回归，无金融标签） | 不适用，符号回归 |
| <a id="setup-trajectory-balance-2022"></a>[Trajectory Balance](notes/cards/2022_TrajectoryBalance.md) | 非金融：超网格、分子和序列生成 · 不适用 | 网格分布误差、留出样本上的拟合以及高奖励样本的多样性 | 目标采样概率与终点奖励成正比 | 不适用，分布学习 |
| <a id="setup-gflownet-2021"></a>[GFlowNet](notes/cards/2021_GFlowNet.md) | 非金融：超网格合成任务、分子生成 · 不适用 | 超网格上比较经验分布误差，生成任务比较高奖励样本的多样性 | 超网格任务为给定奖励函数的成比例采样；分子任务为预训练代理模型预测的结合能 | 不适用，超网格与分子生成 |

<a id="by-route"></a>

## 4. 按路线

各路线内按首次公开时间从新到旧排列；同一篇工作可以属于多条路线。

### 公式 / 符号 / 代码因子挖掘（`formulaic`，31 篇）

以公式、符号表达式、DSL、AST、文法或可执行程序表示的因子生成与搜索，包括遗传规划、AutoML、RL / MCTS / GFlowNet 与代码演化。

[VolSDEFactor](notes/cards/2026_VolSDEFactor.md)（2026-12） · [VariantTree](notes/cards/2026_VariantTree.md)（2026-12） · [FinDO](notes/cards/2026_FinDO.md)（2026-12） · [S2E-Search](notes/cards/2026_S2E-Search.md)（2026-11） · [CosmosAlpha](notes/cards/2026_CosmosAlpha.md)（2026-11） · [Boolean Factor Portfolios](notes/cards/2026_BooleanFactorPortfolios.md)（2026-11） · [Anchor Audit](notes/cards/2026_AnchorAudit.md)（2026-11） · [QBX](notes/cards/2026_QBX.md)（2026-10） · [EvoQuantLab](notes/cards/2026_EvoQuantLab.md)（2026-10） · [AlphaRLM](notes/cards/2026_AlphaRLM.md)（2026-10） · [AlphaPADI](notes/cards/2026_AlphaPADI.md)（2026-10） · [GoAnt](notes/cards/2026_GoAnt.md)（2026-09） · [AlphaRJM](notes/cards/2026_AlphaRJM.md)（2026-09） · [AlphaPareto](notes/cards/2026_AlphaPareto.md)（2026-09） · [AlphaG-OPD](notes/cards/2026_AlphaG-OPD.md)（2026-08） · [AlphaSeek](notes/cards/2026_AlphaSeek.md)（2026-07） · [AlphaPROBE](notes/cards/2026_AlphaPROBE.md)（2026-02） · [AlphaCFG](notes/cards/2026_AlphaCFG.md)（2026-01） · [AlphaSAGE](notes/cards/2025_AlphaSAGE.md)（2025-09） · [TLRS](notes/cards/2025_TLRS.md)（2025-07） · [AlphaQCM](notes/cards/2025_AlphaQCM.md)（2025-05） · [Warm Start GP](notes/cards/2024_WarmStartGP.md)（2024-12） · [QFR](notes/cards/2024_QFR.md)（2024-09） · [AlphaForge](notes/cards/2024_AlphaForge.md)（2024-06） · [Alpha2](notes/cards/2024_Alpha2.md)（2024-06） · [RiskMiner](notes/cards/2024_RiskMiner.md)（2024-02） · [Synergistic RL](notes/cards/2024_SynergisticRL.md)（2024-01） · [AlphaGen](notes/cards/2023_AlphaGen.md)（2023-05） · [AlphaEvolve](notes/cards/2021_AlphaEvolve.md)（2021-03） · [AutoAlpha](notes/cards/2020_AutoAlpha.md)（2020-02） · [Alpha101](notes/cards/2016_Alpha101.md)（2016-01）

### LLM 驱动的因子生成（`llm-formula`，38 篇）

语言模型直接提出、实现或改写因子表达式与打分程序，包括让模型提交可执行因子的评测。只提供假设、组织调度、编码状态或筛选既有信号时不计入。

[VariantTree](notes/cards/2026_VariantTree.md)（2026-12） · [FactorLLM1.0](notes/cards/2026_FactorLLM1.0.md)（2026-12） · [CoCo-Alpha](notes/cards/2026_CoCo-Alpha.md)（2026-12） · [AlphaResearch](notes/cards/2026_AlphaResearch.md)（2026-12） · [Report2Alpha-Bench](notes/cards/2026_Report2Alpha-Bench.md)（2026-11） · [CosmosAlpha](notes/cards/2026_CosmosAlpha.md)（2026-11） · [AutoAlphaBench](notes/cards/2026_AutoAlphaBench.md)（2026-11） · [Auto-Alpha](notes/cards/2026_Auto-Alpha.md)（2026-11） · [LineageEvo](notes/cards/2026_LineageEvo.md)（2026-10） · [AlphaRLM](notes/cards/2026_AlphaRLM.md)（2026-10） · [AlphaPilot](notes/cards/2026_AlphaPilot.md)（2026-10） · [AlphaLedger](notes/cards/2026_AlphaLedger.md)（2026-10） · [AlphaDiverse](notes/cards/2026_AlphaDiverse.md)（2026-09） · [AutoScientist-Quant](notes/cards/2026_AutoScientist-Quant.md)（2026-08） · [AgonAlpha](notes/cards/2026_AgonAlpha.md)（2026-08） · [X-Alpha](notes/cards/2026_X-Alpha.md)（2026-07） · [AlphaSeek](notes/cards/2026_AlphaSeek.md)（2026-07） · [AlphaSchema](notes/cards/2026_AlphaSchema.md)（2026-07） · [Agora/SJS](notes/cards/2026_Agora-SJS.md)（2026-06） · [QuantEvolver](notes/cards/2026_QuantEvolver.md)（2026-05） · [AlphaMemo](notes/cards/2026_AlphaMemo.md)（2026-05） · [Hubble](notes/cards/2026_Hubble.md)（2026-03） · [FactorEngine](notes/cards/2026_FactorEngine.md)（2026-03） · [AlphaLogics](notes/cards/2026_AlphaLogics.md)（2026-03） · [AgenticFactorInvesting](notes/cards/2026_AgenticFactorInvesting.md)（2026-03） · [QuantaAlpha](notes/cards/2026_QuantaAlpha.md)（2026-02） · [FactorMiner](notes/cards/2026_FactorMiner.md)（2026-02） · [AlphaPROBE](notes/cards/2026_AlphaPROBE.md)（2026-02） · [CogAlpha](notes/cards/2025_CogAlpha.md)（2025-11） · [TreEvo](notes/cards/2025_TreEvo.md)（2025-08） · [EFS](notes/cards/2025_EFS.md)（2025-07） · [RD-Agent(Q)](notes/cards/2025_RD-Agent-Quant.md)（2025-05） · [Alpha-Jungle](notes/cards/2025_Alpha-Jungle.md)（2025-05） · [AlphaAgent](notes/cards/2025_AlphaAgent.md)（2025-02） · [LLM Strategy Finding](notes/cards/2024_LLMStrategyFinding.md)（2024-09） · [QuantAgent](notes/cards/2024_QuantAgent.md)（2024-02） · [Alpha-GPT 2.0](notes/cards/2024_Alpha-GPT2.md)（2024-02） · [Alpha-GPT](notes/cards/2023_Alpha-GPT.md)（2023-07）

### LLM / Agent 研究流程（`llm-agent`，23 篇）

重点在流程编排：研究轨迹、经验记忆、预算调度、多智能体分工与自改进闭环，而不是某种特定的表达式表示。

[QuantCrew](notes/cards/2026_QuantCrew.md)（2026-12） · [FinDO](notes/cards/2026_FinDO.md)（2026-12） · [CoCo-Alpha](notes/cards/2026_CoCo-Alpha.md)（2026-12） · [AlphaResearch](notes/cards/2026_AlphaResearch.md)（2026-12） · [S2E-Search](notes/cards/2026_S2E-Search.md)（2026-11） · [Report2Alpha-Bench](notes/cards/2026_Report2Alpha-Bench.md)（2026-11） · [AutoAlphaBench](notes/cards/2026_AutoAlphaBench.md)（2026-11） · [Auto-Alpha](notes/cards/2026_Auto-Alpha.md)（2026-11） · [EvoQuantLab](notes/cards/2026_EvoQuantLab.md)（2026-10） · [AlphaPilot](notes/cards/2026_AlphaPilot.md)（2026-10） · [AlphaLedger](notes/cards/2026_AlphaLedger.md)（2026-10） · [GoAnt](notes/cards/2026_GoAnt.md)（2026-09） · [AutoScientist-Quant](notes/cards/2026_AutoScientist-Quant.md)（2026-08） · [AgonAlpha](notes/cards/2026_AgonAlpha.md)（2026-08） · [X-Alpha](notes/cards/2026_X-Alpha.md)（2026-07） · [Agora/SJS](notes/cards/2026_Agora-SJS.md)（2026-06） · [QuantEvolver](notes/cards/2026_QuantEvolver.md)（2026-05） · [FactorEngine](notes/cards/2026_FactorEngine.md)（2026-03） · [AgenticFactorInvesting](notes/cards/2026_AgenticFactorInvesting.md)（2026-03） · [Alpha-R1](notes/cards/2025_Alpha-R1.md)（2025-12） · [EFS](notes/cards/2025_EFS.md)（2025-07） · [RD-Agent(Q)](notes/cards/2025_RD-Agent-Quant.md)（2025-05） · [Alpha-GPT 2.0](notes/cards/2024_Alpha-GPT2.md)（2024-02）

### 神经 / 隐式因子（`neural`，11 篇）

深度网络直接输出 alpha 信号或学习因子表示，包括离散隐因子、动态载荷等保留部分可解释结构的做法。

[LEXICON](notes/cards/2026_LEXICON.md)（2026-12） · [MC-JEPA](notes/cards/2026_MC-JEPA.md)（2026-11） · [KAPM](notes/cards/2026_KAPM.md)（2026-11） · [Historical Visual Retrieval](notes/cards/2026_HistoricalVisualRetrieval.md)（2026-11） · [GIDF](notes/cards/2026_GIDF.md)（2026-11） · [FToken](notes/cards/2026_FToken.md)（2026-11） · [Det-MASO](notes/cards/2026_Det-MASO.md)（2026-10） · [MAPLE](notes/cards/2026_MAPLE.md)（2026-07） · [PRISM-VQ](notes/cards/2026_PRISM-VQ.md)（2026-05） · [CAVB](notes/cards/2025_CAVB.md)（2025） · [AlphaGAT](notes/cards/2025_AlphaGAT.md)（2025）

### 统计因子表示（`statistical`，5 篇）

用核回归、谱分解或分组动态模型等统计方法构造因子、估计载荷或提取因子模拟组合。只用统计量评价候选、对既有因子加权或用神经网络学习载荷的工作不因此归入本路线。

[Spectral Peer Factors](notes/cards/2026_SpectralPeerFactors.md)（2026-12） · [Kernel Conditional Factors](notes/cards/2026_KernelConditionalFactors.md)（2026-12） · [Pooled Volatility Factors](notes/cards/2026_PooledVolatilityFactors.md)（2026-11） · [Market-Specific Momentum](notes/cards/2026_Market-SpecificMomentum.md)（2026-11） · [Global Seasonality](notes/cards/2026_GlobalSeasonality.md)（2026-11）

### 因子池与组合（下游模块）（`pool-combination`，45 篇）

研究候选准入、去冗余、筛选启停、配权或组合构建的机制，包括把组池与拟合嵌入搜索的工作和以池为单位的评测。仅用已有组合器回测候选时不计入。

[VolSDEFactor](notes/cards/2026_VolSDEFactor.md)（2026-12） · [VariantTree](notes/cards/2026_VariantTree.md)（2026-12） · [QuantModelBench](notes/cards/2026_QuantModelBench.md)（2026-12） · [Martingale-CEGAR](notes/cards/2026_Martingale-CEGAR.md)（2026-12） · [FinDO](notes/cards/2026_FinDO.md)（2026-12） · [FactorLLM1.0](notes/cards/2026_FactorLLM1.0.md)（2026-12） · [DIVO-Factors](notes/cards/2026_DIVO-Factors.md)（2026-12） · [StockASkill](notes/cards/2026_StockASkill.md)（2026-11） · [Report2Alpha-Bench](notes/cards/2026_Report2Alpha-Bench.md)（2026-11） · [Pooled Volatility Factors](notes/cards/2026_PooledVolatilityFactors.md)（2026-11） · [Global Seasonality](notes/cards/2026_GlobalSeasonality.md)（2026-11） · [FToken](notes/cards/2026_FToken.md)（2026-11） · [Boolean Factor Portfolios](notes/cards/2026_BooleanFactorPortfolios.md)（2026-11） · [AutoAlphaBench](notes/cards/2026_AutoAlphaBench.md)（2026-11） · [Auto-Alpha](notes/cards/2026_Auto-Alpha.md)（2026-11） · [FactorBench](notes/cards/2026_FactorBench.md)（2026-10） · [EvoQuantLab](notes/cards/2026_EvoQuantLab.md)（2026-10） · [AlphaPilot](notes/cards/2026_AlphaPilot.md)（2026-10） · [AlphaPADI](notes/cards/2026_AlphaPADI.md)（2026-10） · [AlphaLedger](notes/cards/2026_AlphaLedger.md)（2026-10） · [GoAnt](notes/cards/2026_GoAnt.md)（2026-09） · [AlphaRJM](notes/cards/2026_AlphaRJM.md)（2026-09） · [AlphaPareto](notes/cards/2026_AlphaPareto.md)（2026-09） · [AlphaDiverse](notes/cards/2026_AlphaDiverse.md)（2026-09） · [AutoScientist-Quant](notes/cards/2026_AutoScientist-Quant.md)（2026-08） · [X-Alpha](notes/cards/2026_X-Alpha.md)（2026-07） · [AlphaSeek](notes/cards/2026_AlphaSeek.md)（2026-07） · [AlphaSchema](notes/cards/2026_AlphaSchema.md)（2026-07） · [QuantEvolver](notes/cards/2026_QuantEvolver.md)（2026-05） · [AlphaMemo](notes/cards/2026_AlphaMemo.md)（2026-05） · [AgenticFactorInvesting](notes/cards/2026_AgenticFactorInvesting.md)（2026-03） · [QuantaAlpha](notes/cards/2026_QuantaAlpha.md)（2026-02） · [FactorMiner](notes/cards/2026_FactorMiner.md)（2026-02） · [AlphaPROBE](notes/cards/2026_AlphaPROBE.md)（2026-02） · [Alpha-R1](notes/cards/2025_Alpha-R1.md)（2025-12） · [CogAlpha](notes/cards/2025_CogAlpha.md)（2025-11） · [AlphaSAGE](notes/cards/2025_AlphaSAGE.md)（2025-09） · [AlphaEval](notes/cards/2025_AlphaEval.md)（2025-08） · [EFS](notes/cards/2025_EFS.md)（2025-07） · [AlphaQCM](notes/cards/2025_AlphaQCM.md)（2025-05） · [AlphaGAT](notes/cards/2025_AlphaGAT.md)（2025） · [LLM Strategy Finding](notes/cards/2024_LLMStrategyFinding.md)（2024-09） · [AlphaForge](notes/cards/2024_AlphaForge.md)（2024-06） · [RiskMiner](notes/cards/2024_RiskMiner.md)（2024-02） · [AlphaGen](notes/cards/2023_AlphaGen.md)（2023-05）

### 基准与统一评测（`benchmark`，11 篇）

给出统一数据、切分、指标或执行契约，用来横向比较多个挖掘方法。

[QuantModelBench](notes/cards/2026_QuantModelBench.md)（2026-12） · [QuantCrew](notes/cards/2026_QuantCrew.md)（2026-12） · [QBX Process](notes/cards/2026_QBXProcess.md)（2026-12） · [FactorLLM1.0](notes/cards/2026_FactorLLM1.0.md)（2026-12） · [AlphaCheck](notes/cards/2026_AlphaCheck.md)（2026-12） · [Report2Alpha-Bench](notes/cards/2026_Report2Alpha-Bench.md)（2026-11） · [AutoAlphaBench](notes/cards/2026_AutoAlphaBench.md)（2026-11） · [FactorBench](notes/cards/2026_FactorBench.md)（2026-10） · [MarketSenseAI](notes/cards/2026_MarketSenseAI.md)（2026-04） · [Look-Ahead-Bench](notes/cards/2026_Look-Ahead-Bench.md)（2026-01） · [AlphaEval](notes/cards/2025_AlphaEval.md)（2025-08）

### 审计、复现与泄漏检查（`auditing`，12 篇）

审视证据链本身：结果留存方式、指标口径、前视检查、试验计数与显著性校正，而不是给方法排名。

[QuantCrew](notes/cards/2026_QuantCrew.md)（2026-12） · [QBX Process](notes/cards/2026_QBXProcess.md)（2026-12） · [Martingale-CEGAR](notes/cards/2026_Martingale-CEGAR.md)（2026-12） · [FinDO](notes/cards/2026_FinDO.md)（2026-12） · [DIVO-Factors](notes/cards/2026_DIVO-Factors.md)（2026-12） · [AlphaCheck](notes/cards/2026_AlphaCheck.md)（2026-12） · [S2E-Search](notes/cards/2026_S2E-Search.md)（2026-11） · [LLM Trading Evidence Audit](notes/cards/2026_LLMTradingEvidenceAudit.md)（2026-11） · [Anchor Audit](notes/cards/2026_AnchorAudit.md)（2026-11） · [QBX](notes/cards/2026_QBX.md)（2026-10） · [Auditing LLM Alpha-Factor Mining](notes/cards/2026_AuditingLLMAlpha.md)（2026-10） · [AgonAlpha](notes/cards/2026_AgonAlpha.md)（2026-08）

### 数据与表达空间（`data-space`，9 篇）

扩展因子的输入数据（高频、订单簿、文本、另类数据）或表达空间本身。

[Spectral Peer Factors](notes/cards/2026_SpectralPeerFactors.md)（2026-12） · [SWELL](notes/cards/2026_SWELL.md)（2026-12） · [QBX Process](notes/cards/2026_QBXProcess.md)（2026-12） · [Economic Embeddings](notes/cards/2026_EconomicEmbeddings.md)（2026-12） · [MC-JEPA](notes/cards/2026_MC-JEPA.md)（2026-11） · [Historical Visual Retrieval](notes/cards/2026_HistoricalVisualRetrieval.md)（2026-11） · [GoAnt](notes/cards/2026_GoAnt.md)（2026-09） · [TextToAlpha](notes/cards/2025_TextToAlpha.md)（2025-10） · [HRFT/IRFT](notes/cards/2024_HRFT.md)（2024-08）

### 可迁移的相邻方法（`adjacent`，10 篇）

不是因子挖掘本身，但机制可以迁移的方法，例如符号回归、生成流网络、智能体信用分配与多重检验。

[MarketSenseAI](notes/cards/2026_MarketSenseAI.md)（2026-04） · [Look-Ahead-Bench](notes/cards/2026_Look-Ahead-Bench.md)（2026-01） · [Tree-GRPO](notes/cards/2025_Tree-GRPO.md)（2025-09） · [DeepMind AlphaEvolve](notes/cards/2025_DeepMind-AlphaEvolve.md)（2025-06） · [GiGPO](notes/cards/2025_GiGPO.md)（2025-05） · [Sequential Cauchy](notes/cards/2023_SequentialCauchy.md)（2023-03） · [Publication Bias](notes/cards/2022_PublicationBias.md)（2022-09） · [Trajectory Balance](notes/cards/2022_TrajectoryBalance.md)（2022-01） · [GFlowNet](notes/cards/2021_GFlowNet.md)（2021-06） · [DSR](notes/cards/2019_DSR.md)（2019-12）
