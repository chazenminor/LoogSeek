# Gemini 2.0 model updates: 2.0 Flash GA, Flash-Lite preview, Pro Experimental / Gemini 2.0 模型更新：2.0 Flash 正式发布、Flash-Lite 预览、Pro 实验版

> ID：MK-20261123-LR-446  
> 主读：Koray Kavukcuoglu 代表 Gemini 团队发布的 [2025-02-05 Google 公告](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-updates-february-2025/)及[同日开发者说明](https://developers.googleblog.com/en/gemini-2-family-expands/)。是历史产品更新，不是披露完整实验协议的技术报告。  
> 范围与方法：PaperMods 0.5.6 Understand/Audit；核读主文、两份版本的原图、功能与定价图、产品/API 日志，以及有助于裁定分母或架构的后续原件。核读日 2026-12-14；聚焦一般计算、数学、文本、视觉/音频理解指标；不运行模型、评测或工具任务，不展开操作性安全内容。

## 一、题眼：同一天的“可以用”，不是同一种可用

这篇公告的作用，是把“我们有一个新模型”拆成四类开发决策：**已正式提供的 Flash、较便宜但有功能取舍的 Lite 预览、为较难请求提供的 Pro 实验版、以及在应用里新增的 Thinking 选择。** 由此之前混在一起的事情才能分开问：有账号能不能选，开发者拿到的是哪个端点，端点的输出和工具支持什么，基准给的又是哪一版的成绩。一个实验模型分数再高，不能替代服务状态；一个已正式提供的端点，也没有因此把同家族其他版本已展示的能力全部纳入正式契约。文中回溯到 I/O 2024 的是 Flash 系列，不是名称相近的 2.0 Flash 已经在那时上线。

研究对象精确到产品、日期和读到的文档：主站页面可见标题是 *Gemini 2.0 is now available to everyone*，HTML 的标题是 *Gemini 2.0 model updates: 2.0 Flash, Flash-Lite, Pro Experimental*；结构化发布时间为 **2025-02-05 16:00 UTC**，同一页的修改时间也标在这个时点。页首的“everyone”提出的是家族开放的总体方向；正文按 GA、公开预览、实验和 Gemini Advanced 等不同条件落实。两篇 12 月 11 日的公告也分别讲基础 Flash 的实验预览、以及应用里的 Deep Research 等功能；它们不属于这篇 2 月公告的端点变更。即使名字都带 Flash，也要用时间与实际产品识别。

### 1.1 先从有版本名的日志重建，再读宣传措辞

| 时间与原始记录 | 当时的变更 | 不等价于 |
| --- | --- | --- |
| 2024-12-11，[Gemini 2.0 首发](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-ai-update-december-2024/) | 基础 2.0 Flash 做实验预览；原文向所有开发者提供多模态输入、文本输出，原生图片和语音的试用限早期合作方，并曾把普遍可用预期放在 1 月。 | 2 月的 `gemini-2.0-flash-001` 已正式提供，或先前演示的全部输出在 2 月端点正式开放。 |
| 2024-12-19、2025-01-21，[API 变更日志](https://aistudio.google.com/docs/changelog#01-21-2025) | Thinking 的公开预览在 12 月 19 日，1 月 21 日换到预览 `gemini-2.0-flash-thinking-exp-01-21`；这里的变更对象是 Thinking 的 API 预览。 | 2 月 5 日才第一次有 Thinking，或者 1 月 21 日时所有 Gemini App 用户的界面都已开放。 |
| 2025-01-30，[Gemini App 更新](https://blog.google/feed/gemini-app-model-update-january-2025/) | 应用开始让普通用户用更新后的 2.0 Flash；Advanced 保有 1M 上下文、相关权益等当时条款。2 月主文的“上周”指这条应用事件。 | 应用公告与 API 上线是同一事件，或其后 GA 端点的精确实验数据已经在 1 月发布。 |
| 2025-02-05，[Gemini API 日期条目](https://aistudio.google.com/docs/changelog#02-05-2025) | `gemini-2.0-flash-001` **GA**（文本输出）；`gemini-2.0-flash-lite-preview-02-05` **公开预览**；`gemini-2.0-pro-exp-02-05` **实验性公开预览**。主文和开发者文都说三个端点在 AI Studio / Gemini API 和 Vertex AI 走相应提供路径。 | 这三个分支同时 GA；“Experimental 有公开入口”就是正式 SLA，或名字中带 2.0 的任何配置都得到了同样模型结果。 |
| 2025-02-05，[应用另行公告](https://blog.google/feed/gemini-app-experimental-models/) | 模型下拉菜单在桌面及原生移动端分批加入 **2.0 Flash Thinking Experimental**（含另一个带应用连接的选择）；**2.0 Pro Experimental** 对 Gemini Advanced 用户。 | Lite 也同时进 App；所有企业账号或地区同日收齐；2 月当天 Deep Research 已经换底座。Deep Research 的 Thinking 升级见 [03-13 公告](https://blog.google/products-and-platforms/products/gemini/new-gemini-app-features-march-2025/)。 |
| 2025-02-25 与 02-28，[API 日志](https://aistudio.google.com/docs/changelog#02-25-2025) | 25 日才记 Flash-Lite 的 GA；28 日专门记为 **`gemini-2.0-pro-exp-02-05` 增加 Search 工具支持**。 | 25 日的正式版本一定与 5 日预览是同一构建；Pro 在不同表面上的搜索接通日期相同。 |

12 月原文的“关键基准领先 1.5 Pro、速度约两倍”是实验 Flash 对特定旧款的厂家描述；2 月没有给实验 Flash 与 GA Flash 的同任务、同服务条件的延迟分布或一次配对表。提前宣布的 1 月目标、1 月的 App 更新与 2 月 API GA 不能合并为同一事件，也不能从这条时间线确定实际上线节奏的内部原因。

这个交叉核对还有两处实际纠正。第一，旧稿记开发者文的某版本元描述称 Lite “下周”，但核读日英文原页两条路径的元描述均未见此语；即使历史上有旧摘要，也不应压过当日两篇正文、模块功能图及端点日志对**当日公开预览**的共同指认。没有旧摘要的原始版本，不为它编修改时间。第二，主文把 Pro 描述为能用搜索、代码执行，[开发者功能图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Full_Chart_G2.0.original.png)也给 Search 打勾，但精确 API 端点的[02-28 条目](https://aistudio.google.com/docs/changelog#02-28-2025)写了届时才新增。现在可以确定的是：**能力矩阵与某一接口实际接通是不同证据**。文档未说明这个落差缘自不同前端、地区、配置还是矩阵表达提前，没有理由任选一个解释。也不能由 28 日特定 API 的记录反推此前所有产品都无搜索。

### 1.2 用功能矩阵读工程取舍，不把“多模态”当成一个开关

[原功能图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Full_Chart_G2.0.original.png)在同一天列的是：三者都接受多模态输入、都能输出文本，都标结构化输出与函数调用；上下文 Flash 与 Lite 为 **约 1M**，Pro **约 2M**。Flash 与 Pro 的图像与音频输出当时还写待开放，Flash 的 Multimodal Live API 写作实验，Pro 写待开放；Lite 不把这些列作初始功能。图中 Lite 的 Search 和 code execution 没打勾，Flash 与 Pro 打了（Pro 的精确接入时间见上）。**让模型按结构提出调用**、**某个内建工具可在该 API 接上**、**模型本身会写程序**分别是三件事。Lite 具备函数调用却没有两项内建工具，仍可在固定题目上仅生成 Python 或 SQL 并被评测方的外部测试判分。反过来，一个模型打勾可执行代码，也不能证明榜上的代码题使用了执行工具或测到了人能维护的交付质量。

主文说 Gemini 2.0 Flash 的 1M 服务着高量、多模态任务；这里的 1M/2M 是可接收上下文容量的数量级，不是答复长度、有效无损记忆长度、可以免费接收的输入量或合格报告的输出规模。后来四月两份卡片的模型说明写 Flash、Lite 文本输出上限 **8,192 tokens**；这不能补一个未披露的 2 月 Pro 输出规格。有关文本自评式的强化学习及产品测试，2 月文章只作定性说明，不提供在当前任务可用的样本和可归因提升；安全相关技术和操作不属本文复述范围。[2 月主公告](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-updates-february-2025/)；[Flash 卡片第 2 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Model-Card.pdf#page=2)；[Lite 卡片第 2 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Lite-Model-Card.pdf#page=2)。

## 二、读原图，不把 13 项异质测量揉成一个“能力指数”

下面逐格读取 Google [主博发布基准 GIF](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light1x.gif)的 **13×5＝65** 个点，并与[开发者博客的深色原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image6.original_JY99INi.png)逐格对照，两图匹配 65/65。GIF 文件只有一帧，不存在随动画切换结果的问题。这是核实**发布者的报告数字**，不是独立跑出成绩。同一集团两种排版不能充当两场复现。图只给列状态、题类和部分切片说明，未给完整逐题输出、解码、随机重复、不确定性或通用抽样规则。除 CoVoST2 是 **BLEU 分**，其余照原图为百分形式；百分形式的 MRCR 指标也不能由图解释成所有回答恰好正确的比例。

| 项目及原图限定 | 1.5 Flash | 1.5 Pro | 2.0 Flash-Lite 公开预览 | 2.0 Flash GA | 2.0 Pro 实验 |
| --- | ---: | ---: | ---: | ---: | ---: |
| MMLU-Pro | 67.3% | 75.8% | 71.6% | 77.6% | 79.1% |
| LiveCodeBench v5，2024-10-01 至 2025-02-01 的 UI 日期窗 | 30.7% | 34.2% | 28.9% | 34.5% | 36.0% |
| Bird-SQL Dev | 45.6% | 54.4% | 57.4% | 58.7% | 59.3% |
| GPQA Diamond | 51.0% | 59.1% | 51.5% | 60.1% | 64.7% |
| SimpleQA，无搜索 | 8.6% | 24.9% | 21.7% | 29.9% | 44.3% |
| FACTS Grounding | 82.9% | 80.0% | 83.6% | 84.6% | 82.8% |
| Global MMLU Lite，15 语言 | 73.7% | 80.8% | 78.2% | 83.4% | 86.5% |
| MATH | 77.9% | 86.5% | 86.8% | 90.9% | 91.8% |
| HiddenMath | 47.2% | 52.0% | 55.3% | 63.5% | 65.2% |
| MRCR 1M | 71.9% | 82.6% | 58.0% | 70.5% | 74.7% |
| MMMU | 62.3% | 65.9% | 68.0% | 71.7% | 72.7% |
| CoVoST2，21 语言，BLEU | 37.4 | 40.1 | 38.4 | 39.0 | 40.6 |
| EgoSchema Test | 66.8% | 71.2% | 67.2% | 71.1% | 71.9% |

**只用高低、不跨尺度求均值的复算。** Flash-Lite 相对 1.5 Flash 是 **11 胜、0 平、2 负**，两项下降是 LiveCodeBench **−1.8 个百分点**及 MRCR **−13.9 点**；Bird-SQL 却 **+11.8 点**。所以“多数所列基准高于 1.5 Flash”对公开图成立，“Lite 一般写代码更差”就把两个定义不同的代码任务混成了一个。2.0 Flash 对 1.5 Pro 是 **10 胜、0 平、3 负**，负项为 MRCR **−12.1 点**、CoVoST2 **−1.1 BLEU**、EgoSchema **−0.1 点**。2.0 Pro 对 2.0 Flash 是 **12 胜、0 平、1 负**；唯一两者反向的 FACTS Grounding 是 Pro **−1.8 点**；图上五列的逐行冠军分布，则是 **Pro 11、2.0 Flash 1、1.5 Pro 1**。后者不能说成 Pro 赢了全部 12 个有百分号的基准，也不能把 12/13 变成有统计置信度的任务胜率。差 0.1 的一格和差 12.1 的一格这里各算一个，只用来核对“多数”的狭义话术。

### 2.1 把代码、数学、知识问答和视觉的证据对应到各自的任务

**代码**。LiveCodeBench 这一行是 Python 竞赛程序生成，显式限定 v5 与日期窗，评委主要看程序能否通过测试。Pro 对 Flash 的差是 **+1.5 点**（36.0 对 34.5）；而自然语言生成可执行 SQL 的 Bird-SQL Dev 差 **+0.6 点**（59.3 对 58.7）。两条方向支持“在列出的这两项里最高”，既不能给显著性，也不能把代码生成、项目架构、修复交付与审批都计作同一泛化能力。原 [LiveCodeBench 项目](https://livecodebench.github.io/index.html)用题目公布日期控制题库窗口、维护不同发布版本，作者[固定的 release_v5 记录](https://huggingface.co/datasets/livecodebench/code_generation_lite/commit/0687ab61843a90a0cc864a2b67db729861cd0ae5)列 **880** 个完整 v5 题，从 2023-05 到 2025-01；2 月图只声明后段日期筛选。880 不等于 Google 在日期窗内实际纳入的分母，配置还可能有重试、样本过滤和 pass@k。未取得对应逐题运行记录，不拿 36.0%×880 反推做对题数，也不把日期较新直接认作训练完全隔离。[BIRD 论文](https://arxiv.org/abs/2305.03111)定义的是数据库与自然语言请求之间的可执行输出，有执行准确率和效率的不同评价；图只标 Dev 与得分，没有足够依据区分不同 SQL 但同结果、效率或业务使用质量。本文不执行任何代码或数据库操作。

**通用与数学**。MMLU-Pro 是更难的多学科选择题测试，原 [MMLU-Pro 论文](https://proceedings.neurips.cc/paper_files/paper/2024/file/ad236edc564f3e3156e1b2feafb99a24-Paper-Datasets_and_Benchmarks_Track.pdf)按学科扩展难度与备选项；Pro 对 Flash 的 **+1.5 点**和 MATH 的 **+0.9 点**不是相同试题的两次重复。[MATH 原基准](https://arxiv.org/abs/2103.03874)是带解答的竞赛题集合，不能当开放科研、公式形式化或推理过程必然正确的代理。HiddenMath 源图描述为专家编制、未在网上流传的竞赛风格保留题，Pro **65.2**、Flash **63.5**；保留策略是厂商对该集合的描述，完整题集和训练暴露不可核，不能因此替开放基准保证无泄漏。GPQA Diamond 的 Pro 对 Flash **+4.6 点**要另看分母，见下文。

**事实性**。发布图已写清 SimpleQA 无搜索；[OpenAI 原论文](https://arxiv.org/abs/2411.04368)是单一短答案事实问答，能把正确、不正确与未作答分开，不是引用后核实的能力。这里 44.3 对 29.9，Pro 明显高于 Flash 的公布值。给定长文档的 [FACTS Grounding 原方案](https://deepmind.google/blog/facts-grounding-a-new-benchmark-for-evaluating-the-factuality-of-large-language-models/)则要求输出符合请求再判支持，**先淘汰不合格，再以裁判判定是否全由原文支撑**；原版 **1,719 条＝860 公开＋859 保留**，最终跨裁判/题目聚合。表里 Flash **84.6**、Lite **83.6**、Pro **82.8**，次序不随无搜索事实题一起变。把一个实验理解成“记在权重的短答案事实”，另一个理解成“按给你的来源答”，并能容纳两个排序同时真。反之，84.6 不会证明错误率恰等于某现实信息任务的 15.4%，也不知道 2 月图具体纳入了哪一版、哪部分题或每个裁判的权重。

**图像、语音、视频**。MMMU 是文本加图像的高等教育多学科理解任务（[作者论文](https://arxiv.org/abs/2311.16502)），Pro 比 Flash 仅多 **1.0 点**，不测生成图像是否合格。CoVoST2 是自然语言语音的自动翻译（[基准原论文](https://arxiv.org/abs/2007.10310)），比较的是**译出的文本**与参考译文，原图用 BLEU，所以 40.6−39.0 是 **1.6 BLEU**，不是 1.6 个百分点“对话成功率”，更不能推声音合成体验。EgoSchema 关注给定视频的理解问题（[作者论文](https://arxiv.org/abs/2308.09126)）；1.5 Pro 71.2、Flash 71.1，差距的大小只属试题与设置。不能把三个输入端评估当成 2 月的原生图片、语音或视频**输出已经正式可用**。

## 三、分母审计：三种“百分数”跨不过的边界

### 3.1 Global MMLU Lite 的 6,000 是语种×题版本，底层是 400 个题 ID

从[发布者 15 语言版固定提交 `4c6fe77`](https://huggingface.co/datasets/CohereLabs/Global-MMLU-Lite/tree/4c6fe771e4bb290b9134d6f127b8eba0957f30e9)取全部 15 个 test Parquet，核对每文件的发布者 LFS 摘要，只读取 `sample_id` 和 `cultural_sensitivity_label` 两列。阿拉伯语、孟加拉语、德语、英语、西语、法语、印地语、印尼语、意大利语、日语、韩语、葡萄牙语、斯瓦希里语、约鲁巴语、中文**每类 400 条且各为 200 CS 与 200 CA**。跨文件总 **6,000 行**；但 ID 的**并集 400、交集也 400**，同一 ID 在各语种间无标签冲突。用英语、日语、中文等一起展示不是 6,000 个独立知识题，某个底题难，可能同步拉低多个语种。题目热难度跨译本相关之外，也必须允许翻译与文化语境另有难点，不能把这些测试视作 400 个完全相同的语言行为。

因此，图上 83.4 对 80.8 的 **+2.6 点**是所报告的总体差，不能据此判“每个语种都 +2.6”或“测试比原 MMLU 多了 15 倍独立证据”。若确实做齐语言×题目并且等权，语言宏平均与按题面计的微平均在此相等；但图未披露该运行有无缺项、平均权重和具体语言分数。评价匹配用底题为组比把所有译本当独立抽样妥当；本文复核的是原库的身份结构与两类标签，不是 2 月各模型的逐题得分。正式引用这个语种数量时应固定该期版本：现在[同库 README](https://huggingface.co/datasets/CohereLabs/Global-MMLU-Lite/blob/main/README.md)已随社区更新扩展语言，不能从今天的列表回填当时的 15 列。[Global MMLU 论文](https://arxiv.org/abs/2412.03304)的完整版与此 Lite 条目也不能互作分母。

### 3.2 GPQA Diamond：原库 198 题，不等于这个 Pro 点可反推成一次答对几题

[Rein 等原论文 §3、表 5](https://arxiv.org/pdf/2311.12022#page=7)将较严格的 Diamond 集定为 **198 题**（原主集 448、Extended 546，不能三选一拿来填）。做一个只检口径的整数测试：假设每列都在同一 198 题中给出一次二元判分并直接四舍五入一位小数，图中前四个数 **51.0、59.1、51.5、60.1** 分别与 **101、117、102、119／198** 相容；这是相容而非重建。Pro 的 **64.7%** 则无可用整数：**128/198＝64.646…% → 64.6%**，**129/198＝65.151…% → 65.2%**。它可能是多次估计或设置的均值，不同纳入/权重、二次舍入也可能改变末位；公告无原始计算，所以**不判定图错，也不宣布多答对了九题**。报告 Pro +4.6 点合法，换成人数、解题数、显著性或某一学科增益，需要配对输出和精确协议。这和上节 15 语言的条目复核补两层边界：有公共库知道分母候选，和有该版实验的实际分母，是两件事。

### 3.3 长上下文：接住 1M 与在 1M 里答对，是两个不同问题

2 月图的 MRCR (1M) 顺序是 **1.5 Pro 82.6 ＞ 2.0 Pro 74.7 ＞ 1.5 Flash 71.9 ＞ 2.0 Flash 70.5 ＞ Lite 58.0**。Pro 的发布容量比另外两个新端点大，表却写 1M；容量 2M 不推出它在这 1M 的诊断任务必胜，更不推出把同样问题拉到 2M 仍高分。图中的 MRCR 只称“长上下文诊断”，未列目标片段数量、任务构造、上下文在 1M 是点还是带宽、序列匹配或聚合。上表的 **82.6−58.0＝24.6 点**正是目前可复查的公布差，不是随机样本上的信赖上下界，也不是 24.6% 索引内容被遗忘。

一个对读者更有帮助的区分是：输入端点接受多少文字，只回答**有没有装进去**；目标在许多相似线索之间能否被辨准，回答**读得对不对**；对来源冲突能否作可信综合又是下一项。这些层可以各变各的。只凭 MRCR 一格不该说“2.0 家族退步”也不该忽略这格。前一节语种问题也类似：可以标同样“15 语言”，却不能用这一栏的聚合数来替任何一个具体应用声称一致质量。

## 四、四月模型卡与七月技术报告是不同层级的补证

**模型卡确实存在，但不是 2 月公告本身有实验附录。** [Flash-Lite 卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Lite-Model-Card.pdf)明记 2025-04-10 发布，[Flash 卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Model-Card.pdf)明记 04-15。第 2 页共同写 2.0 系列延续 1.5 的 **稀疏 MoE Transformer** 路线；直观上一个输入单元不必每次经由所有专家，设计有机会把模型存量与每步生效计算分开。Flash 卡写 Google TPU，Lite 卡更具体地标 **第六代 Trillium 用于训练和推理**。两份材料都不充分说明各分支专家数量、路由、总参数/活跃参数、稀疏比例、模型压缩或部署吞吐。不能从模型叫 Lite 和单价更低就补出降本机制，更不凭系列描述给 Pro 或 Thinking 装定同一个精确规格。Flash 卡把发布卡片时的图像输出也标为实验；卡片记录的输出/工具状态不能倒推二月的每个产品表面。

**先核表是否真有新观测。** 两份卡片的第 4 页都把 13 项、4 列（去掉 2.0 Pro 实验）放在正式文档中。逐项核对每份 **52/52** 个值与二月图同样，连 LiveCodeBench 日期、Lite 的 **公开预览**列头、MRCR 的反例都在。卡片后来加入了架构、用法与局限，是额外的一手证据；但卡片分数的相同内容只是另一个载体，**不能数作两次独立复现或稳定 Lite 重新测试**。卡片写的“速度相近”“两倍速度”等仍没有同任务延迟百分位、硬件条件和吞吐曲线供这篇公告验证。

**后续报告才显示可评判的方法差，而不是给旧表补同一分母。** [Gemini 2.5 技术报告 §3、表 2–3、附录 8.1 Table 11，固定 arXiv:2507.06261v1](https://arxiv.org/html/2507.06261v1#S3)明确列作为对照的 `gemini-2.0-flash-lite-001` 与 `gemini-2.0-flash-001`，其中 Lite 已是后续稳定系列的 ID，不是 2 月预览串。报告正文区分单次与多次候选配置，说明总的 Gemini 评测默认采样、一般 pass@1、部分小评测取多次平均，若引用外部榜另记来源。对照最有意义的同名行如下：

| 口径 | 1.5 Flash | 1.5 Pro | 2.0 Lite | 2.0 Flash | 应怎样读 |
| --- | ---: | ---: | ---: | ---: | --- |
| 二月 LiveCodeBench v5，10/01–02/01 | 30.7 | 34.2 | 28.9 | 34.5 | 原图的后段日期窗；Lite 与 Flash 差 5.6 点。 |
| 七月报告的 LiveCodeBench，01/01–05/01 | 30.3 | 29.7 | 29.1 | 29.1 | 同名指标但日期窗不同，两个 2.0 对照同显示值。不能说 Flash 真从 34.5 退到 29.1。 |
| 二月 MRCR 1M | 71.9 | 82.6 | 58.0 | 70.5 | 二月图未列题构造与干扰项数。 |
| 七月 MRCR‑V2 八针，≤128K | 18.4 | 26.2 | 11.6 | 19.0 | 多长度条件内的汇总，非 1M。 |
| 七月 MRCR‑V2 八针，恰 1M | 10.2 | 12.1 | 4.0 | 5.3 | 固定 1M 的更难方案；不是旧 MRCR 的重报分数。 |

八针新版在附录里明确说加深了相似提示之间的区分、由先前披露方法的 4 针改成 8 针；不能反过来把这个解释当 2 月图没公开的完整提示协议，也不能混同两个不同发布者的同名八针任务。七月报告内部，Flash 从 ≤128K 的 19.0 到恰 1M 的 5.3，是不同长度条件的 **−13.7 点**，Lite 的 11.6→4.0 是 **−7.6 点**；两个条件集合不一定只换长度的逐题配对，不作长度因果估计。跨报告比较时，二月 Flash 70.5→七月 Flash 5.3 不能写成“产品掉了 65.2 点”，因为量表标签和实验协议换了。附录尤为重要：七月的≤128K 汇总不是一个精确 128K 的点，原表的 1M 两行又不能跟 LOFT 或一般找针模型卡结果交换。七月报告未给 2.0 Pro Experimental 同行，仍不足以复现 2 月 Pro 在这些图上的每个差值。

## 五、真正可计算的发布承诺：单价、上下文阈值与成本条件

旧稿只读到“约四万张不同照片，逐张生成一句说明，不到一美元”；主文确实只给了这个成本例子。但同日[开发者文](https://developers.googleblog.com/en/gemini-2-family-expands/)并没有把主张留在定性层面，附[历史 Gemini Developer API 价格原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Gemini-family-pricing-comparison-2.0-flash-lite.original_ndNIfQR.png)，单位是**美元／百万 tokens**。图没有 Pro 实验版单价；这张表也不是 Vertex 托管报价、Gemini Advanced 订阅费或当前仍售模型的报价。以下仅复原当日的公布口径，其中尚未生效的项目单列。

| 开发者历史报价 | 文本／图片／视频输入 | 音频输入 | 文本输出 | 定价图的缓存列（图注为即将推出，不作为当日实收费） |
| --- | ---: | ---: | ---: | --- |
| 1.5 Flash，prompt ≤128K | 0.075 | 0.075 | 0.30 | 0.01875 |
| 1.5 Flash，prompt ＞128K | 0.15 | 0.15 | 0.60 | 0.0375 |
| 2.0 Flash-Lite | 0.075 | 0.075 | 0.30 | 0.01875 |
| 2.0 Flash | 0.10 | 0.70（2025-02-20 起；之前照其他输入模态费率） | 0.40 | 文本／图片／视频 0.025，音频 0.175 |

这里最容易误读了两层。“单一价”是**每种输入类别**不再按长短分档，不是 2.0 Flash 任何模态一个价。Lite 与旧 Flash 的**短请求**输入和输出同价，对**长请求**价刚好折半；却不能只凭价目相同推出时长相同。2.0 Flash 对旧短档贵三分之一、对旧长档便宜三分之一（限表内文本/图像/视频与文本输出价格）；音频生效日另有很不同的数字，不能套用三分之一法则。缓存价与可使用缓存，是图中分开的事情。原文“有更高限速”是提供方发布，张贴的价格表并没有各账号的 RPM、TPM 与真实持续吞吐，一项应用有多少有效请求/分钟，不能从这张图计算。

### 5.1 从价格图复算一个可被推翻的混合流量说法

假设用**完全相同**的未缓存文本/非音频输入量和文本输出量，不计工具、重试或输出长度的策略改变。把每个请求都按旧短档计，所得合计为 $C_0$，其中那些本来超过 128K 的请求按短档计出的金额占比为 $f$。套价可直接得：

$$
C_{\mathrm{1.5\ Flash}}=(1+f)C_0,\qquad
C_{\mathrm{2.0\ Flash}}=\tfrac43 C_0,\qquad
C_{\mathrm{2.0\ Lite}}=C_0.
$$

故 2.0 Flash 相比 1.5 Flash 更便宜的阈值是 **$f>1/3$**。$f$ 是以旧短价格计算的**费用权重**，不是“每三次调用中恰有一次长调用”。比如各有一个 50K 和 150K 输入、各生成 1K 文本输出，$C_0=\$0.01560$，长请求占 $0.01155/0.01560≈74.04\%$。三者的估算费用分别为 **\$0.02715、\$0.02080、\$0.01560**。这构成开发者原文“在混合上下文中可以更低”的正例；只有第一个短请求时，2.0 Flash **\$0.00540** 反比旧版 **\$0.00405** 贵。假设去掉了真实输出长度差，不能据此给用户结论“生产成本下降 23.4%”；它是按图重新算出的条件，而不是观测。

### 5.2 四万图不到一美元是输入量假设，不是计件价

取 40,000 恰为算例，那么低于 \$1 相当于 **每张平均低于 \$0.000025**。用图上 Lite 的输入 \$0.075／百万与输出 \$0.30／百万，若每图有平均 $I$ 输入 tokens（含提示）与 $O$ 输出 tokens，则这一预算要求 $I+4O<333.33\ldots$。例如仅为检验量级：假定每次 258 个图片 tokens、10 个指令 tokens、12 个输出 tokens，则 40,000 次合为 **\$0.948**。若每图占两个 258-token 份，则单输入已是 **\$1.548**，尚未生成说明就超过一美元。[官方 token 计数说明](https://aistudio.google.com/docs/tokens)把 258 作为小图/每瓦片的计数量级且允许较大图分瓦片；本例只用该量级解释限制，**不是**对首发照片分辨率与瓦片数量做历史认定，也没调用计数接口。相同假设下，多轮重试、变长文字、不同图像大小都会改变平均价；更没有提醒从这个例子推四万图的处理用时、正确率或供应侧真实硬件成本。

按功能、正确率与费用合在一起算，Lite 的历史适用方向是很多短的文本交付（如对公开图片写简短标注），在功能必须内建搜索/执行或长上下文任务困难时，上表显示不能只按价选。最有信息量的下一步会是把使用者真正关心的任务和误差代价固定后，在相同输入与工具下分别登记成功样本、预算、延迟和失败，而不是为这篇历史新闻重跑现已变化的端点。本稿没有做这样的运行。

## 六、Audit 收束：哪些事实可以归档成可引用依据

| 历史疑问 | 裁决与可复核入口 |
| --- | --- |
| “2 月的三个 API 版本都是从实验毕业” | **撤回。** [API 02-05、02-25、02-28 各条](https://aistudio.google.com/docs/changelog#02-05-2025)把 Flash 的 GA、Lite 预览与后续 GA、Pro 实验及 Search 接通分开。主文的全员标题不是端点权限表。 |
| “主文的 13 项没有可读数字，所以只能概括格局” | **修订。** [主博 GIF](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light1x.gif)与[开发者同表](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image6.original_JY99INi.png)可核 65/65；最大与反例都可发表为作者报告，不能捏造未公开的实验过程与误差。 |
| “以 15 语言得到 6,000 独立考题；把 GPQA 百分比直接换成题数” | **均不成立。** [Global MMLU Lite 初期提交](https://huggingface.co/datasets/CohereLabs/Global-MMLU-Lite/tree/4c6fe771e4bb290b9134d6f127b8eba0957f30e9)核到共用 400 ID；[GPQA 原论文](https://arxiv.org/pdf/2311.12022#page=7)使 198 二元答题的假设可检，但它重构不了 64.7% 的 Pro 格。 |
| “后续卡片或七月报告重复证实二月的结果” | **区分。** 四月两卡原样重登各 52 格，提供架构与限制新材料而未披露独立重测；[七月 v1](https://arxiv.org/html/2507.06261v1#S3)采用不同日期窗、MRCR 变体乃至 Lite ID。证明有后续测量，不证明两个时期的数值可以相减当趋势。 |
| “同价且能保持延迟；约四万图就是统一计件价” | **需加条件。** [历史定价图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Gemini-family-pricing-comparison-2.0-flash-lite.original_ndNIfQR.png)能复算价格、长短基线与模态/生效时间；不提供图分布、实测延迟、云端运行配置及账单。 |

关键原件指纹（SHA‑256；公开固定文件或核读版本，不是声称存在另一场实验）：

- 主博基准 GIF：`e62f7246ad12052e0ece7849be8b7fe0a6bd7467214a7e8d05c17ee0b0743d9b`；
- 同日开发者基准图：`530d840962c6c813d7936df64239e904908a2f239e1288a4b9327e5728f9e5ab`；
- 开发者功能图／价格图：`fefc1d04c82a2eaf6cbae92a99d6670c33564b98d5061543623fc45e40f0c0be`／`cb01c65251cece4bb062920caa6087c003ebec0ad87b509dbd2302efd19cdef6`。

**读完后留下的结论**：这次发布是同一家族开始明显分担不同工作秩序的历史节点，不是从 Lite 到 Pro 排成的无条件能力直线。正式状态、可用工具、成本结算和测得的各任务表现都要列出条件。2 月图确实给出可读而有反例的数字，Pro 在多数所列点更高、Flash 在给定文档的事实性反而更高、旧 Pro 在 1M MRCR 仍领先。它最值得留给后来读者的正是这样的**分解比较**：先验收任务，再选端点，再读分数与预算，并把解释不完的分母和配置差明确留下。
