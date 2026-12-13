# 注意力快了 6.5 倍，读完长文也快这么多吗？ | MoBA: Mixture of Block Attention for Long-Context LLMs

> ID: MK-20261213-LR-577
> 作者原文 | Primary source: [MoBA: Mixture of Block Attention for Long-Context LLMs](https://arxiv.org/abs/2502.13189v1)
> PaperMods 0.5.6 · Understand / Audit / Cards

[§2.2](https://arxiv.org/pdf/2502.13189v1#page=3)先用平均键选择历史块，再对入选块内词元逐个计算注意力；块均值不是实际代替原文。[图 5a](https://arxiv.org/pdf/2502.13189v1#page=8)比较同训 30B 词元的 1.5B 模型；32K 尾部预测全程用 MoBA 时损失较高，最后 10% 切全注意力才接近稠密基线。

**证据回执：** [表 2](https://arxiv.org/pdf/2502.13189v1#page=9)8B 模型 128K RULER 为 0.7818，对照 0.7849，但末三层和生成仍走全注意力；[§3.4](https://arxiv.org/pdf/2502.13189v1#page=10)最高 6.5 倍只计百万词元预填充的注意力层前向开销，不能套给整次请求。已核稀疏架构、混合训练、评测。
