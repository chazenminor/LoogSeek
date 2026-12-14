# Gemini 1.5 Pro Now Available in 180+ Countries; with Native Audio Understanding, System Instructions, JSON Mode and more / Gemini 1.5 Pro 在 180 多个国家开放公开预览：原生音频理解、系统指令、JSON 模式等新功能

> ID: MK-20261123-LR-404
>
> Google 技术博客索引 #4 · 2024-04-09 · [Google Developers Blog 原文](https://developers.googleblog.com/en/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/)（Jaclyn Konzelmann、Megan Li，Google Labs）
>
> 阅读对象是 **2024 年 4 月的发布与接入边界**，不是 LR-401 的技术论文精读。旧的 [2024/04 permalink](https://developers.googleblog.com/2024/04/gemini-15-pro-in-public-preview-with-new-features.html)会重定向到这篇原文；交叉核对同日 Cloud Next、Vertex AI 与 Gemini API 发布日志、发布日固定修订的 Cookbook、条款档案，并复查原始三幅配图。本文不说明这些历史入口现在如何使用，也没有调用服务。

这次产品变化不是「终于发明了百万 token」，而是把部分研究能力变成了**公开预览可接入的输入、文件与输出接口**。最容易弄错的是，Google 同一天使用“Gemini”和“Studio”指了不同层级：浏览器里的 Google AI Studio、其开发者 API 与面向 Cloud 项目的 Vertex AI 并不共用每一项支持、发布状态和数据规则。**是否能接入、能送进哪些信号、能收到什么形状的输出、能否生产使用或持有某类数据，是四个独立问题。**

## 1｜4 月 9 日谁开放了什么？

| 当时的入口 | 原始记录 | 该记录不能替另一端证明什么 |
|---|---|---|
| **Google AI Studio**，浏览器试用与原型入口 | [2 月 15 日私有预览](https://developers.googleblog.com/en/gemini-15-our-next-generation-model-now-available-for-private-preview-in-google-ai-studio/)称标准档将是 128,000 token，受邀预览可试 1M，视频拆成帧且**不带声音**。4 月 9 日开发者公告显示已能把视频帧和语音一起用于问答，同时给演示台提供音频输入和系统指令 | 帧＋音轨是 4 月 Studio 的公开说法，不等于同日 Gemini Developer API 已经可收有声视频；Studio 界面也不是同名的 Vertex AI Studio |
| **Gemini Developer API**，同发布配套，开发者程序接入 | [4 月 9 日日志](https://aistudio.google.com/docs/changelog#04-09-24)列 `gemini-1.5-pro-latest` **Preview**，文本／图像／音频输入、File API、系统指令 beta、JSON MIME 参数与函数调用模式；[发布文](https://developers.googleblog.com/en/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/)把此入口的开放范围写作 180+ 个国家，并说视频中的帧＋语音 API 支持随后再到 | `-latest` 是当日公布的调用名，未公开权重快照，不能拿它跨日做版本唯一标识；180+ 为发布方口径，不是本次逐地区实测或冻结的国家清单 |
| **Vertex AI**，Cloud 项目中的端点和 Studio | [Cloud Next 专文](https://cloud.google.com/blog/products/ai-machine-learning/google-cloud-gemini-image-2-and-mlops-updates)称 1M Public Preview，且报告可处理音频流及视频音轨；[Vertex 4 月 9 日发布记录](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_09_2024)明确点名 `gemini-1.5-pro-preview-0409`，列出文本、代码、音频、PDF、视频及有声视频，系统指令在 Vertex 为预览 | 同天同系列不等于 API 名称、模型快照、请求格式、项目配额、条款相同；Cloud 写“可处理视频音轨”不能抹掉 Developer API 原文的 “随后” 限定 |

这是一次值得保留的**表面矛盾核查**：一篇[同日 Google 公司综述](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-next-2024-generative-ai-gemini/)还写了 1.5 Pro 的 *private preview*，但句子出现在 **Gemini Code Assist 的升级**段；[Cloud Next 开场稿](https://cloud.google.com/blog/topics/google-cloud-next/welcome-to-google-cloud-next24)和 Vertex 的独立发行项直接把 Vertex 1.5 Pro 记成公开预览。不是哪个“public”或“private”写错，而是不能删掉作用对象。另一个易犯的替换是把 4 月 9 日叫作“所有用户现已生产可用”：GA/预览与地理可达是两条轴，且原文没有可用性 SLA、排队时长或故障覆盖。

沿后续记录核对，不把后来的功能倒填：

- **5 月 14 日**，[Developer API 日志](https://aistudio.google.com/docs/changelog#05-14-24)才明确把内建视频和纯文本支持加入 File API，把 Pro 2M 记为**候补名单**；[I/O 原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-gemma-developer-updates-may-2024/)单独介绍更新版 Pro 和 Flash。这个日志记录的是 Developer File API，不是说此前没人能在 Studio/Vertex 上传视频。
- 两个 API 都后来用了同一个 **`gemini-1.5-pro-001`** 字面型号，但 [Developer API 日志](https://aistudio.google.com/docs/changelog#05-23-24)在 **5 月 23 日**标 GA，[Vertex 日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#May_24_2024)在 **5 月 24 日**标 GA。两个发布日期按各自来源保留，无法由相差一天推出是同一后端在同一时刻切换。
- **2M** 的时间标尺也不同：[Vertex 6 月 17 日](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#June_17_2024)说输入上限 1M→2M；[Developer 6 月 27 日](https://aistudio.google.com/docs/changelog#06-27-24)说 2M 的一般可用；[Vertex 9 月 24 日](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#September_24_2024)在 `-002` 与其他发布项旁另记 2M GA。可引用每个入口的记录，不能把 2M 写到 4 月，或把其中任一个 GA 日期变成整个家族统一发布。历史别名不是当前入口的建议；例如[Developer 2025-09-29 条目](https://aistudio.google.com/docs/changelog#09-29-2025)后来明列 1.5 世代下线。

## 2｜一次讲座试验里，有三个容易被混为一谈的“长”

**一是输入信号种类。** [2 月公告](https://developers.googleblog.com/en/gemini-15-our-next-generation-model-now-available-for-private-preview-in-google-ai-studio/)的 Studio 视频只有帧，[4 月正文](https://developers.googleblog.com/en/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/)把独立音频扩到 Studio 和 Gemini API，把视频帧＋语音写成 Studio 当时已有、Developer API 待开放；[同日 Vertex 版本](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_09_2024)则列有声视频。这里的“原生”最低限度说明当时的产品可把音频作为输入，用户不用先在本地转录；它不公开服务内部有无中间文本表征，不是模型能直接用语音回答，也不证明行业首例。[3 月报告](https://arxiv.org/pdf/2403.05530v1#page=9)此前已经有音频检索研究；这和 4 月某个**接口**第一次开放并不矛盾。

**二是可观测的 token 预算。** 直接看了发布页的 [College Quiz 原始截图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image4_oRNnQHx.original.png)。左下计数器是 **117,791 / 1,048,576**，约为这个界面上显示预算的 **11.233%**；后者为 $2^{20}$，解释了为何正文以「100 万」作近似。正文明说素材是一段 Jeff Dean 讲座录音、117,000+ token，且演示提速；截图这一帧内聊天区还显示等待模型回复，只证明准备状态与计数器，**看不到测验答案正确与否**，也不能断言计数器全部来自音轨。不能由这一帧读出刚好一百万 token 的回答质量、完整时长、音频分钟的通用 token 换算、输出上限或实际延迟。[早期报告的独立转录表](https://arxiv.org/html/2403.05530v2#S4.T5)用 15 分钟片段测词错误率，回答的也是另一件事，不能用其结果给这份测验补合格率。

**三是文件对象有多大、活多久。** [发布日固定提交的 File API 快速入门](https://github.com/google-gemini/cookbook/blob/ecd199690d1c6824f9731a64a763b14b6bf1e291/quickstarts/File_API.ipynb)与 [Audio 快速入门](https://github.com/google-gemini/cookbook/blob/ecd199690d1c6824f9731a64a763b14b6bf1e291/quickstarts/Audio.ipynb)都对应 GitHub 公共修订 `ecd199690d1c6824f9731a64a763b14b6bf1e291`（2024-04-09 14:58:15Z，静态阅读未运行）。与后来页面的当前限额无关，这份发布日资料就写了 **每文件 2 GB 的上限、项目共 20 GB、保留 48 小时**，可用资源标识作为同项目生成请求的媒体引用；能查文件元数据，不等于可当文件下载盘。它还把存储的文件与 API 密钥关联的**云项目**联系起来，并未说谁拿到可见文件名就能跨项目访问。文件占用的压缩字节和输入给模型的 token 是不同的表；在数据形态和其他上下文固定之前，2 GB 并不等于“单请求装 2 GB 的有效媒体内容”。同样，重复引用已上传文件不是承诺模型不重新处理输入，也不是上下文缓存的计费凭证（[6 月 18 日日志](https://aistudio.google.com/docs/changelog#06-18-24)另列支持上下文缓存）。48 小时说的是上传文件对象，不是所有提示、输出、日志或合规留存都在这个时点删除。

这组源材料足以回答“是否有输入口、是否已有发布日调用示例”：两份 Cookbook 的静态示例用 `models/gemini-1.5-pro-latest`，存储和生成是两个阶段。它不能回答“模型能否从教材里的画图与旁白冲突处作出正确判断”。需要的是同一材料给三组受控输入（仅转录、仅帧、有声帧），其中有些问题只靠给定信号能答、有些答案必须跨信号组合，再盲标答案和依据是否一致。比如自制课件两幅同样颜色的示意图、旁白只改一处对应规则，检查输出是否在规则反转后改对，而不是重复原来的表述。本次没有做这样的实验。

## 3｜系统指令、JSON 与函数调用：分别控制哪一层？

| 2024-04-09 的发布项 | 它改变的接口 | 不随之得到的证明 |
|---|---|---|
| **系统指令** | 为角色、格式、目标提供单列的控制输入；[原始界面图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image2.original_vYfZuyj.png)能看到 Studio 的独立栏，[开发者日志](https://aistudio.google.com/docs/changelog#04-09-24)称 beta，[Vertex 同日记录](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_09_2024)另称 1.5 Pro 与指定 1.0 Pro 稳定版可预览此功能 | 栏位和文案不构成权限边界；没测长文、互相矛盾的业务要求或多轮时的服从率 |
| **JSON 模式** | [原帖](https://developers.googleblog.com/en/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/)区分已可用的 REST/cURL 和还未到的 Python SDK；[4 月日志](https://aistudio.google.com/docs/changelog#04-09-24)写有 `response_mime_type`。最小契约是请求结构化编码，而非从音频/图像得到经过核实的事实 | JSON 语法可解析、不漏关键字段、字段值真实，至少是三层。不能回填“4 月已在每个入口用任意 JSON Schema 强约束”。[Vertex 6 月 25 日](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#June_25_2024)把 schema 的受控生成当成单独功能记录，而后又有 [9 月 GA](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#September_24_2024)条目 |
| **函数调用模式** | 开发者可限定是否允许返回文本、是否要求函数调用形式；[后续参考](https://ai.google.dev/gemini-api/docs/function-calling#function_calling_modes)把典型模式说明为 NONE／AUTO／ANY，即不调、可选、要求调用。四月文讲的是输出选择，五月日志才单列并行返回多个调用 | 选择调用、参数合法、应用授权并执行是不同的事件。模式不证明模型选对函数、校对过参数，或业务已执行；也不是允许读取或发送用户数据的权限声明 |

一个良性的抽取例：从自写展览资料输出有日期和作品名的对象。能正确解析对象还是可能把开馆日写成装展日；通过字段规范仍可能错。对同一资料报 **解析通过率、字段规范通过率、语义与来源正确率**，以及被限额、截断或没有答案的分母，才能知道错误在哪一层。函数调用再从中分出声明的调用通过率与业务验证，并非用 JSON 外形给可靠性盖章。首发没有上述实际分数。它交付的是让应用把这些环节分开掌握的接口，不是一条已测得的成功率。

## 4｜公告中的嵌入图其实可以核算，而且声称有一个明确的范围

[首发原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image3_Ix73238.original.png)不是 Gemini 1.5 Pro 生成质量榜。它与所链接的 [Gecko 论文 v1 Table 1](https://arxiv.org/pdf/2403.20327v1#page=7)一致，比的是**文本嵌入**：把句子或文档变成向量，用距离/排名支持找资料等任务。[开发者公告](https://developers.googleblog.com/en/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/)写 Gemini API 的 `text-embedding-004`、Vertex 的 `text-embedding-preview-0409`；[Vertex 4 月 9 日](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_09_2024)还把多语种预览型**另列**，到 [5 月 14 日](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#May_14_2024)其稳定的文本型名也为 `text-embedding-004`。Developer 日志的当日项写成复数 `text-embeddings-004` 并说可选小于 768 的输出尺寸，首发标题图及产品公告用的是单数 `text-embedding-004`；不把这一拼写差异本身判成有第三个检查点。官方把 Gecko 研究与发布服务对应起来；公开表没有足以逐字节确认研究权重、部署权重与服务调用设置一致的材料。

### 复算之一：64.37 不是 7 类等权均值

Gecko 256 维那一行依次给分类 **78.99**、聚类 **45.07**、句对分类 **87.25**、重排序 **57.78**、检索 **52.44**、相似度 **84.93**、摘要 **32.36**。若 7 类各占一票，算得 **62.6886**，不是图中的 64.37。[MTEB 原论文 Table 1](https://aclanthology.org/2023.eacl-main.148.pdf#page=5)对应的英文子集按类有 **12、11、3、4、15、10、1** 套数据，总计 **56**。用这七个权重：

$$(12\times78.99+11\times45.07+3\times87.25+4\times57.78+15\times52.44+10\times84.93+1\times32.36)/56=64.3711.$$

同样重算原图 **12 行**的总分，和发布的两位小数都在 **0.01 分以内**（用已舍入的分类均值本来就可能落在下一个 0.01）。因此 Avg 是数据集级组合而非各能力平票；**15 项检索**在整体比重超过只有 **1 项**的摘要，不能把 64.37 称为检索准确率。检索读出是排名前 10 的相关性排序指标（nDCG@10），不是拿它接进问答系统以后的答对概率。

### 复算之二：压小向量有收益，但不是每一列都赢

| 原图表内对象 | 维数 | Avg | Retrieval | Rerank |
|---|---:|---:|---:|---:|
| Gecko 研究版 | 256 | **64.37** | **52.44** | 57.78 |
| OpenAI text-embedding-3-large 的 256 输出对照 | 256 | 62.00 | 51.66 | **57.99** |
| instructor-xl | 768 | 61.79 | 49.26 | 57.29 |
| Gecko 自己的 FRet-only 对照 | 768 | 62.64 | **53.16** | 57.60 |
| Gecko 完整研究版 | 768 | 66.31 | 55.70 | 58.91 |
| gritlm-7b | 4,096 | 66.76 | 57.41 | 60.49 |

同是 256 维，Gecko 的总分 **+2.37**、检索 **+0.78**、重排序 **−0.21**；其 64.37 也高过图中的 **gtr-t5-xxl 58.97、gtr-t5-xl 58.42、instructor-xl 61.79** 三个 768 维外部基线。但如果把标题里的“全部”套到**同作者的完整 768 维 Gecko**，Avg 就不成立；如果把它当作“所有列”，自己的 FRet-only 768 检索 **53.16** 也高过 256 的 **52.44**。更高维的其他模型有更高总分。准确表述是：「**这个时间截面下列出的 768 维外部基线，256 维研究版的综合数更高**」，不是全球所有模型、所有任务或用户文档上的统治。按相同 float32 存储，768→256 只说明单向量的原始数值负载是 3,072→1,024 字节；不能据此承诺数据库索引体积、成本或请求延迟恰好变成三分之一。

[论文](https://arxiv.org/pdf/2403.20327v1#page=7)研究的是语言模型合成查询–文档训练对、再按候选文本重新赋相关标签，并在训练目标里同时约束较短的 256 维表示和完整的 768 维表示；这解释了为什么较短前缀是设计目标，而非随便截断任意一个嵌入模型。它的 FRet-only 行专门区分是否加入人工/MTEB 域内训练数据，提供了一种依赖检查，却没有公开此次 API 推理结果逐项对表或测试混入审核。一次作者表里的平均提升不能直接外推到企业检索领域；也不能用这个表替 1.5 Pro 的 JSON、音频或长上下文宣传给分。旧稿漏读了图，因而说嵌入结果没有数字；对这项现在可以补上**同期作者确实披露的数字**，而不是把整篇公告升格为独立运行的评测报告。

## 5｜地理可达、静态存储、推理地点与数据使用是四张表

[开发者原帖](https://developers.googleblog.com/en/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/)的 **180+** 是可接入市场口径；链接到地区页是会更新的文档，本次未找到 4 月 9 日的冻结名单，不能用今天的列表回数，也不能拿 180 解释部署在哪些数据中心。[同日 Cloud 专文](https://cloud.google.com/blog/products/ai-machine-learning/google-cloud-gemini-image-2-and-mlops-updates)另列 **11 个新增地点**（并说此前有 10 个），讲的是 Vertex 三类 API 的**静态数据驻留**。我逐项点过原文列举为 11，随后 US/EU 计算处理边界限定的是 [Vertex 同日列出的 1.0 Pro 若干型号与 Imagen](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_09_2024)，**不含这次的 1.5 Pro 预览型号**；这一行不足以为 1.5 Pro 证明推理地点承诺。更不能把地区 API 扩张等同于不保留数据或不使用数据。

从[官方历史条款索引](https://aistudio.google.com/docs/terms-archive/index)找到四月九日之前最新列出的[3 月 20 日版](https://aistudio.google.com/docs/terms-archive/terms_03_20_24)：它范围是 Developer 服务（含该入口的 AI Studio），将标为 Preview 的服务排除于生产用途，说明提交的提示及附带文件可以用来提供和改进 Google 产品与机器学习技术，可能由人在去掉账户和密钥关联后进行质量审阅，并明确不要提交敏感、机密或个人信息。是当时的服务用途和数据规则，不是说每次请求必然被人看。它也不是 Vertex 专门服务条款。反过来，Cloud Next 的“企业就绪”文字或 AutoSxS GA，不能覆盖 Developer 这条预览限制。

[5 月 2 日](https://aistudio.google.com/docs/terms-archive/terms_05_02_24)和[5 月 14 日条款](https://aistudio.google.com/docs/terms-archive/terms_05_14_24)后来才在档案中出现付费/不付费的数据使用分层：付费提示与输出按其处理条款不用于改进产品，但仍可能临时保存或缓存，并未说无运营日志；5 月 14 日另写在 EEA、瑞士、英国向用户提供 API 客户端时的付费要求。**不能把 5 月的规则倒回 4 月，也不能用 File API 的 48 小时推断个人信息自动获得相同的法律或系统处理保障。** 这里仅恢复历史文本，不作当前合同或地区可用性建议。

[Cloud 专文](https://cloud.google.com/blog/products/ai-machine-learning/google-cloud-gemini-image-2-and-mlops-updates)同期把提示管理、Rapid Evaluation 写作预览，把 AutoSxS 写作 GA。并排比较、版本管理和置信样式是团队**可以用来做验收**的工具。它们不代表 Google 已在这些工具上完成了首发 1.5 Pro 的可审计音频、JSON、函数调用可靠性测试，更不自动把某一功能的状态传给另一项。

## 6｜这次开放留下了什么可复用的判断？

如果复盘一个多模态产品，不应只记模型名与日期。给每个主张保留一行：**入口／版本名与日期、支持的输入模态组合、项目/文件期限、有效上下文预算、输出契约、实际评测分母和数据规则**。下一个团队拿到记录时，才能区分「视频不能发送」「可以发送但没有音轨」「声音读了但答得不对」。同理，生成了合法 JSON，只能沿输入事实继续查到“能否用于应用”，不能从形状跳过语义核验。对这篇公告来说，最值得称为创新的是把模型能力分成了这些可以各自测试与管理的产品层。

引用时，保留下面这些较短的证据卡，避免把不同入口的“现在”拼成一个时间：

| 证据卡 | 可复核的一手锚点 | 使用边界 |
|---|---|---|
| **两种公开预览、一个仍私测的渠道** | [Developer 4 月日志](https://aistudio.google.com/docs/changelog#04-09-24)：`gemini-1.5-pro-latest`；[Vertex 版本记录](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#April_09_2024)：`gemini-1.5-pro-preview-0409`；[同日 Code Assist 综述](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-next-2024-generative-ai-gemini/)的 private preview 指其集成 | 180+ 不定义 Vertex 地区、可生产性或以后哪天 GA，也没有部署权重同一性的证据 |
| **讲座演示与实际预算** | [原画面](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image4_oRNnQHx.original.png) **117,791 / 1,048,576**；[正文](https://developers.googleblog.com/en/gemini-15-pro-now-available-in-180-countries-with-native-audio-understanding-system-instructions-json-mode-and-more/)给出一则提速的 117,000+ token 讲座案例；[5 月日志](https://aistudio.google.com/docs/changelog#05-14-24)才记录 Developer File API 内建视频 | 界面和一个案例不能给测验正确率、视频音轨的对等实证或长输入的端到端时延 |
| **File API 不是长期存储或评测分母** | [发布日固定 Cookbook 原件](https://raw.githubusercontent.com/google-gemini/cookbook/ecd199690d1c6824f9731a64a763b14b6bf1e291/quickstarts/File_API.ipynb)写单文件 **2 GB** 上限、项目 **20 GB**、**48 小时** | 不等于一个请求的最大有效媒体、更不承诺其他留存；后续缓存是另一个接口 |
| **嵌入平均与评价取舍** | [发布原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image3_Ix73238.original.png)、[同版 Gecko Table 1](https://arxiv.org/pdf/2403.20327v1#page=7)、[MTEB 56 套权重](https://aclanthology.org/2023.eacl-main.148.pdf#page=5)。256 研究行的均值可重算 **64.3711**，同维对照和重排回撤可见 | 不是 Pro 的生成准确率，也不是全部模型/全部任务通胜或 API 权重核验 |
| **四月数据规则不等于之后的付费分层** | [2024-03-20 Developer 档案](https://aistudio.google.com/docs/terms-archive/terms_03_20_24)、[5 月档案](https://aistudio.google.com/docs/terms-archive/terms_05_14_24)、[同期 Vertex 地区公告](https://cloud.google.com/blog/products/ai-machine-learning/google-cloud-gemini-image-2-and-mlops-updates) | 合同对象、时间、静态数据与推理位置不得互代；不是关于当下可用性或合规的建议 |

PaperMods 0.5.6 Understand / Audit / Cards：通读原始发布，核对两个入口的日期化条目和发布日静态示例，查看三幅原配图并用正式基准反算综合分。仍缺 2024 年 4 月 9 日冻结的完整市场清单、两个端点的权重或逐项配额对照、长音频的分层准确率和延迟、JSON/函数调用的实测合规率、Gecko 研究到服务的配置对照。未运行任何模型或 Notebook，未读用户数据，未播放或下载讲座音视频。
