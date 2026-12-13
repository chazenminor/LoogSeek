# Gemini 3 Deep Think：后发布的 3.1 Pro 分数为什么反而低？

> ID: MK-20261213-LR-543 | Version: v1.0 | Created: 2026-12-13


> 原索引：Google #173 · 2026-02-12 · [官方原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-deep-think/)
> 阅读范围：2 月 12 日的研究推理更新、[2 月 19 日 3.1 Pro 发布文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/)（#174），对照 [2025 年 11 月首发文](https://blog.google/products-and-platforms/products/gemini/gemini-3/)。未独立审计外部榜单。

## 新一代基础版本与专门推理模式不是同一条序列

| 发布时点与对象 | ARC-AGI-2 | 无工具 HLE |
|---|---:|---:|
| 2025-11 Gemini 3 Deep Think | 45.1%，明示使用代码执行 | 41.0% |
| 2026-02-12 更新的 Gemini 3 Deep Think | 84.6%，文中称经 ARC Prize Foundation 核验 | 48.4% |
| 2026-02-19 Gemini 3.1 Pro | 77.1%，文中称经核验 | 此处不补值 |

2 月 19 日原文把 77.1% 与上一代 **3 Pro** 比较，称推理成绩超过两倍；没有说比前一周的专门模式提高两倍。两个 2 月结果相差 7.5 个百分点，后发布者数值更低，与厂商原比较并不冲突。发布时间的先后不能替代模型档位与任务预算。

## 哪一条证据更容易比较？

11 月和 2 月的 Deep Think 对 HLE 都明示无工具，差为 7.4 个百分点。ARC-AGI-2 则需另查工具、运行预算与判定规则；核验成绩不等于所有配置完全一致。另报的 Codeforces 3455 是 Elo 类评分，不能与答题百分比相加。物理、化学竞赛表述限定在书面部分，也不能扩写为完成全部实验环节。

## 研究工作中的证据等级

原文引述数学审阅与工程设计的早期试用案例。它们适合回答“研究人员在哪一环尝试过模型”，没有给出所有失败尝试、选例过程或等时人工基线。若要判断能否节省研究时间，应冻结一批有独立验收办法的问题，分开记录模型提出候选、专家确认、修订与失败后的总耗时。只有能被独立确认的新增结果，才适合作为研究收益的分子。
