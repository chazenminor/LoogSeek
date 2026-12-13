# Google 技术博客追踪｜存量核对、下一批来源与近期选读

> ID：MK-20261213-NT-005 · 版本：v1.0 · 创建：2026-12-13 · 更新：2026-12-13
> 状态：来源核查与一篇窗口外延选读；新增候选未普遍核读

基线：[LoogSeek · e606391](https://github.com/chazenminor/LoogSeek/blob/e606391eb4b959c24bb5b9c9cd8605dee82ff232/muse-knowledge/05-lab-reports/google/index-2024-03-2026-11.md)；核查窗口止于 2026-12-12。本文是旁路核查记录，不改主索引，不为候选抢占 LR 号。基线计数未叠加同期 #72–86 的处理结果。

**先修一处日期，再接着读。** #71《图学习的演进》应按官网恢复 **2025-03-31**。[正文](https://research.google/blog/the-evolution-of-graph-learning/)标明署名 Bryan Perozzi，[3 月月档](https://research.google/blog/2025/03/)也列在 3 月 31 日。LR-465 当时未看到日期，采用两处 4 月 2 日的转发记录；本次应保留旧文件路径及修订说明，改文章日期、作者、核验等级和索引相应注记。按现有行重算，2025 年 3、4 月是 13、18 条；恢复后为 14、17 条，正好与旧统计吻合。

## 1. 仓库里到底有什么

| 检查 | 结果 |
|---|---|
| 条目守恒 | 227 条，行号 1–227 无断号。65 条标为已精读，6 条跳过（#16、19、28、31、32、50），156 条仅建索引（#72–227）。这是原有状态，不代表重新审核了 65 篇的内容。 |
| 文件、批次、ID | 13 批各 5 条。按主表已读顺序与批次表配对，65 个文件名与目录一致，文首 ID 分别对应 LR-401–465，无缺号、无多余文件。50 份文首前 750 字内明确写了第几项；另 15 份（#1–14、#21）靠批次顺序及标题确认。#30 文件名只到月，正文有日期 2024-09-12，不是缺文件。 |
| 同步状态 | [805b048](https://github.com/chazenminor/LoogSeek/commit/805b048) 收入前 35 篇，[31253cf](https://github.com/chazenminor/LoogSeek/commit/31253cf) 收入后 30 篇。Google 目录从该提交到本地 origin/main 无差异；本地 HEAD 同一基线，目录无待提交改动。65 行“本地未推”、13 个批标题的 local only、表头“尚未分配稳定编号”均不能当成当前状态。草稿/正式是编辑状态，与是否已推送无关。 |
| 网址缺口 | 141 条没有提取单页（2024/25/26：20/64/57），另 2 条只有模型卡目录，合计 143。按状态拆为已读 **15**、跳过 **5**、仅索引 **123**。缺网址不等于没读过。 |
| 先补已有资料 | 已读但缺链的是 #2、3、10、11、13、14、22、24–27、41–43、45。优先从各自报告页头提名候选，逐一验证单页及版本；镜像、合集和论文不能自动视作原博客。 |
| 旧说明编号漂移 | 仅目录的是 #133、**144**（非 #148）。表内仍标二手来源的是 **#141、154、159**（VaultGemma、WeatherNext 2、Gemini 3 Pro Model Card）；#33 已有第 6 批核验期刊页的说明。比较的是现有表内注记，不表示今天已复核这三份原件。 |
| 去重 | 首链接相同的有 #7/35、#8/9、#133/144。分别涉及同页更新、同场发布和目录共用。不能以网址相同自动删除，宜记录“发布事件、文档、版本”三层关系。 |

## 2. 历史队列｜#87–101，三组各五条

按旧行号交接，不是强制按日期重排。日期均为 2025 年，标题为中文短名，链接指向官方单页。以下 **10 条原缺链接、1 条校正对应页、4 条复核**；#87 和 #88 另补到日。若仅采用这 10 条补链，旧口径缺口从 143 降至 133；这是条件数，未回写，不含其他组及下文 #226。

| 行号 | 月日 | 来源 | 处理方式与阅读问题 |
|---|---|---|---|
| #87 | 04-15 | [Veo 2 进入 Gemini 与 Whisk](https://blog.google/products-and-platforms/products/gemini/video-generation/) | 补日、补链。和 #10（Veo）区分模型与产品；若只有开放入口，保留索引即可。 |
| #88 | 04-24 | [Music AI Sandbox](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/) | 补日、补链。比较可编辑的音乐属性与用户范围；不要把扩大准入当成质量增益。 |
| #89 | 05-01 | [AMIE 多模态对话](https://research.google/blog/amie-gains-vision-a-research-ai-agent-for-multi-modal-diagnostic-dialogue/) | 补链。只核评测人群、模拟或真实场景与评审盲法，不把实验表现写成临床结论。 |
| #90 | 05-02 | [Amplify 本地化数据](https://research.google/blog/amplify-initiative-localized-data-for-globalized-ai/) | 补链。语言、地区、标注群体各用什么单位计数？ |
| #91 | 05-06 | [Gemini 2.5 Pro Preview 编程更新](https://developers.googleblog.com/gemini-2-5-pro-io-improved-coding-performance/) | 校正标题对应页。旧链指向[同日产品稿](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-pro-updates/)，两文关联同一更新，不计独立证据。 |
| #92 | 05-06 | [最小信息损失的文本简化](https://research.google/blog/making-complex-text-understandable-minimally-lossy-text-simplification-with-gemini/) | 补链。可读性和原意保留应分别验收，特别记录删去的限定词。 |
| #93 | 05-07 | [神经连接成像](https://research.google/blog/a-new-light-on-neural-connections/) | 补链。只比直接观察和模型推断的证据层次。 |
| #94 | 05-12 | [商品 3D 生成](https://research.google/blog/bringing-3d-shoppable-products-online-with-generative-ai/) | 补链。把视觉可信与多视角几何一致性拆成两项。 |
| #95 | 05-13 | [信任图上的差分隐私](https://research.google/blog/differential-privacy-on-trust-graphs/) | 补链。比较各结论所依赖的信任前提，不能脱离假设比较效用。 |
| #96 | 05-14 | [RAG 与充分上下文](https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/) | 补链。先分检索证据够不够，再按是否答对、是否拒答分类。 |
| #97 | 05-14 | [AlphaEvolve](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) | 复核。记录评价器、搜索预算、可复核结果；勿以最好单次结果代替分布。 |
| #98 | 05-20 | [Gemini 2.5 I/O 更新](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-updates-io-2025/) | 复核。和 #91 关联，分开已有版本、功能预告与本次可用能力。 |
| #99 | 05-20 | [Veo 3、Imagen 4、Flow 与 Lyria 2](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/) | 复核。一文多产品；同一发布稿不膨胀成四条独立研究。 |
| #100 | 05-20 | [Gemma 3n 预览](https://developers.googleblog.com/en/introducing-gemma-3n/) | 补链。关联 #118 正式版，比较内存、硬件及权重可用性，保留版本差异。 |
| #101 | 05-20 | [SynthID Detector](https://blog.google/innovation-and-ai/products/google-synthid-ai-content-detector/) | 复核。关联 #14、#33，区分水印方法与查验入口。 |

批次建议：#87–91 先筛产品稿；#92–96 重点比较“简化后还原了什么、检索后还缺什么”；#97–101 先精读 #97，再将同场发布按版本归并。跳过纯开放公告时仍记录依据，不把来源已核写作精读完成。

## 3. 截止日之后｜9 条新增候选，非全量

窗口 2026-11-24 至 12-12，按来源首发日，入口为 Google Research [11 月](https://research.google/blog/2026/11/)和 [12 月](https://research.google/blog/2026/12/)月档、[DeepMind News](https://deepmind.google/blog/)。用原表标题关键词核对，以下均不在旧 227 行中。仅选与技术追踪相关的公开单页；除下一节外均是来源核对与待查问题，非独立复现或正式入库。

| 月日 | 入口 | 官方单页 | 读时要分清 |
|---|---|---|---|
| 11-25 | Google Research | [可验证的助手社会推理](https://research.google/blog/verifiable-social-reasoning-for-llm-assistants/) | 哪些判断有明确可验证答案，哪些依赖评价者偏好？ |
| 11-30 | Google Research | [GenFocal 气候风险降尺度](https://research.google/blog/bringing-climate-risk-into-focus-with-genfocal/) | 空间细节增强是否同时改善极端事件的统计校准？ |
| 12-01 | DeepMind | [Antigravity 科学文献数据整理与引文核验](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/) | 分别抽查数字能否回到原表、引文是否支持原句；与 PaperMods 的证据交接直接相关。 |
| 12-02 | DeepMind → Google | [Gemini 4 Live 与实时翻译](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) | 同一发布单页。把交互延迟和翻译正确性分开。 |
| 12-04 | Google Research | [Commitment tuning](https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales/) | 下节附核读卡；博客与论文不是两个实验。 |
| 12-08 | Google Research | [WMO 洪水预报试点](https://research.google/blog/global-models-local-rivers-our-flood-forecasting-pilot-with-the-wmo/) | 对照四国业务系统时，核验站点、预报提前量及本地基线是否相符。 |
| 12-08 | DeepMind → Google | [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) | 首发 12-08，更新 12-09。区分展示样例和系统评测。 |
| 12-10 | DeepMind → Google | [Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) | 按录音环境、语言及说话人条件拆开识别误差。 |
| 12-11 | DeepMind | [CANOS-PST 与 CANOS-Switch 电网拥塞研究](https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/) | 区分离线模拟与实际运行证据，只收录公开评价范围。 |

**防止跨期误收。** [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) 首发 11-18，页中有 11-23 更新，给旧 #226 补日和补链即可；[Genie 4 开放公告](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/genie-4-now-available-project-genie/)也是 11-18，关联 #218 但不能覆盖原研究发布日。[Transformer 残差连接](https://research.google/blog/supercharging-transformer-residual-connections/)和[量子算法与形式验证](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/)均为 11-23，属于旧窗口的回补候选，不计入上面 9 条。

## 4. 核读卡｜模型为什么会同时学不会难题、又记住错题？

[Google Research 博客，12-04](https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales/) · [论文版本记录](https://arxiv.org/abs/2604.25907) · [原论文 v4，§5、表 1–2、附录 I](https://arxiv.org/html/2604.25907v4)。作者 Chu-Cheng Lin、Eugene Ie。预印本首版 2026-04-28，v4 修订于 12-09，晚于博客。下列数字按 v4 对照；这是同一研究的两个载体，本卡不是对全部附录的精读认证。

**同一种低概率，可能来自两种相反原因。** 一个难题的正确答案不在模型习惯生成的区域，模型也几乎不会给一个错标题输出那个错答案。前者希望放大信号，后者希望忽略它。只看当前成功概率，训练算法并不知道二者的区别。

设 P 是给定输入后，边缘化推理轨迹得到指定答案的概率。以 q=0 时单样本损失 1−P 为基准，论文的梯度按 **P⁻ᑫ** 缩放。例：两个样本的 P 分别为 0.01 和 0.81，q=0.5 时放大约 10 倍、1.11 倍，调大全局学习率不会造成这种相对变化。单样本方向相同，不等于整批相加后的方向不变。q=1 的目标是 −log P，不等于对人工标注的唯一推理过程直接做监督学习。GARL 自行采样推理轨迹，再对给定标准答案计算概率；它省下的是**过程标注**，不是答案监督。

**先看冷启动，再看噪声。** 表 1 的无任务提示条件下，Qwen 3 0.6B 在试过的 q≤0.5 上三项任务得分都是零，q=0.75 才出现非零成绩。8B 在 0.75 仍为零，0.85 才出现非零成绩；Gemma 4 E4B 在 FinQA、HotPotQA 和 MuSiQue 的首个非零档分别为 0.5、0.5、0.75。这是有限训练预算和离散档位下的观察，不是证明临界值精确等于这些数字。

表 2 只对 Qwen 3 0.6B、FinQA 做了以下对照：把 20% 训练答案换成其他问题的答案。表中为测试得分（%），箭头为干净训练 → 受污染训练。

| 指标 | q=1 | q=0.75 |
|---|---:|---:|
| 单次回答正确 p@1 | 21.9 → 15.6 | 30.5 → 29.6 |
| 16 次至少一次正确 p@16 | 58.7 → 51.4 | 61.5 → 61.3 |
| 16 次多数投票 m@16 | 33.5 → 27.3 | 38.6 → 38.1 |

所以博客的“下降 29%”指 **6.3 个百分点 ÷ 21.9**，不是下降 29 个百分点。q=0.75 对应单次正确率只下降 0.9 个百分点，约 3%。但只有 q=0.75 干净条件是 3 个种子的均值，另 3 个条件均是单次运行；不能由此给出可靠的跨随机种子置信度。

**一条能阻止过度解读的反例。** 表 1 中 Qwen 3 8B 的 FinQA，未提示 GARL（q=0.85）对比有提示且奖励重塑的 GRPO：p@16 是 75.2 对 59.7，m@16 是 52.9 对 48.7，但 p@1 却是 **45.0 对 46.9**。多次采样有优势，不代表只允许作答一次时也有优势；而且这两组不止损失函数不同，不能把差值全部归因于 q。论文用验证集 m@16 选检查点，也要与部署指标对应起来看。

**最值得追问的实验。** 固定训练算力、提示、验证规则和同一批随机种子，把“随机错标”改成“只在最困难样本上错标”，分别报告 p@1、m@16 和达到首个非零验证成绩的成本。若中间档的优势消失，原结果支持的是特定噪声分布下的折中，不是算法已经识别了噪声。附录 I 还明确提醒：大模型结果是单种子，动态退火 q 未实测，有提示时可发生训练不稳定。
