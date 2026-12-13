# 证明通过，等于原题被解出了吗？ | DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition

> ID: MK-20261213-LR-576
> 作者原文 | Primary source: [DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/abs/2504.21801v2)
> PaperMods 0.5.6 · Understand / Audit / Cards

[§2.1 图 2](https://arxiv.org/pdf/2504.21801v2#page=3)：把定理拆成 Lean 引理，生成子证明再组装训练样例。形式检查器保证给定形式命题通过，不能判定它是否准确表达原题。

[表 1–2](https://arxiv.org/pdf/2504.21801v2#page=8)671B 推理模式 miniF2F 测试单次通过率为 61.9%±1.6%，8192 次尝试覆盖 217/244，即 88.9%。搜索预算与单次可靠性不同，参与过训练的验证集不能当外部复测。

**证据回执：** [§3.2 表 4](https://arxiv.org/pdf/2504.21801v2#page=10)PutnamBench 总 658，因兼容问题实测 649，每题尝试 1024 次。初数 49，发现两题形式化错误后留 47；摘要仍写 49，引用取正文修正。核读 v2 子目标与评测章节，未复现。
