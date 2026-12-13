# 能装下一百万个词元，就能找回那句话吗？ | DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence

> ID: MK-20261213-LR-562
> 作者原文 | Primary source: [DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/abs/2606.19348v1)
> PaperMods 0.5.6 · Understand / Audit / Cards

精读范围：作者 v1 预览报告。核读长上下文架构、配置与评测，查看图 1/3/9、表 1/6/7；未覆盖全部训练工程，未复现实验。日期采用作者 arXiv 题录，不从编号推断。

## 保存与检索是两种成本

[§2.3、图 3](https://arxiv.org/pdf/2606.19348v1#page=10)把两路注意力交错：CSA 将历史压缩后筛选相关条目，HCA 压缩得更粗而遍历全部压缩条目，两者另留未压缩局部窗口。[§4.2.1](https://arxiv.org/pdf/2606.19348v1#page=25)的 Pro 配置中，CSA 最多选 1024 个压缩条目。这个数既不是原文 token 数，也不是全模型可利用的历史上限。

[图 1 及引言](https://arxiv.org/pdf/2606.19348v1#page=1)百万词元位置，Pro 单 token 推理计算量与累计 KV 缓存估算约为 V3.2 的 27% 和 10%。[§2.3.4](https://arxiv.org/pdf/2606.19348v1#page=13)另一个约 2% 换用了 BF16、8 组 KV 等设定的基准。这些不是墙钟耗时或服务器账单。

[图 9](https://arxiv.org/pdf/2606.19348v1#page=40)的八针 MRCR 中，固定 Pro-Max，128K／256K／512K／1024K 的平均匹配比为 0.92／0.82／0.66／0.59。模型跑到最后一档，检索质量却没有保持不变。

**证据回执：** [表 7](https://arxiv.org/pdf/2606.19348v1#page=39)另报 Pro-Max MRCR 1M 83.5；在已核设置中尚未找到可恢复其样本和权重的说明，不能用它替换图 9 的 1024K 八针单点，也不能据差异认定论文有误。图 9 不单独识别性能下降的原因。
