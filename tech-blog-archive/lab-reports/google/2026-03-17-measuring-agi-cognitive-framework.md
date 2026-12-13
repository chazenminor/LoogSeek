# 给通用智能画一张能力剖面图，为什么不能只报总分？

> ID: MK-20261213-LR-518 | Version: v1.0 | Created: 2026-12-13


> Google 历史索引 #179 · 发布：2026-03-17 · [原文：Measuring progress toward AGI: A cognitive framework](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/measuring-agi-cognitive-framework/)
> Ryan Burnell、Oran Kelly · 配套论文：[Measuring Progress Toward AGI: A Cognitive Taxonomy](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/measuring-progress-toward-agi/measuring-progress-toward-agi-a-cognitive-framework.pdf)。
> 2026-12-12 UTC 核对：博客的分类与三阶段协议，论文第 2–3 节、图 2 及方法局限。未通读分类附录或独立审计比赛题库。

## 一、问题：一项任务会动用多种能力

一名助手能替你整理文献，却在用户改动纳入条件后继续沿用旧表。它可能没有读出新条件，可能提取了错误记忆，也可能理解条件却没有抑制旧计划。单一“完成/未完成”得分难以区分这些原因。这个例子是读者可用的诊断问题，并非文中实验。

## 二、作者的解法：把可观察的能力分开描述

论文将感知、生成、注意、学习、记忆、推理、元认知、执行功能、问题解决和社会认知列作十个候选维度。它按系统能完成什么分类，不要求机器与人共享内部机制。十类是工作假说，并不表明十个维度已经通过因子分析证明相互独立。

博客提出三步：用保留测试集覆盖多类任务；让人类做同样的任务；逐维把模型放回人群分布。论文第 3.2 节有个容易被摘要省掉的限制：建议从至少具有高中同等教育程度的成年人中构造人口结构有代表性的样本。因此所谓人类百分位，首先是这组人的百分位，不代表每个专业群体的极限。

## 三、怎样看图 2：三个模型都是假设对象

[论文第 5–6 页](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/measuring-progress-toward-agi/measuring-progress-toward-agi-a-cognitive-framework.pdf#page=5) 依次展示至少一项低于人群中位数、各项都越过中位数、各项都达极高百分位的剖面。它在教读者怎样读图，没有给出某个 Gemini 系统已经达到的等级。作者列出维度内直接汇总与项目反应理论等备选方案，没有把某种评分方式宣布为已验证标准。

还有一个统计陷阱：在记忆上超过一半人、在推理上也超过一半人，不等于在两项上同时超过同一半人。两次比较中被超过的人可能并不相同。要声称对一个具体人群的综合支配，必须知道同一个体的多维成绩联合分布。

## 四、点评与可验证的下一步

回到文献例子，可以让相同题目在“条件始终可见”“条件要从历史取回”“中途规则改变”三个版本下重复。若只在第三版退化，就比泛泛说记忆不足多了一层辨别力。仍需控制题干长度、工具权限、响应时间和抽样波动。论文将任务质量、构念效度和随机性分别列为不确定性来源；这些控制就是把三类不确定性落实到试题。

**结论：** 这是一份测量设计提案，不是 AGI 认证，也没有推出完成日期。配套 Kaggle 活动在征集评测，不能当作分类框架已经获得外部效度验证。
