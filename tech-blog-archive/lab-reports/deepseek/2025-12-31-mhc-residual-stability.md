# 保住残差均值，能保住每条信息吗？ | mHC: Manifold-Constrained Hyper-Connections

> ID: MK-20261213-LR-570
> 作者原文 | Primary source: [mHC: Manifold-Constrained Hyper-Connections](https://arxiv.org/abs/2512.24880v2)
> PaperMods 0.5.6 · Understand / Audit / Cards

精读范围：作者 v2（2026-01-05），正文及附录 A，未复现实验。

[图 2–3](https://arxiv.org/pdf/2512.24880v2#page=6)的 27B HC 出现损失突升；矩阵连乘的最大绝对行和或列和汇总峰值约 3000，是混合可能放大的诊断量，不是梯度实测值。[§4.1–4.2](https://arxiv.org/pdf/2512.24880v2#page=8)把混合矩阵推近非负双随机矩阵，行列和为 1 时保持跨通道均值。此处的守恒与保留每条信息不同：将 (+1,−1) 等权平均到两条流，两条都成 0。有限迭代后报告的连乘峰值也约为 1.6 而不是理想的 1。

[表 4](https://arxiv.org/pdf/2512.24880v2#page=12)27B 同训 1T token，最终训练损失差 0.021，但 mHC 估算计算量 643.5 对照 603.4 PFLOP/s-days，约多 6.6%。[表 5](https://arxiv.org/pdf/2512.24880v2#page=13)三样本 BBH 对普通残差 43.8→51.0，对未约束 HC 仅 48.9→51.0；五样本 MMLU 对 HC 则下降 0.3 分。

**证据回执：** [图 8](https://arxiv.org/pdf/2512.24880v2#page=14)在 3B、9B、27B 核对等预算收益，但基线等预算来自拟合，不能外推成所有规模规律；表 4 FLOPs 与另报 6.7% 运行耗时开销并非同一量。
