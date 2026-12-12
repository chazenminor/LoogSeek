# LoogSeek 三家公司技术报告｜第 4 个 30 篇批次

> ID：MK-20261213-NT-019 · 创建：2026-12-13
> 承接[第 3 批](2026-12-13-lab-tracking-batch-03.md)。推送状态，以同名提交是否出现在远端为准。

本批为 Google 增加 30 份正式报告，仓库累计从 360 增至 390。含 Google 历史后段以及近期官方研究与工程报告，不重复编号同一研究的多个版本、公告和卡片。

- Google 历史 #102–130：[结案台账](2026-12-13-google-middle-final-audit.md)，29 条已归为 18 篇正式稿、3 条版本、5 条索引、3 条范围排除。
- Google 历史 #179–227：[逐项来源与处置](2026-12-13-google-late-history-audit.md)，49 条已核对，9 份研究稿、12 条归并、15 条发布记录、13 条仅元数据。
- Google 在 2026-11-24 至 12-12 的四篇已核稿会进入收尾余量。各报告所述结果均限于原始证据范围，不以索引可见性替代全文覆盖。

## Google

| Source index | Stable ID | Report |
|---|---|---|
| #132 | LR-525 | [Gemini 2.5 Deep Think：日常版、数学竞赛版与“金牌”不是一个对象](../05-lab-reports/google/2025-08-01-deep-think-version-boundaries.md) |
| #137 | LR-526 | [Kaggle Game Arena：直播赛冠军为什么不是最终榜首？](../05-lab-reports/google/2025-08-04-kaggle-game-arena-evaluation.md) |
| #142 | LR-527 | [Gemini 与 ICPC：五小时内完成，为何成绩表写 677 分钟？](../05-lab-reports/google/2025-09-17-deep-think-icpc-2025.md) |
| #138 | LR-528 | [Frontier Safety Framework：框架版本、模型评估与风险处置不能混为一层](../05-lab-reports/google/2025-09-22-frontier-safety-framework-versioning.md) |
| #143 | LR-529 | [Gemini 2.5 Computer Use：网页任务的分母为什么会从 643 变成 559？](../05-lab-reports/google/2025-10-07-computer-use-benchmark-denominator.md) |
| #145 | LR-530 | [Veo 3.1 与 Flow：参考图、首尾帧和续写约束的不是同一件事](../05-lab-reports/google/2025-10-15-veo-31-flow-control.md) |
| #151 | LR-531 | [聚变研究中的 AI：从虚拟实验到物理证据还缺哪一步？](../05-lab-reports/google/2025-10-16-fusion-simulation-evidence.md) |
| #147 | LR-532 | [Earth AI：专用工具使哪个指标提高了 64%？](../05-lab-reports/google/2025-10-23-earth-ai-geospatial-evaluation.md) |
| #154 | LR-533 | [WeatherNext 2：单点预报都对，整片区域仍可能错](../05-lab-reports/google/2025-11-17-weathernext-2-marginals.md) |
| #155 | LR-534 | [Gemini 3：同日公布的 Pro 和 Deep Think 分数，哪些可以直接比较？](../05-lab-reports/google/2025-11-18-gemini-3-release-comparability.md) |
| #156 | LR-535 | [Google Antigravity：代理完成任务后，人究竟需要审什么？](../05-lab-reports/google/2025-11-20-antigravity-task-review.md) |
| #157 | LR-536 | [Nano Banana Pro：十四张输入、十四个物体和五个人分别是什么限制？](../05-lab-reports/google/2025-11-20-nano-banana-reference-consistency.md) |
| #168 | LR-537 | [原生语音代理：会调用工具，为什么还可能听不懂被打断的用户？](../05-lab-reports/google/2025-12-12-native-audio-tool-evaluations.md) |
| #164 | LR-538 | [Gemini 3 Flash：快、便宜、少用 token 是三条不同的证据](../05-lab-reports/google/2025-12-17-gemini-3-flash-efficiency.md) |
| #166 | LR-539 | [FunctionGemma：58% 到 85%，改善发生在哪一步？](../05-lab-reports/google/2025-12-18-functiongemma-mobile-actions.md) |
| #167 | LR-540 | [MedASR：同一个语音模型，为什么有两列词错误率？](../05-lab-reports/google/2025-12-18-medasr-decoder-comparison.md) |
| #163 | LR-541 | [Gemma Scope 2：模型内部的“显微镜”到底测到了什么？](../05-lab-reports/google/2025-12-19-gemma-scope-2-interpretability.md) |
| #169 | LR-542 | [MedGemma 1.5：一篇文章中四种“提高”不能排成同一个榜](../05-lab-reports/google/2026-01-13-medgemma-15-metric-boundaries.md) |
| #173 | LR-543 | [Gemini 3 Deep Think：后发布的 3.1 Pro 分数为什么反而低？](../05-lab-reports/google/2026-02-12-gemini-3-deep-think-reasoning.md) |
| #200 | LR-544 | [机器人知道下一步，也知道上一步真的完成了吗？](../05-lab-reports/google/2026-07-30-gemini-robotics-er-2.md) |
| #214 | LR-545 | [主动复看视频：省去的帧里，会不会正好藏着答案？](../05-lab-reports/google/2026-09-01-introducing-agentic-video-in-gemini.md) |
| #221 | LR-546 | [EmbeddingGemma 2：压缩到六分之一，检索还保留多少？](../05-lab-reports/google/2026-10-06-embeddinggemma-2.md) |
| #218 | LR-547 | [Genie 4：画面连贯，为什么还不能证明世界状态连贯？](../05-lab-reports/google/2026-10-27-genie-4-a-new-generation-of-world-simulation.md) |
| 增量窗口 | LR-548 | [约 97% 的识别率，前提是答案已经在库里](../05-lab-reports/google/2026-11-25-antigravity-mass-spec-evaluation.md) |
| 增量窗口 | LR-549 | [能验证的是角色设定，还是对真实意图的判断？](../05-lab-reports/google/2026-11-25-verifiable-social-reasoning.md) |
| 增量窗口 | LR-550 | [GenFocal 生成了 80 个风暴，为什么不能逐个对日期？](../05-lab-reports/google/2026-11-30-genfocal-climate-distributions.md) |
| 增量窗口 | LR-551 | [8,192 片芯片跑了 1.70 分钟，这次“训练”到哪里为止？](../05-lab-reports/google/2026-11-30-ironwood-moe-scaling.md) |
| 增量窗口 | LR-552 | [引文存在、原文支持、数字抄对，是三次不同的核查](../05-lab-reports/google/2026-12-01-antigravity-curation-citation.md) |
| 增量窗口 | LR-553 | [先开口、跟得上、把事办完：实时助手的三只钟](../05-lab-reports/google/2026-12-02-gemini-live-latency.md) |
| 增量窗口 | LR-554 | [MedGemma 2：原模型的评测结果能沿用到手机端吗？](../05-lab-reports/google/2026-12-03-medgemma-2-benchmark-boundaries.md) |
