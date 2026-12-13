# GRPO 是学会了新题，还是更常答对？ | DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models

> ID: MK-20261213-LR-566
> 作者原文 | Primary source: [DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](https://arxiv.org/abs/2402.03300v3)
> PaperMods 0.5.6 · Understand / Audit / Cards

精读范围：v3（2024-04-27），数据筛选、GRPO、图 2/4/7 和表 1/5。未复现实验。

[图 2、表 1](https://arxiv.org/pdf/2402.03300v3#page=5)的数学语料以网页分类与人工补标取得。在四轮中最后一轮与第三轮高度重合，不代表搜到了全网。1.3B 对照中，两组各训 150B token，DeepSeekMath 语料与 OpenWebMath 对应 MATH 13.6% 和 8.9%；两库可用 token 量相差较多，重复程度没有控制成相同，不能推出单页质量差。

[图 4 和 §4](https://arxiv.org/pdf/2402.03300v3#page=13)中，GRPO 用同题候选相对奖励估计改进方向，不训练独立价值网络，但仍用奖励模型。训练时每题的 64 份回答不是测试时 64 票。[表 5](https://arxiv.org/pdf/2402.03300v3#page=12)的无工具 MATH，Instruct 到 RL 46.8%→51.7%；摘要的 60.9% 另用了 64 份答案的测试时自一致性，不能全算 RL 收益。

**证据回执：** [图 7](https://arxiv.org/pdf/2402.03300v3#page=21)在 GSM8K、MATH 的大量采样下，RL 多数票正确率更高，却没有同步提高至少命中一次的覆盖。覆盖不变不能排除模型同时学会和失去不同题，需同一道题的配对命中记录。
