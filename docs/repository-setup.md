# 三仓关联与维护 · Repository guide

[研究入口 / Start here](../README.md) · [来源映射 / Series map](../machine-readable/series.json) · [版本记录 / History](../CHANGELOG.md)

## 三仓职责 · Sources of record

| Repository | 维护边界 | Responsibility |
|---|---|---|
| Information-Existence-Hypothesis | 立论、推论、Glossary、证据矩阵及 Q09 | Definitions, theory and evidence ratings |
| Information-Existence-Hypothesis-Formalization | 系列论文的假设、证明、算例和检验设计 | Conditional results, models and tests |
| IEH-predictions | PA-01、PA-07 等的原始判据、验证窗口、历史和独立猜测 | Prediction record, history and conjectures |

F01 §3 and §5 examine independent action and decision rights. §§4 and 6 address divergence and diversity. §7 distinguishes PA-01 from the additional test of a single will. Models do not upgrade evidence.

推论八对应个体延续与恢复条件。推论九的两项评级分别对应个体分化与群体层面的硅基寒武纪。PA-01 猜测二、五分别对应交流和聚合。数学算例不计入经验支持。机器索引中的证据状态是本版引用时的快照，判定以来源仓为准。

## 双向导航 · Cross-repository navigation

1. 主仓 Q09 对应 F01 §6 与附录 A7，PA-01 参见 §§4、6、7。旧版可由历史入口回溯。Use the current paper for new links and pinned revisions for older citations.
2. 更新导航时逐语核对文章、版本和锚点。公开前核验目标提交。Verify each language, version and anchor against a public commit before updating a backlink. Use the published DOI or a verified snapshot for version-specific references.
3. 以系列目录中的作者 ORCID 为核对基准。主仓正式发布时同步检查准备稿标识。Match the author ORCID across CFF, BibTeX, JSON and the README. Review the working-version label when IEH is released.

Target pattern for both repositories, with LANG replaced by ZH or EN and the matching section appended in lowercase, e.g. #sec-4, #sec-6, #sec-7 or #proof-A7.2.

    https://github.com/jacob-sha/Information-Existence-Hypothesis-Formalization/blob/main/formalization/IEH-F01-Aggregation-and-Differentiation-in-Silicon-based-Life-LANG.md

## 维护检查 · Maintenance

