# 一次证明和八千次尝试，分别衡量什么？ | Kimina-Prover Preview: Towards Large Formal Reasoning Models with Reinforcement Learning

> ID: MK-20261213-LR-582
> 作者原文 | Primary source: [Kimina-Prover Preview: Towards Large Formal Reasoning Models with Reinforcement Learning](https://arxiv.org/abs/2504.11354v1)
> PaperMods 0.5.6 · Understand / Audit / Cards

[§2.2–2.3](https://arxiv.org/pdf/2504.11354v1#page=3)用 Lean 检查形式证明。作者修订 miniF2F 的八道不可解题，跨论文应先对齐题本。[表 1](https://arxiv.org/pdf/2504.11354v1#page=5)32K 上下文下，72B 单次通过率 52.94%，1024 次覆盖 77.87%，8192 次覆盖 80.74%。

**证据回执：** [§3.2.1](https://arxiv.org/pdf/2504.11354v1#page=4)称 1024 次时 72B 领先 7B 约 7.87 点，表格列值为 77.87−70.8=7.07 点。小模型另用了蒸馏，不应把差值净归参数量。核读 §§2–3 与表 1，未复现。
