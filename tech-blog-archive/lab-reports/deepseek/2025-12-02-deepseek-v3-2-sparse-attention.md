# 每次只读 2,048 个位置，计算量就变成线性了吗？ | DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models

> ID: MK-20261213-LR-585
> 作者原文 | Primary source: [DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models](https://arxiv.org/abs/2512.02556v1)
> PaperMods 0.5.6 · Understand / Audit / Cards

[图 2、§2.1](https://arxiv.org/pdf/2512.02556v1#page=4)先给历史位置打分，再用主注意力读选中的 2048 条，而非只看最近 2048 token。固定 k 时主注意力由 O(L²) 降至 O(Lk)，但索引器仍是二次量级。[图 3](https://arxiv.org/pdf/2512.02556v1#page=6)128K 位置每百万输出 token 估算成本约 4.6→1.3 美元，按 H800 每卡时 2 美元折算，不是整段均价。

**证据回执：** [表 1 与 §2.2](https://arxiv.org/pdf/2512.02556v1#page=5)的等后训练比较是 V3.2-Exp 对 Terminus；文本偏好 Elo 1424→1418，长文本 AA-LCR 高 4 分。不同评价不一致，不能归为最终版的整体提升。核读 §§2.1–2.3，未复现。
