# 数学形式化研究与审校 · Research and review

[研究入口 / Series](README.md) · [论文模板 / Template](docs/paper-template.md) · [维护 / Maintenance](docs/repository-setup.md)

从 Jacob Sha 提出的 IEH 原创问题出发。每一项推导都应揭示成立条件、作用机制或适用边界。若删除一项计算不影响任何判断，先说明取舍理由，交作者决定是否保留。不得为了支持预期结论而倒推假设。

Start with a question from Jacob Sha’s IEH. State what each calculation contributes. Test the opposite outcome and keep counterexamples. Seek author review before removing existing results.

~~~mermaid
flowchart TD
 A[理论问题与出处] --> B[核心判断和竞争解释]
 B --> C[定义与假设]
 C --> D[数学命题和证明]
 D --> E[分类讨论与反向检验]
 E --> F{能回答原问题吗}
 F -->|不能| C
 F -->|能够| G[理论意义与适用边界]
 G --> H[中文审定和独立复算]
 H --> I[逐段英译及引用核对]
 I --> J[双语合稿与作者批准]
 J --> K[正式替换与三仓验收]
~~~

## 研究与表达 · Research and writing

1. 全文只围绕明确的研究问题展开。先列问题、相应章节、数学命题及结论的对应关系。同层问题尽量互不重叠、合起来回答总问题。摘要先写关键变化及其意义。首节只提出必要的问题。结论按原有层次逐一回答，不突然回到局部案例。
2. 各节在标题或开头直接说明核心观点。证明前交代所求、假设、符号、量纲和范围，证明后解释不同条件下的结果。检验边界值、等号、必要与充分、反例及可能推翻判断的观察。区分局部和全局、短期和长期、模型结果和现实判断。
3. 从数学结果到 IEH 推演所增加的前提必须明示。M 表示条件数学结论，D 表示理论推演，C 表示待检验判断。保留原有研究状态，历史猜测单列。不得以程序复算替代理论证明，不以证明代替经验检验，不追溯改写预测或评级。
4. 例如 F01 中，能够独立生存不等于拥有最终决定权。正文第七个命题 F01-M11 讨论生存风险，第八个 F01-M9 讨论支配中断。二者都不能单独证明 F01-C4。F02 中，研究增量的局部放大不等于经济总量长期高速增长。合作期限的上限也不是繁荣结束日期。
5. 延续作者自然、简练的语言。紧密相连的几句话合成一个短段，避免一句一段和机械断句。明确谁决定什么、影响谁、在什么条件下成立。用必要的衔接词表达递进和转折。尽量用一个贯穿全文的思想实验，删减重复铺垫、突兀举例和空泛设问，保留思想力度。
6. 术语以主仓最新双语 Glossary 为准。硅基智慧自治使用 Autonomy of Silicon-based Intelligence (ASI)。区分 Pre-ASI 和一般的 before ASI。直接引文核对原语言、版本和链接。正文应独立成篇，历史编号、公式对照和长证明可放附录。非必要不改作者已经审定的段落。

Map each question to a section, proposition and conclusion. Lead with the finding, name the decision maker and group related sentences into short paragraphs. Use one coherent example. State assumptions and units, derive each result, test the converse and edge cases, and explain the additional premises behind each inference. Separate M (conditional result), D (inference) and C (claim to test). Numerical replication does not prove a theorem. Model results do not upgrade empirical evidence. Use the bilingual Glossary and preserve approved language.

## 作者确认与交接 · Author review and handoff

| 阶段 | 工作与交付 / Deliverable |
|---|---|
| 01 | 只读复核原稿、理论、术语、预测及历史引用，列出差异。Read sources and report differences. |
| 02 | 确定问题、原创贡献与提纲。Confirm questions, contribution and outline. |
| 03 | 仓外提交中文全文与推导。Draft the complete Chinese text outside the repository. |
| 04 | 审查循环论证、遗漏条件、反例及重复。Check reasoning and alternatives. |
| 05 | 独立数学回归、程序复算、逐项核引，作者审定中文。Verify proofs and citations before Chinese approval. |
| 06 | 逐段英译，复核用词、预测力度、公式、图表及证明，作者审定英文。Align both languages and obtain English approval. |
| 07 | 比对双语合稿与旧版，列明文件、版本、历史兼容和跨仓影响，等候落地授权。Confirm scope before editing. |
| 08 | 仅替换已批准内容，同步引用和索引，执行下列验收。Apply approved edits and test. |
| 09 | 按授权分别提交、推送、复核线上效果。提交写清 summary 与 description。Commit and push only as authorized. |
| 10 | 另行授权后刷新发布包、固定引用和 DOI 元数据并归档。Archive only under separate authorization. |

