# Google 历史索引 #102–130 ｜本批判定与来源

**29 项 = 6 篇已读成稿 + 19 项后续 + 1 项合并跟踪 + 3 项范围排除。** 无整项因来源不可达而删除；#106 博客已读、论文 PDF 未通，分别记账。已读表示通读对应官方博客，是否交叉核读论文见各稿末尾，不代表做了独立复现。其余为元数据核对或筛选，附在单页后的问题不是已经得出的结论。

日期均为 2025 年官方文章首发日，按原行号排列，故 #121–123 补到具体日后时间顺序有回跳。无单独链接的排除项沿用原索引元数据；#112 日期另见 [Google Research 六月月档](https://research.google/blog/2025/06/)。不变更主表行号，不分配新编号。

| # | 月日 | 官方单页或元数据 | 判定 | 证据边界 / 接续点 |
|---|---|---|---|---|
| 102 | 05-20 | Gemini 安全公告 | 范围排除 | 仅保留原索引元数据，不展开技术内容。 |
| 103 | 05-20 | [通用助手愿景](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-universal-ai-assistant/) | 后续 | 把产品演示、现有能力和长期目标分列。 |
| 104 | 05-20 | [Gemini Diffusion](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-diffusion/?trk=public_post_comment-text) | 后续 | 以有日期的官方发布稿确认首发日，不取常更新的模型页日期。区分生成吞吐和用户等待时间。 |
| 105 | 05-23 | [用户级差分隐私](https://research.google/blog/fine-tuning-llms-with-user-level-differential-privacy/) | 后续 | 比较用户级和样本级保护的统计单位，核效用对照。 |
| 106 | 06-03 | [ACT 对话澄清](https://research.google/blog/learning-to-clarify-multi-turn-conversations-with-action-based-contrastive-self-training/) | 已读 | 动作 Macro F1 与整段对话成功分开；论文 PDF 返回验证页。 |
| 107 | 06-05 | [Gemini 2.5 Pro 预览](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-pro-latest-preview/) | 后续 | 确认是否沿用到 #110；同一模型不重复累计结果。 |
| 108 | 06-05 | [R2-D2 区域气候降尺度](https://research.google/blog/zooming-in-efficient-regional-environmental-risk-assessment-with-generative-ai/) | 已读 | 与 PNAS 原文核对 8 个成员整体和其中 7 个成员的成本分母。 |
| 109 | 06-06 | [行程优化](https://research.google/blog/optimizing-llm-based-trip-planning/) | 已读 | 产品机制案例，不是百分比性能评测。 |
| 110 | 06-17 | [Gemini 2.5 系列](https://developers.googleblog.com/en/gemini-2-5-thinking-model-updates/) | 后续 | 分别标记 Pro、Flash 转正式及 Flash-Lite 首次预览；与 #107、126 关联。 |
| 111 | 06-23 | [量子技术](https://research.google/blog/a-colorful-quantum-future/) | 后续 | 区分演示、物理量测结果与长期前景。 |
| 112 | 06-23 | M-REGLE | 范围排除 | 只保留月档标题与日期，不展开生物研究流程。 |
| 113 | 06-24 | [Gemini Robotics On-Device](https://deepmind.google/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices/) | 后续 | 仅就公开端侧计算与评测边界追踪，不扩展设备操作。 |
| 114 | 06-24 | [气候韧性综览](https://research.google/blog/how-ai-is-helping-us-build-a-more-resilient-planet/) | 后续 | 先排出专题文章与综览的引用关系，仅对新增证据单独建稿。 |
| 115 | 06-25 | AlphaGenome | 范围排除 | 保留原索引元数据，不展开生物研究流程。 |
| 116 | 06-25 | [Gemini CLI](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-cli-open-source-ai-agent/) | 后续 | 区分开源发布、产品功能、评测结果。 |
| 117 | 06-25 | [MUVERA](https://research.google/blog/muvera-making-multi-vector-retrieval-as-fast-as-single-vector-search/) | 已读 | 跨 v1/v2 标出平均延迟降幅与最大加速倍数的不一致。 |
| 118 | 06-26 | [Gemma 3n 正式开发者指南](https://developers.googleblog.com/en/introducing-gemma-3n-developer-guide/) | 后续 | 核对端侧内存、设备类型和可用版本。 |
| 119 | 06-27 | [REGEN](https://research.google/blog/regen-empowering-personalized-recommendations-with-natural-language/) | 已读 | 与首版表 2–3 核对合成反馈、真实商品输入和推荐分母。 |
| 120 | 06-30 | [合乘车道 ETA](https://research.google/blog/how-we-created-hov-specific-etas-in-google-maps/) | 已读 | 区分旧系统和只用车速的初始方案，保留未公开的误差口径。 |
| 121 | 06-12 | [热带气旋预测](https://deepmind.google/blog/how-were-supporting-better-tropical-cyclone-prediction-with-ai/) | 后续 | 补日。分别核验路径误差与强度误差的提前量。 |
| 122 | 06-03 | [Gemini 2.5 音频](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-2-5-native-audio/) | 后续 | 补日。原生对话与生成能力不混作一个指标。 |
| 123 | 06-13 | [ANCESTRA](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/ancestra-behind-the-scenes/) | 后续 | 补日。作为制作案例记录人工拍摄和后期贡献，勿作受控性能比较。 |
| 124 | 07-09 | [MedGemma](https://research.google/blog/medgemma-our-most-capable-open-models-for-health-ai-development/?_bhlid=42510355638247408e7946d048b02f1dd16c0fff) | 后续 | 仅追踪模型版本和评测边界。官方博客 07-09 与预印本首版 07-07 日期不同。 |
| 125 | 07-21 | [Gemini Deep Think 与 IMO](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/) | 后续 | 核题目数、计分和参评条件；不从单届比赛外推普遍推理能力。 |
| 126 | 07-22 | [Flash-Lite 正式可用](https://developers.googleblog.com/en/gemini-25-flash-lite-is-now-stable-and-generally-available/) | 合并跟踪 | 并到 #110 的版本时间线，保留日期与单页，不把可用性变动重复算成独立模型研究。 |
| 127 | 07-23 | [Aeneas 古铭文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/aeneas/) | 后续 | 区分文本补全、地域判断、年代及人机合作结果。 |
| 128 | 07-23 | [FireSat 首批图像](https://blog.google/innovation-and-ai/technology/research/first-firesat-images/) | 后续 | 首批样例只证明有展示，尚需与完整检测评估分开。 |
| 129 | 07-28 | [SensorLM](https://research.google/blog/sensorlm-learning-the-language-of-wearable-sensors/) | 后续 | 官方博客证实 07-28；勿与预印本日期混用。 |
| 130 | 07-30 | [AlphaEarth Foundations](https://deepmind.google/blog/alphaearth-foundations-helps-map-our-planet-in-unprecedented-detail/) | 后续 | 核表征分辨率和下游制图精度的不同分母。 |

优先接续 **#104、#118、#125、#127、#130**。这五项分别适合检查速度口径、硬件约束、竞赛分母、专家协同和跨地域迁移。每一项先确认原始技术报告与博客关系，再决定是否有独立证据值得单独成稿。
