# Gemini 1.5 Flash debut and Gemini 1.5 Pro update / Gemini 1.5 Flash 首发与 Gemini 1.5 Pro 更新

> ID: MK-20261123-LR-408
>
> Google I/O · 2024-05-14 · [Google 发布原文](https://blog.google/innovation-and-ai/products/google-gemini-update-flash-ai-assistant-io-2024/)（Demis Hassabis 代表 Gemini 团队）；与[同日开发者说明](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-gemma-developer-updates-may-2024/)和[同日 Vertex 说明](https://cloud.google.com/blog/products/ai-machine-learning/vertex-ai-io-announcements)联读。
>
> 阅读对象：**1.5 Flash 出现在公开产品线时，容量、质量、延迟和价格分别改变了什么**。不把发布稿标成论文；研究结果回到 5 月历史 PDF，必要时和 6 月 arXiv v3 对照。3 月的首版长上下文研究见 LR-401，4 月 1.5 Pro 预览接入见 LR-404；本文不重复计算为同一模型或同一次证据。价格均是指定历史版本的刊载值；没有发起模型、计费或基准服务调用。

这次发布最有价值的是：**Google 把百万级多模态输入带到了不同价位，但没有把 Pro 的质量曲线一并带过去。** 三类证据各回答一件事：5 月公告能确认两个入口的 1M 预览，近发布期的原报告能确认四种语言、固定输入下较低的输出字符用时，历史价表能确认相同计费档内的更低单价。哪种输入真正需要更多上下文、何时因此变慢、以及按可用答案计还便不便宜，仍要看任务。报告里的好例子是长视频：同样 150 帧时 Flash 50.8%、Pro 56.3%；把完整的 1 fps 采样序列给 Flash，会升到 65.9%，超过只有 150 帧的 Pro，却低于同样看到完整采样的 Pro（72.2%）。信息预算能缩小乃至跨过某个不等条件下的质量差，不能抹去同条件的差距。[5 月原报告，表 9，第 25 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=25)；[v3 对照](https://arxiv.org/pdf/2403.05530v3#page=25)。

## 1. 先锁定版本：发布日、商业入口与研究检查点不是一个时钟

### 5 月报告可以回到原件

旧稿停在发布文的 `goo.gle` 跳转。这次打开了它：[原文技术报告短链](https://goo.gle/GeminiV1-5)落到可直接替换的 [Google Cloud Storage PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf)。本次取到的现版对象 generation 为 `1730305616797550`，对象元数据创建于 2024-10-30 16:26 UTC，154 页，**不是 5 月 14 日的冻结版**。

近发布时间的可核材料是同一 Google PDF 地址的 [Internet Archive 目录（5 月 14 日至 6 月 14 日）](https://web.archive.org/cdx/search/cdx?url=https%3A%2F%2Fstorage.googleapis.com%2Fdeepmind-media%2Fgemini%2Fgemini_v1_5_report.pdf&from=20240514&to=20240614&filter=statuscode%3A200&output=json)：5 月 17 日 19:18:06 UTC 的抓取为 `MJ43EGTWW2FTLP6PIY54RCTB2FLBWUDN`。实际打开、提取正文和渲染图表用的是[6 月 1 日原字节回放](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf)，计算所得 Base32 SHA-1 与该 5 月抓取记录一致；PDF 153 页，编译元数据 `2024-05-17 16:44:52 UTC`，SHA-256 `64510f1079490ee11109aaff2bc92655011f878eba496910c18345af013628c2`。因此下文称它“5 月件”，但**不能据此说 I/O 当天页面上传的就是这串字节**。

[arXiv 提交史](https://arxiv.org/abs/2403.05530)的 3 月 8 日 v1、4 月 25 日 [v2](https://arxiv.org/html/2403.05530v2)以原 1.5 Pro 为研究对象；6 月 14 日提交的 [v3](https://arxiv.org/pdf/2403.05530v3)有本篇所需的 Flash、更新 Pro、服务实测及模型卡。还可见 8 月 8 日 v4、12 月 16 日 v5。不能拿 v1/v2 当 Flash 实验来源。5 月件与 v3 的表 3、表 9 核心单元格一致，表 1 的语音胜项计法却有变动（见 §6）；较晚稿不是一项独立重复。

### 哪个版本在什么地方可用

| 2024 年日期 | 入口、对象 | 当时能从原始材料确认什么 |
|---|---|---|
| 5-10 / 5-14 | Developer Gemini API / Google AI Studio | [API 日志](https://aistudio.google.com/docs/changelog#05-10-24)把 `gemini-1.5-flash-latest` 预览登记在 5-10；5-14 I/O 是面向公众的正式公告，同日 [Cookbook 固定修订](https://github.com/google-gemini/cookbook/blob/d02da75312127ea5fb05c7584298ea32f443017d/quickstarts/Gemini_Flash_Introduction.ipynb)实际指向这个别名，并把 input/output 限制作为分开的字段查询。公告给 1.5 Flash 和 1.5 Pro 的常规预览窗口为 1M；开发者 I/O 回顾称预览覆盖 200 多个国家和地区（含欧洲经济区、英国、瑞士），这不是 Cloud 计算区域数或 5-10 的逐日覆盖名单。 |
| 5-14 | Vertex AI / Cloud | [Cloud 发布日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#May_14_2024)将 Flash 明确记为 `gemini-1.5-flash-preview-0514`，支持文本、代码、音频、PDF、视频及带声音的视频输入分析，生成目标主要是文本。Cloud I/O 文章给 Flash 1M，发布日志把包括两种 1.5 的批预测列为预览；不是调用 Notebook 就会落到该 Cloud 端点。 |
| 5-14 | Pro 的两种窗口、消费产品 | AI Studio / Vertex 的 **2M 是 Pro 的排队私有预览**，不是 Flash 公开窗口。本日 [Gemini Advanced 公告](https://blog.google/products-and-platforms/products/gemini/google-gemini-update-may-2024/)的订阅版又是另一个入口，公告给 1.5 Pro 1M。主帖提到 Pro 在 AI Studio 可对上传视频使用画面和音频，开发者帖把原生音频、system instructions、JSON mode 追溯到 4 月并宣布新增视频帧与并行函数调用；不能把所有这些功能都算成 5 月才给 Pro，也不能按一个入口套另一个入口。 |
| 5-23 / 5-24 | Developer API / Vertex AI | Developer [5-23](https://aistudio.google.com/docs/changelog#05-23-24)、Vertex [5-24](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#May_24_2024)分别登记 `gemini-1.5-flash-001` 与 `gemini-1.5-pro-001` GA；5-14 开发者帖说“将于 6 月 GA”是发布时的预计说法，实记按两个日志。GA、扩容与起始计费可发生在不同日子。 |
| 6-17 / 6-27 | Pro 的 2M 开放、独立功能 | [Vertex 6-17](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes#June_17_2024)记 Pro 输入由 1M 提到 2M；[开发者 6-27](https://developers.googleblog.com/en/new-features-for-the-gemini-api-and-google-ai-studio/)宣布 Pro 2M GA。Developer 日志另于 6-18 登记 context caching，Vertex 6-27 列 Pro 缓存。缓存支持和长窗不应合成一个首日已普遍可用的功能。 |
| 8-12 / 9-24 / 10-03 | Flash 后续价格和不同模型 | 8-12 才是第二段降价（§4）。9-24 [新稳定版本](https://aistudio.google.com/docs/changelog#09-24-24)包括 `gemini-1.5-flash-002`；同名可变别名不是权重承诺，日志 11-21 又记录 Flash 别名路由更新。5 月件 §8 已讨论研究版 **Flash-8B**，但 [Developer 日志](https://aistudio.google.com/docs/changelog#08-27-24)是 8-27 才记其实验端点、[10-03](https://aistudio.google.com/docs/changelog#10-03-24)记 `gemini-1.5-flash-8b-001` 稳定发布。不可从 8B 倒填 5-14 Flash 的参数或价格。 |

主帖的上下文可视化是动画；其页面替代文字列 Gemini 1.0 Pro 32,000、GPT-4 Turbo 128,000、Claude 3 200,000、Gemini 1.5 200 万。按图面口径，200 万约是 128,000 的 15.6 倍、200,000 的 10 倍。那比较的是各自所列规格/容量，图上第四列未把两种 Gemini 1.5 和两档开放状态画开。作为交付指标，应另外查**输入上限、输出上限、文件/模态限制、配额**；附录模型卡同时把系列输入写作视频至约 2 小时、音频至约 22 小时，输出为文本；这是研究/模型层规格，不是 1M Flash 预览可以把两种最大时长同时送入的证明。输入规格不是输出长度，也不是该长度下准确率或时延的承诺。[原动画（官方素材）](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_videos/gemini_2M_tokens.mp4)；[I/O 开发者回顾](https://developers.googleblog.com/en/google-io-2024-recap-making-ai-accessible-and-helpful-for-every-developer/)。

## 2. Flash 做了什么：先拆模型结构、训练动力与部署系统

5 月件 §3、§4 和附录模型卡给出的线路比主帖多得多。**1.5 Pro 是稀疏 MoE Transformer，Flash 是稠密 Transformer 解码器。** Pro 用路由选择一部分权重参与计算；Flash 不是把每个 Pro 专家的权重缩小后原样保留。Flash 解码层让注意力和前馈模块并行计算，并用较高阶的预条件方法训练；前者给 TPU 编译执行留下更短关键路径的空间，后者针对训练更新的条件。直观上，串行块的前馈要等注意力产生更新后的输入；并行表述可让两个分支读共享输入并随后和残差合并。类似结构的算式和实现缘由见 [PaLM §2](https://www.jmlr.org/papers/volume24/22-1144/22-1144.pdf#page=7)；这不是 Flash 完整实现或其独立加速归因。并行了同一层里的算子也不等于自回归生成可以不等上一个 token。[5 月件，§3.2、§4，及附录模型卡第 104–106 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=6)；[v3 的 §3–4](https://arxiv.org/pdf/2403.05530v3#page=6)。

**训练路线。** 报告说 Flash 训练中使用更大的 1.5 Pro 做在线蒸馏。高层理解是学生优化时可以获得教师输出的训练信号，并非上线后逐请求让 Pro 回答，也不是说 Flash 复制 Pro 权重开局；模型卡明确写随机初始化，且模型训练完成后是静态模型。“在线”修饰蒸馏信号生成方式，“静态”修饰训练产物，两者不矛盾。5 月件引用 [Anil 等的 online distillation](https://arxiv.org/abs/1804.03235)等，v3 增补 [Agarwal 等的 on-policy distillation](https://arxiv.org/abs/2306.13649)。这些可解释为什么训练中教师反馈可能比预先缓存一批固定答案灵活，但引用并不证明 Flash 恰用文献中某个损失、采样方式或教师同步法。两版 §4 披露系列用多个 4,096 芯片规模的 TPUv4 pods、跨数据中心，预训覆盖文档/代码及图、音、视频，随后做指令与人类偏好调整；没给 Flash 专属的总芯片数、算力、训练 token、各模态占比、蒸馏环节占比，也没给层宽、总参数/部署内存、数值精度和单独的蒸馏消融。

**能说明到哪。** 更小的稠密学生、算子并行、架构、训练数据不同和部署设置共同变化。报告测到的是最终模型/系统的比较，不能分出各因素的净效应，也不支持“学生成绩一定被教师锁死”。表 11 的 DROP、表 18 的 DUDE 或 V* Bench 等中心值就是局部学生分数超过 Pro 的反例；这仍非证明有统计显著的普遍反超。报告对 Pro 相对 1.0 Ultra 的训练算力改善是定性陈述，不能变成 Flash 节省了多少训练算力、多少参数或多少服务毛利。

## 3. “快”怎样量：字符归一化、四种语言、每组 32 请求取最小

[5 月件 §3.3、表 3](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=6)固定了 **10,000 输入字符**，不是 10,000 tokens，也不是整段 1M 或视频。Gemini 和 Claude 3 走 Vertex AI 流式 API，GPT-3.5/4 走 OpenAI 流式 API。句子说对 32 个请求计算按输出字符平均的时间、再报告 32 次中的最小值以降低流量扰动。表头单位为**毫秒/输出字符**，越低越快；没公布故障处理、流量分布、提示词、完整完成时间或 p50/p95 原始值。表中部分原数及同比：

| 输出语言 | 1.5 Flash（ms/字符） | 1.5 Pro | Claude 3 Haiku（表内第二） | GPT-3.5 Turbo | 读者换算：Flash/Pro 字符生成速率 |
|---|---:|---:|---:|---:|---:|
| 英语 | 1.5 | 4.3 | 2.2 | 2.6 | 2.87 倍 |
| 日语 | 4.3 | 10.9 | 10.7 | 12.9 | 2.53 倍 |
| 中文 | 5.2 | 14.1 | 12.8 | 18.4 | 2.71 倍 |
| 法语 | 1.9 | 4.7 | 3.0 | 4.1 | 2.47 倍 |

**复算。** 英语 Flash `1000/1.5 ≈ 667 字符/秒`，Haiku `1000/2.2 ≈ 455`；字符速率增约 46.7%，或说每字符耗时降约 31.8%，分母和方向不同。这支持原文“超过 650 字符/秒”的读法。中文的同模型换算只有约 192 与 71 字符/秒（Flash、Pro），不宜把英语的 667 当所有语言吞吐。日语和中文两个例子同样表明所有语言采用一个字符→token 比例会失真。表中的“每字符”还不说明不同模型是否写了一样长的答案、首字符前等了多久或完成了同样质量的任务。

[6-27 Vertex 文章](https://cloud.google.com/blog/products/ai-machine-learning/vertex-ai-offers-enterprise-ready-generative-ai)的“给 10,000 字符时平均比 GPT-3.5 Turbo 快 40%”脚注引的是 [6 月技术报告](https://arxiv.org/pdf/2403.05530v3#page=6)，并不是另一次独立实测。英语表值的每字符耗时降幅是 `(2.6−1.5)/2.6=42.3%`；四语相同权重算各自相对耗时降幅得约 **58.6%**（42.3%、66.7%、71.7%、53.7%）。这两种复算都不能追定文章“平均 40%”用的是哪组语言、分母或聚合；不把 40% 当四语精确均值。文章另说启用缓存且输入大于 32,000 **字符**时输入价可低至特定比较比例，也不是普通未缓存输入账单。

从这些数能为 5 月定位建立支持：**所测语言、提示规模和端点里，Flash 的最佳观察项每字符用时最低**。不能进一步说具有某个首 token 分位数、百万上下文端到端延迟，或高峰负载下的最大并发吞吐。一次任务的时间至少包括排队、上传/预处理、前缀处理、首响应及流式输出、后处理与可能返工，表 3 未将这些阶段逐项分开，还有不同平台的网络与服务层条件。小规模请求中空闲的最佳值，并不估计排队时用户的经验。关键缺项是输入的 token/图像/音频分布、实际生成长度、缓存命中、区服硬件与调度、完整 32 值、错误及超时、精确 checkpoint ID 和同量级竞争者的同预算结果。

## 4. “便宜”怎样量：5 月已有明确价表，但 Developer 和 Vertex 不能混算

I/O 主帖没有报金额；它已经链接到同日开发者说明，从那里可以追到历史价表。最有信息的是两张官方原页的快照，而不是今日链接展示的价格。

| 证据日期及平台 | Flash：低档输入 / 输出 | 1.5 Pro：低档输入 / 输出 | 长档及计费单位 |
|---|---:|---:|---|
| [Developer，5-18 归档](https://web.archive.org/web/20240518100331/https://ai.google.dev/pricing)；当时页面标付费从 5-30 开始 | $0.35 / $1.05 | $3.50 / $10.50 | 低档按提示 ≤128K tokens，表中金额为每百万输入/输出 tokens；提示 >128K 时 Flash $0.70 / $2.10，Pro $7.00 / $21.00。 |
| [Vertex，5-21 归档](https://web.archive.org/web/20240521051657/https://cloud.google.com/vertex-ai/generative-ai/pricing)；原页注明新价 6-14 生效 | $0.000125 / $0.000375 | $0.00125 / $0.00375 | **文本**均按每 1,000 字符，提示阈值仍分 ≤128K 与 >128K，长档把上述文本费率翻倍。图像按张、视频与音频按秒，不能直接代入文本费率。 |

两张表在各自平台的同计费档内，Flash 的输入与输出基础单价均为 Pro 的 **1/10**。这比较的是当时列出的标准费率，不含缓存、赠送额度、重试、安全过滤、附加基础设施或回答长度的变化。Developer 这张快照还把 Flash 免费档列为 15 RPM、100 万 TPM、1,500 RPD，Pro 列为 2 RPM、32,000 TPM、50 RPD；两个付费档均列 360 RPM、1,000 万 TPM、10,000 RPD。RPM/TPM/RPD 是每分钟请求数、每分钟 token 数及每日请求数的额度，**不是**表 3 的实测服务容量。页面将免费/付费“提示及回复用来改进产品”的状态分列为是/否，属于当时的 Developer 条件，不是数据不留存或 Vertex 适用同一规则的承诺。[Developer 5-18 历史价表](https://web.archive.org/web/20240518100331/https://ai.google.dev/pricing)；[Developer 5-14 更新日志](https://aistudio.google.com/docs/changelog#05-14-24)当日仍把两个 1.5 的 billing 标为稍后开放，因此也不把该表标成“5-14 已经扣费”。

**读者算账。** 用 5 月 Developer 低档、假设纯文本请求 100,000 输入 tokens、1,000 输出 tokens，Flash 为 `0.1×0.35+0.001×1.05=$0.03605`，Pro 为 `$0.36050`。若 200,000 输入，输出仍 1,000 tokens，Flash 上长档为 `0.2×0.70+0.001×2.10=$0.14210`，并不是把前一笔账单乘二。低档边界是**输入提示长度**，不是“输出也要超过 128K 才用长档输出价格”。Vertex 的历史文本字符按 UTF-8 code points、排除空白，不能将同一串文本跨平台按一个固定转换率核死。商业价格也不披露 Google 的单位硬件成本。

[8 月 Developer 公告](https://developers.googleblog.com/en/gemini-15-flash-updates-google-ai-studio-gemini-api/)则说 8-12 起这个短档改成每百万 $0.075 / $0.30。与 5 月原价直接复算输入降 **78.57%**、输出降 **71.43%**，与公告约 78%/71% 的量级相符；[Vertex 公告](https://cloud.google.com/blog/products/ai-machine-learning/lower-costs-more-languages-for-gemini-on-vertex)报告的是各自档位“最高约 85%/80%”，不能和前者互相替换，更不能倒写到 I/O。缓存重复前缀与批量作业也应单独记成本与等待。对于一个实际工作量，较合适的分母是“最终达到同一验收条件的结果数”；同批收费加上下游复核/重试，再除以此数。没有这组共同分母，就不能把条目单价比换成总体节约比。

## 5. “能读多久”和“用得好”是不同的观测

### 5.1 诊断先把任务做小：长前缀概率、单针召回、相似目标辨别

- **图 7，下一 token 预测。** x 轴是序列位置（对数分段），y 轴是前缀内累积平均 NLL（正确下一个 token 的负对数概率的平均，低为好）；作者使用留出的长文档，并将同仓库文件打乱再拼成长代码序列。Flash 曲线到 **文档 1M、代码 2M**；到代码 10M 的曲线/作者对幂律尾段讨论属 Pro。图上的 R² 与拟合虚线也不宜写成“Flash 每个输入都有效理解了 2M token”。即使 NLL 下降，也可能利用重复代码提供的预测线索，不能推出对所有早期事实有同等依赖。对外模型无法获得 logits，所以图没有一条等口径的第三方曲线。[5 月件，图 7、§5.2.1.1，第 10–11 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=10)。
- **图 8–10，单针。** 人为把一个带明显标记的数字、视频帧文字或短音频关键词插入长背景并指定查询。Flash 的约 2M 研究条件下，文字 100%，视频约 99.8%；§5.2 总述把音频写成 **99.1%**，§5.2.1.4 详段另给 Flash **98.7%**。原图 10 上的热图是 Pro 与 Whisper→GPT-4 Turbo 管线，不是 Flash 逐格，无法确定两种 Flash 百分比的切片和分母是否完全相同；v3 同样保留这两个数字。报告前置图 1 的 10M 级结果标明来自 **2 月 Pro**，视频始末包含多份同一纪录片、抽样 1 fps；显式标记检索既不是逐帧动作还原，也不是逐词转录或多证据问答。竞争方灰色/API 不支持要单独记，不能当作可回答任务上的错误率。[5 月件，第 2、10、12–14 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=12)；[v3 §5.2](https://arxiv.org/pdf/2403.05530v3#page=10)。
- **图 11–12，难度不是只加长度。** 图 11 让同一次输出中找齐 100 个不同目标，使用 2 月 Pro，约 1M 时是超过 60% 的目标级召回量级，不能当 Flash 分数。图 12 的 MRCR 才给 Flash：2,000 个构造对话实例，以累积字符串相似度对比多个曾发生过的请求，故意让主题/形式相似或让先后顺序成为歧义。Flash 大约 20K 后超过该对比中的 GPT-4 Turbo，Flash 与 Pro 在 1M 处作者写约 0.75；原图两条尾段接近 0.72–0.75 的图读量级。它是平均相似度，不能替换成“75% 完全找对”，也不证明在 1M 处用上了每一段。图上的长度受各 API 上限约束，不能从跨过交点外推出所有模型的完整长度段。[5 月件，图 11–12，第 15–16 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=15)。

以上三项分别测序列预测、已知形式的定位、近似干扰中的匹配。一个窗口能收进去更多信息，但何时能精确区分证据、何时生成答案仍有可能错，需要接下来不同任务的读出。

### 5.2 更接近使用的任务：输入质量、覆盖、方向和比较分母有时比窗口更重要

**长视频，表 9。** 1H-VideoQA 任务描述为 **125 个五选一题**，覆盖 40–105 分钟的公开视频；按 1 fps 取帧，再给 16 帧、150 帧或不再下采样，zero-shot。没有把 1 fps 叫视频原始完整帧率；原报告表也没有把原音轨作为同一比较条件列出。Flash 为 **39.7 / 50.8 / 65.9%**，Pro **45.2 / 56.3 / 72.2%**，GPT-4V **36.5 / 52.3% / 未支持**。Flash 随更多帧 +26.2 个百分点；它对 GPT-4V 同帧由 +3.2（16 帧）转为 −1.5（150 帧）。同样给到全部 1 fps 样本，Flash 比 Pro 低 6.3 个点。因此有两类对照：固定帧数看模型质量，改帧数看观察覆盖。图 15 **只有 Pro** 的第一帧/16/150/全帧柱状。三分钟 EgoSchema 的 70.2%→72.7%（16→150 帧）与 1H-VideoQA 下的 45.2%→56.3% 是两套题，支持长视频任务更能区分取帧的价值，不是同分布实验。[5 月件，图 15、表 9，第 23–25 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=24)。

**表 9 分母独立核查。** 五选一均匀随机的期望准确率 20%。若 125 道题各计一次 0/1、等权，分数应以 0.8 个百分点为步距；表 9 所有 8 个有分数格均不符合正常取一位小数的这些离散点。反查 126 作分母：Flash 的 50、64、83 个正确数会四舍五入到 39.7、50.8、65.9；Pro 的 57、71、91 个会到 45.2、56.3、72.2，GPT-4V 的 16 帧 46 个会到 36.5。但 GPT-4V 的 150 帧 52.3 仍不吻合（66/126 应为 52.4）。因此 **126 只是能复原七格的诊断值，不是查到的真实题目数**。附录举了失败例子，未见相应逐题计分、缺失处理、权重或样本量明细，不能枚举正确数、配对置信区间或显著性。[表 9 同一报告版本](https://arxiv.org/pdf/2403.05530v3#page=25)；[v3 附录 §12.5.2](https://arxiv.org/html/2403.05530v3#S12.SS5.SSS2)。

**长语音，表 8。** 内部 YouTube 任务是转写 15 分钟片段，按词错误率（WER）读，不是找关键词。无分片时 Flash 8.8%、Pro 5.5%、1.0 Pro 100%；固定 30 秒分片的 1.0 Pro 7.8%、Whisper 7.3%，未分片 Whisper 12.5%、USM 8.8%。Flash 不分片即适用，低于旧 1.0 Pro 的不分片错误，但比两个分片对照或 Pro 差。3.3 个百分点与约 **60% 相对额外 WER** 是相对 1.5 Pro 的不同口径。片段未经分割和较低错误率并非同一目标，报告没有给各自运行时、转写总词数或端到端人审成本。[5 月件，表 8，第 23 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=23)。

**学一个新任务，表 4–7、图 13。** MTOB 以约 250K tokens 的语法书、约 2,000 词条与约 400 平行句为整套输入；另有约 100K 半书，以给接不下全套的 GPT-4 Turbo/Claude 留出共同条件，及 0-shot 对照。Flash 的 0→半书→全套人工评分（0–6）是 Kalamang→英 **0.14→3.00→3.14**，英→Kalamang **0.08→4.94→4.66**。后者不是资料越多分数越高，也低于全套下的 Pro 5.46；对照是使用资料学习的非母语者，且同一学习者评分，不能泛化为母语者水平或把基线很差当作绝对没有训练曝光的证明。ASROB 只用了 **6 段约 45 分钟**材料里的 5 段作为上下文（一共约 800 句），1 段约 100 句当测试；测试说话人出现在其中 3 段参考录音，不能外推到陌生说话人。Flash 无资料 CER **73.3%**，给 800 音频例子和两类文本资料时 **25.2%**；同条件 Pro **23.0%**（Pro 的最优另一格 22.9%）。应区分相同输入条件和各自最优设置。[5 月件，表 4–7，第 17–20 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=18)。

图 13 扩到六种低资源语言：FLORES 用 **dev** 侧至多 997 例作为上下文，取独立 **devtest** 前 200 句；另一套用 Gatitos 至约 4,000 条作上下文、200 个人工测试平行句；每点三次重采样取均值、指标 chrF。Flash 的 Bemba +21.4、Navajo +15.9 chrF 为相对各自 zero-shot 增量，而 Acholi 少量示例先降、继续加才升。较大增量的一部分可以来自较低零样本起点，不表示 Flash 最终质量超过 Pro，也没有隔离窗口长度和示例覆盖多样性的净效应。[5 月件，图 13、§5.2.2.3，第 20–21 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=20)。

**哪些读出不是 Flash 的。** 图 14 的 710K-token《悲惨世界》文档问答是 100 道生成/人工筛选题、用 1.5 Pro 做成对裁判，对 Pro 全书、Pro/其他模型 RAG 或无上下文条件做 Bradley–Terry 拟合；`6.2417/(6.2417+1.7656)=77.95%` 是 Pro 全书对 Pro 4K 检索的拟合偏好，不是 Flash 的问答正确率，也不是 100 题里恰有 78 题对。图 17 的 1,024 张图片成表任务同样没列 Flash。图 16 倒有 Flash，是给示例后一次出方案的规划评测，例如 BlocksWorld 一例时 Flash 26%、Pro 35%，误差棒按作者图注是 **70%** 区间；它测受控示例的求解，不是自治执行稳定性。旧稿将“适合提取文档或表格”直接等同于类业务验证，这些原图反而告诉我们哪些应用只有定位或需要再验证。[5 月件，§5.2.2.4、§5.2.2.7–8，第 21–28 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=22)。

## 6. 等话题但不等质量：把“赢了多少”拆到任务和分母

报告 §6 所谓“核心”是非长上下文能力的组合，混合公开 benchmark 与作者保留的内部集；默认在指令调整后的检查点做评估（§5 脚注），抽样评估采用温度 0，**但有明列的例外**。例如核心音频用指令调整之前的模型，部分数学表有多次采样/表决，不能将它们等同为一个公开服务 checkpoint 的一次推断。分析按表头的 metric、较好方向与分项处理，并保留不对称的提示设置（如 GPQA 给 1.0 模型 4-shot、1.5 模型 0-shot）。

### 6.1 表 2 对 1.0 Pro 的 41/50 可以重建，对 Ultra 的百分比不能按印刷数字重建

以下是**读者复算**：取 5 月件表 11 的 15 个主要行（不用同一格附带的 majority 结果）、表 12 的 5 个子项（不重复计权重平均）、表 13 两套 prompt 各两个指标、表 18 的 15 行、表 19 的 6 行和表 20 的 5 行。用显示中心值严格比较，WER/CER 型错误低者为好，其他按各表。Ultra 在表 12 没有可比列。这个计数不做显著性或跨任务加权，也没有从每个项目的样本数反推企业任务胜率。

| 原始表 | Flash 胜 1.0 Pro / 可比行 | Flash 胜 1.0 Ultra / 可比行 | 彰显边界的例子 |
|---|---:|---:|---|
| 表 11，常规文字、理科、代码、多语 | 15/15 | 7/15 | 1.5 Flash 的 MATH **54.9%**，1.0 Ultra **53.2%**，同为 4-shot Minerva；同条件的 1.5 Pro 是 **67.7%**。 |
| 表 12，函数调用子项 | 4/5 | — | simple functions 88.0% 不及 1.0 Pro 92.0%；parallel multiple 73.5% 对 27.0%。 |
| 表 13，逐条与全答复遵从 | 3/4 | 1/4 | 较长任务全答复 Flash 55.0% 对 Pro 58.6%，较短集相应为 66.8% 对 64.0%；两个任务集和误差区间不可忽略。 |
| 表 18，图像、图表和文档 | 15/15 | 11/15 | ChartQA Flash 85.4、Ultra 80.8；DUDE Flash 48、Pro 46，指标为 ANLS，不是完全正确率。TAT-DQA Flash 23.6、Pro 37.8，差大于 ChartQA。 |
| 表 19，短视频及情景问答 | 4/6 | 3/6 | Flash 对 Ultra 的三项中心值更高为 ActivityNet-QA、EgoSchema、OpenEQA；对 1.0 Pro 的两个下降是 VATEX、YouCook2。 |
| 表 20，语音识别/语音翻译 | 0/5 | 0/5 | FLEURS Flash 9.8、1.0 Pro 6.4、Ultra 6.0、1.5 Pro 6.5，混合语言的聚合不可当某一种语言的 WER。 |
| 合计 | **41/50（82.0%）** | **22/45（48.9%）** | 对 1.0 Pro 恰复原表 2 总计；对 Ultra 的这一**读者规则**未复原发表总计。 |

表 2 对 1.0 Pro 显示的三类分项实际只加到 `(18+19+0)/(19+21+5)=37/45`；把未在这一行式拆分中显式列出的五个函数调用子项纳入，恰好是上表的 41/50。表 10 确有独立的函数调用类别，这为该计数提供结构支持，但不代表作者发布了一份可逐项剔除的清单。

对 Ultra，原表自身同时写 **46.7%** 和 **21/44**，而 `21/44=47.73%`。表中显示的合格子类相加是 `(8+13+0)/(19+21+5)=21/45=46.67%`；相邻正文又写文字是 **8/18**；从表 18–19 中心值逐项数，则为 **14/21** 视觉项（原表 2 写 13/21），总数 **22/45**。因此不能只一句“正确的应该是 21/45”或认定作者必定数错某一视觉题。它有分母与纳入规则缺口：已报告汇总、按显示分项算和按明细中心值算，分别留存。以上三种口径都不足以把 Flash 写成在同批 1.0 Ultra 基准上全局领先。[5 月件，表 2、10–13、18–20，第 3、29–33、39–42 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=3)；[v3 仍保留表 2 原表](https://arxiv.org/pdf/2403.05530v3#page=3)。

### 6.2 回到代表任务，就知道小模型省在哪里、还要付出什么

1. **文字、数学与可执行任务不是同一度量。** 表 11 的 Flash MMLU 5-shot 是 **78.9%**，Pro **85.9%**，不能用 §6.1.2 那句包括 Flash 在内“超过 80%”替代；也不能拿另行多次采样表决的 Pro 91.7% 比 Flash 版本的常规运行。Functional MATH 的 1,745 题用原题/改写题做对照；Flash **69.7→53.6%**，按原题分母相对降 **23.1%**，1.5 Pro **81.1→64.6%** 相对降约 **20.3%**。它支持仍有迁移落差，未证明所有降幅来自训练记忆。Natural2Code（团队自建留出、0-shot）Flash **77.2%**，超过 Ultra **74.9%** 但低于同代 Pro **82.6%**；HumanEval **74.3%** 对 Ultra **74.4%** 则没有超过。报告 §6.1.3 把 1.0 Ultra 在受污染实验中的 **74.4→89.0%** 当示警；它不是对 Flash 实际污染率的检测。[5 月件，第 29–32 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=30)。
2. **复杂指令与函数调用，变化集中在某些题型。** 多指令评估的长集 1,326 条、平均约 8 项；短集 406 条、平均约 5 项；人工按每条指令给分，逐条通过和整条回复全部通过是两种分母。Flash 的长集 **87.9%** 对 **55.0%**，不是从一个分数取补数。函数调用表 12 是选取并修订过的 BFCL，排除 Java/JavaScript 与执行型评估，得分不能用于证明外部动作都成功。表 10 的 Flash 相对 1.0 Pro **+54.6%** 接近五个子项相对改变量的等权平均（读者用表 12 显示值算 **54.54%**），并非表 12 加权分 **67.8→81.8%** 的相对升幅（**20.65%** 或绝对 **14.0** 个百分点）。parallel multiple 的 27% 是很小的基线，放大了相对百分比。对比 prompt 发出的请求口径并不等于同一真实调用链的成功率。[5 月件，表 10、12、13，第 29、33 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=33)。
3. **短语音是清晰的逆风项。** 表 20 明列四种转录统计及一个翻译统计，Flash 五项均劣于三个 Gemini 对照；却仍可超过一些专用模型在该表的表现。FLEURS 只测原作者称训练覆盖的 55 种语言，四种语言用 CER（其余按 WER），CoVoST-2 为见过的 20 种→英语、报告 BLEU。报告 v3 的表 1 比 5 月件增加“WER 相对差异在 3% 内可计作新系统胜”的脚注，May Pro 的 Audio 胜项相对 Feb / 1.0 Pro / 1.0 Ultra，从 **2/5、1/5、1/5** 变成 **4/5、3/5、2/5**，但表 1 的总体胜项未相应重列，表 20 核对的原值仍相同。例如 Pro 的英语 YouTube 4.8 对 Ultra 4.7，按数值差是 2.13% 相对变差，能落在后改的“近似算胜”区间；这不是又跑出更低 WER，也不是从每条原预测做了显著性检验。这个口径变更更不能洗掉 Flash 的较大退步。[5 月件，表 1、第 3 页；表 20、第 42 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=42)；[6 月 v3，表 1](https://arxiv.org/pdf/2403.05530v3#page=3)。
4. **更新版 Pro 的“更强”和 Flash 的“更快”是不同对照。** 图 2 的 Pro Feb→May MATH **58.5→67.7**（+9.2 个点，旧值分母约 +15.7%）、BigBench-Hard **84.0→89.2**、EgoSchema **65.1→72.2**。FLEURS **6.6→6.5**，图例是越低越好且变化小。MathVista 旧值在图上 **54.7**、紧邻 §2 正文 **52.1**，新值同为 **63.9**；在没有旧版样本、检查点和口径核对前，不把它写成唯一的增益。图 2 只刻画 Pro 的选定更新项，不能替代 Flash 固定比较。§7 的数学专门版 Pro 或 §8 的 Flash-8B 也是不同对象。[5 月件，§2、图 2，第 4–5 页](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=5)。

报告对现实工作也用了外部题、人工偏好与模型裁判等不同读出。表 16 Flash 对 1.0 Pro 的胜/平/负是 51.5/13.9/34.5%，对 1.0 Ultra 是 38.3/22.0/39.7%，顺序随机、同题有多次不同人评分；不是同一请求的完成成功概率。常被转述的第 19 图职业节时，用的是 **1.5 Pro 对 1.0 Pro** 的估计、按任务频度加权，并非 Flash 客户实际耗时。类似地，模型卡提醒具体部署要另做应用级评估，发布“公共预览”没有回答产品合格线、隐私和输入数据可用性等决策。[5 月件，表 16、图 19、模型卡](https://web.archive.org/web/20240601190137id_/https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf#page=36)。

## 7. 复用时应带走什么

| 条件与结论 | 使用边界 |
|---|---|
| **接入卡：** 2024-05-14 Flash I/O 公开预览 1M，Developer 别名与 Vertex 专用预览 ID 不同；同期 Pro 2M 是 waitlist。 | 历史可用规格与研究窗口、后续 GA、消费产品分开记。历史快照间不能重建首日所有账户或精确 checkpoint 路由。 |
| **效率卡：** 原报告表 3，10,000 输入字符、每语组报告 32 次中的最优字符归一化时间；英语 1.5 ms/字符，中文 5.2；历史价表同平台同档基础单价约为 Pro 的十分之一。 | 两条证据分别是公开系统的限条件测量和刊载费率。没有长窗高并发尾延迟、接受率、同结果质量的总账单、资源成本和独立消融。 |
| **质量卡：** 原报告表 9，Flash 从 16 帧到整段 1 fps 增 26.2 个点，但同最全视觉输入仍落后 Pro 6.3 个点；表 20 见核心语音退步；表 2 对 1.0 Pro 的 41/50 可按明细复算。 | 视频正确题数和 Ultra 汇总不可由展示材料唯一复原；也不把单针检索、多个相似目标的匹配、长文综合问答互换。 |

**最有辨别力的验证设计（未运行）。** 同期最该收的是蒙版逐请求数据：固定两端点版本和地区，同一批无敏感的文档或公共视频，用同样取帧、上下文边界与输出验收，分别记录不同长度下首响应、完成时延的 p50/p95、错误与重试，并保留账单与最终验收率。第二个比较才固定时间/价格预算，允许两模型改变输入帧数或检索范围。这样可以分别回答“同证据下模型是否更好”和“给定预算时能否多取得足够的证据”，不会拿更长输入的收益去冒充蒸馏质量，也不会把较便宜的错误行动当作节约。对于历史报告，只能要求原作者或公共复现提供原始记录，如今的服务结果不能补造成 2024-05 的测试数据。

**仍未取得/未公开。** 5-14 当刻 PDF 字节及运行 checkpoint 映射、训练与优化消融和实际算力、表 3 32 次逐请求结果、表 9 逐题有效分母、表 2 Ultra 精确纳入规则，及 Flash 音频单针 99.1%/98.7% 的切分解释。没有重放源码/模型，没有把现价回填。以本地 PaperMods 0.5.6 的 Understand / Audit / Cards 组织：原始业务对象与技术对象分开，核查围绕会改变判断的表、图及时间戳，末节的卡片只继承上文已定位的结论与限制。
