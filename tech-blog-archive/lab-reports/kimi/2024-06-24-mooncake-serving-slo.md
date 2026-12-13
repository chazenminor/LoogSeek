# 提前拒绝，为什么反而能服务更多请求？ | Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving

> ID: MK-20261213-LR-573
> 作者原文 | Primary source: [Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving](https://arxiv.org/abs/2407.00079v5)
> PaperMods 0.5.6 · Understand / Audit / Cards

精读范围：作者 v5（2026-10-08），架构、调度与负载回放 §§1–3、6–8，图 1/9–13、表 2/3，未复现实验。文件日期用论文首投，非官博日期。

[图 1 与算法 1](https://arxiv.org/pdf/2407.00079v5#page=10)让读入提示与逐词生成驻不同机器。前缀命中节省读入计算，搬运或排队可能抵消节省。生成端增大批量可涨总吞吐，却可能拉长同一用户的相邻 token 间隔。提前拒绝使用预估读入完成时的生成负载，避免反馈晚于过载。

[图 13](https://arxiv.org/pdf/2407.00079v5#page=17)中 Mooncake 10+10 实例，对照 20 个 vLLM 实例；首词元 30 秒内都近 100%，相邻词元不超过 0.1 秒约 100% 对 57%，即达标请求相对约多 75%，不是每人少等 75%。同页表 3 换成 8+8 实例与两倍速回放，23000 请求的拒绝数为 4183、3771、3589；预测策略相对基线少 594、相对简单提前拒绝只少 182。

**证据回执：** 图 12 的模拟报告 50%–525% 达标吞吐增幅，对照逐请求而 Mooncake 用批处理，不能当作分离阶段净收益。真实轨迹回放用同架构替代模型，而非对在线 Kimi 用户随机分流。
