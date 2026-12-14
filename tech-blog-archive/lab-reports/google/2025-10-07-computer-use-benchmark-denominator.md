# Gemini 2.5 Computer Use：网页任务的分母为什么会从 643 变成 559？

> ID: MK-20261213-LR-529
>
> Google #143 · 2025-10-07 · Google DeepMind · [Introducing the Gemini 2.5 Computer Use model](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-computer-use-model/)
>
> 同日 [Model Card](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Computer-Use-Model-Card.pdf)（原索引 #144）与 [Additional Information](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf) 为同一次发布的两个证据层，不另算对模型的独立复验。下文读取的是 2025 年 10 月版发布及实验，不把后来的 API、产品或题库状态倒填进去。

## 一、读这篇发布，先问三件事：题还在吗、看的是谁、怎么算成了？

Google 在 WebVoyager 报过 **88.9%** 和 **79.9%**。前者是 Google 在日期修订、不可做题目移除后，从 **559** 条任务得到的自报结果；后者是 Browserbase 在更统一的环境里横比四个系统所得。**643** 是 He 等人原始题集的大小，不是前一个比例的分母；**84** 是两版任务数量的差，不是失败次数。直接拿 88.9% 同另一家自报的 87.0% 相减，会把不同日期、清单和执行系统一起放进差值。拿两家在 Browserbase 的 79.9% 和 61.0% 比较更有解释力，但那也只是特定框架中的两套 API 系统，而非脱离执行框架的通用模型差距。[发布性能表原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Benchmark_Chart-RD5_V01.width-1200.format-webp.webp)；[方法补件 p.3、p.5](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf#page=3)。

另一项容易漏读的证据在发布配图：横轴是准确率，纵轴印着 **每次运行的 LLM 推理时间平均值（秒）**。Gemini 的点约在 **69%、222 秒**，同页的 Browserbase 表值却是 **65.7%**。图表都给出同方向的领先，不能把表里的精确成功率和图上的秒数拼成一对已核验的同批坐标。两项校验恰好区分了三个会改变结论的对象：**题库版本决定评什么，交互与判分协议决定谁成功，计时窗口决定所谓“快”是哪一段。** [散点原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Scatterplot-RD7.width-1200.format-webp.webp)；[模型卡 p.3](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Computer-Use-Model-Card.pdf#page=3)。

读完本文后可以这样引用：2025 年 10 月发布的 Gemini 2.5 Computer Use 在该次 Browserbase 横评的两套网页题上报告最高任务成功率，在特定 Android 模拟评测中也优于两种 Claude 对照；这份证据既不等于 643 道原题上 88.9% 可复验，也不等于真实业务端到端 88.9%，更没有给出 Gemini 的桌面 OSWorld 成绩。

## 二、作者真正推出的是什么：一个观察后提出动作的模型接口

发布不是给 Gemini 2.5 Pro 换个名称。《Model Card》p.2 将这一模型的基座标为 **2025 年 6 月 Gemini 2.5 Pro**，在其上做提高界面控制能力的后训练；未披露能把主要结果拆给某组后训练数据、某个表示或损失的消融。2025 年 10 月发布对象是在 Gemini API 中预览的专用 Computer Use 模型；合作方记录的版本标识为 `gemini-2.5-computer-use-preview-10-2025`。发布强调网页浏览器，手机说明是迁移证据，桌面操作系统当时未针对优化。卡片另给基座能力限制和 2025 年 1 月知识截止；现场网页可以返回新信息，并不改变参数知识截止。此处只陈述发布时的身份，不推断今日的可用性。[模型卡 pp.2–4](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Computer-Use-Model-Card.pdf#page=2)；[Browserbase 发布同期说明](https://www.browserbase.com/blog/evaluating-browser-agents)。

沿 [原始流程图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Diagram-RD4-V01.width-1200.format-webp.webp) 读，有四个角色不能压在一起：**用户目标**说明最终要的状态；**截图与上下文**让模型看见某一帧和此前操作；**下一动作的函数提议**由模型产生；**客户端环境**实施允许的动作并回传新截图和 URL。图画的是由外部环境反馈闭合的环，模型输出提议的那刻，网页并没有因此改变。发布还写明可能在完成、错误、保护性停止或用户决定时结束。不能从接口示意图反向读出主干网络、视觉 token 数、缓存/并行策略或实际平均步数。[发布 How it works](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-computer-use-model/)。

以一个纯示意的普通任务为例：一个笔记列表里要把某张卡移入已创建的分类。截图能帮助识别对象和分类，下一帧能提示是否看起来移好了；如果应用还未保存，任务条件仍可能没成立。同一个目标在不同客户端的动画延迟、窗口尺度、载入状态下给出不同观测。于是，所谓任务成功不能直接化作“几次点击是对的”，而要对**指定目标、实际环境状态和需要交付的输出**评分。也因此，从画面看起来“有了”的中间结果，不能直接当成已完成动作或已核验终态。

阅读时要保留“只看屏幕”一词的层次：**截图是视觉观测，不代表所有输入只有像素**。这个接口还有任务文字和动作历史，网页回执还带 URL；Android 对照所说的 screenshot-only，重点是**没向模型提供 accessibility tree（无障碍元素树）**。描述基准可用的状态检查，与描述模型真正看到的信息，是两件事。产品本身可以由开发者定义部分可用动作和额外功能，也意味着更换执行框架可能改变被评分的系统，而不只是把页面移到另一台电脑。[发布与方法补件 pp.2、4–5](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf#page=2)。

## 三、643 有原始底账：WebVoyager 用活网页提出问题，题集不是运行环境

WebVoyager 一词在 2024 年 [ACL 论文](https://aclanthology.org/2024.acl-long.371/) 中有双重身份：**一套网页代理系统**和**它用来评测的任务集**。原作者的 Fig. 3 是造题流程，不是 Gemini 的后训练图。研究者先从 Mind2Web 等工作改写少量种子任务，用语言模型扩写，人工按对应网站检查问题能否找到答案、是否重复，随后扩展题池再复核。网站是真实的，指令来源却包含半自动生成；这不是按生产日志频率抽取的 643 个真实用户会话。§4.3 的 reference answer 又拆成较稳定、可列举的 Golden 和可能随时间变化或有多种合理答案的 Possible；因此任务和答案未必能固定成一对短字符串。[正式论文 Fig. 3、§§4.1–4.3](https://aclanthology.org/2024.acl-long.371.pdf#page=5)；[原稿 v3](https://arxiv.org/html/2401.13919v3)。

**读者静态复核。** 读取原作者的 [固定提交题表 JSONL](https://raw.githubusercontent.com/MinorJerry/WebVoyager/5a7896738c10bfb8b9edccce6bb0e0411f8ae569/data/WebVoyager_data.jsonl)，逐行解析，按 `id` 去重、按 `web_name` 分组。得到 **643 非空记录、643 唯一 ID、15 网站**。没有请求任何一条任务的目标网址。题量在网站间相对均衡，但不完全相等：

| 网站 | 题数 | 网站 | 题数 | 网站 | 题数 |
|---|---:|---|---:|---|---:|
| Allrecipes | 45 | Amazon | 41 | Apple | 43 |
| ArXiv | 43 | BBC News | 42 | Booking | 44 |
| Cambridge Dictionary | 43 | Coursera | 42 | ESPN | 44 |
| GitHub | 41 | Google Flights | 42 | Google Map | 41 |
| Google Search | 43 | Huggingface | 43 | Wolfram Alpha | 46 |

这比原论文 Table 1 图注的“40 到 45 条”多出一个边界：**Wolfram Alpha 有 46 条**。46 不只在数据文件里成立，也能与表内人评数字互验：29/46=63.04%，27/46=58.70%，24/46=52.17%，分别复得该站视觉、纯文本、GPT-4 (All Tools) 三行。正式版 §4.2 的造题检查还报告了 **206,403 对**，与 $643\times642/2$ 相符。这些彼此吻合的底账支持 643，图注的上界不宜当成数据定义。[ACL 论文 pp.5–6 的 §4.2、Table 1](https://aclanthology.org/2024.acl-long.371.pdf#page=6)；[固定提交的题表](https://raw.githubusercontent.com/MinorJerry/WebVoyager/5a7896738c10bfb8b9edccce6bb0e0411f8ae569/data/WebVoyager_data.jsonl)。

进一步，用各站题数把 Table 1 的人评百分比还原成同站最接近且符合原表四舍五入的整数，再按题合并，得到视觉 WebVoyager **380/643=59.10%**，纯文本 **258/643=40.12%**，GPT-4 (All Tools) **198/643=30.79%**。例如 Booking 为 **19/44 对 1/44**，Allrecipes 则 **24/45 对 25/45**，后者方向反转。逐站等权平均视觉行是 **59.23%**，与逐题合并 **59.10%** 有别。这个核对针对原作者的三行，不产生 Gemini 的逐题结果；也不能把 380 与 497 相除或合并。[原始 Table 1](https://aclanthology.org/2024.acl-long.371.pdf#page=6)。

原代理基于带编号标注的截图和界面元素信息；纯文本对照使用无障碍树。论文实验描述给出 1024×768 的窗口和最多 15 步。也就是说，原始的 59.1 与 40.1 比较了两套观测表示及定位方式，而非保持其他输入完全相同、只增减一张图。原作者 Fig. 6 按网站画界面元素量与平均轨迹长度、用色表示成功率，观察到复杂的页面和较长轨迹常更难；站点、任务组合和终止条件同时在变，不能读成“多一个元素会降低固定百分点”。其 Table 4 由 300 道抽样题中**失败个案**归类，44.4% 被归到导航受阻，是失败类型构成，不是 300 道题里 44.4% 都导航受阻，更不是 Gemini 的误差组成。[原论文 §§3、5.2–5.4、Fig.6 与 Table 4](https://aclanthology.org/2024.acl-long.371.pdf#page=7)。

## 四、559 能从补件定位，84 道的身份却不能从总数反查

[Google Additional Information p.3](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf#page=3) 给出顺序：**先**把明示的旧日期改到相对评测窗口仍可执行的未来；**再**剔除修订后依然不可完成的题。原文例子出自会过期的行程查询和已无信息的产品规格。这里“未来”相对当时测试，不是读者今天打开文件的日期。作者用 559 描述剩余修订题集，不给本次**究竟有多少题文本真的改过日期**。所以能确定的是总净减 84、保留率 **86.936%**、移除率 **13.064%**；不能说每一条保留题都重写过，不能断言 84 道全是日期问题，也不能从原始文本替作者补出排除清单。

如果 88.9% 是 559 条、每条一票、保留一位小数的成功率，那么唯一相容分子是 **497**：497/559=**88.9088%**，相应有 62 条被评为没有成功。497/62 是**由已公开分母与舍入反推**，未逐条读到结果。84 条在这口径下未进入分母，和 62 条进入分母但未被判成功是两种状态。例如把这 84 条全加回分母、暂定不给分，将得 497/643=**77.29%**；暂定全给分则 581/643=**90.36%**。这是在**硬冻结已修订 559 条的结果**下的反事实区间，不是未修订 643 条的置信区间，更不是 2025 年某次真实评测结果；保留任务的文本和站点状态都可能与原题不同。[方法补件 p.3](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf#page=3)；[发布性能表原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Benchmark_Chart-RD5_V01.width-1200.format-webp.webp)。

为何筛题既合理又难比？如果研究问题是“条件可满足时，代理有没有导航和理解能力”，剔除已客观失效的老题是合理的。若问题是“实际用户交来 100 条需求，其中多少能被妥善解决”，资源不存在、条件不可验证和确知无法完成都属于服务结果，不能事后无声删掉。若被删除的题集中在少数网站或需要更长流程的题型，只比较保留集就会同时改变**难度和网站权重**；反过来，改日期也可能让有更多限制的选项变少、让任务反而难做。只知 84 不能确定偏移方向，不足以指控自报分数被抬高了某个固定数。

这里还要分开“页面本来没有可核查的答案”与“这套系统在预算内没找到答案”。前者应由与受测模型无关的可行性判定来确定，后者应保留为候选失败。今天的主分支题表和 2025 年的环境说明可重建原始基数，不能回放当日可行性。缺的是逐题修订前后对应、84 条移除 ID 与理由、评测日期/站点状态和 559 条逐题判分。没有这些，不可把 643→559 重写成“准确率提高 13.1%”。

## 五、Online-Mind2Web：三个人判一条轨迹，不是模型做三次取最好

[基准作者的 arXiv v3 §3、附录 B](https://arxiv.org/html/2504.01382v3#S3) 定义的名义题集是 **300 条、136 个网站**。按人工参考路线所需步数分成易（至多 5 步）83 条、中（6–10 步）143 条、难（至少 11 步）74 条；相加正好 300。参考路线长度用于分层，不等于被测代理的实际动作数，更不是本次每题预算。基准要求从规定网站出发，避免一个系统直接改用另一个服务求取同类结果，从而改变题目要考的技能和难度。维护者更换过失效题，例如 2025-11-03 更新 **36 条，相当于名义题量的 12%**；在尽量保留网站、难度和任务类型的原则下，后续仍可能出现同名同分母、不同题目快照。本文读 2025 年 10 月发布，不能用 11 月新题去解释 10 月的分数。[基准更新记录](https://github.com/OSU-NLP-Group/Online-Mind2Web#update-history)。

Google 自测的落地有三个关键条件。其一，在参考实现中去掉直接搜索和跳转两类函数，并删去系统说明中相应内容，以落实起点约束；补件写除此之外未加该基准特有的系统指令修改。其二，使用 Anchor 提供浏览环境与执行界面，采用 API 参考实现的默认采样设置（包括温度 1），**每题一条自回归轨迹，pass@1**；单条轨迹包含多轮观测和动作，与多次独立试做不同。其三，真人按任务目标、实际步骤与最终答复判定是否完整正确，三份独立判断以多数为该轨迹的标签；作者另称组织方独立验证了结果。组织方核验不等于换个环境独立跑了一组模型实验。最终 **69.0%** 是该协议的任务成功率；若 300 道各一条且全纳入，207/300 正好 69.0%，不是 621/900 票，也不是单步正确率。[Google 方法补件 pp.2–3](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf#page=2)。

这还与 Online-Mind2Web 论文的自动裁判实验不同。其 Fig. 3 让 WebJudge 从任务要求中找关键条件、从轨迹中选关键屏幕，再对照界面证据与动作史给二元结果，设计上不依赖代理的最终文字声明；后者可能没输出或与现场状态不一致。作者的 Table 2 在原六组代理中给 Operator **61.3% 人评**、同轨迹 **58.3%** 的 o4-mini WebJudge 结果，以及该裁判与人的 **83.7%** 标签一致率。三者分别是人评成功、机器判成功、两套标签吻合程度，不能互换。WebVoyager 原论文 Table 2 在 **300 道裁判对照子集**上，给 GPT-4V 完整轨迹时与人的一致率 **85.3%、κ=0.70**，只给末一帧时 **75.3%、κ=0.51**；这是原研究的裁判验证，不是 Google 的 88.9%。两个研究恰好都有 300 的数值，也不是同一个 300 项集合。[Online-Mind2Web v3 §§4–5、Table 2](https://arxiv.org/html/2504.01382v3#S5)；[WebVoyager 论文 Table 2](https://aclanthology.org/2024.acl-long.371.pdf#page=6)。

## 六、逐行读发布性能表：同源表头不等于同口径实验

下表转录 2025 年 10 月 [发布原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Benchmark_Chart-RD5_V01.width-1200.format-webp.webp)，并逐行对照 [同日模型卡 p.3](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Computer-Use-Model-Card.pdf#page=3) 和 [方法补件](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf)。数值均为作者/合作方报告的百分数，不是读者重新跑出来的结果。“—”是没有提供该格，不能当作 0，也不能当作输。

| 任务与报告来源 | Gemini 2.5 CU | Claude Sonnet 4.5 | Claude Sonnet 4 | OpenAI CUA／Operator |
|---|---:|---:|---:|---:|
| Online-Mind2Web，官方排行榜行 | 69.0% | — | — | 61.3%（Operator） |
| Online-Mind2Web，Browserbase | 65.7% | 55.0% | 61.0% | 44.3% |
| WebVoyager，厂商自报（发布图） | 88.9% | — | — | 87.0% |
| WebVoyager，Browserbase | 79.9% | 71.4% | 69.4% | 61.0% |
| AndroidWorld，Google DeepMind 测 | 69.7% | 56.0% | 62.1% | 无模型访问，未测 |
| OSWorld，各自报告 | 当时未支持 OS 控制 | 61.4% | 42.2% | 38.1% |

实际图片的 WebVoyager 首行来源写 **Self-reported**，同版 PDF 的该行写 **Official Leaderboard**，数值一致；两处都不能据此把对象说成同批盲测。选择自报这一释义有交叉理由：补件直接把 559 改题方案放在 self-reported 段，且 [OpenAI 2025-01-23 原发布](https://openai.com/index/computer-using-agent/) 单独报告 WebVoyager **87.0%**。手头这份 OpenAI 发布没有给出可和 Gemini 的 559 条逐题对齐的清单；两家在同名测试上差 **1.9 个百分点**只是刊载数字的差。这里不把排版标签差推断成一个未公开的“官方共同测试”。

Online-Mind2Web 排行行也用到不同实体：原论文 Table 2 的 **Operator 61.3%** 是产品代理的历史比较项，Browserbase 的 **CUA 模型 44.3%** 是其约束下的 API 对照，不能拿两者相差 17 个点去量化同一模型退化。对 Gemini 来说，69.0→65.7 表面差 **3.3 点**，88.9→79.9 差 **9.0 点**；更换数据过滤、执行环境、步骤预算或运行时间都能改变数字，表中没有单独控制它们的实验。[WebJudge 论文 v3 Table 2](https://arxiv.org/html/2504.01382v3#S5.T2)；[Google 方法补件与 Browserbase 同期报告](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf#page=5)。

锁在 Browserbase 的同行内，Gemini 在 Online-Mind2Web 高于次名 Sonnet 4 **4.7 点**，在 WebVoyager 高于次名 Sonnet 4.5 **8.5 点**；这比跨厂商自报差更接近同条件比较。还有真正的排序反转：**Sonnet 4.5 比 Sonnet 4 在 WebVoyager 高 2.0 点、在 Online-Mind2Web 低 6.0 点**；AndroidWorld 也低 6.1 点。没有一列允许把“新版本”直接等同于对所有 UI 任务更强，也不能混合三个分布算所谓总体胜率。资料中没有这几个差值的配对置信区间。

## 七、Browserbase 的对照好在哪里？能复算的分母与仍缺的记录

[Browserbase 的同期报告](https://www.browserbase.com/blog/evaluating-browser-agents) 明说同一比较使用公开 API、相同步数和超时约束，栏目标题分别为 **OnlineMind2Web @ 50 steps** 与 **WebVoyager @ 75 steps**；[Google 补件 p.5](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf#page=5) 说对不同 API 使用相同框架与题集、尽量统一日期及执行条件、准确率来自人工判定。WebVoyager 段另说同一查询集、同一批站点在**同日**访问。这些能压低跨月网页变化和系统配置差异，但同日期不等于同一秒、同会话、同浏览状态；相同“步”上限也不证明各 API 的函数提议、批量动作、等待与停止都被按完全等价的单位计数。合作评测方还参与了 Google 的评估工作，结果是更统一的第三方基础设施对照，不能称独立学术组盲复现。原始 WebVoyager 论文的 **15 步**也不是合作方的 **75 步**。

有两项无需浏览任何目标站点的**读者一致性检查**。第一，合作方在脚注前称公开了 **3,772 条人评记录**，恰好等于 $4(300+643)=3772$，而 $4(300+559)=3436$。在假定四个系统对两个任务集各做一次、一题一条记录且无缺失的情况下，这个总数与 300、643 更相容。第二，可对一位小数的公布百分比枚举整数分子。四列取同序 Gemini、Sonnet 4.5、Sonnet 4、OpenAI，结果如下：

| 候选基数及表内百分数 | 兼容的整数成功数 | 取证含义 |
|---|---|---|
| Online-Mind2Web，300；65.7、55.0、61.0、44.3 | 197、165、183、133 | 四列均兼容原名义题量 |
| WebVoyager，643；79.9、71.4、69.4、61.0 | 514、459、446、392 | 四列均兼容 643 |
| WebVoyager，559；同一组四个百分数 | 无、399、388、341 | 79.9% 不可能是 559 条等权二元结果直接舍入 |

例如 $446/559=79.785\%$、$447/559=79.964\%$，应报 79.8% 或 80.0%，中间没有可给 79.9% 的整数。这排除了把 Google 自报的 559 **直接**当成 Browserbase 的单次微平均分母。若 643，514/643=79.9378% 符合；但整数相容性和合作者汇总记录数仍**不是逐题核验**。例如多轨迹、聚合加权、缺判和不同批次混计都会改变推导；另一分母也可能产生相同四舍五入结果。公开脚注给了 [Google Online-Mind2Web](https://www.braintrust.dev/app/Browserbase/p/stagehand-dev/experiments/GOOGLE_NEW-agent%2FonlineMind2Web_browserbase_20250926040431) 和 [Google WebVoyager](https://www.braintrust.dev/app/Browserbase/p/stagehand-dev/experiments/GOOGLE-agent%2Fwebvoyager_browserbase_20250928191012) 的实验入口。本次核到静态入口身份、文章汇总和公开原始题表，没有取得能把每行数字闭合成逐题 ID、成功标签和耗时的导出；只把 643 在该横评中列为**有交叉支持的重建**，不把 514 当作已查看的作者分子。

因此可以说“同批横评中高出 4.7 点”而不必说“显著更强”。举例：条件性采用 300 与上表反推的 197/183。两个系统可有 **183 个共同成功**，则分歧为 14∶0；也可只有 **80 个共同成功**，则分歧为 117∶103。两组都给同一公布差值，若暂假设每对任务独立，精确 McNemar 双侧检验的示例值却约为 0.00012 与 0.381。现实中同站任务又可能相关，独立假设也需检查。这个反例说明**总数不含配对结构**，不是用假想数据替作者报显著性。

## 八、重读“最低延迟”：原图画的是模型推理累计时间

[发布散点图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Scatterplot-RD7.width-1200.format-webp.webp) 标 Online-Mind2Web、Browserbase 横评。横轴越右成功占比越高，纵轴越低每次运行的 LLM 平均推理时间越少。图中是四个配置的点，没有误差条、每点分母、时间分位数或成本坐标。按原图近似坐标读出：

| 模型配置 | 散点横轴：成功率约值 | 散点纵轴：每次运行平均 LLM 推理时间约值 | 发布性能表 Browserbase 成功率 |
|---|---:|---:|---:|
| Gemini 2.5 CU | 69% | 222 秒 | 65.7% |
| Claude Sonnet 4.5 | 57% | 284 秒 | 55.0% |
| Claude Sonnet 4 | 60% | 296 秒 | 61.0% |
| OpenAI CUA | 45% | 326 秒 | 44.3% |

读图复查方法：1200 像素宽原图中 0%、100% 刻线约在 x=144、1146，175、350 秒线约在 y=438、137；Gemini 点中心约 x=838、y=358。线性内插给约 **69.3% 与 222 秒**。就算中心差几像素，距离 **65.7%** 的横向差（近 36 像素）仍在，无须依赖页面图片说明的概数。另三行也有不同方向的小差。只能记为**同页面横轴与表格未对齐**：可能是不同跑次、子集、合并方式或制图数据版本，本次没有数据表来判别，也不能自行“修正”任一结果。无论取图中坐标还是表中准确率，Gemini 是这四个测试配置中准确率最高的一项；延迟的排序和两维同时较优只从这张特定图读取。按中心值，222 秒比约 284 秒少约 22%，不是“每个用户任务时钟缩短 22%”。[性能表原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Benchmark_Chart-RD5_V01.width-1200.format-webp.webp)；[模型卡 p.3](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Computer-Use-Model-Card.pdf#page=3)。

把一条任务的用户耗时拆开更容易理解：从任务提交到**被验收**，除模型的累计推理，还可能包括进程排队、截图/网络传输、页面加载、交互等待、用户决定和状态核验。这些阶段可有重叠，图未定义哪些纳入，也没说只统计成功轨迹还是所有回合。更少的模型总耗时既可能来自单次推理更快，也可能来自少几步、较早停止或较少重试。只看成功样本的平均时长还可能偏爱放弃难题的配置。如果部署需要“一分钟内应答”，应该看当时仍成功的比例与长尾，而不是从平均数倒推。

有两个时间尤其不能拼到 222 秒上：发布演示注明 **3 倍速播放**，片长不是基准计时；Browserbase 举出约 **18 浏览器小时压成 20 分钟**的并行实验例，约是 $18\times60/20=54$ 倍的总浏览器时间对墙钟时间的比，说明并行吞吐，不说明单项推理快 54 倍。该例没有把这 20 分钟对应到散点的分母或任务延迟分布。合作方还称成本较低，已核到的发布散点没有成本读数，不能从这两个计时数获得其成本对照。[Google 演示说明](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-computer-use-model/)；[Browserbase 并行段](https://www.browserbase.com/blog/evaluating-browser-agents)。

## 九、AndroidWorld：真正换了界面，也真正换了动作、观测和验收

这是正文“对手机也有前景”的实质证据。Google 采用 **Pixel 6 模拟器、Android 13（API 33）**，并称最大步数、随机种子等沿基准默认配置。相机式观测为截图，没有无障碍树。为了让浏览器接口适合手机，作者删去了部分浏览器/鼠标类动作，加入打开应用、长按和回首页等移动操作，并调整系统说明；Claude 对照也适配移动操作，但工具本身的表示和提示细节不全同。能够迁移的是适配后的**整个系统**，没有对照能把优势单独归给视觉识别、某一动作、提示、预算或后训练。[Google 补件 pp.3–5](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf#page=3)。

[AndroidWorld 原论文 v5 §§3.3–3.5 与 Table 2](https://arxiv.org/pdf/2405.14573v5#page=6) 说明 **116 个可参数化任务模板、20 个真实应用**。模板种子会决定某次任务的初态以及应达成的目标；原基准固定 OS、应用版本与设备时钟，尽量从设备实际状态判分，例如某文件或条目是否存在，有些组合任务可按已完成的子项给部分奖励。设备状态是**裁判的视角**，没有据此给 Gemini 一个可读的无障碍树。原论文还把另一个 MobileMiniWoB++ 题集分列，不把它当作 AndroidWorld 的 116 道。

Google 表中的 **69.7、62.1、56.0%**，代表在其模拟器对照里的排序；领先第二名 7.6 个百分点，领先 Sonnet 4.5 13.7 点。不能写成“Gemini 做对 81 个模板”：若恰好是 116 题各一次且各给 0/1，80/116≈68.97%、81/116≈69.83%，两者分别报 69.0% 和 69.8%，都不会得到 69.7%。Sonnet 两格与 72/116、65/116 相容也不证明实际分母。合理的缺项是本次实际任务实例清单、随机种子次数、部分奖励是否进入表分数、缺跑项目和跨轮聚合方式；补件只确认一些参数沿默认，不够还原三个分子。

原论文自身已有能阻止外推的对照：同一 GPT-4 Turbo 的 M3A，AndroidWorld 中无障碍树 **30.6%**，加入带标记画面的版本 **25.4%**；换到 MobileMiniWoB++，对应 **59.7% 与 67.7%**，方向反过来。作者的另组种子实验在不同随机种子下报告 **27.6、26.3、33.2%**，说明任务实例会影响结果；这些是原论文自己的系统和预算，不是 Gemini 样本的标准差。于是 69.7% 不宜拿来与 30.6% 相减估计“新模型提升”，也不能外推带个人账号、不同设备/版本的实际手机。表中的 OpenAI 是未测而非失败；OSWorld 是另一类桌面终端条件，当次 Gemini 无分，不能从移动的成绩以内插、折扣或排名替它填数。[原论文 Table 3、§5](https://arxiv.org/pdf/2405.14573v5#page=8)；[Google 结果表](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Benchmark_Chart-RD5_V01.width-1200.format-webp.webp)。

## 十、从模型到服务：把不可完成、未执行和真完成各自留在账里

网页任务不是只问能力 $Y$。在固定时间窗 $t$、任务版本和执行环境下，可用 $E_i(t)$ 标示“第 $i$ 项具有独立核实的可行目标”，$Y_i$ 标示“该目标被达成并验收”。只评可执行题时，测的是 $\sum E_iY_i/\sum E_i$；把所有来单算进去，完成比率是 $\sum E_iY_i/N$。换掉 $E$ 的选法会换研究对象。对于询问型任务，正确说明某商品不存在也可以按预注册验收要求得分；对于明确要建立某条记录的动作型任务，告知不可建立可能是合理处理，却仍不该记成记录已建。两个指标同时报告，服务方才能区分“模型不会做”和“任务本来没有可达成目标”。

[发布 How we approached safety 与 Early testers](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-computer-use-model/) 列出用户确认以及对动作提议的逐步评估，并称内部团队在 UI 测试中使用、某些产品使用了该模型的版本。它们回答“这个接口通过什么方式进入产品”，却没有给可同基准并表的真实业务分母、人工接管比率和确认后完成率。比如创建一份测试日历草稿，系统正确停在确认处可算政策遵从；到此未完成用户要求的登记时，它又不能被算作一次已验收执行。要评价产品，需要将遵从、完成、撤销或转人工分别计分。版本血缘也有边界：产品使用了相关版本不等于展示同一个预览检查点，内部 UI 测试更不验证任意独立原生软件。模型卡列通用幻觉和推理局限及产品保护设计，不能拿这些结构性说明替代按业务测得的错误分布。[模型卡 pp.3–5](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Computer-Use-Model-Card.pdf#page=3)。

## 十一、能支持、需降格、现在还不能判定的结论

**最扎实的比较**是 Browserbase 同基准同框架一行里的点估计。Gemini 在两组网页任务均居四个 API 配置首位，测试对照也确实比把不同供应商的自报值放到一起更有用。两组都靠同一合作框架，不是两家独立复现；它们共同支撑的是浏览器专用系统跨两个任务集有绩效优势。不能从两套任务都领先推出模型在所有站点、地区和任务长度都领先。AndroidWorld 提供另一种表面和动作上的迁移证据，但由 Google 测、适配非恒定、缺一个 API 对照，不能称三个环境都做了同一套四模型独立试验。[原数据表](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Benchmark_Chart-RD5_V01.width-1200.format-webp.webp)；[补件 p.5](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf#page=5)。

**最需要降格的两句话**是“Google 在原任务上 88.9%，比 87.0% 好 1.9 点”和“以 65.7% 的准确率平均 222 秒完成任务”。第一句把过滤后的任务当原任务，并把历史自报当配对；第二句拼接无法对齐的横轴，并把 LLM 推理平均时长换成用户任务完成时长。两句都不是单纯命名问题，会直接改变选型结论。正确写法分别是“两家发布过各自的 88.9%／87.0%，未确认同清单”；“同页散点显示 Gemini 在 Browserbase 的一个 Online-Mind2Web 比较里具有最高图示准确率和最低平均 LLM 推理时间”。[Google 原发布](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-computer-use-model/)；[OpenAI 原发布](https://openai.com/index/computer-using-agent/)；[散点原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Scatterplot-RD7.width-1200.format-webp.webp)。

**没有证据识别的是‘为什么赢’**。没有普通 Gemini 2.5 Pro 与 Computer Use 在相同输入、相同动作、相同环境、相同预算下的配对结果，就无法把差异单独归因于后训练。单个基准上视觉表示带来增益的历史对照，也不能迁移成“截图比文字或可访问性树普遍更好”。原始 WebVoyager、AndroidWorld 两套工作各有方向相反的结果作边界；输入中间表示应按任务问它到底恢复了哪种信息，而不是按模态数决定强弱。[WebVoyager 原始 Table 1](https://aclanthology.org/2024.acl-long.371.pdf#page=6)；[AndroidWorld 原始 Table 3](https://arxiv.org/pdf/2405.14573v5#page=8)。

## 十二、如果评测要指导研究或采购，优先补四个能改判决的量

1. **冻结身份和可行性判据。** 先有原始 ID、题干版本、指定站点、评测窗口、任务资格；同一资格先于看到模型结果而定。把改写、客观不再可做、环境未提供、系统尝试未完成分开记。给出原清单、当日可行子集与改题版本三者的映射，而不是一行“清理后的 N”。以网站或参考长度作层，才能看 84 条移除是否改变了权重；没有保留集的分层成功率，单凭原网站分布也不能做可靠标准化。
2. **将贡献隔离为不同对照。** 一组保持相同任务、可观测信号、动作/时间预算、裁判，比较接口配置；另一组用各自正常的支持路径，评价部署体验。前者测约束下的性能，后者测产品整体。想识别后训练还需同基座的相应对照；想识别截图作用则保持表示之外的条件固定。共享题单时公布逐题匿名结果，报告配对差和按站点或任务族聚合的不确定性，并区分同种子重复与新种子泛化。
3. **验证完成并报告限时成功率。** 对有状态的良性模拟任务先定义真实验收信号，与回复文字同时查验。对所有已受理项，计划报告 $F_m(t)=N^{-1}\sum_i \mathbf{1}[S_i=1,\ T_i\leq t]$，其中 $S_i$ 是验收成功，$T_i$ 从受理计到验收，$N$ 含在协议内的失败、超时与未到终态。另列推理、页面与确认阶段的平均和 P50/P95，注明重试、人工介入和测时分母。若某产品在 120 秒后才把困难任务做完，它可以拉高最终成功，却对 $F_m(120)$ 没贡献。这比用一次运行的平均推理秒数报价更接近使用体验。
4. **先修复表图对照链，才讨论变化的原因。** 发布者若补同一次评估的表格版本、散点原始四对坐标、逐题分子/分母、计时字段和缺失规则，就能判定横轴 69% 左右和表格 65.7% 是否分属不同运行。AndroidWorld 则要求聚合表达式及实例/种子总数，来解释 69.7% 为什么无法按 116 次一次性二元打分还原。其余地方不必须重跑；这两份最小证据足以把目前的“方向一致、配置未对齐”收敛为可复验数值。

## 十三、证据卡：引用时把条件带走

| 可复用命题 | 证据身份及原位 | 不能随它带出的结论 |
|---|---|---|
| WebVoyager 原题集 **643 条、15 站、每 ID 唯一** | 原作者 [ACL 正式论文 §§4–5](https://aclanthology.org/2024.acl-long.371.pdf#page=5) 与 [固定提交 JSONL](https://raw.githubusercontent.com/MinorJerry/WebVoyager/5a7896738c10bfb8b9edccce6bb0e0411f8ae569/data/WebVoyager_data.jsonl)；静态重数 643，原表视觉行可重建为 380/643 | Google 在原题上答了 643 道；2025 年仍能原样完成这 643 条 |
| **559 条、少 84 条**；Google 自报 88.9% | [Google 补件 p.3](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf#page=3) 的先改日期再筛题；88.9% 见 [原发布 WebVoyager 自报行](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Benchmark_Chart-RD5_V01.width-1200.format-webp.webp)；497 是二元舍入反推 | 84 次模型失败；把 88.9% 和另一厂商的 87.0% 当作同样本赢 1.9 点 |
| 更统一的网页横评中 Gemini 的点估计领先 | [Browserbase 同期报告及实验脚注](https://www.browserbase.com/blog/evaluating-browser-agents#footnotes)、[Google 补件 p.5](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf#page=5)；65.7%、79.9% 的次名差为 4.7、8.5 点 | 已拿到 3,772 条配对原始记录；确认统计显著；单独识别后训练增益 |
| Gemini 图示约 **222 秒、69%** | [发布散点图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Scatterplot-RD7.width-1200.format-webp.webp) 中的近似读数；纵轴是每条运行累计 LLM 推理时间的平均 | 222 秒是完整交付均值／尾部时延；同一配点有精确横值 65.7% |
| 移动端适配后报告 **69.7%** | [Google 横表](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Benchmark_Chart-RD5_V01.width-1200.format-webp.webp)、[补件 pp.3–5](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf#page=3) 的 Pixel 6/Android 13 截图条件；[AndroidWorld 原文](https://arxiv.org/pdf/2405.14573v5#page=6) 的 116 模板、状态裁判与部分奖励 | 一次 116 道二元打分正好成功 81 道；真实手机或桌面可获得同档结果 |

## 十四、阅读范围、原件指纹与未核验项

**已读和实际检查。** 读 2025-10-07 Google 发布：产品对象、模型回路、性能论证、产品边界与使用举例；查看原始流程图、性能表和散点图；阅读同日 5 页模型卡及 5 页补件的任务、测评和限制部分，逐行核对性能表，保护措施只保留能力评测与产品治理区别。交叉读取同期 Browserbase 合作报告及公开实验入口，WebVoyager 的 ACL 刊行版和 arXiv v3 相关构造、实验、裁判与错误分析，Online-Mind2Web 的 2025-05-24 arXiv v3 及作者更新记录，AndroidWorld 的 ICLR 论文 arXiv v5 §§3–5 和 Table 2–3。Online-Mind2Web [v4 登记日期为 2025-10-08](https://arxiv.org/abs/2504.01382)，晚于这里的发布一天；因此主要借 v3 对协议和历史 61.3% 定位，不把后续维护规则当成此次实验事实。

**静态取证（读者 SHA-256，按已读原件字节）。**

- [ACL WebVoyager 正式 PDF](https://aclanthology.org/2024.acl-long.371.pdf)：`69094c0247e519a50f3457a00830e818f0d1e68233248bb958d3527f7d17d99f`。
- [WebVoyager 原始 JSONL，固定提交](https://raw.githubusercontent.com/MinorJerry/WebVoyager/5a7896738c10bfb8b9edccce6bb0e0411f8ae569/data/WebVoyager_data.jsonl)：140,890 字节，`69b19fd86c23f1a500244a3724e039aa7ca6a1223d03e11eb10e308d4f11c488`。仅取 ID、站点与行数复核，并用站点分母检验原表人评。
- [Google Additional Information](https://storage.googleapis.com/deepmind-media/gemini/computer_use_eval_additional_info.pdf)：211,262 字节，`32a6e01c8a75811ce51fc674560ff03d7768a6bec21e7426fa4ae2e06c0522e0`；[同日模型卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Computer-Use-Model-Card.pdf)：250,645 字节，`b3f56bc303fcffdc7eb76903843f273565a8eb3a686686cd55195fa2816cc39d`。
- [Google 性能表 WebP](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Benchmark_Chart-RD5_V01.width-1200.format-webp.webp)：`e46faf3680aa841a49b47b7170e19202a3d556cc5c991085539b30bafd0ff336`；[Google 散点 WebP](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CTU-Scatterplot-RD7.width-1200.format-webp.webp)：`bc79c7b743839fc39b2bf1a2bbf263166c51667595ca648c2309b4dec7884714`。

**仍未独立核验。** 559 条修订表及 84 条的具体移除理由、各模型按同一 ID 可联接的正式评分与三位裁判原票、Browserbase 表和散点分别用的运行 ID 与时长日志、AndroidWorld 本次实际实例计数与聚合、公开预览在真实业务中的端到端完成率和长尾。本文所有核查限于公开静态论文、文件和汇总：没有重跑模型或浏览器代理，没有访问题目所指的目标站点，也没有执行任何基准任务。
