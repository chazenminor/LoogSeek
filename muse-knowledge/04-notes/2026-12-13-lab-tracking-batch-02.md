# LoogSeek 三家公司技术报告｜第 2 个 30 篇批次

> ID：MK-20261213-NT-010 · 创建：2026-12-13
> 承接[第 1 批](2026-12-13-lab-tracking-batch-01.md)；本批不替远端发布作证明。

本批新增正式报告 30 篇：Anthropic 7、OpenAI 5、Google 18。累计正式报告由 300 增至 330。逐项来源审计、索引、非实证文章及技术分节在对应页面注明证据级别；同项工作不因有多篇公告而重复计数。

- Anthropic：[旧系统卡逐项核查](2026-12-13-anthropic-system-cards-audit.md)按 17 索引行、20 卡片计。三篇正式稿只精读指出的技术问题，不等于整张卡逐页审查。近期窗口的九篇研究稿已补齐，非研究公告不算。
- OpenAI：[历史 45 项的第一轮判定](2026-12-13-openai-historical-audit.md)及[近期窗口处置](2026-12-13-openai-recent-disposition.md)分别计，不把公开政策提议当效果研究；历史仍有逐篇精读工作。
- Google：[历史 #102–130 审计快照](2026-12-13-google-historical-middle-audit.md)保留当时的待续标记；本表可用于核对后续新增的逐篇记录。#78 与 #87 记录为同代入口差异、#100 是 #118 的早期预览、#98 是总览，未另编号。#72–101、#102–130 余项，#131–227 未编号项及近期官方来源继续逐条收尾。

## Anthropic

| Source index | Stable ID | Report |
|---|---|---|
| #81 | LR-138 | [代理为什么提前交卷？Haiku 4.5 把上下文余量变成了决策信息](../05-lab-reports/anthropic/2025-10-15-haiku-4-5-context-budget.md) |
| #88 | LR-139 | [同一张 ARC 成绩图，测试集换了，结论还能沿用吗？](../05-lab-reports/anthropic/2025-11-24-opus-4-5-arc-splits.md) |
| #100 | LR-140 | [多代理多出的 8.1 分，能归因于分工吗？](../05-lab-reports/anthropic/2026-02-17-sonnet-4-6-browsecomp-revisions.md) |
| 增量窗口 | LR-141 | [使用多久、为何使用、觉得自己还能做什么：拆开 Claude 用户追踪调查](../05-lab-reports/anthropic/2026-12-02-wellbeing-ai-use.md) |
| 增量窗口 | LR-142 | [同一天的三个比例：美国中期选举期间，Claude 用户问了什么？](../05-lab-reports/anthropic/2026-12-03-2026-midterms.md) |
| 增量窗口 | LR-143 | [AI 研发会持续加速吗？拆开 216 组情景、三条反例和一个主观判断](../05-lab-reports/anthropic/2026-12-10-acceleration-in-ai-capabilities.md) |
| 增量窗口 | LR-144 | [49 万人说了什么？从开放访谈到可复核的 AI 需求地图](../05-lab-reports/anthropic/2026-12-10-your-thoughts-on-ai.md) |

## Openai

| Source index | Stable ID | Report |
|---|---|---|
| #8 | LR-286 | [GPT-4o mini：价目表和基准表之间差了一项什么证据？](../05-lab-reports/openai/2024-07-18-gpt-4o-mini.md) |
| #12 | LR-287 | [Fine-tuning now available for GPT-4o / 微调能改善软件交付吗？](../05-lab-reports/openai/2024-08-20-gpt-4o-fine-tuning.md) |
| #17 | LR-288 | [Introducing the Realtime API / “能打断”的语音助手到底改变了什么？](../05-lab-reports/openai/2024-10-01-realtime-api.md) |
| 增量窗口 | LR-289 | [People must remain in control of the future（能否给不同实验室设一道可比较的能力门槛？）](../05-lab-reports/openai/2026-11-30-people-must-remain-in-control-of-the-future.md) |
| 增量窗口 | LR-290 | [Update-aware reasoning in an internal OpenAI model（模型谈到“以后会学到什么”，究竟能证明什么？）](../05-lab-reports/openai/2026-12-08-update-aware-reasoning.md) |

## Google

| Source index | Stable ID | Report |
|---|---|---|
| #72 | LR-479 | [Taking a responsible path to AGI / 能力到了什么水平，与什么条件下可以部署，是两个问题](../05-lab-reports/google/2025-04-02-taking-a-responsible-path-to-agi.md) |
| #80 | LR-480 | [Start building with Gemini 2.5 Flash / 推理预算是上限，不是每道题的固定开销](../05-lab-reports/google/2025-04-17-start-building-with-gemini-25-flash.md) |
| #88 | LR-481 | [Music AI Sandbox, now with new features and broader access / 生成一段新音乐和接好下一小节是两种任务](../05-lab-reports/google/2025-04-24-music-ai-sandbox-new-features.md) |
| #90 | LR-482 | [Amplify Initiative: Localized data for globalized AI / 如果问题一开始就没被采到，翻译再好能补回来吗？](../05-lab-reports/google/2025-05-02-amplify-initiative-localized-data-for-globalized-ai.md) |
| #91 | LR-483 | [Build rich, interactive web apps with an updated Gemini 2.5 Pro / 网页偏好提高 147 Elo，能推出更可靠的程序吗？](../05-lab-reports/google/2025-05-06-gemini-25-pro-preview-io-edition.md) |
| #92 | LR-484 | [Making complex text understandable: Minimally-lossy text simplification with Gemini / 改写得更易读，原文里的限制条件还在吗？](../05-lab-reports/google/2025-05-06-minimally-lossy-text-simplification-with-gemini.md) |
| #96 | LR-485 | [Deeper insights into retrieval augmented generation: The role of sufficient context / 检索结果很相关，为什么仍然不够回答？](../05-lab-reports/google/2025-05-14-rag-the-role-of-sufficient-context.md) |
| #104 | LR-486 | [Gemini Diffusion：每秒生成 1,479 个 token，写一条短消息也快吗？](../05-lab-reports/google/2025-05-20-gemini-diffusion.md) |
| #99 | LR-487 | [Fuel your creativity with new generative media models and tools / 声音生成、镜头控制和素材管理，谁在解决哪一层问题？](../05-lab-reports/google/2025-05-20-generative-media-models-io-2025.md) |
| #101 | LR-488 | [SynthID Detector — a new portal to help identify AI-generated content / 内容来源的证据，能不能直接证明内容真假？](../05-lab-reports/google/2025-05-20-synthid-detector-portal.md) |
| #118 | LR-489 | [Gemma 3n：E2B 为何有 50 亿参数？](../05-lab-reports/google/2025-06-26-gemma-3n-developer-guide.md) |
| #125 | LR-490 | [Gemini Deep Think 的 IMO 35 分，谁验证了什么？](../05-lab-reports/google/2025-07-21-deep-think-imo.md) |
| #127 | LR-491 | [Aeneas 解读古铭文：提供平行文本和直接给答案，哪一步帮到了历史学家？](../05-lab-reports/google/2025-07-23-aeneas-inscriptions.md) |
| #130 | LR-492 | [AlphaEarth Foundations：十米网格、一年信息，以及“误差降低 24%”的条件](../05-lab-reports/google/2025-07-30-alphaearth-foundations.md) |
| #146 | LR-493 | [Quantum Echoes：把量子优势、可核验性与应用分开](../05-lab-reports/google/2025-10-22-quantum-echoes-verifiable-advantage.md) |
| #153 | LR-494 | [SIMA 2：同一世界的新任务，不等于从未见过的世界](../05-lab-reports/google/2025-11-13-sima-2-embodied-generalization.md) |
| #162 | LR-495 | [FACTS Benchmark Suite：一个事实性分数掩盖了什么？](../05-lab-reports/google/2025-12-09-facts-benchmark-suite.md) |
| #171 | LR-496 | [D4RT：把重建变成点查询，谁支付固定成本？](../05-lab-reports/google/2026-01-22-d4rt-dynamic-reconstruction.md) |
