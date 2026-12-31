# IEH Formalization · Jacob Sha

Read [WORKFLOW.md](WORKFLOW.md) and the [paper template](docs/paper-template.md) before drafting or editing either language. Start with the author’s question and confirm scope. Keep stable identifiers separate from display order. Preserve reviewed prose, proofs, original prediction criteria, evidence grades and history. Record the last approved step, unresolved checks and permissions.

任何语言和会话均先读上述流程与模板。沿用作者审定稿，逐段核对，区分条件证明、理论推演与待验证判断。逐项记录反向检验和作者确认，不以旧交接代替新授权。

Keep derivations and citation history intact. Check series.json, CFF and both languages. Run scripts/check_repository.py and the registered checks. / 保护数学推导和引用历史。核对目录、双语章节及引用，运行原仓校验。

## Three-repository handoff / 三仓交接

Read the [IEH workflow](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/WORKFLOW.md#three-repo-review) or the sibling theory checkout's WORKFLOW.md. From the theory root run `python -B scripts/maintain_ieh.py review`. Compare an existing private handoff with `--resume PATH`. Verify all three worktrees and approvals. Report drift, tests actually run, open questions and the next authorized action. Do not infer permission from a previous session.

先核对三仓分支、提交、暂存和未提交内容。交接材料不授予权限。主仓运行上述命令，先读本地 WORKFLOW.md 三仓复核一节。复核候选不等于证据支持。保留 Jacob Sha 署名、历史记录及原始判据。既有变更不得夹带提交。交接写明已做检查、待办及下一步。

[三仓同步与检索 / Cross-repository checks](docs/repository-setup.md#sync) · 每次更新和季度复核均运行 python -B scripts/check_repository.py --cross-repo。记录待同步项，不自动改写其他仓库。Log pending reverse links before handoff.
