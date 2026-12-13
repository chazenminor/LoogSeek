# Fuel your creativity with new generative media models and tools / 声音生成、镜头控制和素材管理，谁在解决哪一层问题？

> ID: MK-20261213-LR-487 | Version: v1.0 | Created: 2026-12-13


> 日期：2025-05-20 · 总索引第 99 项
> 官方链接：[Google 原文](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)
> 阅读范围：核对发布文章中 Veo、Imagen、Lyria、Flow 的功能归属与开放状态。未观看入选样片、试听音乐或测试生产工具。
> 一句话定性：Veo 3 的新增点是生成带声音的视频；同日许多可控编辑功能其实写在 Veo 2 一节。Flow 又属于组织制作流程的工具，不能把三者的能力全部算给一个新模型。

## 一、把一段成片拆回制作环节

| 层次 | 当日公告描述 | 适合独立检查的量 |
|---|---|---|
| Veo 3 | 同时生成画面、环境声音和对白 | 声音事件能否与动作对齐，多人对白是否错配 |
| Veo 2 更新 | 参考图、镜头控制、画面扩展、物件增删 | 修改指定对象后，其他主体与前后帧是否保持 |
| Imagen 4 | 多种宽高比，最高 2K，强调纹理和文字表现 | 小字的实际拼写与局部细节，不只看整体美感 |
| Flow | 串联 Veo、Imagen 与 Gemini，集中管理角色、地点、物件和风格 | 跨镜头连续性、候选淘汰次数和人工修订时间 |

第三列是建议的评估方式，原博没有公布成套对照数字。同步生成声音能减少事后配对的工序，也增加了另一类失败：视觉事件完全合理，声音却早半拍，或者错误地来自另一个角色。只评价静帧无法捕捉它。

## 二、入口开放与功能开放不等价

发布当日，Flow 在美国向 Google AI Pro 和 Ultra 订阅者开放；Veo 3 的消费端入口则写明美国 Ultra 用户，另列企业 Vertex AI。Veo 2 的参考图与镜头控制当时已进入 Flow，其他新功能进入 Vertex AI API 仍用将来时。所谓快至 Imagen 3 十倍，说的是计划推出的 Imagen 4 快速变体，不是所有已开放版本的平均速度。

音乐部分也有相同的归档问题。[4 月的 Sandbox 更新](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/) 已介绍 Lyria 2 和 Lyria RealTime。5 月强调前者进入 Shorts 与 Vertex AI，后者进入 API 和 AI Studio。渠道扩展值得记录，不是又创造了两种模型。

## 三、怎样避免把工具收益误认成模型收益

同一脚本可以先固定素材，只换视频生成版本，比较画面与声音；再固定模型，比较是否使用统一素材管理界面。第一组针对生成质量，第二组针对流程效率。若只看一段由创作者精心筛选的成片，无法判断改进出在模型、选片还是后期组织。
