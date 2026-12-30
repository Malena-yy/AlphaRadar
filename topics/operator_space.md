# 公式因子的算子空间对照

将一个因子从一种搜索框架迁移到另一种时，先核对算子返回什么，再核对它可以读取哪些字段和时点。例如，输入 3 和 2 时，AlphaGen 的 `Greater` 返回 3，AlphaSAGE 的同名算子返回 1。两种实现都能通过二元表达式的语法检查，但前者保留数值，后者只保留比较结果。

本文按论文中列出的字段、算子、窗口和组合规则比较。表中摘录有区分度的定义，完整列表见每行所引版本。仅有示例、语言约束或程序接口的工作单独讨论。生成阶段可以表达哪些公式与评价阶段允许调用哪些函数，需分别查证。

## 1. 算子数、词元数与可选窗口

| 工作与原文定位 | 论文中的计数单位 | 对搜索空间的含义 |
| --- | --- | --- |
| [AlphaGen v1，表 1、4](https://arxiv.org/pdf/2306.12964v1) | 表 1 举例，表 4 列出实验算子及定义 | `Abs/Log`、四则、取大取小、滞后、滚动统计、差分、加权均值与协方差、相关系数构成基础集合。滚动算子额外接收时间跨度 |
| [QFR v3，表 III](https://arxiv.org/pdf/2409.05144v3) | 列出实验使用的全部算子词元 | 一元、二元、单序列与双序列操作与 AlphaGen 接近。表中写作 `Larger/Smaller`、`Medium`，按该表可核对名称与参数个数，不能由名称推出完整数值处理 |
| [TLRS v2，第 II-B 节、表 I](https://arxiv.org/pdf/2507.20263v2) | 编号 0–21 是算子，22–27 是价量字段，28–32 是时间跨度，33–46 是常量，47 是结束符 | 表中 22 个算子词元包括 `Abs/Log`、算术、`Larger/Smaller`、`Ref`、滚动统计及 `Cov/Corr`。跨度可取 10、20、30、40、50 日。第 V 节说明专家公式也使用该表词元 |
| [AlphaPADI v2，第 4.1 节、附录 A.1 表 4](https://arxiv.org/pdf/2610.04959v2) | 61 个语义词元中有 6 个字段、14 个常量、5 个窗口和 36 个算子，另有 4 个控制词元 | 窗口可取 1、5、10、20、40 日。时序运算要消耗窗口词元。初始化时，只有栈内剩下一条完整表达式才可结束，超过 20 个词元的序列重新采样 |
| [CosmosAlpha v2，附录 E 表 13–16](https://arxiv.org/pdf/2611.04555v2) | 26 个算子名，其中 13 个无窗口，另 13 个各有 5、10、20 日三种窗口。将窗口展开后共 52 个原语 | 表达式可用 9 个字段，单条最多引用 6 个不同字段、调用 32 个算子，解析入口限制为 512 个字符。行业分类供去均值调用，行业代码和远期收益都不能作为公式叶节点 |

上表的 22、36 和 52 不能直接用于排列搜索难度。以 5 日滚动均值为例，TLRS 表 I 没有 5 日时间跨度，AlphaPADI 把 5 和均值操作分别编码，CosmosAlpha 则在统计原语数量时将 5 日版本单列。该差异约束一次调用能生成的表达式，不能据此断定其他算子的组合能否重建同一信号。

## 2. 相同名称如何改变输出

### 2.1 比较、取值与符号

| 语义 | 确认定义的工作 | 可复核的差别 |
| --- | --- | --- |
| 取大或取小 | [AlphaGen v1 表 4](https://arxiv.org/pdf/2306.12964v1)、[AlphaCFG v1 表 6](https://arxiv.org/pdf/2601.22119v1)、[AlphaQCM 正式版表 B.5](https://proceedings.mlr.press/v267/zhu25ag.html) | `Greater(x,y)` 与 `Less(x,y)` 分别返回两个输入中的较大值和较小值 |
| 判断大小 | [AlphaSAGE v3 表 3](https://arxiv.org/pdf/2509.25055v3)、[AlphaPROBE v1 表 3](https://arxiv.org/pdf/2602.11917v1) | `Greater/Less` 返回 1 或 0。AlphaPROBE 另用 `GetGreater/GetLess` 返回较大值或较小值 |
| 正值指示 | [RiskMiner v2 表 4](https://arxiv.org/pdf/2402.07080v2)、[AlphaQCM 表 B.5](https://proceedings.mlr.press/v267/zhu25ag.html) | `Sign(x)` 在 x 为正时返回 1，零与负数均返回 0。RiskMiner 对 `Greater/Less` 仅注明比较，未在该表明确返回值 |
| 三值符号 | [AlphaSAGE v3 表 3](https://arxiv.org/pdf/2509.25055v3)、[AlphaCFG v1 表 6](https://arxiv.org/pdf/2601.22119v1)、[AlphaPROBE v1 表 3](https://arxiv.org/pdf/2602.11917v1) | `Sign(x)` 分别保留负、零、正三种情况，输出 −1、0、1 |

一个可手算的例子是将 `Sign(x)` 乘以另一信号 y。在 x 为负、y 为正时，正值指示版本输出零，三值版本输出 −y。若需要条件分支，还要检查比较条件如何传入。[Synergistic RL v2 表 1–2](https://arxiv.org/pdf/2401.02710v2) 的 `Cond(x,y,t,f)` 在 x 大于 y 时取 t，否则取 f。它把大小比较写进了算子本身。

### 2.2 截面、行业与时间方向

| 工作与原文定位 | 作用范围 | 比较时要保留的信息 |
| --- | --- | --- |
| [Alpha101 v3 附录 A.1](https://arxiv.org/pdf/1601.00991v3) | `rank` 做截面排序，`scale(x,a)` 将绝对值之和缩放至 a，默认 a 为 1，`indneutralize` 做分组去均值 | 分组可按板块、行业或子行业。时序操作遇到非整数天数时向下取整 |
| [AlphaEvolve v2 第 3、4.1 节](https://arxiv.org/pdf/2103.16196v2) | `RankOp` 在同一时点所有股票上排名，`RelationRankOp` 和 `RelationDemeanOp` 限定在同板块或行业 | 关系运算读取其他股票的同一时点输出。`GetScalarOp` 和 `GetVectorOp` 则从本股输入矩阵取值。论文还引用基础数学操作，新增算子不能当作全集 |
| [AlphaCFG v1 表 6](https://arxiv.org/pdf/2601.22119v1) | `CSRank(x)` 在同日不同股票间排名，`Rank(x,t)` 在同股过去 t 日内排名 | 两者都在表中列为 Rolling，应以参数和定义区分计算方向 |
| [AlphaQCM 表 B.5](https://proceedings.mlr.press/v267/zhu25ag.html) | `Rank` 作用于当期截面，`TsRank` 作用于单股序列 | 表中时序集合写为从 s 到 s−d，按含两端的记法计有 d+1 个观测。与“过去 d 日”的实现对照时需检查端点 |
| [CosmosAlpha v2 表 14–15](https://arxiv.org/pdf/2611.04555v2) | `rank` 在当日合格且有限的样本中计算百分位，并列取平均名次。`rank_sub` 与 `rank_div` 先分别排名再做差或比值 | `indneutralize(x)` 隐式依赖当期行业字段。迁移时要保留该字段的时点和覆盖范围 |

### 2.3 滚动统计与数值边界

**绝对偏差的中心和聚合方式。** [AlphaGen 表 4](https://arxiv.org/pdf/2306.12964v1)与 [AlphaCFG 表 6](https://arxiv.org/pdf/2601.22119v1) 的 `Mad` 计算相对均值的绝对偏差再取均值。[AlphaSAGE 表 3](https://arxiv.org/pdf/2509.25055v3)与 [AlphaPROBE 表 3](https://arxiv.org/pdf/2602.11917v1) 的 `TsMad` 采用中位数绝对偏差。例如对窗口 [1, 1, 4]，前者为 4/3，后者为 0。

**窗口内的位置和缺失处理。** [CosmosAlpha 表 15 及表后说明](https://arxiv.org/pdf/2611.04555v2)规定 `ts_argmax` 和 `ts_argmin` 返回窗口内首次达到极值的位置，从 1 开始。滚动聚合至少需要向上取整的 2w/3 个有限观测，w 为窗口长度，双序列按配对有效观测计。线性衰减给近期更高权重，在可用观测上重新归一化。滞后与差分另查相应时点的值。滚动标准差用样本分母。

**差分、相对变化与离散程度。** [Alpha-Jungle v3 表 2](https://arxiv.org/pdf/2505.11122v3) 分别定义 `Diff` 为当前值减滞后值，`Pct` 为相对变化率，`Vari` 为滚动标准差除以滚动均值。因此 `Vari` 应与变异系数比较，直接映射到方差会改变单位。表中另列自相关、滚动标准分数和三角变换。

## 3. 哪些证据能界定可生成的公式

| 证据类型 | 工作与原文定位 | 能确认的范围 |
| --- | --- | --- |
| 明列支持的函数 | [QuantaAlpha v4 表 7](https://arxiv.org/pdf/2602.07085v4) | 分开列出时序与截面统计、数学变换、逻辑和条件、辅助函数、技术指标。包括 `WHERE`、`REGBETA`、`REGRESI`、`MACD`、`RSI` 和布林带。表中同时有 `TS_ARGMAX`、`HIGHDAY`，未列出二者完整的计数规则 |
| 明列生成器操作 | [HRFT/IRFT v5 表 1、5](https://arxiv.org/pdf/2408.01271v5) | 风险因子表达式包括二元四则、倒数、绝对值、平方与开方、三角函数、反正切、对数和指数。该操作表未列滚动算子 |
| 说明来源和示例 | [AutoAlpha v2 第 2 节](https://arxiv.org/pdf/2002.08245v2) | 引用 Alpha101 作为字段和算子来源，举例含四则、最小值和标准差。引用关系未确定启用子集和参数边界 |
| 列举代表项 | [FactorMiner v2 表 7](https://arxiv.org/pdf/2602.14670v2) | 明示 60 余项中的代表项，包括 `Slope/Rsquare/Resi`、`IfElse`、逻辑运算及多种平滑方法。仅靠表 7 无法确定全部签名 |
| 检查生成物 | [Hubble v2 第 3.1 节](https://arxiv.org/pdf/2604.09601v2)、[DIVO-Factors v1 表 1](https://arxiv.org/pdf/2612.21811v1) | Hubble 举例列出 `TS_SMA`、`TS_LOGRET`、`CS_RANK`、`IF` 等，并校验语法树与签名。DIVO-Factors 展示实验中保存的具体公式。两类示例都不能还原全部合法组合 |
| 训练语料 | [FactorLLM1.0 v1 第 2.3–2.4 节](https://arxiv.org/pdf/2612.41077v1) | 语法数据覆盖 36 个字段和 88 个算子。具体生成任务另给字段、算子与公式约束，不能把语料覆盖数当作每个任务的可用操作数 |
| 对照研究接口 | [QBX Process v1 第 3.2 节](https://arxiv.org/pdf/2612.10760v1) | QBX 允许在给定列上逐行执行算术、比较和条件等受限操作。自由编程组提交 Python 拟合函数，仍要求预测逐行独立、确定且能序列化。可导入的包不能代替表达式词表 |

同样的边界也适用于其他路线。[QuantEvolver](../notes/cards/2026_QuantEvolver.md) 把生成领域专用语言（DSL）表达式和实现代码分为两步。[CogAlpha](../notes/cards/2025_CogAlpha.md) 和 [FactorEngine](../notes/cards/2026_FactorEngine.md) 的候选可以包含程序逻辑。比较后两者时需核对输入、执行约束和时间检查。[Alpha-R1](../notes/cards/2025_Alpha-R1.md) 的动作是从既有因子中决定启停，直接比较生成算子数无法刻画它的选择范围。

## 4. 论文定义与实现启用表

以下按链接中的固定提交解释代码或文档。它们可用于核对计算语义，和论文实验所用版本之间的对应关系仍需独立证据。

| 参照与定位 | 可复核的实现差异 |
| --- | --- |
| AlphaForge [启用表](https://github.com/dulyhao/alphaforge/blob/d0cfc27df23c60f271bc885fd43027b86b787746/alphagen/config.py#L8-L39)与[表达式定义](https://github.com/dulyhao/alphaforge/blob/d0cfc27df23c60f271bc885fd43027b86b787746/alphagen/data/expression.py#L399-L446) | 配置启用倒数、带符号对数、四则、幂运算与多类滚动算子。`ts_rank` 有实现但在该表中被注释。`ts_mad` 采用均值绝对偏差，`ts_div` 返回当前值除以滞后值，`ts_pctchange` 在比值上减 1 |
| Qlib [条件算子](https://github.com/microsoft/qlib/blob/8a165037314818e6d6b93dc165841e5582063a74/qlib/data/ops.py#L639-L677)与[滚动斜率](https://github.com/microsoft/qlib/blob/8a165037314818e6d6b93dc165841e5582063a74/qlib/data/ops.py#L1221-L1256) | `If` 分别接收条件、真分支和假分支。将四参数 `Cond(x,y,t,f)` 转到此接口时需先显式构造 x 大于 y 的条件。`Slope` 的解释变量是窗口内位置索引 |
| KunQuant [逐元素操作](https://github.com/Menooker/KunQuant/blob/15788ccc4798bca99d0f6737079179d03ce0f8f3/doc/Operators.md#L151-L170)与[复合操作](https://github.com/Menooker/KunQuant/blob/15788ccc4798bca99d0f6737079179d03ce0f8f3/doc/Operators.md#L345-L349) | `Select` 接收布尔条件与两支输入。`SetInfOrNanToValue` 显式替换非有限值。`Clip` 文档用嵌套最值操作描述对称截断 |
| gplearn [保护性运算](https://github.com/trevorstephens/gplearn/blob/0390aea8639ce5f6c0b388400e07b58c05acad6a/gplearn/functions.py#L124-L143) | 分母绝对值不超过 0.001 时，受保护除法返回 1。平方根先取绝对值，对数先取绝对值且在接近零时返回 0。相比之下，[CosmosAlpha 表 15](https://arxiv.org/pdf/2611.04555v2) 将负数开方、非正数取对数以及分母绝对值不超过 10 的负 12 次方的除法记作缺失 |

复核两份公式能否互换时，可先对负数、零、并列极值、窗口首尾和缺失样本逐项比较输出，再核对同一股票池中的有效行、截面排名和方向。若原文只列函数名，保留未确定的参数含义和边界处理，避免把某个引擎的默认行为归给论文。
