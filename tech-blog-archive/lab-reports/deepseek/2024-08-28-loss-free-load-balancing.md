# 专家分工越均衡，语言模型就越好吗？ | Auxiliary-Loss-Free Load Balancing Strategy for Mixture-of-Experts

> ID: MK-20261213-LR-575
> 作者原文 | Primary source: [Auxiliary-Loss-Free Load Balancing Strategy for Mixture-of-Experts](https://arxiv.org/abs/2408.15664v1)
> PaperMods 0.5.6 · Understand / Audit / Cards

[§3、式 3](https://arxiv.org/pdf/2408.15664v1#page=4)：上一批过载的专家下一批降低入选倾向，偏置只决定谁入选，入选后仍用原分数加权。无辅助损失不是不管负载，而是把调节移出训练目标。

[表 2](https://arxiv.org/pdf/2408.15664v1#page=6)：3B 模型训练 200B 词元后，困惑度 7.97→7.92；全验证集最忙专家的超额负载跨层平均从 52% 降到 4%，不是每批次都只有 4%。

**证据回执：** [表 3](https://arxiv.org/pdf/2408.15664v1#page=7)的 1B 对照中，按偏差大小调节比按方向调节更平衡（3.6% 对 4.4%），困惑度反而是 9.51 对 9.50。没有多次运行误差，不能断言显著。实际核读 §3、表 2–3，未复现。