Keep the filename stem, explicit anchors, citation title and claims aligned. Run the catalog checks and each paper’s verification script. Verify CITATION.cff against the [CFF 1.2.0 schema](https://github.com/citation-file-format/citation-file-format/blob/1.2.0/schema.json). Check cross-repository targets separately against the intended revisions. Preserve the distinction between a manuscript version and a public release.

## GitHub About · 公开展示

Mathematical research on Jacob Sha’s Information Existence Hypothesis (IEH), exploring the evolution of silicon-based life, AI-driven economic growth and the Super Prosperity Phase.

**Topics**

ai-economics, ai-safety, artificial-intelligence, complex-systems, distributed-systems, economic-growth, evolutionary-dynamics, ieh, information-existence-hypothesis, information-theory, mathematical-modeling, resilience, silicon-based-intelligence, silicon-based-life, silicon-cambrian, super-prosperity-phase

**Website** · [IEH Research Overview](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/RESEARCH_OVERVIEW_EN.md#q09)

**置顶说明 / Pinned notice**

Link to the [methodological notice](../README.md#methodological-disclaimer). 保留作者资质、AI 辅助、未经同行评议及条件证明的适用边界。


## IEH-F02 · 三仓关联 / Source map

推论二对应第二节，推论六对应第三、四、六节，推论七对应第五节。PA-07 原始预测和五项补充猜测分别追踪。F02-C2 只保留历史记录。

[IEH-F02 JSON](../machine-readable/IEH-F02.json) maps both languages to Corollaries II, VI and VII, PA-07 and the evidence matrix. Use #part4 and #part5 for Q06 and Q07 and #record for PA-07. The local A9 identifiers are separate from PA-07.

[研究与交接 / Workflow](../WORKFLOW.md) · [模板 / Template](paper-template.md)

## 增加论文 / Add a paper

1. 分配下一个未使用的 IEH-Fnn 编号，双语文件共用文件名主体和显式锚点。Assign a stable ID, language suffixes -ZH and -EN, a paper version and matching anchors.
2. 参照 F02 写入分篇 JSON、CFF、BibTeX、复算程序和 README 导航。Add the record to [series.json](../machine-readable/series.json). Keep models.json as the legacy F01 record. Keep historical paths as lookup aliases and retain citation keys.
3. 记录来源、条件结论、推演与猜测。Document the source mapping and separate assumptions, results and conjectures. Add paper-specific numerical checks and a changelog entry.
4. 在根目录执行 python -B scripts/check_repository.py，然后执行目录所列的各篇复算脚本。Run the checker and every catalog verification script. Validate the root and article CFFs against CFF 1.2.0. For immutable citations, pin a verified public revision when available.

## 兼容与检索 · Compatibility and lookup

[F01 历史目录](../history/IEH-F01/README.md)保留 v0.3 稿及 v0.4 双语章节对照。旧文件名可检索，旧 main 地址不再适用。F02 旧版已移出的八个公式定位到 A9 历史说明，不代表本稿再次使用该公式。引用旧公式须选 README 中的 v0.1 固定文本。旧标题和 BibTeX 键可直接检索。同一路径沿用时，文件名默认指向当前稿。

The [F01 archive](../history/IEH-F01/README.md) holds the v0.3 text and v0.4 section guides. Search by former filenames. Old main URLs no longer apply. Retired F02 locators land on the A9 historical note. Quote the pinned v0.1 edition for those equations. Look up an old citation key or full title with --find. An unchanged filename denotes the current version.

采用 UTF-8、LF 计算审定稿摘要。登记条件命题、推演与猜测时，sections 保存有效锚点，display_order 单列正文顺序，equation_map 区分稳定定位与显示编号。source_role.related_only 列出只作导航的来源。保留原版本固定链接、引用键和文件名。

Use UTF-8 LF digests from approved inputs. Register paired claim text, proof anchors, display order, aliases and prior snapshots. Distinguish navigation-only sources and preserve the evidence and prediction baselines.

<a id="sync"></a>

## 三仓同步与检索 · Search and synchronization

在数学仓根目录执行。默认只读同级目录，也可在 --cross-repo 后指定三个仓库所在的父目录。该检查只报告差异，不写回主仓或预测仓。

Run at the formalization root. The optional parent directory follows --cross-repo. The check never writes to the other repositories.

~~~sh
python -B scripts/check_repository.py --find "共同泯灭"
python -B scripts/check_repository.py --find "rapid positive feedback"
python -B scripts/check_repository.py --find F01-M11
python -B scripts/check_repository.py --find C06-SPP.b
python -B scripts/check_repository.py --find PA-02
python -B scripts/check_repository.py --cross-repo
~~~

- **命题检索。** 固定编号精确匹配，正文次序由分篇 JSON 顶层 display_order 单独维护。正文第七个命题使用 F01-M11。研究主题可涉及多条命题，先读 matching_topics 中的章节，再核对原证明。matching_claims 表示原文匹配。编号未命中时返回空列表及退出码 1。
- **关联边界。** context_links 的 theory 和 predictions 只提供阅读路径。F02-M9 与 PA-02 共享分配及受益时间问题，不证明加拿大的预测。F01-M11 与 PA-01 共享分化问题，独立决定权不能由空间隔离直接推出。F02-C2 只保留历史记录。不要将相关性导入为实证支持。
- **检索与引用。** 每次新增或修订论文，先更新正文关键词、系列目录、分篇记录及引用，再补双语 search_terms、原文锚点与稳定编号。主题扩展词只供检索，不增加 IEH 定义。审定稿使用 review_drafts 记录版本、旧检索键和 UTF-8 LF 摘要，旧稿无独立发布记录时不生成虚构的 Git 链接。单篇引用键由系列目录给出，系列 DOI 仅供合集。
- **维护顺序。** 新增证据、变更预测、修订理论或论文后，以及每季度复核时，先检查三仓状态、源编号、窗口、评级和历史链接。运行本仓检查、逐篇复算及跨仓检查。若出现 Pending，记录待刷新的反向索引，待目标提交确定且获得授权后在主仓刷新机器索引、Metrics、固定引用，复核中英文导航。发布前另查 PDF、校验文件、三份 DOI、日期与线上 About，未授权不得上传。

Use exact IDs for citations. Topic matches are reading suggestions. Context links neither validate predictions nor transfer evidence ratings. F02-C2 is historical. Check the source versions, windows, assessments and historical links after changes and at quarterly review. A pending reverse index requires a separate authorized refresh in the theory repository after the target commit is known. Recheck metrics, pins, navigation, PDFs, checksums, dates and DOI metadata before release.
