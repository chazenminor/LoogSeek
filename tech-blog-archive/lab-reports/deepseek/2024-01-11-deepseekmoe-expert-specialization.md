# 专家更难替换，就意味着分工更清楚吗？ | DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models

> ID: MK-20261213-LR-569
> 作者原文 | Primary source: [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](https://arxiv.org/abs/2401.06066v1)
> PaperMods 0.5.6 · Understand / Audit / Cards

精读范围：作者 v1，核读架构、小模型消融、专家替换、16B 比较。未复现。

[图 2 与 §3](https://arxiv.org/pdf/2401.06066v1#page=5)把宽专家拆细，以相近预算允许更细的组合，另外留少量每次都参与的共享专家。始终参与是事实，刚好学到公共知识是待验证的解释。[表 1](https://arxiv.org/pdf/2401.06066v1#page=10)在约 2B 总参数、0.3B 激活、100B 训练 token 的比较中，GShard 选 2/16；DeepSeekMoE 固定 1 个、另选 7/63。两者约 0.74 GFLOPs/token，Pile 损失 1.808→1.781，五样本 TriviaQA EM 15.0→16.6，CLUEWSC 则 66.7→64.4。

**证据回执：** [图 4](https://arxiv.org/pdf/2401.06066v1#page=13)是用低排名候选替换首选，DeepSeekMoE 的损失增得更快。它识别到的是首选难替代，但没有直接测到专家知识是互不重叠的；GShard×1.5 的粒度、容量也不同。表 4 的计算量比例不等于单请求时延。
