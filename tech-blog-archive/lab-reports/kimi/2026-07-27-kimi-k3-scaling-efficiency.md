# 激活参数更多，为什么还能说更省训练计算？ | Kimi K3: Open Frontier Intelligence

> ID: MK-20261213-LR-571
> 作者原文 | Primary source: [Kimi K3: Open Frontier Intelligence](https://arxiv.org/abs/2607.24653v2)
> PaperMods 0.5.6 · Understand / Audit / Cards

精读范围：作者 v2（2026-08-07），架构、训练扩展效率和评测口径，核对图 2/7 与表 1/2。未复现实验。

[§2 图 2](https://arxiv.org/pdf/2607.24653v2#page=3)同时改序列记忆、残差信息汇合和专家容量，不是一个模块替换。沿序列 KDA 用逐通道可变化更新保留状态，MLA 还能回查位置；沿模型深度用 Attention Residuals 重选早期表示。层数 23×(3 KDA+1 MLA) 加一层末尾全局注意力，合计 69+24=93 层。[表 1](https://arxiv.org/pdf/2607.24653v2#page=11)的每 token 激活参数 K2 32.6B→K3 104.2B，是成品的激活规模。

[图 7](https://arxiv.org/pdf/2607.24653v2#page=10)按验证损失相同时读训练 FLOPs 拟合曲线，约 2.5 比 1，等价于该比较点估算少约 60%。没有对应的实际训练账单、单次推理时延或足以重估拟合精度的散点；同时变了模型、数据和训练安排，不能把收益独归一个部件。

**证据回执：** [§6.1.3 表 2](https://arxiv.org/pdf/2607.24653v2#page=27)的 HLE 和 ZeroBench 结果用不同工具设置；ZeroBench 是 pass@5，不是单次准确率。任务分数也不验证训练 FLOPs 的拟合值。
