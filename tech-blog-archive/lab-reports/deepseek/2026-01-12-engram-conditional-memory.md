# 模型把哪些计算换成了查表？ | Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models

> ID: MK-20261213-LR-574
> 作者原文 | Primary source: [Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models](https://arxiv.org/abs/2601.07372v2)
> PaperMods 0.5.6 · Understand / Audit / Cards

精读范围：作者 v2（2026-07-12），北京大学与 DeepSeek-AI，§§2–6、图 1/3/4/6、表 1/2/4，未复现。

[图 1、§2.2–2.3](https://arxiv.org/pdf/2601.07372v2#page=3)从局部词元组合查到训练中的向量，再由上下文决定用多少；不是可更新文档库或本次对话的 KV。图 3 中较佳区域是把约 20%–25% 的非激活稀疏预算给查表，而非全部参数的百分比。

[表 1](https://arxiv.org/pdf/2601.07372v2#page=9)同为 26.7B 总参数、3.8B 激活（不含词嵌入）、同顺序 262B token，减少路由专家给查表参数；三样本 BBH 50.9→55.9。五样本 MMLU 57.4→60.4 是 +3.0 个百分点，摘要所报 +3.4 对应表中 MMLU-Redux 的差值，引用时不能合并。[图 4](https://arxiv.org/pdf/2601.07372v2#page=13)早层分布更接近自己的终点，只支持表示形成较早的一种解释，不保证答案更对，也不意味着实际可删七层。

**证据回执：** [表 2](https://arxiv.org/pdf/2601.07372v2#page=11)32K 多查询检索 84.2→97.0，单查询 100.0→99.3，非全面提升。表 4 吞吐损失低于 3% 来自 4B/8B 稠密底座外加 100B 主存表，不是 27B MoE 主对照的时延。
