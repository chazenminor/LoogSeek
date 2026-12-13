# 每个 token 的 890 字节从哪里来？ | DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression

> ID: MK-20261213-LR-565
> 作者原文 | Primary source: [DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression](https://arxiv.org/abs/2609.19969v1)
> PaperMods 0.5.6 · Understand / Audit / Cards

精读范围：作者 v1 的架构、缓存和基础模型对照；不是全篇复现。论文提交为 9 月 17 日，[官方更新](https://api-docs.deepseek.com/updates/)分别记有 9 月 10 日产品发布和 10 月 17 日 Flash-1017 检查点更新，不能把后者成绩回填。

[§2.3.1 图 4 与 §4.2.1](https://arxiv.org/pdf/2609.19969v1#page=10)将生成存储内容和选择其读取位置拆开。只一部分层生成新的 KV 与索引键，其他层可重选位置或连位置一并复用。[配置](https://arxiv.org/pdf/2609.19969v1#page=22)平均每 token 有 2.5 条全局表示，不是每层都保留一条。

[§2.4.4](https://arxiv.org/pdf/2609.19969v1#page=14)的四位主 KV 含缩放量共 288 字节；按[索引键所用格式](https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf#page=10)为 68 字节。复算 2.5 × (288 + 68) = 890 字节/token，吻合[图 1b](https://arxiv.org/pdf/2609.19969v1#page=1)。这是全局缓存项，不包括峰值显存、运行时解量化或推理加速。

[§3.2](https://arxiv.org/pdf/2609.19969v1#page=19)的约八分之一持久缓存还依赖不长期保留局部状态，缺失时重算最近窗口。作者明确说这不严格等价于原计算；质量影响较小并非无损。

**证据回执：** [表 1](https://arxiv.org/pdf/2609.19969v1#page=24)的统一内部评测中，LongBench-V2（1-shot、精确匹配）44.7→45.2，MGSM（8-shot、精确匹配）85.7→80.2，底座参数规模和训练数据都不同。它不是 FP4 或局部重放的单因素消融，不能用这些分差反推压缩本身的效果。
