# 参与贡献

AlphaRadar 面向具备金融、量化和算法背景的读者。请直接讨论研究问题、方法和证据，重点说明论文特有的假设与实验口径。欢迎推荐公开研究、纠正事实与引用、比较不同方法，也欢迎改进索引和检查脚本。

## 直接反馈

| 事项 | 入口与所需信息 |
| --- | --- |
| 推荐论文 | [新论文候选](https://github.com/Malena-yy/AlphaRadar/issues/new?template=paper.yml) · 公开原文、收录理由，已知的发表与代码链接。分类可以留空 |
| 内容有误 | [内容勘误](https://github.com/Malena-yy/AlphaRadar/issues/new?template=correction.yml) · 文件位置、原表述、修改建议和原文版本、章节、公式或表格 |
| 导航、工具或专题建议 | [阅读与工具反馈](https://github.com/Malena-yy/AlphaRadar/issues/new?template=feedback.yml) · 使用场景、具体问题和预期 |
| 仓库安全问题 | 按[安全报告说明](SECURITY.md)私下反馈 |

## 哪些论文适合收录

论文应提出因子表示、生成、搜索、筛选、组合、评估或审计机制。仅报告收益预测或交易表现的工作，需能指出独立的因子机制。相邻领域方法要说明原任务、迁移对象、成立条件以及是否已有直接借用证据。仅有转述时请先提供公开原文。

先在[论文总表](INDEX.md#all-papers)和 [papers.yaml](papers.yaml) 搜索简称、题名、arXiv 编号和 DOI。同一工作的修订版、会议版与期刊版通常合并登记。存在实质差异时注明所比较的版本。数据与结论引用对应版本，区分作者报告、推导和分析判断。

正式发表与并行预印本分别用 `doi` 和 `ssrn_doi` 登记裸标识符，核对题名、作者和发表渠道，改题时在 `versions` 中说明。速读卡的“文献依据”链接实际分析版，索引从此处提取版本。`code` 只登记可确认的官方仓库。仅提供提示词、伪代码或框架时用 `code_kind` 标注材料类型，在 `code_note` 说明缺少的关键部分。

## 提交内容修改

1. 从最新主分支创建主题分支。一次修改围绕一个读者能独立理解的主题，关联已有 Issue。
2. 编辑源文件。登记与对应笔记一起修改，事实纠正还要检索引用同一结论的专题和简报。历史简报保留当期的统计范围和状态时点。
3. 生成索引并检查。核对新增链接和渲染效果，说明变更影响及公开依据，再提交 Pull Request。

| 内容 | 修改位置 |
| --- | --- |
| 论文事实、版本、状态、分类、实验口径 | [papers.yaml](papers.yaml) 文件头有字段说明。[taxonomy.yaml](taxonomy.yaml) 定义路线、标签与问题 |
| 速读卡、精读 | 使用[速读卡模板](notes/_template_card.md)或[精读模板](notes/_template_deep.md)，按[笔记规范](notes/AGENTS.md)给出固定版本、方法、证据和局限 |
| 横向比较、定期汇总 | [研究全景](topics/landscape.md)、[问题与应对机制](topics/problems.md)、[简报模板](digests/_template.md)与[简报目录](digests/README.md) |

以已收录的 AlphaGen 为例，下面展示只有原文入口时的最小登记格式。请勿重复添加示例。新条目追加到现有 `papers:` 列表，日期和分类以实际工作为准。

```yaml
- id: alphagen-2023
  short: AlphaGen
  title: Generating Synergistic Formulaic Alpha Collections via Reinforcement Learning
  summary: 用更新因子池并重估权重后的组合 IC 训练生成策略。
  first_public: 2023-05
  arxiv: '2306.12964'
  url: https://arxiv.org/abs/2306.12964
  routes: [formulaic]
  problems: [redundancy, objective-gap]
  also: [search-space, eval-cost]
  status: triaged
  added: '2026-11-03'
```

确认收录后用 `triaged`，索引直接链接原文。主要问题至多三个，其他标注须有具体机制。阅读状态与发表、开源状态分别记录。

按候选的实际提出者区分 `llm-formula` 与纯流程调度。`pool-combination` 要有入池、组池或组合评估机制。生成器使用整池得分或由此形成的池对偏好时标 `pool-score`，用更新前后分差作奖励时标 `pool-reward`。仅用于准入、教师输入或回测的分差不算生成奖励。

- 速读卡保存在 `notes/cards/`。填写 `card` 路径并将状态设为 `card`，补齐版本、单位、标签和核查日期。`setup` 保留 `markets`、`freq`、`test`、`label`、`cost` 五项，分别标明标签起止日、执行与持有规则。费用区分明确费率、已扣费但费率不明、未扣费、费用口径不明和不适用。未核实的字段用 `null`。
- 精读保存在 `notes/deep/`。保留速读卡，新增 `deep` 路径并将状态改为 `deep-read`。两个路径都从仓库根目录写起。

## 本地生成与检查

需要 Git、Python 3.12 或以上和 PyYAML。在仓库根目录运行，以下示例适用于 macOS 和 Linux。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install PyYAML
python scripts/build_index.py
python scripts/build_index.py --check
python scripts/check_links.py
python -m unittest discover -s tests
git diff --check
```

`INDEX.md`、README 的 `SUMMARY`、`PROBLEMS`、`STATUS` 区块与卡片至 `META:END` 为生成内容。请通过源文件修正并一并提交生成结果。链接检查覆盖仓库内的文档、图片和章节锚点。请手动打开新增和修改的外部链接，核实身份、版本和引用位置。脚本修改请附可复现的测试。

## 公开边界与许可

正文只保留研究内容、可复核的来源和必要的限制。开发记录、任务分工、命令输出、私有数据、凭据和论文 PDF 不入库。贡献者应有权公开所提交的材料。文档采用 [CC BY 4.0](LICENSE)，脚本、测试与 GitHub 配置采用 [MIT](LICENSE-MIT)。
