# Gemini 2.5 Computer Use：网页任务的分母为什么会从 643 变成 559？

> ID: MK-20261213-LR-529 | Version: v1.0 | Created: 2026-12-13


> 原索引：Google #143 · 2025-10-07 · [官方原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-computer-use-model/)
> 阅读范围：发布文、[评测补充说明](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf) 的三类环境；[同日模型卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Computer-Use-Model-Card.pdf) 作为 #144 归并。未运行在线任务。

## 活网页不是静态试卷

旧题可能要求查询已经过去的日期，也可能依赖已下线的页面。评测补充说明写明，WebVoyager 原有 643 条任务，调整日期、剔除仍不可完成的任务后保留 559 条。两者相差 84 条，约占原数 13.1%。这 84 条不是模型失败次数，也不能据此计算模型原始成功率。

若退场任务集中在特定网站或高难操作，剩余分数就会发生选择偏移。另一套方法即使也叫 WebVoyager，若没有使用相同题单和采集时点，分数差异就可能混入网站变化与任务选择的影响。

## 三种环境并不只差屏幕大小

Online-Mind2Web 要求从规定网站开始，不能直接换到另一个站点完成近似目标。WebVoyager 涉及前述时效修订。AndroidWorld 则让模型转到移动交互，报告使用 Pixel 6 模拟器与 Android 13。文章明确称模型主要针对浏览器优化，还没有针对桌面操作系统级控制充分优化。不能把手机模拟器或网页结果直接外推到桌面应用。

发布页汇合厂商自报、Browserbase 评测与 Google 自测。关于质量与时延同时领先的说法，正文限定为 Browserbase 框架下的 Online-Mind2Web。页面还标出演示按三倍速播放，观看时长不能作实测响应时间。

## 怎样把结果做得可比较？

每轮冻结题目列表和可完成性判据，保留移除理由；报告同一批任务上的完整成功率、失败前耗时和成功条件下耗时。若只比较成功样本的速度，提前放弃复杂任务的系统反而可能显得更快。评价的最小单位应是被验收的完整任务，而不是一次界面动作。
