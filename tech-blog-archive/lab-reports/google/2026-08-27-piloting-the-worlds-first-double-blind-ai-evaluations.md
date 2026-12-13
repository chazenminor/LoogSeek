# 双盲 AI 评估：保住了考题，是否就保住了分数的解释力？

> ID: MK-20261213-LR-521 | Version: v1.0 | Created: 2026-12-13


> Google 历史索引 #207 · 发布：2026-08-27 · [原文：Piloting the world's first double-blind AI evaluations](https://deepmind.google/blog/piloting-the-worlds-first-double-blind-ai-evaluations/)
> 2026-12-12 UTC 核对：William Isaac、Sol Messing、Kristian Lum 的博客和[技术报告](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/piloting-the-worlds-first-double-blind-ai-evaluations/double-blind-evaluations-technical-report.pdf)摘要、第 1、3、5 节及讨论。仅分析研究设计与证据效度，未接触私有题库、模型或独立审计执行环境。

## 一、动机：两方各自有一件不愿交出去的东西

外部评估方希望保留未公开题目，模型开发方则不能把完整模型交给所有评估者。普通保密协议可以约定留存边界，但双方仍需信任对方遵守。文章提出将评估移到受约束的共同计算环境，双方可以完成测试，原则上不需要把各自资产直接披露给另一方。

这里的“双盲”指资产相互保密，不是临床试验中受试者和研究人员不知道分组的定义。模型仍要在执行任务时接收题目。盲的是模型拥有方不能据此查阅评估方保留的问题，而非被测系统从未处理过问题。

## 二、试点到底证明了什么？

博客只泛称 Gemini Flash Lite。[报告第 3 节](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/piloting-the-worlds-first-double-blind-ai-evaluations/double-blind-evaluations-technical-report.pdf#page=6) 将型号具体到 Gemini 2.5 Flash Lite，材料来自 MLCommons 的 AILuminate 保留题集；结论另提与新加坡 AI 安全研究所合作的本地情境私有题集。不能记为后续所有 Flash 型号已经通过认证。

报告的版本还有疑点：第 3 页概述写 AIRR 1.0，第 6 页实验设置写 AIRR 1.4。两处都与 AILuminate 相关。本笔记按同一次试点记录，在作者解释前不拆成两个独立实验，也不自行认定哪一个是笔误。

## 三、把可信度拆成三道问题

| 问题 | 这份报告能支持到哪里 |
|---|---|
| 两家机构能否不直接交换完整资产而合作？ | 报告描述实地试点和具体参与方，是工程可行性证据。 |
| 试题在历史训练中是否从未出现近似版本？ | 评估时减少新增泄露途径，不能倒推所有训练材料均不存在语义相似题。 |
| 最终成绩能否代表实际部署表现？ | 仍取决于抽样覆盖、评分规则、评估预算、版本一致性和结果报告的完整性。 |

“全球首次”是官方对封闭题集与专有前沿模型组合的定位。报告也提到了更早的小规模概念验证，不应扩大为第一次私密模型评估。

## 四、点评：越不公开题目，越需要公开哪些信息？

读者若无法看到题目，最需要知道的是选用什么版本、何时固定、涵盖哪些类别、每类有多少样本、是否预先指定全部结果和不确定性。否则保密可能增强题库寿命，却无法排除只展示部分结果的选择偏差。

这是保密协作方式的可行性报告，不是某模型达到特定分数的证书。版本冲突、题库效度和大规模推广后的成本尚待独立澄清。
