# 总分稳定，每次看对的却是同一批题吗？ | PerceptionBench: Evaluating Atomic Visual Perception in Multimodal Large Language Models

> ID: MK-20261213-LR-587
> 作者原文 | Primary source: [PerceptionBench: Evaluating Atomic Visual Perception in Multimodal Large Language Models](https://arxiv.org/abs/2607.24957v1)
> PaperMods 0.5.6 · Understand / Audit / Cards

[§2.3](https://arxiv.org/html/2607.24957v1#S2.SS3)3000 题中，1800 从既有基准失败案例拆分、1200 新写；去除四模型稳定答对的题，不能由此推日常使用错误率。[表 1](https://arxiv.org/html/2607.24957v1#S3)GPT-5.6-Sol 总分 59.7%、K3 为 58.5%，视觉幻觉专项正确率则为 26.9% 对 41.7%，专项正确率不是幻觉发生率。

**证据回执：** [§3.5 表 2](https://arxiv.org/html/2607.24957v1#S3.SS5)K3 四次总分 58.2%–58.8%，73.9% 的题至少对一次，仅 42.7% 四次全对。差值 31.2 个百分点是有时对有时错的题。总分稳定不代表逐题稳定。核读 §§2–3 和局限，未复现。
