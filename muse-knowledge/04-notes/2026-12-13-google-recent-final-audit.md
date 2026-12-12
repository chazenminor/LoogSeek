# Google 近期技术博客｜2026-11-24 至 12-12

**20 个主题，13 份核读稿，7 项仅留元数据。** G01–G09 对应原交接的九项，八篇成稿；G07 是产品公告。G10–G14 是两个实验室目录中补出的五项；G15–G20 是额外筛选的官方开发者主题。编号仅用于本批核查，不替换历史索引。

## 计数方法

复核 [Google Research 11 月](https://research.google/blog/2026/11/)和 [12 月](https://research.google/blog/2026/12/)月档，窗口内分别 2、4 项；[DeepMind 新闻](https://deepmind.google/blog/)按落地页首发日筛出 8 项，转去 Google AI 的文章只算一次。两者共 14 项。另从 [Google Developers](https://developers.googleblog.com/en/search/?technology_categories=AI)选取公开方法和相关发布。开发者补充按相关性取样，不是整个 Google 产品、云或安全博客全集。

同一系列的两篇 Ironwood MoE 文章共用一次训练基准，合并为 G15；MedGemma 的端侧说明并入 G12。CANOS 的同一篇发布保留两条研究证据。按上述口径，20 个主题对应 22 篇纳入的官方博客页面，作者论文及白皮书不叠加。日期为 2026 年月日；核读指正文及指定图表或相关论文章节，不声称所有附录均已通读或结果已复现。

| 本批号 | 首发 | 官方来源 | 状态及理由 |
|---|---|---|---|
| G01 | 11-25 | [可验证的社会推理](https://research.google/blog/verifiable-social-reasoning-for-llm-assistants/) | [核读稿](../05-lab-reports/google/2026-11-25-verifiable-social-reasoning.md) · 论文 §3、图 4。24,000 次人类标注，不能写成 24,000 个个案。 |
| G02 | 11-30 | [GenFocal](https://research.google/blog/bringing-climate-risk-into-focus-with-genfocal/) | [核读稿](../05-lab-reports/google/2026-11-30-genfocal-climate-distributions.md) · 博客正文和图注。论文出版页未取到，不把分布相似当逐日预测。 |
| G03 | 12-01 | [文献整理与引文核验](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/) | [核读稿](../05-lab-reports/google/2026-12-01-antigravity-curation-citation.md) · 核到白皮书图 3。无技能时两组只有 11 项，其他组 12 项。 |
| G04 | 12-02 | [Gemini 4 Live 与同传](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) | [核读稿](../05-lab-reports/google/2026-12-02-gemini-live-latency.md) · 两项产品合为一次发布；起始延迟与任务完成分开。 |
| G05 | 12-04 | [Commitment tuning](https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales/) | [核读稿](../05-lab-reports/google/2026-12-04-commitment-tuning-garl.md) · 升级原卡，复查 v4 表 1、2。博客、预印本及修订不另计。 |
| G06 | 12-08 | [WMO 洪水预报试点](https://research.google/blog/global-models-local-rivers-our-flood-forecasting-pilot-with-the-wmo/) | [核读稿](../05-lab-reports/google/2026-12-08-wmo-flood-forecast.md) · 四国 279 个站点；本地业务系统的分提前量比较来自捷克。 |
| G07 | 12-08 | [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) | 仅元数据 · 展示为主，12-09 更新不另计。分层编辑示例不足以给出保真成功率。 |
| G08 | 12-10 | [Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) | [核读稿](../05-lab-reports/google/2026-12-10-gemini-transcribe-comparability.md) · 区分实时与预录、模型支持范围与评测范围。 |
| G09 | 12-11 | [CANOS 两项研究](https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/) | [核读稿](../05-lab-reports/google/2026-12-11-canos-evidence-boundaries.md) · 单篇发布，两个子研究。仅核离线评价，不叠加百分比。 |
| G10 | 11-25 | [Antigravity 质谱评测](https://deepmind.google/blog/interpreting-mass-spectra-with-google-antigravity/) | [核读稿](../05-lab-reports/google/2026-11-25-antigravity-mass-spec-evaluation.md) · 只看图 5 的基准边界：已入库的 100 个样本，各三次；非未知对象的普遍识别率。 |
| G11 | 12-01 | [CellGemma](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) | 仅元数据 · 只记 DeepMind 转引的首发页、日期与标题，不展开技术操作。 |
| G12 | 12-03 | [MedGemma 2](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/)、[续文](https://developers.googleblog.com/en/bringing-health-ai-to-the-edge-with-medgemma-2/) | [核读稿](../05-lab-reports/google/2026-12-03-medgemma-2-benchmark-boundaries.md) · 合并 12-08 端侧补充；量化版本不能直接沿用未对齐的成绩。 |
| G13 | 12-10 | [AlphaFold Kinome](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/) | 仅元数据 · 仅收官方题录，不展开技术操作。 |
| G14 | 12-11 | [AI 眼筛十年回顾](https://research.google/blog/10-years-from-a-landmark-paper-to-one-million-ai-eye-screenings/) | 仅元数据 · 超百万次是累计筛查量，不是独立患者数；旧研究回顾不新计验证队列。 |
| G15 | 11-30 | [Ironwood MoE 扩展](https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-1-scaling-to-8k-chips/)、[续文](https://developers.googleblog.com/en/benchmarking-moe-training-on-ironwood-part-2-pursuing-peak-performance/) | [核读稿](../05-lab-reports/google/2026-11-30-ironwood-moe-scaling.md) · 合并 12-02 第二篇；达到基准目标的时间不等于完整预训练。 |
| G16 | 12-08 | [JAX/XLA 注意力算子](https://developers.googleblog.com/en/optimizing-splash-attention-with-jax-and-xla-on-ironwood-tpu-v7x/) | [核读稿](../05-lab-reports/google/2026-12-08-splash-attention-jax-xla.md) · 单配置收益与 20 组几何均值拆分。 |
| G17 | 12-08 | [端侧结构化决策](https://developers.googleblog.com/en/on-device-structured-decisions-in-google-ai-edge-gallery/) | 仅元数据 · 系统托管与跨平台两种集成路径；演示非独立性能比较。 |
| G18 | 12-07 | [跨周代理评估](https://developers.googleblog.com/en/evaluating-personal-ai-agents-with-longitudinal-simulation/) | [核读稿](../05-lab-reports/google/2026-12-07-longitudinal-agent-evaluation.md) · 合成案例与状态回放；不是用户实测。 |
| G19 | 12-09 | [Kotlin ADK 2.0](https://developers.googleblog.com/en/announcing-adk-for-kotlin-20-graph-based-workflows-and-production-ready-agents-for-the-jvm/) | 仅元数据 · 框架更新，声明图式编排能力，不作性能证据。 |
| G20 | 12-03 | [Eclipse 集成](https://developers.googleblog.com/en/bringing-google-antigravity-to-your-eclipse-ide/) | 仅元数据 · 开发工具入口公告，不能证明模型能力提升。 |

## 最有用的三组跨文对照

- **G03 ↔ G10：** 专门工具能减少检索失误，却不能把资料库没有覆盖的对象变成已验证答案。对照时分别核对有没有收录、有没有完成、完成后对不对。
- **G01 ↔ G18：** 对模拟代理的判断必须限定当时可见的信息。模拟器有完整真值，并不保证对话里已经提供足够线索。
- **G15 ↔ G16：** 前者衡量达到验证目标的训练时间，后者只测一个算子。硬件相同不意味着可以把两个加速比相乘。
