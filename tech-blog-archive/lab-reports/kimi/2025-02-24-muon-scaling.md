# 训练计算量减半，是否等于训练快一倍？ | Muon is Scalable for LLM Training

> ID: MK-20261213-LR-578
> 作者原文 | Primary source: [Muon is Scalable for LLM Training](https://arxiv.org/abs/2502.16982v1)
> PaperMods 0.5.6 · Understand / Audit / Cards

[图 2](https://arxiv.org/pdf/2502.16982v1#page=4)中 800M 模型不加衰减到 24,000 步损失低 0.023；到 66,000 步则加衰减低 0.017。只看早期会选出相反方案。[图 3、表 2–3](https://arxiv.org/pdf/2502.16982v1#page=7)五档稠密模型等损失拟合，Muon 约用 AdamW 的 52% FLOPs；不是实测耗时，比例也不是固定常数。

**证据回执：** [表 4](https://arxiv.org/pdf/2502.16982v1#page=8)同训 1.2T token 的 Moonlight 中间检查点，HumanEval pass@1 29.3→37.2，而三样本 BBH 45.3→43.2。计算效率提高不等于所有能力改善。核读 §§2–3，未复现。
