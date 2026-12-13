# 缓存减少，等于每个用户都更快吗？ | DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model

> ID: MK-20261213-LR-567
> 作者原文 | Primary source: [DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](https://arxiv.org/abs/2405.04434v5)
> PaperMods 0.5.6 · Understand / Audit / Cards

精读范围：作者 v5（2024-06-19），MLA、缓存、服务吞吐小节和图 1/3、表 1/9。不把部署对照当组件消融。

[图 3、§2.1](https://arxiv.org/pdf/2405.04434v5#page=7)显示注意力头共享压缩的键值历史，各头仍用自身查询。位置部分另外保留；结合[表 1](https://arxiv.org/pdf/2405.04434v5#page=9)和[配置](https://arxiv.org/pdf/2405.04434v5#page=12)，每层 512 个内容元素加 64 个位置元素，60 层共 34,560 个元素/token。元素数不是字节数。

[附录 D.2 表 9](https://arxiv.org/pdf/2405.04434v5#page=32)的 420B token MoE 对照中，换成 MLA，缓存 860.2K→34.6K 个元素/token，五样本 MMLU 57.5→59.0；小模型 C-Eval 51.6→50.9。不是每项都改善。[图 1b](https://arxiv.org/pdf/2405.04434v5#page=1)的 93.3% 降幅则与稠密 67B 比实际缓存，其部署还有量化。

**证据回执：** [§3.2.3](https://arxiv.org/pdf/2405.04434v5#page=16)报告单机 8 张 H800 的聚合输出吞吐提升约 5.76 倍。包含稀疏计算、量化与批处理，不是 MLA 净效应，也不能作单请求延迟。
