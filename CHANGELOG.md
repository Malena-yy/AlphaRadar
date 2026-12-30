# 内容变更记录

记录仓库公开内容的实质变化。

## 2026-12-30

- [本期简报](digests/2026-12-30.md)新增 33 篇论文及对应速读卡。补充 P1–P10 的代表机制与评价口径。
- 增加“统计因子表示”路线，收录核方法、谱分解及分组动态模型等因子构造工作，保留原有路线与问题编号。
- 补充 6 篇工作的发表信息和相关代码链接，修正 AlphaSeek 与 AlphaMemo 的首次公开月份。更新 TLRS、CosmosAlpha 与 QuantaAlpha 的版本说明，补充滚动检验、合池增量和成本敏感性证据。
- 增加[精读目录](INDEX.md#deep-reads)、[选读路径](topics/landscape.md#reading-paths)和[因子从入池到退出的证据](topics/factor_lifecycle.md)。扩展训练反馈、评价预算和搜索偏差的横向比较，笔记提供所分析版本的原文链接。
- 新增 7 篇精读，涵盖 [AlphaGen](notes/deep/2023_AlphaGen.md) 的组合奖励、[核条件因子模型](notes/deep/2026_KernelConditionalFactors.md)的载荷估计、[AlphaResearch](notes/deep/2026_AlphaResearch.md) 与 [CoCo-Alpha](notes/deep/2026_CoCo-Alpha.md) 的反馈机制，以及 [Anchor Audit](notes/deep/2026_AnchorAudit.md)、[Martingale-CEGAR](notes/deep/2026_Martingale-CEGAR.md) 和 [AlphaCheck](notes/deep/2026_AlphaCheck.md) 的评价与统计推断。
- 区分整池得分与入池前后得分差，补充[生成器训练](topics/generator_training_with_ic.md)中的信用分配对照。[问题专题](topics/problems.md)按 P1–P10 列出代表性实验、对照条件与证据边界。
- [论文索引](INDEX.md)区分笔记依据版本、发表版与 SSRN 记录，标明公开材料类型。速读卡可直接跳转到对应的[实验口径](INDEX.md#setups)和相关专题。

## 2026-11-17

- 完善 FactorBench 笔记的因子覆盖门槛、风格中性化和组合比较口径，并修正精读中的公式渲染。

## 初始版本

- 建立因子挖掘研究跟踪仓库，提供公开论文登记、速读卡、精读、横向专题与跟踪简报。
- 以 P1–P10 问题框架和九条研究路线组织文献，区分主要针对与顺带涉及的问题，保留版本、来源及证据范围。
- 提供论文总表、按问题、实验口径与按路线索引，以及 README 阅读导航；相关工作按首次公开时间查阅。
- 提供研究全景、问题与应对机制、生成器训练、算子空间、评估口径、搜索多重性及相邻方法迁移等专题分析。
- 根据登记表生成索引、卡片元数据与首页统计；提供登记、生成内容、相对链接、图片路径、章节锚点与空白校验，并接入 CI。
- 提供贡献指南、论文候选与内容勘误模板及协作规范；文档采用 CC BY 4.0，脚本与 GitHub 配置采用 MIT。
