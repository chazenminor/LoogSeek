# 先允许试错，再把解答缩短，能保留多少正确率？ | Kimi k1.5: Scaling Reinforcement Learning with LLMs

> ID: MK-20261213-LR-572
> 作者原文 | Primary source: [Kimi k1.5: Scaling Reinforcement Learning with LLMs](https://arxiv.org/abs/2501.12599v4)
> PaperMods 0.5.6 · Understand / Audit / Cards

精读范围：作者 v4（2025-06-03）；推理训练、长度效率，表 2/3、图 5–9，未复现。

[§2.3–2.4](https://arxiv.org/pdf/2501.12599v4#page=8)用最终结果给奖励，保留中途走错但最终纠正的解；用同题样本的平均奖励作比较基线，不需独立价值网络。短而正确可加分，短而错不能靠简短获奖。Long2short 另选检查点和训练，不是把原输出直接截断。

[表 2/3](https://arxiv.org/pdf/2501.12599v4#page=12)长答版到短答版，AIME 2024 pass@1 77.5%→60.8%，MATH-500 EM 96.2%→94.6%。前者降 16.7 个百分点，后者降 1.6；版本在训练和推理预算都不同，不是预算单因素因果估计。[图 7](https://arxiv.org/pdf/2501.12599v4#page=13)的 60.8% 为 8 次运行 pass@1 平均，3,272 是平均生成 token，不是每题上限。

**证据回执：** [图 9](https://arxiv.org/pdf/2501.12599v4#page=15)中加入长度惩罚后按步数改善稍慢，按累计训练 token 更快。两种横轴回答不同效率问题；上线是否快还要看同硬件端到端延迟。
