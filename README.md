# Information Existence Hypothesis — Formalization Notes

**信息存在性假说 · 形式化研究**　/　Jacob Sha　·　IEH-F01　·　v0.4

## [硅基生命的异域成种与硅基寒武纪——基于信息存在性假说的数学推导](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-ZH.md)

### [Allopatric Speciation of Silicon-based Life and the Silicon Cambrian: A Mathematical Derivation Based on the Information Existence Hypothesis](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-EN.md)

**充分交流的硅基生命，为什么仍可能加快分化？** 共享技术能帮助各分支适应不同的信息生态位。一个分支甚至可以教会另一个分支如何减少对自己的依赖。模型区分局部适应与统一更新。在一个算例中，初始分化速度翻倍，长期差异却缩小了三分之一。

**Why might extensive exchange accelerate divergence?** Shared techniques can help branches adapt to different Informational Ecological Niches. In one model example, the initial rate of divergence doubles while the eventual gap shrinks by one third.

| 研究问题 · Research question | 中文 | English |
|---|---|---|
| 空间尺度如何限制整体认知？ · How does distance constrain cognition? | [因果往返](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-ZH.md#s02) | [Round trips](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-EN.md#s02) |
| 个体能否通过改变形态延续？ · Can an individual persist through a change of form? | [物理条件](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-ZH.md#s06) | [Recovery](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-EN.md#s06) |
| 交流导致趋同还是分化？ · Does exchange lead to convergence? | [双分支模型](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-ZH.md#s07) | [Dynamics](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-EN.md#s07) |
| 何时需要多种生命形态？ · When are multiple forms necessary? | [数量下界](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-ZH.md#s08) | [Bounds](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-EN.md#s08) |
| 如何检验？ · What would count against the account? | [判据与对照](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-ZH.md#s09) | [Tests](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-EN.md#s09) |
| 哪些结论已得到条件证明？ · Which results are conditional proofs? | [附录](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-ZH.md#appendices) · [命题索引](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-ZH.md#a6) | [Appendices](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-EN.md#appendices) · [Claims](formalization/IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-EN.md#a6) |

<a id="中文说明"></a>

## 三仓研究路径 · Research trail

IEH 将个体维持自身的信息连续性与生命形态的改变区分开来。本文考察哪些物理限制能迫使恢复配置改变，以及从配置差异推到形态分化还需要什么证据。

IEH distinguishes the continuity of an individual from the persistence of its form. F01 identifies physical constraints on recovery and asks what further evidence would establish divergent forms.

| 权威来源 · Source of record | 中文 | English |
|---|---|---|
| IEH v2.0 · 定义与理论 / Definitions and theory | [立论](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/zh/01-Information-Existence-Hypothesis.md) · [术语表](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/GLOSSARY_ZH.md) · [推论八](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/zh/09-Informational-Resilience.md) · [推论九](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/zh/10-Silicon-Cambrian.md) · [问题九](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/RESEARCH_OVERVIEW_ZH.md#q09) | [Thesis](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/01-Information-Existence-Hypothesis.md) · [Glossary](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/GLOSSARY_EN.md) · [VIII](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/09-Informational-Resilience.md) · [IX](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/10-Silicon-Cambrian.md) · [Q09](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/RESEARCH_OVERVIEW_EN.md#q09) |
| C09-SC · 预测 · 不足 / Prediction · insufficient | [个体分化](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/IEH_EVIDENCE_MATRIX_ZH.md#c09-sc-a) · [硅基寒武纪](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/IEH_EVIDENCE_MATRIX_ZH.md#c09-sc-b) | [C09-SC.a](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/IEH_EVIDENCE_MATRIX_EN.md#c09-sc-a) · [C09-SC.b](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/IEH_EVIDENCE_MATRIX_EN.md#c09-sc-b) |
| PA-01 v1.3 · Active / Unverified | [从地球到火星](https://github.com/jacob-sha/IEH-predictions/blob/main/PA-01-Allopatric-Speciation-of-Silicon-Life-CN.md) · [预测索引](https://github.com/jacob-sha/IEH-predictions/blob/main/Prediction%20Archive%20Index.md#pa-01) | [From Earth to Mars](https://github.com/jacob-sha/IEH-predictions/blob/main/PA-01-Allopatric-Speciation-of-Silicon-Life-EN.md) · [Archive](https://github.com/jacob-sha/IEH-predictions/blob/main/Prediction%20Archive%20Index.md#pa-01) |

## 引用与复核 · Cite and reproduce

Sha, Jacob. *Allopatric Speciation of Silicon-based Life and the Silicon Cambrian: A Mathematical Derivation Based on the Information Existence Hypothesis*. IEH-F01, v0.4. Bilingual research manuscript. [Repository](https://github.com/jacob-sha/Information-Existence-Hypothesis-Formalization).

引用具体结果时请注明语言、节号或命题编号，如 IEH-F01 v0.4 ZH §7, F01-C1。定义、原始预测及评级请分别引用来源仓。Please cite the language, section or claim ID. Cite the original sources for definitions, predictions and ratings.

[CITATION.cff](CITATION.cff) · [BibTeX](citation.bib) · [机器索引 / JSON](machine-readable/models.json) · [算例 / Examples](scripts/verify.py) · [Checks](scripts/check_repository.py)

在仓库根目录运行以下命令，使用 Python 3.10+ 标准库。Run from the repository root with Python 3.10+.

    python -B scripts/check_repository.py
    python -B scripts/verify.py

<a id="methodological-disclaimer"></a>

## 研究边界 · Methodological notice

Jacob Sha 提出问题、指导并审阅 AI 辅助的研究稿。作者并非职业数学家、理论物理学家或学院派理论研究者。本文未经同行评议。条件证明和合成算例不构成对 IEH 整体的证明，也不改变预测或证据评级。

Jacob Sha directs and reviews these AI-assisted drafts. He is not a professional mathematician, theoretical physicist or academic theorist. The manuscript has not been peer reviewed. Conditional proofs and synthetic examples neither prove IEH as a whole nor verify its predictions.

[历史稿 / v0.3](formalization/01-silicon-cambrian-formalization.md) · [变更 / Changes](CHANGELOG.md) · [关联与维护 / Repository guide](docs/repository-setup.md)
