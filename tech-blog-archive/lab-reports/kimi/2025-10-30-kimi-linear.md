# 读得更快，也记得更准吗？ | Kimi Linear: An Expressive, Efficient Attention Architecture

> ID: MK-20261213-LR-568
> 作者原文 | Primary source: [Kimi Linear: An Expressive, Efficient Attention Architecture](https://arxiv.org/abs/2510.26692v2)
> PaperMods 0.5.6 · Understand / Audit / Cards

精读范围：作者 v2（2025-11-01），§3–4、表 1/5、图 1/7、附录 D。未复现实验。

[§3 式 6、§4 图 3](https://arxiv.org/pdf/2510.26692v2#page=4)用各通道可不同的遗忘和误差更新，改变线性记忆如何保留旧信号；仍留全注意力层来查看历史。小规模消融[表 1](https://arxiv.org/pdf/2510.26692v2#page=8)比较线性与 MLA 层配比：3:1 与 7:1 训练困惑度同为 9.23，验证却 5.65 与 5.70，1:1 为 5.66。3:1 是小模型候选里的取舍，不是跨规模定律。

[图 1b](https://arxiv.org/pdf/2510.26692v2#page=1)的一百万 token 解码约 6.3 倍优势与更大可用批量有关；[图 7](https://arxiv.org/pdf/2510.26692v2#page=13)固定批量 1 时，解码每输出 token 约 2.2 倍，预填充约 2.9 倍。延迟预算不能直接套用 6.3。[表 5](https://arxiv.org/pdf/2510.26692v2#page=12)1.4T 同训练 token 的 128K 八项均分 52.2→54.5，但五升三降。

**证据回执：** [附录 D](https://arxiv.org/pdf/2510.26692v2#page=28)的百万 token RULER 94.8 来自另训 5.7T token 的版本。不能与表 5 的 128K 得分拼成同一个模型随长度的变化曲线。
