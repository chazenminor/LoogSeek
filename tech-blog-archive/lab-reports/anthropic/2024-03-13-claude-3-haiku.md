# Claude 3 Haiku：我们最快的模型 / Claude 3 Haiku: our fastest model yet

> ID：MK-20261123-LR-122 · 版本：v2.0 · 创建：2026-11-23 · 更新：2026-12-14
> 原件：Anthropic 2024-03-13 的 [Haiku 上线公告](https://www.anthropic.com/news/claude-3-haiku)与[内嵌价格/能力原图](https://assets.claude.com/cd618b78eaafebb4e7f215fe170b6adaef3b0202.png)；同代材料为 [2024-03-04 家族公告](https://www.anthropic.com/news/claude-3-family)及 [Claude 3 家族模型卡，42 页版](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf)。
> 范围：PaperMods 0.5.6 Understand / Audit / Cards。通读发布页、脚注和原图，核读模型卡的良性评测部分及适用的基准原作、云平台历史资料。安全专项不展开；没有调用模型、运行测评或访问私人数据。此文是发布公告精读，不是论文或现行采购价格表。

**先分三笔账。** Anthropic 当时确实把比 Sonnet、Opus 便宜的视觉输入模型带到了 API。发布页所称 **21,000 token/s** 讲的是短于 32k token 提示下的输入摄取，不是答案生成速率；**每美元 400 个判决书样例**用尽了输入预算，没给模型的回答计费；**75.2% 的 MMLU 或 81.7% 的 ChartQA**则各有自己的数据、提示和计分单位，不能从这些分数推算速度或用户对答案的偏好。这个历史版本的贡献是让速度、成本与能力之间多了一个可选点，而不是让所有三项都在同一次同口径实验中胜出。

## 1. Haiku 在 3 月 13 日发布了什么？

3 月 4 日的家族公告列出 Haiku、Sonnet、Opus，并按一般能力从低到高定位；Anthropic 当时开放 Opus、Sonnet，Haiku 尚未开放。九天后，Haiku 发布页宣布它进入 Anthropic API 和 claude.ai 的 Claude Pro，并已可在 Amazon Bedrock 使用，Google Cloud Vertex AI 则仍是即将提供。与发布日不同，历史 API 型号是 **claude-3-haiku-20240307**；AWS 同日材料的 Bedrock 型号是 **anthropic.claude-3-haiku-20240307-v1:0**。编号内日期不是产品公开日。Google 自己的服务记录标注 **3 月 19 日 GA**，其宣传博客是 **3 月 20 日**，两者都是原公告之后，不应倒填到 3 月 13 日。今天读档时，Anthropic 退役日志已将原始 API 型号列为 **2026-04-20 退役**；不据此推断各第三方渠道同日关闭。[3 月 4 日 Model availability](https://www.anthropic.com/news/claude-3-family#model-availability)、[3 月 13 日原帖](https://www.anthropic.com/news/claude-3-haiku)、[AWS 同日发布](https://aws.amazon.com/blogs/aws/anthropics-claude-3-haiku-model-is-now-available-in-amazon-bedrock/)、[Vertex 发布记录](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes-archive#:~:text=March%2019%2C%202024)、[Google 云博客](https://cloud.google.com/blog/products/ai-machine-learning/anthropics-claude-3-models-go-ga-on-vertex-ai)、[Anthropic 退役历史](https://platform.claude.com/docs/en/about-claude/model-deprecations#2026-02-19-claude-haiku-3-model)。

产品是文本与图像输入、**文本输出**的模型；OCR、读图后问答、识别表格与视觉数学是不同的任务，“支持图片”也不是会生成图片。家族公告列 **200K** 生产上下文，模型卡给出家族知识截止 2023 年 8 月。两项都不能替代发布日期、输出长度或超过某长度时的质量。文章提到安全与稳健性，是厂商对流程和防护层的陈述；它没有把那些程序变成可据以估计 Haiku 单次业务输出出错率的数据。原网页的结构化发布时间确认为 2024-03-13，modified 为 2026-10-15，未给逐项修订记录。以下把现在可复查的原件状态和当时的事实分开。[家族 Model details](https://www.anthropic.com/news/claude-3-family#model-details)；[模型卡第 1 页](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=1)。

## 2. 快的是哪段：读入、首字等待，还是整段生成？

| 官方说法或量 | 能确认什么 | 不能拿来代替什么 |
| --- | --- | --- |
| 3 月 13 日正文：提示短于 32k token 时，约 **21k token/s**，折算约 **30 页/s**。 | [脚注 1](https://www.anthropic.com/news/claude-3-haiku#:~:text=Prompts%20containing%20over%2032K%20tokens)明确讲 **ingestion speeds**，即读入提示。按正文折算，每页约 700 token，只是代表性换算。 | 不等于解码可生成 21k token/s，不给实际首 token 时延、完整响应时延、不保证每种分页或看图的吞吐。 |
| 同脚注：超过 32k token，输入摄取速度可能降低 **30%–60%**；图片还可能带来额外延迟。 | 32k 是该快读口径的条件，不是模型最大上下文。 | 原文没有按长度、服务端或图像尺寸给速度曲线，不能把 21k/s 一直线外推到 200k，也不能把速度下降百分比当请求时延同比变化。 |
| 正文：大多数工作负载比同类快约 **3 倍**。 | 是发布者对某同类集合和工作负载的概括。 | 未给“同类”集合、输入输出长度分布、并发、缓存、服务区域、比较日期和统计口径，不能由 21k/3 推出某个对手恰好 7k token/s。 |
| 3 月 4 日家族帖：约 10k token、含图表的 arXiv 论文可在 **3 秒内读完**；AWS 同日发布亦使用这个例子。 | 是当时的示例及其复述。AWS 比较演示另用一条客服邮件提示比较 Haiku 与 Claude 2.1，不是该论文。 | 论文示例没有原始文档与计时日志；AWS 两侧输出长度也不同。不能把相同示例的转载视为独立实测，也不能由演示给整个人群估计速度倍率。 |

来源：[Haiku 正文与三条脚注](https://www.anthropic.com/news/claude-3-haiku)、[家族 Near-instant results](https://www.anthropic.com/news/claude-3-family#near-instant-results)、[AWS 原始对比演示](https://d2908q01vomqb2.cloudfront.net/da4b9237bacccdf19c0760cab7aec4a8359010b0/2024/03/13/2024-claude-3-haiku-compare-mode.gif)。

把一次请求拆成排队/传输、摄取提示、首 token 返回、持续解码和最后一个 token，就看清为什么“读得快”未必“用户等得少”。只把 10k 文字 token 除以 21k token/s 得 **0.48 秒**，这是用发布指标做的摄取尺度换算，不是实测首字或答案时间，与含图表、细节未披露的“<3 秒”也不构成矛盾。若实际比较办公负载，应固定文档与输出规格，分别量首 token 时间、生成阶段 tok/s、最终时延（至少中位数和尾部）、失败和重试，按长度和图片数分层。并行处理许多请求的总吞吐和单请求快慢也应分别列。原公告只说可并行处理小任务，没报告同时服务的请求数或饱和吞吐。

## 3. Audit：两种一美元展示和一个隐含计价混合

### 3.1 输入、输出按不同单价，不能把“半价”写成无条件

[家族官方价格段](https://www.anthropic.com/news/claude-3-family#model-details)明确单位美元 / 百万 token。Haiku 输入 **0.25**、输出 **1.25** ，所以发布帖的 1:5 是**输入与输出的单价比**，不是每次调用必然产出五倍 token。发布页的[价格图](https://assets.claude.com/cd618b78eaafebb4e7f215fe170b6adaef3b0202.png)上 GPT-3.5 是 **0.50 / 1.50**，Gemini 1.0 Pro 是 **0.47 / 1.42**。GPT 那对单价与 [OpenAI 2024 年 1 月 gpt-3.5-turbo-0125 公告](https://openai.com/index/new-embedding-models-and-api-updates/#:~:text=Input%20prices%20for%20the%20new%20model)按单位折算相符；这并不证明图中 GPT-3.5 的评测也用该 API 快照。Gemini 两价是 Anthropic 的历史图示对照，我没有能把它们与某个 Google 计价口径、地区、token 换算式一一对应的明细。

设输入、输出分别为 I、O token，按表价调用费用是 **(0.25I＋1.25O)/1,000,000 美元**。只比输入，Haiku 是图中 GPT-3.5 的 50.0%、Gemini Pro 的约 53.2%；只比输出则是 **83.3%**、**88.0%**。例如同一任务是 10,000 输入、500 输出，三者对应 **0.003125、0.005750、0.005410 美元**，Haiku 的费用是两对照的约 **54.3% 和 57.8%**。这只是固定相同 token 数的发布价算术，不保证不同 tokenizer 下同样文档大小，也不计补答/重试、平台或网络成本。

| 发布页“一美元”示例 | 按其官方脚注的输入重算 | 若少量输出也计入 |
| --- | --- | --- |
| 400 个最高法院案卷样例 | 每案估 10,000 token；400×10,000＝400 万输入 token，正好 1 美元。 | 若每案只回 200 token，单案约 0.00275 美元，1 美元至多 **363 案**，不是 400。 |
| 2,500 张图像 | 每张估 1,600 token；2,500×1,600＝400 万输入 token，同样正好 1 美元。 | 若每张另回 80 token，单张约 0.00050 美元，1 美元是 **2,000 张**。还未计文字问题。 |

案卷是按 token 估算的发布例子，脚注链接指向[法院意见索引](https://www.supremecourt.gov/opinions/slipopinion/23)，没有提供 400 件实测任务、输出正确率或账单；图像的 1,600 token 也不是各尺寸统一定额。[脚注 2、3](https://www.anthropic.com/news/claude-3-haiku#:~:text=Each%20Supreme%20Court%20case)。因此“处理并分析”的产品说法是读入规模估算所支持的愿景，不是以一美元获得 400 份可交付分析。

### 3.2 家族成本图的横向距离可以复算，纵向的“智能”不行

[3 月 4 日家族定位原图](https://assets.claude.com/05673b39013e6c32e10027c120348009bfa532bd.png)横轴是每百万 token 的价格（对数刻度），纵轴只写基准能力，未给数值刻度、组合权重或聚合公式。原 PNG 为 2200×1174。我取明确标为 1、10 的刻度中心（横坐标约 **777.5、1365.5 px**）和三个橙点中心（约 **554.5、1188.5、1602.5 px**），用 **10^[(点位置−777.5)/588]** 插值，得到约 **0.42、5.00、25.30 美元 / 百万混合 token**。按同页三档两类牌价 (0.25/1.25，3/15，15/75)，若总 token 里输出占 1/6，三档混合价是 **0.4167、5.00、25.00**；反解图中三点，各自对应约 **16.8%、16.7%、17.2%** 的输出 token。图上的位置与约 **5:1 的输入:输出数量混合**相容，而非明确使用输入价、输出价或两者各半。作者没有公布混合权重；这是从图形反推的近似，不是官方公布的计费模式。更不能从无刻度的纵轴算“每美元智能”或拟合扩展律。

## 4. 发布表的能力数字：真正同口径的格子没有想象中多

下表转读 [3 月 13 日 Haiku 官方原图](https://assets.claude.com/cd618b78eaafebb4e7f215fe170b6adaef3b0202.png)中的良性结果。除 DROP 是 F1（按 0–100 报分）外，这些是各基准报告的正确性百分数，不是同一种成功事件。shot 指提示里给几条例题，不是每题采样次数；CoT 指用了中间推理提示；Maj1@32 是 32 个候选答案投票后只给一个最终答案计分。空白指未列出，不是 0。

| 基准 | Haiku | GPT-3.5 | Gemini 1.0 Pro | 关键条件 |
| --- | ---: | ---: | ---: | --- |
| MMLU | 75.2% | 70.0% | 71.8% | 均 5-shot，Haiku 高 5.2 / 3.4 个百分点；没有同样提示与同一批原始响应的记录。 |
| GSM8K | 88.9% | 57.1% | 86.5% | 分别 0-shot CoT、5-shot、Maj1@32；提示预算和推理采样不同。 |
| MATH | 40.9% | 34.1% | 32.6% | 图上均 4-shot；Claude 的 CoT 见模型卡表 1 脚注。 |
| MGSM | 76.5% | 未列 | 63.5% | 两个报分模型均是 8-shot。 |
| HumanEval | 75.9% | 48.1% | 67.7% | 都标 0-shot；代码任务的功能测量，Gemini 原报告标为后训练 API 模型。 |
| DROP | 78.4 | 64.1 | 74.1 | F1；前两者各 3-shot，Gemini 的示例数可变。 |
| BIG-Bench-Hard | 73.7% | 66.6% | 75.0% | 图上均 3-shot CoT，此项是 Gemini 高 1.3 个百分点。 |
| ARC-Challenge | 89.2% | 85.2% | 未列 | 25-shot，仅汇总对比。 |
| HellaSwag | 85.9% | 85.5% | 84.7% | 均标 10-shot，比分差小；Gemini 报告列验证集，OpenAI 描述了私有 holdout，不宜把标签完全等同。 |

按这九行、只数有数字的配对，Haiku 高于 GPT-3.5 **8/8**，高于 Gemini 1.0 Pro **7/8**。这只是**发布矩阵的覆盖与方向核算**，不是在任务分层、模型版本、采样预算双盲统一的研究中赢了同等比例。原图的 GPT-3.5 MMLU、GSM8K、HumanEval、DROP、ARC、HellaSwag 六个值与 [OpenAI 2023 年 GPT-4 技术报告表 2](https://cdn.openai.com/papers/gpt-4.pdf#page=7)相符；MATH 的 34.1 和 BBH 的 66.6 另可在 [Gemini 1.0 技术报告表 2](https://arxiv.org/html/2312.11805v4#:~:text=Table%202%3A%20Gemini%20performance)复核，那里标作 2023 年 11 月的 API 测值。Gemini 的 86.5% GSM8K 也确实来自后者的多样本投票列。价格、品牌名、测分出处分别对得上，并不等于“2024-03-13 同时跑了三个同名最新 API”。

**同一 Haiku 的两个数字可同时成立。** [3 月 4 日家族文本图](https://assets.claude.com/3f72732ff94c1a201ce1217b801737a37b615203.png)的 MATH 是 **38.9%（0-shot CoT）**，13 日图是 **40.9%（4-shot）**；模型卡表 1 含这两行及 **50.3%（4-shot、Maj@32）**。后两个数相差 **9.4 个百分点**，不能当成免费改模型的增益；投票要额外生成样本。MGSM 的 **75.1%（0-shot）**和 **76.5%（8-shot）**也同见于模型卡表 4，差 **1.4 个百分点**；正式发布图选择的正好是和 Gemini 标注一样的 8-shot。MMLU 自身的 **75.2%（5-shot）**与 **76.7%（5-shot CoT）**又差 **1.5 个百分点**。无需假设 Haiku 九天内重训，已有的协议差别就足以解释表面改值。MGSM 原作把 **250 道** GSM8K 题翻成十种语言，模型卡图 9 展示语言间的落差；同一道母题的不同语言版本不能当作 2,500 道相互独立的新数学技能题。[模型卡表 1，第 6 页](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=6)、[表 4 / 图 9，第 16 页](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=16)、[MGSM 原作](https://arxiv.org/abs/2210.03057v1)。

**0-shot 不是单抽样。** [HumanEval 原作 §2](https://arxiv.org/pdf/2107.03374#page=2)有 164 道普通 Python 函数题，以单元测试读出功能正确性。若 Haiku 的 75.9% 是一次遍历、每题一个二元通过值，则相邻的 124/164 与 125/164 约是 75.6% 和 76.2%，对不出 75.9%。当前资料不足以从它倒推出成功题数、样本次数或未配对的回归项。Haiku 在同表 HumanEval 比 Sonnet 高 **2.9 个百分点**，MBPP（Pass@1）高 **1.0**，APPS 却低 **1.1**。这比“便宜模型代码能力越级”更能决定用哪个测试挑模型；没有一个数在评价整个代码库的维护或复核质量。

**另一个分母核查：AMC 表里的 150 是缩放分值，不是题数。** [模型卡第 7 页表 2、§5.2 与脚注 9](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=7)说每题在 T＝1 采五次，把正确率乘 150。Haiku 的 AMC 12、10、8 分别是 **48/150、54/150、36/150**，反向是 **32%、36%、24%** 的作答正确率。正文说 150 道原题、各级 50 道；脚注却说 AMC 10 和 12 用 2023 A/B，两级各 50，而 AMC 8 用一份 25 题的 2023 卷，合计 **125** 而非 150。按脚注且假定每道独立运行五次，AMC 8 的 24% 可写成 **30/125 次作答**，按正文 50 道则是 **60/250**；两者都生成 36/150，表值本身无法裁决。且 [MAA 当年 AMC 8 原始规则页](https://maa.org/wp-content/uploads/2024/08/2023-Problems-AMC8-PDF.pdf#page=1)是每题答对 1 分、空白 0 分，满分 25，不能把模型卡的标准化 36/150 写成真实考场分。表中 GPT 的 AMC 比较还是 2022 年试题，横向也不是同卷。

## 5. 视觉分数、事实核对与人工偏好，是三种质量信号

### 5.1 支持视觉只是功能；“表现先进”需要读到具体任务

3 月 13 日原图的末行只勾出 Haiku、Gemini 1.0 Pro 支持视觉，GPT-3.5 不支持。视觉数值应回到 [家族视觉比较图](https://assets.claude.com/b21d16ddfa243f9baafc30828e685f80eabdd002.png)和[模型卡表 3，第 8 页](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=8)。下面保留表 3 的任务划分和读法，以同代家族为对照；零样本是默认，表上标 † 的 MathVista 和 ChartQA 的 Claude 列用了 CoT，§5.3 报告视觉评测温度 T＝0，本文不把这一设置回填给转引自外部的模型分数。

| 视觉任务 | Haiku | Sonnet | Opus | 单位与应读出的差异 |
| --- | ---: | ---: | ---: | --- |
| MMMU（val，合计） | 50.2 | 53.1 | 59.4 | 跨学科多模态题得分；同表 Gemini 1.0 Pro 47.9、1.0 Ultra 59.4，比较对象不同结论也不同。只引用总分。 |
| DocVQA（test） | 88.8 | 89.5 | 89.3 | 0–100 标为百分数的 ANLS，允许近似字符串，不是答对页占比。GPT-4V 88.4、Gemini 1.0 Ultra 90.9。 |
| MathVista（testmini） | 46.4 | 47.9 | 50.5 | 视觉数学题得分；这栏不是 OCR 率，也非整套视觉质量。 |
| AI2D（test，表 3） | 86.7 | 88.7 | 88.1 | 图示理解准确率。第 7 页 §5.3 紧邻表格却把 Haiku、Sonnet、Opus 写作 **80.6、89.2、88.3**，两套数字不能合并。 |
| ChartQA（test） | 81.7 | 81.1 | 80.8 | relaxed accuracy，Haiku 在表 3 这项高于两个同门；GPT-4V 的 78.5 标 4-shot CoT，Gemini 1.5 Pro 是 81.3。 |

- **ChartQA 的一分具体代表什么？** [基准原作 Table 2、§5.1](https://aclanthology.org/2022.findings-acl.177.pdf)把测试分成 1,250 道人工题和 1,250 道机器生成后清理的题；数值允许相对参考答案 5% 误差，非数值需精确匹配。若这 2,500 道题都各一次、均权二元列入统计，按一位小数反推，81.7% 与 81.1% 分别相当于 2,042–2,043 与 2,027–2,028 次命中，表上相差约 **14–16 道净命中**。这是有条件的换算，不是公开的逐题分数：并不告诉我们同一批题上 Haiku 多赢了哪些、又输掉哪些，更不等于对全部图表的实质领先。
- **DocVQA 更高一个点不是再对一批题。** [原数据论文 §3.2 和 §5.1](https://openaccess.thecvf.com/content/WACV2021/papers/Mathew_DocVQA_A_Dataset_for_VQA_on_Document_Images_WACV_2021_paper.pdf)写测试集为 5,188 问、1,287 张图，ANLS 按字符串编辑相似度平均，避免小转录差错全扣。原作者同一人类基线的 ANLS 是 0.981，严格匹配准确率却是 94.36%，从原定义就可看到不能把 Haiku 的 0.888 乘题数当成准确问数。
- **AI2D 矛盾要保留，不用猜来的设置消解。** 家族网页图和模型卡表 3 同为 Haiku **86.7%**；卡正文 **80.6%** 相差 **6.1 个百分点**。正文披露部分图像等比例放大到长边 800 像素，并写过有 “3–4%” 的增益，但没给 Haiku 的放大前/后逐组结果，不能指认 6.1 的差一定是分辨率造成的。引用时标“表 3 / 家族图口径 86.7%，与 §5.3 段落不同”。[模型卡 §5.3，第 7 页](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=7)。

模型卡 [Fig. 1，第 9 页](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=9)的图文演示用的是 **Opus**。我用 [Pew 的直接原图](https://www.pewresearch.org/wp-content/uploads/sites/20/2024/02/SR_24.02.05_tech-use_2.png?w=640)复查，七国的年轻与年长比例差分别是加拿大 8、法国 10、德国 11、意大利 10、日本 15、英国 12、美国 4 个百分点，等权平均是 **70/7＝10 个百分点**；它证实了这例的读图与运算，不能给 Haiku 记一次成功，也不能当 G7 人口合并的比率。卡的参考文献 [57] 链到 Pew 1 月 31 日的美国社交媒体文章；能匹配图形和七国数值的原件在 [Pew 2 月 5 日的国际技术使用文章](https://www.pewresearch.org/short-reads/2024/02/05/8-charts-on-technology-use-around-the-world/)。

### 5.2 哪些是人工偏好，哪些是事实的核对？

[3 月模型卡 §5.5 及图 5–7](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=13)的人类成对选择以 **Claude 3 Sonnet** 为 Claude 3 比较对象。在编码、写作、长文问答、多语言等场景，评审员每轮选较好回复，图示以 Claude Instant 等为基线。这类 win rate 读的是评价人的相对偏好，既不读绝对正确，也没有 Haiku 柱。文中“专家偏好明显”不能转记给 Haiku。

Haiku 真正在 [§5.7 / 图 11，第 18–19 页](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=19)出现：对照参考答案，把回复记作正确、含与参考相矛盾的说法、或不确定且没有给出矛盾信息。100Q Hard 为 100 道刻意选得较冷僻的人工题；Multi-factual 是同题需合并多个事实。按图的蓝/灰色柱，在 100Q Hard 上 Haiku 正确约 **33%**、Claude 2.1 约 **22%**；Multi-factual 则约 **42% 对 44%**，Haiku 的错误柱也更高。图读数只到约数，Multi-factual 题数与逐题结果没有在此披露；不能写成真实任务的幻觉发生率。重要的反例是同一模型相对前代，较难的单事实题提升与多个事实要一起对时的回落可以同时存在。家族宣传的“准确性两倍”主要说 **Opus** 在这里的一类题，不是 Haiku 的普遍倍数。

## 6. 看见长文、找到一句话、答懂整篇，三个层次

| 证据 | Haiku 的实值与对照 | 能用来支持什么 |
| --- | --- | --- |
| [模型卡图 14，第 21 页](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=21) | 内部到 1M token 的按位置 loss 曲线；代码、文本分列。图注明生产只开放至 200k。 | 能观察长序列上的预测损失，并不说明 1M 对用户可用，也不等同于百万 token 内容都可按题准确提取。不同语料的纵值不能直接当作相同任务精度比较。 |
| [表 7 / 图 15，第 22 页](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=22)、[图 16，第 23 页](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=23) | Needle In A Haystack：Haiku 表 7 全长度平均 **95.9%**、200k **91.9%**，Claude 2.1 分别 **94.5%、92.7%**。 | 人工插入目标句、随后问该句的事实；句题对 30 组，改变长度/位置，每个组合 20 个变体、两语料各 10，并用定位提示。主要测找针，不测长文推理。 |
| [QuALITY 表 6，第 21 页](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=21) | Haiku 0-shot **79.4%**、1-shot **80.2%**；Sonnet **84.9%、85.9%**；Claude 2.1 **82.8%、85.5%**；Claude 2.0 **80.5%、84.3%**；温度 T＝1。 | 较长英文文本上的阅读理解选择题。基准原作平均上下文约 5,159 token，人工参考 93.5% 来自 20 篇、367 题上的新评审者多数票，并非对同一次发布实验逐题复审。[QuALITY 原作](https://aclanthology.org/2022.naacl-main.391.pdf)。 |

**核算一：平均值看不见长端的反转。** 取表 7，Haiku 相对 Claude 2.1 平均 **+1.4 个百分点**，200k 时 **−0.8 个百分点**；相对自身平均少 **4.0 个百分点**。同时，图 16 的 200k 末端按颜色和刻度目读，Haiku（红）约 **91.5%**、Sonnet（蓝）约 **92.1%**；同页系的表 7 却列 Haiku **91.9%**、Sonnet **91.4%**，跨了 92% 附近的方向差。精确比较用表 7 数字标注来源，图上只能作约读，不能用二者互证 200k 下同门的细小排序，差异原因未披露。图 15 更进一步显示，固定长度时还要看针出现在哪里；例如长侧不同深度的色块不一致，不能把 95.9% 当作任何位置的保底。

**核算二：找到目标句与答懂文本可以相逆。** §5.8.1 正文概括 Sonnet 与 Haiku 一直超过旧 Claude；表 6 却给出 Haiku 对 Claude 2.1 **−3.4 / −5.3 个百分点**（0/1-shot），对 Claude 2.0 也各低 **1.1 / 4.1 个百分点**。它在这两种提示下只比旧族里更轻的 Claude Instant 1.2（78.7% / 79.3%）略高。这里优先保留表的具体值，不给原文解释填补原因。正因为证据方向变化，不能用容量、摄取速度或插针召回，替代“从原文归纳并给出可靠答案”的业务验收。

## 7. Cards：以后翻回这篇，先找这四条

| 卡片 | 可以引用的结论 | 不能跨过去的边界 |
| --- | --- | --- |
| 历史身份 | 3 月 4 日家族预告，13 日 Claude 3 Haiku 在 Anthropic API / Claude Pro 与 Bedrock 可用，Vertex 后续 GA。 | 模型号里的 20240307 不是上线日；2026-04-20 是 Anthropic API 退役日，不是所有渠道共用的日期。 |
| 计费与摄取 | 历史价 0.25/1.25 美元每百万输入/输出 token；21k token/s 是 <32k 提示口径下的读入指标。 | 一美元案例是输入成本，不是分析完成价；速度没有完整请求级分布，不能把单点换成用户时延。 |
| 判断质量 | 可见比较包括 MMLU 75.2%、ChartQA 81.7% 等；Haiku 在特定代码/视觉题上能高于同门。 | 同为百分数也不一定同单位。按基准拆提示、样本数、计分和时期；三月卡的人类偏好图不测 Haiku。 |
| 长文风险 | QuALITY 上 Haiku 两口径低于 Claude 2.1，但插针全长平均高 1.4 个百分点，200k 反低 0.8 个百分点。 | 容量、输入速度、检索与理解要分列；图 16 与表 7 对 200k 的同门排序未能对齐。 |

**如果按这篇文章考察一个廉价快速档，先规定何为可交付。** 例如从经授权的虚构订单或自造报表中抽取几列字段：短文本、图片页、跨页计算分别成组；要求保留原文页码，抽取正确和证据定位分别判分。然后固定并发和输出字数，把输入计费、首 token 时延、最后 token、转人工比例和每一项正确性放在同一个请求表里，再用本任务的阈值决定是否接受性能交换。这样可以检验“更快读入是否真的降低总交付时间”，不需要借原文没有测过的 3 倍或半价填结果。

**仍不能核实的项目。** 3 倍比较的同类池、请求分布、硬件/服务配置、缓存、输出吞吐、尾延迟和置信区间没有公开；输入示例缺少真实账单/精确输出量；主要评测未发布匹配的逐题响应、采样明细及误差，若干外部基线来自不同数据切分或旧报告。AMC 的题数、AI2D 的正文和表分、NIAH 的图表末端差异也不能用共同测量日志裁决。未把其他模型的演示和人类偏好换算给 Haiku，未测安全属性或用其作能力推断。

**版本回查。** 2024-03-13 内嵌价/能力图原 PNG SHA256：**014366d4f1a8a255cfd2d1c6e5297d0774e5027ed48c33ef8f2bf84176d3c872**。上文采用的 42 页模型卡原 PDF 为 **28,241,567 字节**，PDF 元数据日期为 2024-03-04，SHA256 **a96214e5d495dec76f6120891233aa97a73386b35b065a6709840b07588ed118**；启动页模型卡短链目前指向另一个 CDN 文件，复查时使用文中标明的 42 页件及各页锚点，避免把后来合订增补中的评测误认作 Haiku 的首次发布结果。
