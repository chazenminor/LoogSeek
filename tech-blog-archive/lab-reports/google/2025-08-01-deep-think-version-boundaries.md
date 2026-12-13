# Gemini 2.5 Deep Think：日常版、数学竞赛版与“金牌”不是一个对象

> ID: MK-20261213-LR-525 | Version: v1.0 | Created: 2026-12-13


> 原索引：Google #132 · 2025-08-01 · [官方原文](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-deep-think/)
> 阅读范围：Google 发布文、[同日模型卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Deep-Think-Model-Card.pdf) 版本信息。竞赛旧文不在本批重写。

## 原始声明的三个限定

2025 年 8 月 1 日开始面向 Google AI Ultra 用户提供的版本，是参加数学奥林匹克的研究模型的变体。作者把两个版本放在同一段中比较：竞赛版求解复杂数学题可用数小时，应用版为日常交互缩短等待时间；应用版在 2025 年 IMO 题上的**内部测试**达到铜牌档。少量数学家获邀试用的是更完整的竞赛版本。把“金牌水平”直接写到当天应用版上，会同时换掉模型、时间预算和评价场景。

## 为什么延长推理和并行推理不能互换？

发布文描述并行探索多种假设、给予更长推理时间，并通过强化学习鼓励使用这些路径。前者可能增加候选多样性，后者可以加深某条路径的论证。若没有可靠的筛选，增加候选只会带来更多需要检查的答案。文章没有把这三项改变拆成等预算对照，因此不能从整机成绩推出其中某项的贡献。

应用端还可以使用代码执行与搜索。若要比较另一个模型是否有同样能力，至少应同时冻结题目、可用工具、总时间、候选次数与最终判分标准。网页设计演示支持“能够生成并改进一个示例”，不能代替跨任务质量测量。

## 和后续竞赛怎样接起来？

[9 月 ICPC 报告](https://deepmind.google/blog/gemini-achieves-gold-medal-level-at-the-international-collegiate-programming-contest-world-finals/) 又使用了进阶版本，任务变为程序自动判题。数学证明与程序判题对可验证性的要求不同。把三个版本分别登记，才能讨论哪些效果可能下放到产品，哪些仍依赖研究预算。
