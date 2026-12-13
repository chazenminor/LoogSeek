# 机器人知道下一步，也知道上一步真的完成了吗？

> ID: MK-20261213-LR-544 | Version: v1.0 | Created: 2026-12-13


> Google 历史索引 #200 · 发布：2026-07-30 · [原文：Introducing Gemini Robotics ER 2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-robotics-er-2/)
> 2026-12-12 UTC 核对：Gemini Robotics ER 2 的任务编排和时间评估；对读 #184、199、217、222 发布正文与部分图注。未逐帧审查演示，未在硬件上复测。

## 一、问题：动作、判断与完成是三件事

一只手把绳子绕过礼盒，看起来像在打结。下一瞬绳子松开时，单帧里曾经出现过的蝴蝶结形状不能证明礼盒最终系好。任务规划者既要选取适当动作，又要判断动作造成的状态是否真的出现、是否保持。这是高层时间推理和底层动作执行不同的地方。

## 二、如何读同日发布的两个型号

[#199 Gemini Robotics 2](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/) 讨论从全身到手指的动作与控制。#200 ER 2 是上层视觉语言推理者，负责观察、分步、调度动作或导航能力、追踪是否要重试。把能规划和能执行合并成一个分数，无法知道瓶颈究竟在哪。

原文 Advancing physical agentic capabilities 以真实动作模型、仿真动作模型、人类远程操作三种执行条件对照 ER 1.6 与 ER 2。作者称三个条件下 ER 2 的编排结果都更好。远程操作可以帮助分辨瓶颈，但加入人的判断后结果不再是全自主达成率。未读取图中各组精确误差，不能将该陈述换成统一提升幅度。

## 三、两个看似相近的时间指标

| 原文定位 | 测量什么 | 不能据此推出什么 |
|---|---|---|
| Continuous progress classification | 每帧被分进五档进度，每档 20%，准确率 57.4%。 | 不能称为 57.4% 的完整任务成功；接近边界的误分与完全看反也未分开。 |
| Precision moment-finding | 寻找关键时刻，报告准确率 91.3%、平均绝对时间偏差 0.96 秒。 | 时间定位误差不是设备响应延迟。未核对命中容差和尾部误差，不能保证每个事件都在一秒内识别。 |

两项一个覆盖全过程，一个定位关键帧，难度、样本单位和标签都不同。91.3% 与 57.4% 的差不能解释为某一代模型提高了 33.9 个百分点。

## 四、如何沿着五篇文章看演进

- [#184 ER 1.6](https://deepmind.google/blog/gemini-robotics-er-1-6/) 的重点是空间指向、成功检测与仪表阅读。ER 2 增加用原始视频检测中途失误的能力，将仪表扩展到十种类型。任务变宽后，跨代结果需要对齐测试集。
- #199 的多指手示例中，同一 Apollo 配置下拧上灯泡与拧下灯泡的结果分别为 36% 和 92%（网页图像说明）。动作名称看似互逆，但成功条件和接触约束并不对称。
- [#217 Gemini 4 Argon for Robotics](https://developers.googleblog.com/en/gemini-4-argon-for-robotics/) 展示通用推理模型应用于物理理解和仿真等开发环节。问答成绩不是机器人闭环操作成绩。
- [#222 Robotics 2.5](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) 报告覆盖 200 种任务，并单列生产线汽车零件取放概念验证的 96% 成功率。96% 不适用于整个 200 任务集合，200 也不是该现场试验的分母。

## 五、点评

实际复核可以把同一段操作中的每一步分别标记为执行失败、错误宣告成功、完成后多余重试。若系统很擅长找某一帧，却总在暂时成功后误判结束，就应检验成功状态能否持续，而非只追求更细的时间戳。上述三分类是分析建议，文中没有给出完整分解。
