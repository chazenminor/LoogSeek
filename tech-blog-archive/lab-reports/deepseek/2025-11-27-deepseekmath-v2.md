# 找不到错误，就算证明正确吗？ | DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning

> ID: MK-20261213-LR-583
> 作者原文 | Primary source: [DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning](https://arxiv.org/abs/2511.22570v1)
> PaperMods 0.5.6 · Understand / Audit / Cards

[§2.1.2](https://arxiv.org/pdf/2511.22570v1#page=4)另让模型核查验证员扣分理由；元验证器评分析 0.85→0.96，判分正确率不变，不是专家复评。[图 2](https://arxiv.org/pdf/2511.22570v1#page=7)的 31 道候选题，每题 32 轨迹。从一次到最多八次尝试，所谓 Pass@1 0.15→0.27 是轨迹末稿的平均证明分，可有部分分，不是完整解了 27% 的题。

**证据回执：** [表 1](https://arxiv.org/pdf/2511.22570v1#page=8)的 Putnam 118/120 来自高预算搜索后由专家评分的最佳稿，非随机单次；自然语言自检不提供形式化保证。核读 §§2–3，未复现。
