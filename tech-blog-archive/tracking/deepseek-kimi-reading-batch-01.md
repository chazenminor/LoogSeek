# DeepSeek 与 Kimi：首批精读清单 | DeepSeek and Kimi Reading Queue

这张表冻结 30 个公开原始研究单元，两家各 15 个。原发布的 30 篇以短证据卡为主，不应标为完整精读。原链接和稳定 ID 保留，现逐篇回到作者原文重写；进度见[精读质量复核 | Deep Reading Quality Review](reading-quality-review.md)。此清单不代表官博或两家公司全部历史。Moonshot AI 联合署名且由官方项目组托管的 TCSExam 放在 Kimi 方向，但不标作 Kimi 模型发布。

| 队列 ID | 公司 / Lab | 原始论文或报告 / Primary source |
|---|---|---|
| DS01 | DeepSeek | [DeepSeekMoE](https://arxiv.org/abs/2401.06066) |
| DS02 | DeepSeek | [DeepSeekMath](https://arxiv.org/abs/2402.03300) |
| DS03 | DeepSeek | [DeepSeek-V2](https://arxiv.org/abs/2405.04434) |
| DS04 | DeepSeek | [Auxiliary-Loss-Free Load Balancing](https://arxiv.org/abs/2408.15664) |
| DS05 | DeepSeek | [DeepSeek-V3](https://arxiv.org/abs/2412.19437) |
| DS06 | DeepSeek | [DeepSeek-R1](https://arxiv.org/abs/2501.12948) |
| DS07 | DeepSeek | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| DS08 | DeepSeek | [DeepSeek-V3 Hardware Reflections](https://arxiv.org/abs/2505.09343) |
| DS09 | DeepSeek | [DeepSeek-OCR](https://arxiv.org/abs/2510.18234) |
| DS10 | DeepSeek | [DeepSeekMath-V2](https://arxiv.org/abs/2511.22570) |
| DS11 | DeepSeek | [DeepSeek-V3.2](https://arxiv.org/abs/2512.02556) |
| DS12 | DeepSeek | [mHC](https://arxiv.org/abs/2512.24880) |
| DS13 | DeepSeek | [Engram](https://arxiv.org/abs/2601.07372) |
| DS14 | DeepSeek | [DeepSeek-V4](https://arxiv.org/abs/2606.19348) |
| DS15 | DeepSeek | [DeepSeek-V4.1-Flash](https://arxiv.org/abs/2609.19969) |
| KM01 | Kimi / Moonshot AI | [Mooncake](https://arxiv.org/abs/2407.00079) |
| KM02 | Kimi / Moonshot AI | [Kimi k1.5](https://arxiv.org/abs/2501.12599) |
| KM03 | Kimi / Moonshot AI | [MoBA](https://arxiv.org/abs/2502.13189) |
| KM04 | Kimi / Moonshot AI | [Muon](https://arxiv.org/abs/2502.16982) |
| KM05 | Kimi / Moonshot AI | [Kimi-VL](https://arxiv.org/abs/2504.07491) |
| KM06 | Kimi / Moonshot AI | [Kimina-Prover Preview](https://arxiv.org/abs/2504.11354) |
| KM07 | Kimi / Moonshot AI | [Kimi-Audio](https://arxiv.org/abs/2504.18425) |
| KM08 | Kimi / Moonshot AI | [Kimi K2](https://arxiv.org/abs/2507.20534) |
| KM09 | Kimi / Moonshot AI | [Kimi Linear](https://arxiv.org/abs/2510.26692) |
| KM10 | Kimi / Moonshot AI | [Kimi K2.5](https://arxiv.org/abs/2602.02276) |
| KM11 | Kimi / Moonshot AI | [WorldVQA](https://arxiv.org/abs/2602.02537) |
| KM12 | Kimi / Moonshot AI | [Attention Residuals](https://arxiv.org/abs/2603.15031) |
| KM13 | Kimi / Moonshot AI | [Kimi K3](https://arxiv.org/abs/2607.24653) |
| KM14 | Kimi / Moonshot AI | [PerceptionBench](https://arxiv.org/abs/2607.24957) |
| KM15 | Kimi / Moonshot AI | [TCSExam](https://moonshotai.github.io/TCSExam/paper/tcsexam.pdf) |

## 去重与边界 | Deduplication

- [DeepSeek 官方更新](https://api-docs.deepseek.com/updates/)只当来源线索；V4.1-Flash 发布、初稿及 Flash-1017 的关系不算三篇。R1 预印本和 Nature 版登记为同研究，V3 技术报告和模型卡也不分开计数。
- [Kimi 官博](https://www.kimi.com/en/blog/)与作者论文有重叠，也并不互相覆盖。K2.5 配套 Agent Swarm 博文不另计，检查点升级和纯产品公告不当独立原论文；Kimi Linear、Attention Residuals 从作者论文入口补入。
- 候选不可访问、证据未核或不适合展开时，明确记录阻塞或范围，不因批量目标放宽精读标准。备用候选：[DeepSeek-OCR 2](https://arxiv.org/abs/2601.20552)。

## 入库报告 | Published Reports

| 队列 / Queue | 报告 / Report |
|---|---|
| DS01 | [MK-20261213-LR-569](../lab-reports/deepseek/2024-01-11-deepseekmoe-expert-specialization.md) |
| DS02 | [MK-20261213-LR-566](../lab-reports/deepseek/2024-02-05-deepseekmath-grpo.md) |
| DS03 | [MK-20261213-LR-567](../lab-reports/deepseek/2024-05-07-deepseek-v2-kv-cache.md) |
| DS04 | [MK-20261213-LR-575](../lab-reports/deepseek/2024-08-28-loss-free-load-balancing.md) |
| DS05 | [MK-20261213-LR-559](../lab-reports/deepseek/2024-12-27-deepseek-v3-routing-balance.md) |
| DS06 | [MK-20261213-LR-560](../lab-reports/deepseek/2025-01-22-deepseek-r1-evaluation.md) |
| DS07 | [MK-20261213-LR-576](../lab-reports/deepseek/2025-04-30-deepseek-prover-v2.md) |
| DS08 | [MK-20261213-LR-581](../lab-reports/deepseek/2025-05-14-deepseek-v3-hardware.md) |
| DS09 | [MK-20261213-LR-579](../lab-reports/deepseek/2025-10-21-deepseek-ocr-optical-compression.md) |
| DS10 | [MK-20261213-LR-583](../lab-reports/deepseek/2025-11-27-deepseekmath-v2.md) |
| DS11 | [MK-20261213-LR-585](../lab-reports/deepseek/2025-12-02-deepseek-v3-2-sparse-attention.md) |
| DS12 | [MK-20261213-LR-570](../lab-reports/deepseek/2025-12-31-mhc-residual-stability.md) |
| DS13 | [MK-20261213-LR-574](../lab-reports/deepseek/2026-01-12-engram-conditional-memory.md) |
| DS14 | [MK-20261213-LR-562](../lab-reports/deepseek/2026-04-26-deepseek-v4-long-context.md) |
| DS15 | [MK-20261213-LR-565](../lab-reports/deepseek/2026-09-17-deepseek-v4-1-flash-kv-cache.md) |
| KM01 | [MK-20261213-LR-573](../lab-reports/kimi/2024-06-24-mooncake-serving-slo.md) |
| KM02 | [MK-20261213-LR-572](../lab-reports/kimi/2025-01-22-kimi-k1-5-long2short.md) |
| KM03 | [MK-20261213-LR-577](../lab-reports/kimi/2025-02-18-moba-block-attention.md) |
| KM04 | [MK-20261213-LR-578](../lab-reports/kimi/2025-02-24-muon-scaling.md) |
| KM05 | [MK-20261213-LR-580](../lab-reports/kimi/2025-04-10-kimi-vl.md) |
| KM06 | [MK-20261213-LR-582](../lab-reports/kimi/2025-04-15-kimina-prover-preview.md) |
| KM07 | [MK-20261213-LR-584](../lab-reports/kimi/2025-04-25-kimi-audio.md) |
| KM08 | [MK-20261213-LR-564](../lab-reports/kimi/2025-07-28-kimi-k2-open-agentic-intelligence.md) |
| KM09 | [MK-20261213-LR-568](../lab-reports/kimi/2025-10-30-kimi-linear.md) |
| KM10 | [MK-20261213-LR-561](../lab-reports/kimi/2026-02-02-kimi-k2-5-visual-agentic-intelligence.md) |
| KM11 | [MK-20261213-LR-586](../lab-reports/kimi/2026-01-28-worldvqa.md) |
| KM12 | [MK-20261213-LR-563](../lab-reports/kimi/2026-03-16-attention-residuals.md) |
| KM13 | [MK-20261213-LR-571](../lab-reports/kimi/2026-07-27-kimi-k3-scaling-efficiency.md) |
| KM14 | [MK-20261213-LR-587](../lab-reports/kimi/2026-07-27-perceptionbench.md) |
| KM15 | [MK-20261213-LR-588](../lab-reports/kimi/2026-11-05-tcsexam.md) |
