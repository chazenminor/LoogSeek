# 听清每个词，就能听懂整段声音吗？ | Kimi-Audio Technical Report

> ID: MK-20261213-LR-584
> 作者原文 | Primary source: [Kimi-Audio Technical Report](https://arxiv.org/abs/2504.18425v1)
> PaperMods 0.5.6 · Understand / Audit / Cards

[§2.2](https://arxiv.org/pdf/2504.18425v1#page=4)用离散语义与连续声学特征对齐相加。相同言词也可伴不同环境声音，不能用转写独测音频理解。[表 4](https://arxiv.org/pdf/2504.18425v1#page=16)在 FLEURS 中文 WER 报 2.69 对 Qwen2.5-Omni 2.92，英语 4.44 对 4.17，越低越好，不是两语同向。

**证据回执：** [表 5](https://arxiv.org/pdf/2504.18425v1#page=17)MMAU 对同对手，环境声、语音分别高 5.70、6.74 分，音乐低 0.48 分。完整模型比较没有单独移除连续特征，不能归因给该通道。核读输入表征与评测，未复现。
