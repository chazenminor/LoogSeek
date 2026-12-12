# LoogSeek 三家公司技术报告｜第 1 个 30 篇批次

> ID：MK-20261213-NT-008 · 创建：2026-12-13
> 统计基线：远端此前的提交 `e606391e` 共 270 份编号稿。本文不记录推送是否已达远端，发布以 Git 远端提交为准。

本批包含[上轮交接](2026-12-13-lab-tracking-handoff.md)的 8 篇与下表新增 22 篇，共 30 篇不同的正式报告；新增后全库 300 篇。Anthropic 8 篇、OpenAI 9 篇、Google 13 篇为本批新增数（含上轮），短注、来源核对与台账不计。编号不表示原始发布日期的全局排序。

- 历史名单与近期名单是不同分母：历史盘点沿用 2026-11-23 冻结索引，增量核读范围截至 2026-12-12。继续清理这两套名单，不据本批认定三家公司已经全量覆盖。
- [Anthropic 历史补读判定](2026-12-13-anthropic-archive-continuation.md)所列系统卡以版本关系另核。新近研究记录按原文研究单元统计，不把转载和论文自动重复入档。
- Google 先完成源链接已核、证据明确的专题；#72–101 的其余稿和 #131 之后未入本批的历史记录仍继续处理。OpenAI 历史上被跳过的发布稿按是否新增独立技术证据决定入档，而不是把 45 项统统补成精读。
- 结项时，每一条须归至精读、并入、仅索引、来源受限或明确排除；这五种状态不能相互替代。

## Anthropic

| Source index | Stable ID | Report |
|---|---|---|
| #18 | LR-132 | [重构得更准，就找到了更好的特征吗？](../05-lab-reports/anthropic/2024-06-28-sae-reconstruction-and-density.md) |
| #22 | LR-133 | [模型说得出一个词义，能预测它什么时候出现吗？](../05-lab-reports/anthropic/2024-09-06-sae-interpretability-evaluation.md) |
| #24 | LR-134 | [哪个注意力头把星期三推进到星期四？](../05-lab-reports/anthropic/2024-10-01-successor-heads-four-tests.md) |
| 增量窗口 | LR-135 | [能预测下一版模型，不等于能给它划上限：预训练损失的两种用途](../05-lab-reports/anthropic/2026-12-04-measuring-capabilities-pacing-frontier.md) |
| 增量窗口 | LR-136 | [一颗天体，两次找到：从公开巡天档案到矮行星候选体](../05-lab-reports/anthropic/2026-12-08-new-dwarf-planet-hidden-in-public-data.md) |
| 增量窗口 | LR-137 | [多个智能体何时该共享信息，何时该各自判断？](../05-lab-reports/anthropic/2026-12-09-multi-agent-governance.md) |

## Openai

| Source index | Stable ID | Report |
|---|---|---|
| #15 | LR-279 | [OpenAI o1-mini：小模型的专门化，换来了什么？](../05-lab-reports/openai/2024-09-12-openai-o1-mini.md) |
| #18 | LR-280 | [Introducing vision to the fine-tuning API / 视觉微调：一张截图能改变多少任务结果？](../05-lab-reports/openai/2024-10-01-vision-fine-tuning.md) |
| #31 | LR-281 | [OpenAI o3-mini：同名模型的 39% 和 61%，在比较什么？](../05-lab-reports/openai/2025-01-31-openai-o3-mini.md) |
| 增量窗口 | LR-282 | [Searching for distant planets with Astra（四条变暗的曲线，算几次独立发现？）](../05-lab-reports/openai/2026-11-24-searching-for-distant-planets-with-astra.md) |
| 增量窗口 | LR-283 | [The demand for frontier intelligence（模型更强，企业就一定更愿意用吗？）](../05-lab-reports/openai/2026-12-02-the-demand-for-frontier-intelligence.md) |
| 增量窗口 | LR-284 | [How we measure alignment（能排出模型名次，为什么仍估不准真实失败率？）](../05-lab-reports/openai/2026-12-03-how-we-measure-alignment.md) |
| 增量窗口 | LR-285 | [How Mazda and OpenAI are rethinking automotive design with Astra（车头改善了，整车阻力为什么反而上升？）](../05-lab-reports/openai/2026-12-09-mazda-openai-automotive-design-astra.md) |

## Google

| Source index | Stable ID | Report |
|---|---|---|
| #79 | LR-470 | [DolphinGemma: How Google AI is helping decode dolphin communication / 机器听到了一声“马尾藻”，海豚真的在要马尾藻吗？](../05-lab-reports/google/2025-04-14-dolphingemma.md) |
| #83 | LR-471 | [A new hybrid platform for quantum simulation of magnetism / 在哪个时刻测量，决定了看见怎样的临界标度](../05-lab-reports/google/2025-04-21-a-new-hybrid-platform-for-quantum-simulation-of-magnetism.md) |
| #97 | LR-472 | [AlphaEvolve: A Gemini-powered coding agent for designing advanced algorithms / 能自动评分的问题，离可验证的发现还有多远？](../05-lab-reports/google/2025-05-14-alphaevolve-algorithm-discovery.md) |
| #106 | LR-473 | [ACT：追问能否改变最后的答案？](../05-lab-reports/google/2025-06-03-act-clarification.md) |
| #108 | LR-474 | [R2‑D2：省下高分辨率模拟，换来多少气候不确定性信息？](../05-lab-reports/google/2025-06-05-r2d2-downscaling.md) |
| #109 | LR-475 | [行程规划：为什么需要模型先提案、优化器再调度？](../05-lab-reports/google/2025-06-06-trip-planning.md) |
| #117 | LR-476 | [MUVERA：先压缩候选搜索，再恢复多向量评分](../05-lab-reports/google/2025-06-25-muvera-retrieval.md) |
| #119 | LR-477 | [REGEN：模型真的听懂了用户，还是读到了一条目标提示？](../05-lab-reports/google/2025-06-27-regen-recommendations.md) |
| #120 | LR-478 | [Google Maps 的合乘车道 ETA：没有车道标签，怎样判断预测变准了？](../05-lab-reports/google/2025-06-30-hov-specific-eta.md) |
