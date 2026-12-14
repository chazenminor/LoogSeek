# MedGemma 2：原模型的评测结果能沿用到手机端吗？

> ID: MK-20261213-LR-554
>
> Google 增量 G12 · 2026-12-03 [Google Research 首发技术文](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/) · 2026-12-08 [Google Developers 端侧文](https://developers.googleblog.com/en/bringing-health-ai-to-the-edge-with-medgemma-2/)
>
> 证据类型：**版本化技术发布与模型卡精读**，辅以基准原始研究和独立台架评估。本次未核得单独发布的 MedGemma 2 训练技术论文。[同卡列为 Key publication 的 Nature Medicine 论文](https://www.nature.com/articles/s41591-026-04626-w)在 2026-10-06 发表于本次发布之前，研究的是 **Gemma 3** 上的 MedGemma 4B/27B；[Gemma 4 架构论文](https://arxiv.org/html/2607.02770v2#S2)提供本代骨架，不报告本次医学后训练或手机评测。两者不能代替 MedGemma 2 原件。

把 12 月 3 日的模型成绩放到 12 月 8 日手机性能表的右边，最容易读出一个实际上没有测试的结论：**手机上跑出的就是那个医学基准分数**。能下载 4/8 位权重在手机运行、在短负载下量出吞吐、在量化前模型上拿到学术分数、验证一个地方的实际流程，是四个依次增加条件的命题。本次两篇发布补足了中间的工程证据，却没有把量化前后的任务成绩按同一输入逐题对齐。

## 1｜顺着模型名查到实际权重：四种“大小”不可交换

[模型卡 §Model Overview](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#medgemma_2_specifications)里两个发布版本都是 **2.0.0 / instruction-tuned**。在 Gemma 4 骨架上做医疗域后训练，同代没有换解码器架构；上一代的 MedSigLIP 医学预训练视觉编码器未沿用，而是使用本代原生视觉编码器。E4B 另有后训练的音频支持，26B 本身没有音频编码器。它们都输出文本，输出有工具调用结构不代表工具或数据已在设备上。

| 发布对象 | 对应的权重与能力单位 | 可核实的文件口径 |
|---|---|---|
| `google/medgemma-2-E4B-it`，BF16 | 稠密文本骨架，有逐层嵌入；约 4.5B **有效**并不等于只有 4.5B 个被保存的权重。支持图像和音频输入 | [官方发布树 394ee9f](https://huggingface.co/api/models/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b)：BF16 `model.safetensors` **15,992,595,884 B**（15.99 GB，十进制）。API 计入 7,996,156,490 个 BF16 参数；裸张量 $2\times$ 参数数约 15.9923 GB，和总文件相差约 0.28 MB（容器等额外数据） |
| `google/medgemma-2-26B-A4B-it`，BF16 | MoE，约 3.8B **每 token 活动**；路由激活少不等于所有专家都不用存储。视觉支持，原生无音频 | [官方发布树 7b3cfd2](https://huggingface.co/api/models/google/medgemma-2-26B-A4B-it/tree/7b3cfd24a9016d61812993108993b225c840f38e)：两份权重文件 **49,832,356,572 + 1,779,652,776 = 51,612,009,348 B**。API 的全模型 BF16 计数 25,805,936,206；模型卡表写基于 Gemma 4 的 25.2B，另列约 0.55B 视觉编码器。文件与标称值不宜用同一个整数口径 |
| `litert-community/medgemma-2-e4b-it-litert-lm`，端侧分发 | **同一 E4B 家族**经训练后量化（PTQ）并重新包装：量化权重、视觉/音频编码器、分词器和聊天/工具模板放入同一包 | [官方分发树 077ef7b](https://huggingface.co/api/models/litert-community/medgemma-2-e4b-it-litert-lm/tree/077ef7b1dcf9f25bc846966d45fbe7f9264a3ddc)：通用 `.litertlm` **4,692,606,976 B**；另列 Google Tensor G6 包 **6,095,038,704 B**及小型编译选项文件。后者比通用包大 **约 29.9%**。[运行时文档](https://developers.google.com/edge/litert-lm/models/medgemma-2#context-and-thinking)明确 Pixel TPU 使用专门编译包；原图未给具体二进制哈希，**4.69 GB**作为全表标题不能替每种后端制品记账 |

按同一十进制单位，通用端侧整包占 BF16 E4B **权重文件**大小的 **29.34%**（约 3.41∶1），不是精度比、权重层平均位宽或运行内存比。若把“有效 4B”直接按 4 位乘得到 2 GB，会遗漏逐层嵌入、较高精度块、编码器、模板及文件额外数据；对比的是两种不同打包边界，也不能从大小反解哪个张量采取几位。对 MoE 而言，以 3.8B 活跃参数直接估算整套权重占用同样错位。[Gemma 4 Table 1 与 §2](https://arxiv.org/html/2607.02770v2#S2)给出逐层嵌入、专家与编码器的分项，可解释命名；它的 QAT 实验不能替代本次 E4B 的 **PTQ** 验证。

模型的最长上下文有三个完全不同的说法：[基础模型卡](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#medgemma_2_specifications)正文 E4B 最高 128K、26B 最高 256K，规格表仍只说两者都**验证到 128K**；[LiteRT-LM 文档](https://developers.google.com/edge/litert-lm/models/medgemma-2#specifications)对该端侧包写 **8,192 推荐、最多可配置 32,768**；[手机发布表](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/MedGemma_2_LiteRT-LM_Benchmarks-updated.original.png)实测固定 **4,096 总窗口**；[同文档在 Pixel TPU 另注明最大 8,192](https://developers.google.com/edge/litert-lm/models/medgemma-2#context-and-thinking)。架构上限、评估曾覆盖、运行时上限、当前推荐和这一次计时负载不是同义词，尤其不能用 4,096 的计时外推 128K。对于共享内存设备，窗口和编码负载会改变缓存、宿主和设备内存，不由权重文件字节数一项决定。

## 2｜真的测了哪些设备负载？把吞吐、时间、内存读成三张账

[12 月 8 日原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/MedGemma_2_LiteRT-LM_Benchmarks-updated.original.png)的 6 行都是 **E4B 4/8 位、1,024 prefill token、256 decode token、4,096 总窗口**，预热、有初始化缓存、5 次取中位数。它是一个**模型运行时的短文本微基准**。Prefill 把已给输入编码进状态，通常可并行吞吐；decode 逐个产生输出，持续成本由生成多长决定。二者不必同比变快，也不含从应用收到请求到检索、外部执行、重试、展示和核验结束的全部时间。对 CPU，[LiteRT 卡](https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm#medgemma-2-e4b-performance-on-litert-lm)称用 XNNPACK 4 线程，第一次运行的耗时与内存可能不同。

| 设备 / 后端 | 端侧图 prefill / decode（token/s） | 端侧图 CPU/宿主内存（MB） | 由阶段吞吐倒算文本时间（秒，非实测端到端） |
|---|---:|---:|---:|
| Pixel 11 Pro / TPU | 1,353 / **18.0** | 183 | 14.98 |
| Galaxy S26 Ultra / CPU | 162 / 13.7 | 3,631 | 25.01 |
| Galaxy S26 Ultra / GPU | 1,138 / 17.2 | 948 | 15.78 |
| iPhone 17 Pro / GPU | 1,433 / 21.7 | 492 | 12.51 |
| MacBook Pro M5 / GPU | 1,109 / 58.1 | 694 | 5.33 |
| Dell XPS 14 (Arc B390) / GPU | 1,384 / 27.9 | 4,293 | 9.92 |

这里倒算的是 $1{,}024/r_{\mathrm{pre}}+256/r_{\mathrm{dec}}$，对四舍五入后的速率中心值做两段除法：假定每段互不重叠、没有额外开销。**阶段中位数之和不等于同轮次总墙钟时间的中位数**，也没测首 token 的定义起点、首段文本何时展示、工具调用或整个请求完成。原图和模型卡实际交叉核读 18 个相应数值，**17 处完全相同**；唯一差异是 Pixel TPU decode **18.0** vs [LiteRT 卡](https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm#medgemma-2-e4b-performance-on-litert-lm)的 **18.2**，据后者同一倒算法是 **14.82 秒**。两者差约 0.16 秒，不大，但没有运行记录可判舍入、修订还是不同运行；不要把两个数字平均成“官方值”。卡里 Pixel 的 **1.09 秒**是另一张图像编码计时列（280 视觉 token 档、960×672 PNG）；它既不是该文本的首 token 延迟，也不能无依据加到实际多模态应用的所有请求上。运行时文档提到 TTFT，[其接口](https://github.com/google-ai-edge/LiteRT-LM/blob/main/python/litert_lm/interfaces.py)也将 TTFT、初始化时间和各段吞吐分列；这两份 MedGemma 性能表本身**没公开 TTFT**。

最干净的图内比较是同一 Galaxy 的 CPU/GPU：prefill **1,138/162 = 7.02 倍**，decode **17.2/13.7 = 1.26 倍**，据这一次实验的 token 配比只对应约 **25.01/15.78 = 1.58 倍**的两段估算加速。若回答拉长，decode 比重更大；若输入变长、输出变短，prefill 权重变大。卡另列同一 iPhone 的 CPU 443/14.5，GPU 1,433/21.7；这也不是“一切任务都快 3.23 倍”。图中 Mac 的 1,109 prefill 比 iPhone GPU 1,433 慢，但 58.1 decode 比 21.7 快；“整体速度”必须先绑定输入输出长度和交互何时视作完成。没有冷启/热机并行、长文多轮、热降频、能耗、p95、设备系统/驱动版本与后台内存压力；5 次是同条件重复次数，不是临床样本数、设备抽样或质量的复测。[发布条件及原图](https://developers.googleblog.com/en/bringing-health-ai-to-the-edge-with-medgemma-2/)；[完整五平台运行时表](https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm#medgemma-2-e4b-performance-on-litert-lm)。

### 为什么 183 MB 不可能作为手机的总占用？

原图列头是 **CPU / Host Memory**，脚注特意说明多数平台不含另外卸载到 GPU/TPU 的内存，Windows 列按作者口径包含 GPU 部分分配。运行卡给的具体内存读数口径：Android/Linux 用 `ru_maxrss`，iOS/macOS 用 `phys_footprint`，Windows 用 `PrivateUsage`。它们对常驻页、进程足迹或提交分配的定义不同；统一写成 MB 不会变成完整设备峰值或独立显卡显存。Galaxy 的 **3,631 → 948 MB**只能说宿主栏读数降为 26.1%；Pixel 的 **183 MB**也只显示很小的宿主数，不知道外设上迁走了多少。对照卡表，Pixel 切到「文本＋视觉」宿主变成 **561 MB**，Windows Dell 对应 **4,293 → 4,658 MB**，Linux RTX 4090 则 **1,026 → 1,046 MB（CPU 栏）**。这不是同一仪表测的跨设备总内存排名。

[开发者文的约 4–5 GB](https://developers.googleblog.com/en/bringing-health-ai-to-the-edge-with-medgemma-2/)说的是活动运行内存量级，**8 GB+ 独显显存**与**12 GB+ 共享设备总内存**是留宿主、系统和应用余量的推荐容量；不是实测单次峰值或两个可相减的内存池。[首发部署表](https://developers.google.com/health-ai-developer-foundations/medgemma/get-started)另报 E4B BF16 推理约 **18 GB**、26B BF16 约 **58 GB**，[LiteRT 概述](https://developers.google.com/edge/litert-lm/models/medgemma-2)对照 BF16 写约 **16 GB**。两处都没有同一负载/采样点的内存明细，不必凑成一个“准确压缩率”。4.69 GB 还是文件字节，不能把这第三种口径混进来。要估算端侧余量，只能把同一请求的宿主、加速器分配与共享去重后的峰值同时记账，并区分空载、冷启动和已有上下文三个状态。

## 3｜三个新闻数字从哪里来？先把评估单位拆开

我实际核了[首发比较图](https://storage.googleapis.com/gweb-research2023-media/images/MedGemma2Figure2-BenchmarkComparison.width-1250.png)中的四组 16 个值，与[模型卡 Agentic 表](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#agentic_tool_use_evaluations)逐格一致。另将只在卡上的 **AgentEHR rare**、**Grounded Clinical QA**放进下表。据同尺寸每一对前后值重算绝对分数差和相对变化。表为作者原模型性能，发布将 BF16 列作评估参考，未另给对应端侧结果，也没有逐行公开精度或引擎记录。分数按原表的 0–100 展示，$+17.5$ 个 F1 点不是 $+17.5$ 个成功率百分点。

| 基准与指标 | E4B：Gemma 4 → MedGemma 2 | 26B：Gemma 4 → MedGemma 2 |
|---|---:|---:|
| MedAgentBench，整项成功率 | 48.7 → 53.3；**+4.6 点 / +9.45%** | 81.3 → 86.3；**+5.0 点 / +6.15%** |
| AgentEHR common，F1 | 10.2 → 27.7；**+17.5 点 / +171.57%** | 23.5 → 30.7；**+7.2 点 / +30.64%** |
| AgentEHR rare，F1 | 7.1 → 23.3；+16.2 点 / +228.17% | 22.5 → 26.5；+4.0 点 / +17.78% |
| ClinSeek-Bench，不接网络，F1 | 33.5 → 44.0；+10.5 点 / +31.34% | 47.2 → 49.1；+1.9 点 / +4.03% |
| MedCalc-Bench-Verified，数值答案准确率 | 37.9 → 59.1；**+21.2 点 / +55.94%** | 66.2 → 72.8；**+6.6 点 / +9.97%** |
| Grounded Clinical QA，内部准确率 | 85.2 → 94.8；**+9.6 点 / +11.27%** | 90.8 → 95.6；**+4.8 点 / +5.29%** |

**“2.5 倍以上”**来自 $27.7/10.2=2.716$ 倍，指最终 F1/基线 F1；**31%**来自 $7.2/23.5=30.64\%$，指相对增加而非 31 点。E4B 在 common 上相对改善更大，30.7 仍高于 27.7。换到 rare，E4B 的相对增加从 171.57% 变为 228.17%，实际 F1 却由 27.7 **减**到 23.3；两组绝对难度和标签构成都变了。不能靠相对数最大选模型或论证整个任务有效。

### 各行到底在数什么？

**MedAgentBench：模拟环境里的任务级二元验收。** [Jiang 等 v2 §§2.4–2.5](https://arxiv.org/html/2501.14654v2#S2.SS4.SSS1)设计 **300 个任务、10 类**，其中 150 个以检索答案为主，另 150 个按动作载荷的规则验收。参考答案和评分规则经人工编写，轮数受约束，逾限或无效动作算失败。原论文方法并不等于真实生产系统发生了操作；例如为不重启测试环境，原实验把动作请求的内容做规则核对而没有把它当作实际后的临床效果。若 Google 采用同一整套 300 题、每题一判、再四舍五入到一位小数，这四个值与 **146→160**、**244→259** 项成功相容；元数据并未给出实际逐题数、子类成功数或两次运行配对。不知道旧版对、新版错的数量，就不能拿净增数当“只改对、没有改错”。后续比较至少应分开读型/动作型验收、失败类型和外部工具轮数。[原研究 Table 3 与分组](https://arxiv.org/html/2501.14654v2#S2.SS5)；[Google 公布的多轮轻量 ReAct 条件](https://storage.googleapis.com/gweb-research2023-media/images/MedGemma2Figure2-BenchmarkComparison.width-1250.png)。

**AgentEHR：匹配目标标签集，不等于任务百分比或查全患者。** [Liao 等 v1 §2.1、附录 B/D](https://arxiv.org/html/2601.13918v1#S2.SS1)以 MIMIC-IV 标签频率构造 common 与 rare，并另建 MIMIC-III 历史数据库切换集；是按时间切掉未来信息的回顾性实验。原 [附录 Table 5](https://arxiv.org/html/2601.13918v1#A2.T5)六类任务的案例数分别求和是 **3,248（common）、3,231（rare）、3,292（MIMIC-III）**；这是任务实例计数，不能当去重后的个人数或 Google 的实际评估子集。F1 同时处罚漏掉与多给的标签，原文还把通常 F1 与从多条轨迹中取优的 Best@K 单列。[附录 D.3](https://arxiv.org/html/2601.13918v1#A4.SS3)。例如只用颜色标签，参考 \{红、蓝\}，输出 \{红、绿\}，一个命中除以两个输出和两个目标，得 P=R=0.5、F1=0.5，任务并没全对。Google 图注只写 common 和基础 ReAct 回路，卡另有 rare；两处均不报告 MIMIC-III、逐任务权重、每题轨迹数或工具/失败对照。也不能将同一个旧数据库内的频率切分叫作前瞻的跨院临床验证。

**ClinSeek-Bench：固定答案，不固定获得证据的路径。** [Wu 等 v2 §3](https://arxiv.org/html/2605.20176v2#S3.SS1)给同一题配预精选上下文和主动信息检索两路，并限制只使用截止时点前的信息；原作者建立 Text（45 子类×40＝**1,800**）与 MM（**989**）两部分，它们不是一题一位自然人。原文[附录 I.1](https://arxiv.org/html/2605.20176v2#A9.SS1)按样本计算标签集 F1 再平均，单标签等同命中；部分 MM 使用自动语义裁决，报告同一运行复判整体约可移动 **0.4 点**。这里平均的单位和 MedAgentBench 的全任务成败不同。原作者 [Table 1](https://arxiv.org/html/2605.20176v2#S3.T1)中一个 Text 对照把全量记录一次性给出得 62.6，而多轮检索为 63.9，一次检索为 58.5；三个差不能全部解释成“检索到更多内容”。Google 的设置明确**无网页搜索**，没交代所用 Text/MM 的权重、数据版本、判分器、截止策略和工具预算。两个报告共享基准名字，不保证共享同样输入、获知事实范围和评分流程；不能把 Google 的 +1.9 点直接与其他论文的校准误差相减或拼成跨模型排行。

**MedCalc-Bench-Verified：输出对不对，还取决于怎么产生并判分。** [原 NeurIPS 论文](https://papers.nips.cc/paper_files/paper/2024/file/99e81750f3fdfcaf9613db2dbf4bd623-Paper-Datasets_and_Benchmarks_Track.pdf)定义这一问题；[更新的 Verified 作者卡](https://huggingface.co/datasets/nsk7153/MedCalc-Bench-Verified/blob/a85b432cc99c566598f1c592afdfb34a3a86b034/README.md)的公开元数据列 **55 类、1,100 条测试、10,538 条训练**，不是 1,100 个项目部署或唯一患者。各输出类型有对应容差/匹配规则；“Verified”描述标注复核，不是检验 MedGemma 达到使用要求。Google 在首发方法说明中引入轻量外壳执行模型生成的代码，再验算最终输出：数字来自“能读进字段、构造表达、经外部执行、被正确解析和计分”的组合流程，没把各环节错误分出来。若确实是一轮、全部 1,100 条、每条等权，表内 37.9/59.1% 相容于 **417/650** 条，66.2/72.8% 相容于 **728/801** 条；只是从四舍五入反推出可能计数。发布稿没给 Verified 版本号、实跑清单、无效输出如何记、超时和运行成功率。“同一框架输入所有模型”也不是证明换到手机后解析器、沙箱、模板、长度设置都保持不变。

**Grounded Clinical QA：给足参考资料后的内部问答聚合。** [Grounding 表](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#grounding_evaluations)还给上一代 4B 的 13.1；E4B 94.8 的书面有效对照是同代 Gemma 4 的 85.2，而不是跨代差额。给定文章/参考材料的正确与忠实性、能否从本地库检索到需要的信息、答案里每条主张的引用是否真支持它，是三项不同测试。公开材料没有样本数、构成、盲评办法、来源版本、逐题分数或置信区间，也没有把检索召回、引用精确率、无证据时拒答分开测。**94.8 是内部任务 Accuracy，不是手机检索演示的引用准确率**。四个 benchmark 再加内部一行，也不存在作者给的共同合格分数。

## 4｜同一发布中的其他量表，以及一个真的外部复测

工具任务以外，[模型卡](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card)确实还有不同单元的数据；范围比首发对照图宽，强弱也不一致。

- **图像：类别平均、答题与框位置分三类。** [Imaging 表](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#imaging_evaluations)的 MIMIC-CXR 是 5 类的宏 F1。E4B 在该列 **86.3** 高于同代 Gemma 4 E4B **74.2**，却低于上一代 MedGemma 1.5 4B **89.5**；另一个胸片集的相应三值是 **48.8、34.9、48.2**。PathMCQA E4B 的 63.3 也没有超过 1.5 的 70.0。区域定位的 53.7 是框的交并比，不是正确处理病例百分比。不应把对同代基座改善改写成对上一代所有模态改善。更关键的是[模型卡最佳实践](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#best_practices)注明单图 2D 评估使用 **1,120** 视觉 token，而端侧卡的单张图像时钟采用 **280** 档；细粒度输入预算有 **4 倍**差异，不是已经实现 4 倍端到端加速，也不能用后者的时钟证明前者的质量。
- **文书与结构提取：区分答案、字段和评审指标。** [EHR 评分表](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#medical_record_evaluations)中的内部文本 EHRQA E4B 是 **97.4 对 97.1**，内部 FHIR 问答是 **95.6 对 94.6**。这些是问答得分，不是上节的交互式 ReAct 成功率。DischargeMe 用 **2,000** 个测试例、LLM 评审的事实性、来源支持、清晰度与长度相似度合成 0–10 分，作者明确不可与同名共享任务原合成分直接比；E4B 的一项 7.08 vs 7.09 也示例没有一致领先。[PDF→JSON](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#document_understanding_evaluations_optimized_for_4b)一个内部集的 E4B **94.0 宏 F1、92.6 微 F1**（同代基座 **93.4、92.5**）。宏与微的加权对象不同：一个大致关注各类权重是否平衡，另一个聚合更多的字段/实例计数；都不直接报告整份文档无错的比例。
- **音频：字词转录误差不等于应用有效性。** [WER 表](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#medical_audio_evaluations_available_in_4b_only)仅给 E4B 的原生音频结果，四个内部子项和一个外部来源指标；五行都是 E4B 比 Gemma 4 E4B 低、独立 MedASR 更低。比如 Eye Gaze 行 **7.3 对 24.2 对 5.2**，作者用 MSEB 框架；WER 衡量参考词上的替换、删除、插入，不测错误对文本使用者的后果，也没给手机端整段音频到可用文本的时间。[运行时文档](https://developers.google.com/edge/litert-lm/models/medgemma-2#context-and-thinking)对预转换包注明以 CPU 执行音频编码，写到测试片长 30 秒，这也不是音频准确率随端侧转换保持的证据。这是原版之间的比较，不是端侧音频结果或 26B 原生音频支持。
- **文本：答对题目也会受推理和输出预算影响。** [模型卡文字表](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#text_evaluations_optimized_for_4b)的 MedQA 82.3 vs 74.0、MedMCQA 63.8 vs 62.6 对应的增益一大一小；[Best Practices](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#best_practices)提到发布基准的采样参数，并另列典型生成上限，但没给每行完整的 thinking 开关、输出上限和解析器版本。手机原图的 256 decode token 是测吞吐的固定工作量，不能作原模型答题的默认上限。

### 独立复测最有用的发现，是把“答案正确”和“限额内能答完”分开

截至 2026-12-14 的公开材料，有独立原始研究 [arXiv:2612.12130v1](https://arxiv.org/html/2612.12130v1)固定了模型 revision，其 E4B/26B MedGemma 2 版本与前面 HF release tree 对得上；实验装载的是 **BF16 文本部件**，不含端侧 LiteRT、图像音频编码或外部 EHR 工具。复测其 [Table 4](https://arxiv.org/html/2612.12130v1#S3.SS1)在 1,273 道 MedQA 上开启 thinking、用作者模拟的卡配置得到 84.0% vs 75.6%，报告配对差 **+8.3 点（95% CI +6.0～+10.7）**。可从仅新版正确 168 项、仅基座正确 62 项复算 $(168-62)/1{,}273=8.3268\%$；拿各自已舍入的 84.0−75.6 得 8.4 是小数截面的偏差，不是数据冲突。关闭 thinking 在该协议差缩到 **+4.8 点**；26B thinking-on 的同一文本题集为 **92.9 vs 93.4**，配对差 −0.5 点且区间跨零。[同文 §3.4](https://arxiv.org/html/2612.12130v1#S3.SS4)。这不否定 Google 在 26B **工具**任务的提高，题目、分母和执行路径不同。

[独立复测图 2](https://arxiv.org/html/2612.12130v1#S3.SS2)进一步按生成长度截计：在开启 thinking 的 MedQA 中，E4B 以 **4,096 个生成 token**为限时，只有 **57.7%** 的题在限额内完成、**55.9%** 的全体题既完成又正确。若错误地只保留完成者，$55.9/57.7\approx96.9\%$，就把原来近一半未完成的输入隐藏了。这里的 4,096 是**生成限额**，和手机原图的 4,096 **总上下文**不同；这条预算曲线是一项 BF16 文本台架分析，不能外推成手机 MedQA 55.9%，更不能当临床错误概率。但它给出了一个真实的反例：即使不改权重精度，换预算和采样协议也足以改变结论。把偏差都归给 4 位量化，会漏掉已经观察到的上限效应。

## 5｜真正需要的“桥接测量”由两种不同验证组成

**工程桥：先证明换了制品，也保住了目标输出。** 手机版将量化精度、编译器和后端与模板、分词、工具解析、可用内存、上下文和生成限额一起换了。即使权重数值不变，少一个输出括号、一个本该引用的证据因窗口截断、一次工具调用参数未被解析，都是任务失败而不一定在 token 吞吐上留下痕迹。[端侧指南](https://developers.google.com/edge/litert-lm/models/medgemma-2#context-and-thinking)区分了有无 thinking，并说本端工具演示需启用它；示例中的 8,192 总上下文、4,096 thinking 预算又不等于 BF16 报告中常见的 8,192–16,384 生成预算。比较时把这些量分列，不能给一列写“4K”了事。

这次最有判别力、也不需要病例的附加试验，是在版本固定的合成或纯非临床文本任务上，选**完全相同的输入、模板、阶段预算、外壳与评分规则**，配对跑同基座的 BF16 E4B 和确切端侧制品，先报“没答完或不可解析”的全分母比例，再报其中有多少完成且正确。若无法在同一运行时分别用 BF16 和量化制品，差只能归于**整条迁移**；另外才以同一制品在同一设备换后端，区分后端本身的行为。对于需要本地检索的任务，用自造手册变更版本、删掉证据或提供冲突句，另看检索召回、引用对应与无依据时能否说明缺口，不使用任何医学建议或真实记录。

若有人要据性能作容量判断，补报目标设备、系统与运行时版本、CPU/GPU/TPU 路由、实际缓存配置、冷启动和预热各自的 p50/p95、首 token、全部有效输出和峰值内存。分开记录思考、生成、检索、解析和外部返回的时间。重复较重与短负载、空载与已有上下文，别以第一次装载或最短演示代表全天稳定性。**本文未执行这个试验**，上述是能区分原因的证据设计，不是当前评估结果。

[12 月 8 日离线展示](https://developers.googleblog.com/en/bringing-health-ai-to-the-edge-with-medgemma-2/)是一个本地参考文本、向量索引、检索与生成组合，用 **五个固定问题**说明从何处引用。它说明已预置依赖的特定样例可离线运行和展示引用。不证明任意问法有足够证据，不能验证新文档、用户主动问题和未涵盖任务；也没测对照组的效果、覆盖率、长文准确率、是否所有集成应用都无联网或日志。**首发内部 grounding 表给的是有参考材料时的成绩；离线演示又把“找到材料”加进了流程。** 这是额外环节，两个结果不能直接拼接。

**临床外部验证桥：看能否用于定义好的实际流程，而不是复现一张静态榜。** [MedGemma 2 模型卡](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#usage_and_limitations)本身要求单独验证转换版本，声明不把原生输出直接当临床行为依据。卡描述发布前有临床人员做**文本提示下的基线风险审阅**，[安全章节](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#clinical_safety_evaluation)没有给目标手机版本在独立现场实际工作流中的前瞻结果；基准验收、供应商内部安全程序、独立 BF16 答题论文，都不能互换成这类证据。两种参考框架也分开：[STARD-AI](https://www.nature.com/articles/s41591-025-03953-8) DTA 报告关注目标用途、独立数据与开发/验证集合的差别；[DECIDE-AI](https://www.nature.com/articles/s41591-022-01772-9)则针对早期在实际环境使用的 AI 支持工具，要求解释人机流程、安全和效果。这些是判断文章说到了哪一级证据的框架，不是对模型发布的背书或使用许可。

在查到的文献中，这一发行对应的手机配置尚未见可核对的外部多站点流程验证，更没有工作者或患者结果的对照。因此可以保存**已发布的 E4B 可实机推理及明确微基准**，和**原模型在明确工具体系下的若干改善**；不能把“经专业人员审阅过文本提示”或“题库同幅提分复现”跨级当作部署有效。最值得索取的增量不是新百分比，而是**同版制品、同计分单位、目标负载下按配对保留失败并提供边界的桥接表**。

### PaperMods 证据卡：之后引用时带着哪一条限制

| 卡 | 支持的陈述 | 边界与可回查锚点 |
|---|---|---|
| **身份** | MedGemma 2 的 2.0.0 BF16 模型与另打包的 E4B 4/8-bit PTQ | [规格](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#medgemma_2_specifications)、[公开版本树](https://huggingface.co/api/models/litert-community/medgemma-2-e4b-it-litert-lm/tree/077ef7b1dcf9f25bc846966d45fbe7f9264a3ddc)、[Lite 规格](https://developers.google.com/edge/litert-lm/models/medgemma-2#specifications)；有效/活跃参数不是文件字节或峰值，专用 TPU 包不是通用分发包 |
| **实机** | 5 次预热、短文本固定负载的阶段速度与宿主读数 | [端侧原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/MedGemma_2_LiteRT-LM_Benchmarks-updated.original.png)、[LiteRT 卡](https://huggingface.co/litert-community/medgemma-2-e4b-it-litert-lm#medgemma-2-e4b-performance-on-litert-lm)；Pixel 18.0/18.2 未消解，无 TTFT、冷启动、并发或全设备统一内存 |
| **原模型改善** | 相同规模的 Gemma 4 对照，多套计分规则各自有改善 | [首发原图](https://storage.googleapis.com/gweb-research2023-media/images/MedGemma2Figure2-BenchmarkComparison.width-1250.png)及[卡片源表](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#agentic_tool_use_evaluations)；分数来自原模型范围，必须保持特定任务子集、工具与分母，不能横加或称端侧实测 |
| **预算反例** | 不改 BF16 权重，改变可生成长度也足以改变 Accuracy | [独立稿 Fig. 2](https://arxiv.org/html/2612.12130v1#S3.SS2)；非临床前瞻、非手机测试，不是量化退化实测 |
| **临床外推** | 模型卡与两篇文章只给研发起点和有界的开发者展示 | [作者限制](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card#usage_and_limitations)和[端侧文免责声明](https://developers.googleblog.com/en/bringing-health-ai-to-the-edge-with-medgemma-2/)；不传递给未测的临床场景、其他精度或音频/视觉工作负载 |

阅读方法采用 PaperMods 0.5.6 Understand / Audit / Cards：完整读取两份发布的技术段、卡片与运行时表，实际查看首发和端侧两张聚合原图，回到 [Gemma 4 v2 架构](https://arxiv.org/html/2607.02770v2)、[MedAgentBench v2](https://arxiv.org/html/2501.14654v2)、[AgentEHR v1](https://arxiv.org/html/2601.13918v1)、[ClinSeekAgent v2](https://arxiv.org/html/2605.20176v2)、[原版 MedCalc-Bench](https://papers.nips.cc/paper_files/paper/2024/file/99e81750f3fdfcaf9613db2dbf4bd623-Paper-Datasets_and_Benchmarks_Track.pdf)和[Verified 元数据](https://huggingface.co/datasets/nsk7153/MedCalc-Bench-Verified/blob/a85b432cc99c566598f1c592afdfb34a3a86b034/README.md)，只核对任务设计、定义、聚合结果和数值边界。未取训练/测试记录、患者材料和模型权重，没有调用医学工具、运行模型、查看固定示例的内容或复制医学计算。