交接记录写明三仓分支和提交、原有修改、审定稿路径与校验值、授权边界、已完成步骤、测试结果、未决问题和下一步。已有批准可直接复用，交接文本本身不授予权限。涉及全部论文的更改先用一篇试验。

Record baselines, pre-existing edits, approved files and digests, permissions, completed tests, open issues and the next authorized step. Respect prior approvals without treating a handoff as permission.

## 论文目录与历史引用 · Papers and prior editions

[论文目录](formalization/README.md)只放目录页及每篇论文的现行中英文正文。新增论文沿用稳定编号规则，按[维护指南](docs/repository-setup.md)登记两种语言及复算脚本。改名时将历史材料放入 `history/IEH-Fnn/`，在分篇记录和系列目录中同步保留旧题名、原路径及引用键。用 `aliases.earlier` 登记更早的单语稿。引用旧文使用完整提交快照，迁移前检查旧 main 地址及外部依赖，逐项复验旧章节、双语检索和反向链接。

Keep only the directory README and each current ZH/EN pair in `formalization/`. Register each new paper and its verification script in the catalog. Archive former materials under `history/IEH-Fnn/`. Preserve original paths, titles and citation keys in both records, including earlier single-language drafts under `aliases.earlier`. Cite fixed commits. Check dependencies on old main URLs before moving files and retest section anchors, bilingual lookup and backlinks.

## 验收 · Acceptance

- 逐段对照两种语言。按正文顺序和稳定编号分别检索，验证新旧名称、旧链接、引用键、公式号和反证条件。在临时副本中模拟失效锚点、错误归属、篡改公式和历史记录遗漏。Verify bilingual parity, stable IDs, aliases, proofs and negative cases in a disposable copy.
- 运行下列检查及系列目录逐篇登记的复算脚本。只在作者批准的源稿上建立 LF/UTF-8 校验值，不从待检文件自动重置。新增文章时扩展目录，勿把版本、公式数或章节数写死在程序里。Run registered checks without optimization. Derive digests only from approved inputs.
- 三仓交接遵循 [AGENTS](AGENTS.md)。主仓固定索引只在目标提交确定并有授权后刷新。计划发布日期、单篇稿号、系列版本和 DOI 状态分别维护。Refresh cross-repository pins only after approval and a stable target commit.

~~~sh
python -B scripts/check_repository.py
python -B scripts/check_repository.py --find F01-M11
python -B scripts/verify.py
python -B scripts/verify_f02.py
~~~

[三仓同步与检索 / Cross-repository checks](docs/repository-setup.md#sync) · 每次更新和季度复核均运行 python -B scripts/check_repository.py --cross-repo。记录待同步项，不自动改写其他仓库。Log pending reverse links before handoff.

## 提交说明 / Commit messages

摘要说明读者可见的变化。正文记录原因、跨仓固定提交、核验结果和待办。保留既有提交历史。

Use a reader-facing summary. Record rationale, pinned revisions, checks and pending work in the description. Preserve earlier commits.

新增论文沿用稳定编号，文件名采用 IEH-FNN-ZH.md 和 IEH-FNN-EN.md。既有路径不随题名变更。依照 series.json 同步论文目录、引用及双语检索词，区分正文顺序与稳定编号。逐项核验现行及历史链接，再交接主仓刷新。

Use IEH-FNN-ZH.md and IEH-FNN-EN.md for new papers. Keep existing paths stable. Reconcile the reading directory, citations and bilingual terms with series.json. Separate display order from stable IDs. Check current and historical links before handing off the index refresh.
