# 能接一万六千张卡，就验证过那个规模吗？ | Insights into DeepSeek-V3: Scaling Challenges and Reflections on Hardware for AI Architectures

> ID: MK-20261213-LR-581
> 作者原文 | Primary source: [Insights into DeepSeek-V3: Scaling Challenges and Reflections on Hardware for AI Architectures](https://arxiv.org/abs/2505.09343v2)
> PaperMods 0.5.6 · Understand / Audit / Cards

[§5.1、表 3](https://arxiv.org/pdf/2505.09343v2#page=9)：多平面网络的 16,384 端点是设计容量，4,390 美元/端点是模型估算，不是实际账单。[表 4](https://arxiv.org/pdf/2505.09343v2#page=10)实测 2,048 GPU，每日 272.80 对 272.52 十亿词元，相差约 0.10%，作者称属正常波动。

**证据回执：** 成本模型和吞吐实测用不同对照，不能拼成省钱又更快的实测结论；建议架构图与已部署系统图也不能混同。未验证八倍 GPU 规模，未复现。
