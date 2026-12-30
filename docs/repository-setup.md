# 三仓关联与维护 · Repository guide

[研究入口 / Start here](../README.md) · [来源映射 / Series map](../machine-readable/series.json) · [版本记录 / History](../CHANGELOG.md)

## 三仓职责 · Sources of record

| Repository | 维护边界 | Responsibility |
|---|---|---|
| Information-Existence-Hypothesis | 立论、推论、Glossary、证据矩阵及 Q09 | Definitions, theory and evidence ratings |
| Information-Existence-Hypothesis-Formalization | 系列论文的假设、证明、算例和检验设计 | Conditional results, models and tests |
| IEH-predictions | PA-01、PA-07 等的原始判据、验证窗口、历史和独立猜测 | Prediction record, history and conjectures |

Follow the language-specific links in the source map. C08-IR informs §§5–6. C09-SC.a concerns individual differentiation in §§2–5. C09-SC.b concerns the population-level test in §§8–9. PA-01 Conjectures 2 and 5 motivate §§7 and 8.4. Equations are not evidence upgrades.

推论八对应个体延续与恢复条件。推论九的两项评级分别对应个体分化与群体层面的硅基寒武纪。PA-01 猜测二、五分别对应交流和聚合。数学算例不计入经验支持。机器索引中的证据状态是本版引用时的快照，判定以来源仓为准。

## 待单独授权的反向链接 · Proposed backlinks

Only after the public files resolve at the intended revision and each repository change is approved, check both languages and add contextual links. Keep old v0.3 links available for historical citations.

1. 主仓 README.md、README_EN.md 的现有 v0.3 入口补充 v0.4。RESEARCH_OVERVIEW_ZH.md、RESEARCH_OVERVIEW_EN.md 的 Q09 可链接 §8 与附录 A5。机器关系表按原有结构登记 IEH-F01 为形式化研究，保留 C09-SC.a/b 原判定。
2. 预测仓 Prediction Archive Index.md 的 PA-01 项可增加 §7、§9 研究链接。只增相关研究导航，保留预测正文、原判据、Glossary、评级及历史。
3. 反查公开链接、语言、版本与片段。若目标尚未公开，暂缓反向引用。正式引用采用经核验的提交快照或已发布 DOI。

Target pattern for both repositories, with LANG replaced by ZH or EN and the matching section appended in lowercase, e.g. #s07, #s08, #s09 or #a5.

    https://github.com/jacob-sha/Information-Existence-Hypothesis-Formalization/blob/main/formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-LANG.md

## 维护检查 · Maintenance

Keep the filename stem, explicit anchors, citation title and claims aligned. Run the catalog checks and each paper’s verification script. Verify CITATION.cff against the [CFF 1.2.0 schema](https://github.com/citation-file-format/citation-file-format/blob/1.2.0/schema.json). Check cross-repository targets separately against the intended revisions. Preserve the distinction between a manuscript version and a public release.

## GitHub About 草案 · Suggested metadata only

**Description**

Mathematical models for the Information Existence Hypothesis (IEH). Explore information continuity, allopatric speciation of silicon-based life, the Silicon Cambrian and economic growth. AI-assisted, not peer reviewed.

**Topics**

information-existence-hypothesis, silicon-based-life, silicon-cambrian, allopatric-speciation, information-theory, mathematical-modeling, distributed-systems, evolutionary-dynamics

**置顶说明 / Pinned notice**

Link to the [methodological notice](../README.md#methodological-disclaimer). 保留作者资质、AI 辅助、未经同行评议及条件证明的适用边界。


## IEH-F02 · 三仓关联 / Source map

推论二讨论高维认知工具，推论六对应 §§2–8，推论七对应 §§9–10。PA-07 是原始预测来源，A9 中的五项猜测独立跟踪。主仓可在推论六、七的研究导航中分别链接 §7 和 §9，预测仓可在 PA-07 索引链接 §§3–5。待公开目标与授权齐备后再增反向链接。

[IEH-F02 JSON](../machine-readable/IEH-F02.json) maps both languages to Corollaries II, VI and VII, PA-07 and the evidence matrix. Use #s7 and #s9 for proposed theory links and #s3 for the prediction index. No backlinks have been written to the source repositories.

## 增加论文 / Add a paper

1. 分配下一个未使用的 IEH-Fnn 编号，双语文件共用文件名主体和显式锚点。Assign a stable ID, language suffixes -ZH and -EN, a paper version and matching anchors.
2. 参照 F02 写入分篇 JSON、CFF、BibTeX、复算程序和 README 导航。Add the record to [series.json](../machine-readable/series.json). Keep models.json as the legacy F01 record. Preserve earlier paths and citation keys.
3. 记录来源、条件结论、推演与猜测。Document the source mapping and separate assumptions, results and conjectures. Add paper-specific numerical checks and a changelog entry.
4. 在根目录执行 python -B scripts/check_repository.py，然后执行目录所列的各篇复算脚本。Run the checker and every catalog verification script. Validate the root and article CFFs against CFF 1.2.0. For immutable citations, pin a verified public revision when available.
