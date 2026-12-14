# Gemini 2.5: Our newest Gemini model with thinking / 发布 Gemini 2.5：会“思考”的最新 Gemini 模型

- **稳定 ID**：MK-20261123-LR-463
- **阅读对象**：2025-03-25 Google DeepMind 的 [Gemini 2.5 Pro Experimental 首发](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)，署名 Koray Kavukcuoglu；原性能图所用 AI Studio API 型号是 `gemini-2.5-pro-exp-03-25`。不混入后来的 I/O Preview。
- **材料范围**：逐读 Google 原文、修订后总表及小图，核对 Arena 发布时原图与维护者历史汇总，交叉验证数学、事实问答、通用编程和视觉聚合；讨论公开方法与未披露条件。不下载题目或代码执行轨迹、不运行模型，不展开安全或双用评测任务。
- **一句话**：这次实验版在**同一张首发图里**同时展示了强推理和明显的口径依赖。其可信结论是一些发布运行的工作点；“首发时最强”不是一个能够跨任务、跨版本、跨框架使用的单值。

## 1｜比正文里的三个数字更重要的是，图脚告诉你它们不属于同一协议

Google 正文显眼地写出 **HLE 无工具 18.8%**、**SWE-bench Verified 63.8%** 和 **1M token 上下文**。只把三项抄出来，会错过图上真正能检验的事：

- **数学和科学的单次协议强，领先幅度各不相同。** GPQA Diamond **84.0%** 对公开比较中另一最高单次 **80.2%**，高 **3.8 个百分点**；AIME 2025 **86.7%** 对 o3-mini high **86.5%**，只高 **0.2 个百分点**。如果切换到有并行/投票的另一个协议，图上就有高于这两个 Gemini 值的点。这不是与单次领先矛盾，而是问题变了。
- **不同编码评测中方向会变。** Aider Polyglot 报整文件/差分两值 **74.0/68.6%**；LiveCodeBench v5 **70.4%** 低于图上 o3-mini high **74.1%**；SWE Verified 的 **63.8%** 是多条候选轨迹、模型重评后产出的系统分，不是等成本裸模型答一次。Anthropic 原图同一型号的普通/定制框架为 **62.3/70.3%**，也显示框架条件对解释高低有多关键。
- **“窗口够大”与“窗口里能做什么”是两件事。** 3 月 26 日加到同一页的 MRCR 报 **94.5%（128K 累积汇总）**、**83.1%（1M 点值）**，这不能被减成“扩大到 1M 使精度恰好掉 11.4 点”，更不能包办真实长文件推理。
- **Arena 的首发表原图有精确依据。** 维护方图写 **1443、2,540 票**，比图中 Grok-3 的 1404 高 **39 点**，不是“赢了 39%”。维护方后来开放的同日 Text/overall 历史切片能核回若干对照行，却没有这条 Gemini 行；该缺口不是反证，须保留两份证据身份。

来源：[Google 完整原图及图脚](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif)、[三组推理小图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/final_2.5_blog_1.width-1200.format-webp.webp)、[首发正文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)；[Anthropic 原始 SWE 对照图](https://assets.claude.com/08bba4487fb5ac1ba52540ee656d7e4da10ca1be.png?fit=max&fm=webp&q=70&w=2560)；[Arena 发布原帖](https://x.com/arena/status/1904581128746656099)、[当日原图](https://pbs.twimg.com/media/Gm5tt6EagAAcDOU?format=jpg&name=large)及[历史数据说明](https://arena.ai/blog/arena-leaderboard-dataset)。

### 1.1 版本表：相同日期后缀不等于相同二进制快照

| 时间和来源 | 名称 / 范围 | 正确归档方式 |
| --- | --- | --- |
| 2025-03-25，首发正文、原图和 Gemini API 日志 | `gemini-2.5-pro-exp-03-25`，公开实验版，思考默认开启；当时 AI Studio 和 Gemini Advanced 面向的入口不同，Vertex AI 仍写将推出 | 本文主对象；图中 Gemini 分数系 AI Studio API 默认采样，不是 Gemini App 各种产品工作流都得同分 |
| 2025-03-26，原页公开说明的修订 | 给首发对象的对照表增加 MRCR；网页结构化修改元数据另标 3 月 28 日 | 保存两种日期：前者为可见修订说明，后者为网页记录的另一维护时间，不能倒推每项仍在 25 日的原图 |
| 2025-04-04，公开预览与计费更新 | `gemini-2.5-pro-preview-03-25` 是启用计费的公开预览，与仍可用的免费实验端点并列 | 不能以同一日期后缀证明部署逐字节相同；只注明报道的 API 对象和使用日期 |
| 2025-05-06，发布 I/O 编程更新 | `gemini-2.5-pro-preview-05-06`；Gemini API 公告说明旧 `preview-03-25` 会指到此更新 | I/O 是另一条版本记录，不把它的 Aider/网页榜分数回写早期实验版 |
| 2025-06-05/17/26，后续预览与稳定版 | 06-05 新预览加入更多思考预算控制，06-17 稳定 `gemini-2.5-pro`；Gemini API 06-26 明记实验端点关闭、早先预览跳转至稳定版 | 历史名称并非切换后能复测的固定权重；Vertex 有自己的迁移日期（发布说明称 06-19 生效） |
| 2025-07-07，家族技术报告 v1 | `arXiv:2507.06261v1`，报告更后的 2.5 系列评测，论文亦有后续修订 | 可解读家族机制与新评测口径，不是 3 月首发的附录或内部训练日志 |

原文：[3 月发布](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)；[Gemini API 历史日志](https://ai.google.dev/gemini-api/docs/changelog#03-25-2025)；[4 月 Preview 声明](https://blog.google/products-and-platforms/products/gemini/gemini-preview-model-billing-update/)；[5 月 API 日志](https://ai.google.dev/gemini-api/docs/changelog#05-06-2025)、[I/O 回顾](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-updates-io-2025/)；[6 月预览](https://blog.google/products-and-platforms/products/gemini/gemini-2-5-pro-latest-preview/)、[Gemini API 演进](https://ai.google.dev/gemini-api/docs/changelog#06-26-2025)、[Vertex 独立日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)；[技术报告版本史](https://arxiv.org/abs/2507.06261)。以上只是历史记录，不把当时渠道或模型 ID 写成当前可调用的服务。

### 1.2 “Thinking”在这篇公告中能检测到什么？

作者说这是由增强后的基座与更好的后训练共同取得的能力，并把 “thinking” 用来描述模型在作答前进行推理的行为；这不是谷歌首次公开思考模型，正文回顾了 **Gemini 2.0 Flash Thinking**。3 月 API 的可检测属性是**该实验版本默认一直启用思考**，不是用户已获得后来可调的预算、也不是单靠输出中的解释就能观察内部推理是否忠实。正文和图没有基座/后训练的消融研究，不足以从得分差归因给强化学习、提示中的链式推理、物料差异或更多推理算量之一。7 月报告可以说明该家族更后来描述的训练和思考方式，不能填补这个 03-25 对象的未披露参数。[首发 Introducing 部分](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)；[3 月 API 记录](https://ai.google.dev/gemini-api/docs/changelog#03-25-2025)；[家族报告 §2.5](https://arxiv.org/html/2507.06261v1#S2.SS5)。

## 2｜完整读原图：用脚注给同一张表拆成若干可比单元

下表保留原图的百分数和明确的缺项，不用后来榜单补空，也不对无模态支持给零分。括号内另列多次策略的显示值；不是右边同一模型在相同成本下的性能。列名上 Claude 和 Grok 带了思考限定，但细行以图脚为准。

| 评估与设置 | 2.5 Pro Exp | o3-mini high | GPT-4.5 | Claude 3.7 Sonnet | Grok 3 Beta | DeepSeek R1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| HLE 无工具 | 18.8 | 14.0（仅文本） | 6.4 | 8.9 | — | 8.6（仅文本） |
| GPQA Diamond 单次（多次） | 84.0 | 79.7 | 71.4 | 78.2（84.8） | 80.2（84.6） | 71.5 |
| AIME 2025 单次（多次） | 86.7 | 86.5 | — | 49.5 | 77.3（93.3） | 70.0 |
| AIME 2024 单次（多次） | 92.0 | 87.3 | 36.7 | 61.3（80.0） | 83.9（93.3） | 79.8 |
| LiveCodeBench v5 单次（多次） | 70.4 | 74.1 | — | — | 70.6（79.4） | 64.3 |
| Aider Polyglot | 74.0 / 68.6（整文件/差分） | 60.4（差分） | 44.9（差分） | 64.9（差分） | — | 56.9（差分） |
| SWE-bench Verified | 63.8 | 49.3 | 38.0 | 70.3 | — | 49.2 |
| SimpleQA | 52.9 | 13.8 | 62.5 | — | 43.6 | 30.1 |
| MMMU 单次（多次） | 81.7 | 无多模态支持 | 74.4 | 75.0 | 76.0（78.0） | 无多模态支持 |
| Vibe-Eval | 69.4 | 无多模态支持 | — | — | — | 无多模态支持 |
| MRCR 128K 累积 / 1M 点值 | 94.5 / 83.1 | 61.4 / — | 64.0 / — | — | — | — |
| Global MMLU (Lite) | 89.8 | — | — | — | — | — |

[Google 原始 GIF 表与 Methodology](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif)；[单次/多次显示的原小图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/final_2.5_blog_1.width-1200.format-webp.webp)。四条原图说明改变了怎么读这些数字：

1. **Gemini 列的默认设置**：AI Studio 的确切 ID 和默认采样，通常是 pass@1，没有投票或并行挑选；在较小基准上多轮独立试验取平均以减方差。因此 pass@1 不表示发布团队总共只对每题调用一次；它说的是每个被评分的单次回答没有经过同一题的多样本挑选。SWE 的定制设置是明确的例外，详见 §4。
2. **其他列不是谷歌在同一镜像内重跑**。作者混用发布方自报和公开榜单（HLE、AIME 2025、LiveCodeBench、Aider）。Grok 图内多次结果是 **64 样本多数投票**；Claude 的较高结果是有额外并行测试时计算的内部评分，不能假设也是同一个投票方法或相同预算。
3. **同一列的推理设定没有统一常数**。全表脚注列出 Claude 在 GPQA/AIME 2024/MMMU 为扩展思考 64K、Aider 为 32K、HLE 为 16K，其余按可得结果；Grok SimpleQA 是图脚明确说的非扩展例外。AIME 2025 的小图却把 Claude **49.5** 下方标成 64K extended，而全表脚注没有把 AIME 2025 放在 64K 的明列项。这是同页标签不齐。在未核到该行原始运行配置前，不能替作者选定解释或把 49.5 当确证的等预算对照。
4. **星号随行而不是随模型**。HLE 的 o3-mini 和 DeepSeek 值注明仅文本；无工具限定也属于这行，不应传播成“所有评估完全无工具”。图中空白不是做错，图脚在本次语境下的“无多模态”也不是这些厂商以后所有模型的属性。

## 3｜推理与事实性：分数小数位比样本粒度更细时，别造出做对的题数

### 3.1 GPQA 与 AIME：单次领先依条件成立

GPQA 原论文有 448 道专家撰写的多选题，其中 **Diamond 198 道**是门槛更严的子集。这里谈的是测试上判定正确的比例，不是对实验或实际科研的端到端证明。用 198 道一题一次、全等权的二元网格核对，最接近 **84.0%** 的两个值是 `166/198=83.838…%` 与 `167/198=84.343…%`，一位小数为 **83.8% 与 84.3%**。所以 **84.0% 不是这套简单网格上的整数通过数**。Google 图脚已告知小基准可以重复试验取几轮平均，且未给每个项目真正纳入和重复的矩阵；现象与平均方式相容，但反推不出做了多少轮、哪道题成功。GPQA 列的单次 84.0 比下一位 Grok 的 80.2 高 3.8 点；多次策略中，Claude **84.8**、Grok **84.6** 的点都高于 84.0，但没有自己的等成本 Gemini 多次对照。[GPQA 原论文 Diamond 小节](https://arxiv.org/pdf/2311.12022#page=7)；[Google 原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif)。

AIME 2025 在 MAA 的确是两份各 15 题的竞赛（AIME I 与 II）；Google 后来的技术报告也说明其 AIME 2025 评测为 **30 题**。若假设首发对比每题都只交一份二元评分，Gemini **86.7%** 恰好可由 **26/30** 舍入；o3-mini 的 **86.5%** 不在此网格，AIME 2024 Gemini **92.0%** 同样不在单轮 30 题网格。一个数能除回整数不是版本证据，也不应只给其中一个模型填「做对 26 题」而给其他模型填虚构精确次数。AIME 2025 的 **+0.2 点** 小于 30 题的一题权重（3.33 点），原图没有题级配对、一个统一部署或方差信息。最稳妥的是说两份公开单次统计**很接近**，另一个栈把 Grok 的 77.3 经多次协议报到 93.3，不能用来宣称同预算或同协议的名次。[MAA 2025 指定两套竞赛的原始记录](https://maa.org/news/aime-thresholds-are-available/)；[MAA 题量说明](https://maa.org/maa-invitational-competitions/)；[7 月报告的评测定义 Table 11](https://arxiv.org/html/2507.06261v1#S8.SS1)；[首发两幅图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/final_2.5_blog_1.width-1200.format-webp.webp)。

一个容易忽略的统计区分是：假定一个测试有 `N` 题，重复 `R` 次按相同规则逐份评分，然后平均每轮分数，得到的是对一次典型回答的估计。每题生成 `R` 个回答后再投票、挑一个候选，才是另一种多次策略。两种做法都可能令表格出现小数，但只有后者消耗额外计算来**帮助该条最终交付**。在没有配对数据时，也不能用“大约 N×R 个判定”就假定有 N×R 道独立题来做显著性检验。

### 3.2 HLE 与 SimpleQA：18.8 不能压过所有事实性指标

HLE 当年是有答案可核的广领域困难考试，既有文本问题也有配图问题。2025 年 2 月 arXiv **v5** 写公开 **2,700** 道；4 月 **v6** 的摘要改为 **2,500**。这两个是各时点论文陈述，不是 Google 3 月这个运行实际选用分母的确认。3 月图没给具体提交版本、模态拆分后的题量或裁判协议完整参数。把 18.8% 乘今天的 2,500 得 470 只是乘法，**不是核实了该运行做对 470 道**。图中还混入标星的文本子集成绩，所以“18.8−14.0=+4.8 点”只是图片两格显示值相减，不能解成匹配同一输入的模型优势。它的“无工具”有价值：这不是检索助手成功率；它更不能代表解答或真实验证开放研究问题的能力。[3 月网页 HLE 说明](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)；[HLE 论文 v5](https://arxiv.org/html/2501.14249v5)；[HLE 论文 v6](https://arxiv.org/html/2501.14249v6)。

SimpleQA 则是短事实问答。发布图 Gemini **52.9**、GPT-4.5 **62.5**，相差 **−9.6 点**。这足以反驳“发布图的各项正确率都第一”。但 100−52.9 的 47.1 点**并不是幻觉率**：原始任务把回答评为正确、错误或不尝试，两个非正确类别若没披露就不能互换。一个模型可能因为谨慎而不作答，一款模型也可能回答得多但错误更多。要比较可靠性需看准确率与拒答/覆盖的联合分布、再看裁判有没有惩罚等价表述，而不是拿一个百分比反推出模型倾向。[SimpleQA 作者定义](https://openai.com/index/introducing-simpleqa/)；[Google 图](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif)。

## 4｜编程三项，分别在测生成、编辑和工作流

### 4.1 LiveCodeBench 和 Aider：同叫“代码”，成功条件不是一种

LiveCodeBench v5 是即时生成可执行解答的测试。Google 图脚给 [官方排行榜](https://livecodebench.github.io/leaderboard.html)上的时间过滤 **2024-10-01 至 2025-02-01**；不能把 70.4 放到当前榜里的所有时间切片。该点比同图 o3-mini high 低 **3.7 点**，比 Grok 单次低 **0.2 点**；Grok 多次为 **79.4**，不能混成统一的“编程名次”。测试通过评价不等于从大仓库找出该改什么，时间划窗也不证明任何模型的评估题都绝对没见过。7 月报告取了一个不同日期窗（下面会回到这个区别）。

Aider Polyglot 反过来是已有代码的编辑任务，输出格式会决定补丁能否被解析及应用。对这款 Gemini，原图同列 **整文件 74.0、差分 68.6**，相差 **5.4 点**。要与同图 Claude 3.7 Sonnet 差分的 **64.9** 比较，至少要选 Gemini 差分显示值 **68.6**，于是差 **3.7 点**，不是用整文件的 **74.0** 算 **9.1 点**。这只能去掉一个可见混杂；工具具体如何处理候选、交互轮数和请求形式未必相同。同样，若直接以 225 道的一轮整数通过数做网格，两格 **74.0、68.6 都不匹配**。它们可以来自平均或不同协议，没有 Google 此表的精确 Aider 分母。[Google 表中格式标注](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif)。

[Aider 作者后来公布的记录](https://aider.chat/docs/leaderboards/)独立给出一个口径明确的对照：**2025-04-12** 的 `gemini-2.5-pro-preview-03-25`，`diff-fenced`，225 道普通编辑题；第一轮 **92/225=40.89%**，最多两轮的累计成功 **164/225=72.89%**，净多 **72 道**，原表还把输出格式合格率单列为 **92.4%**。这是 **April 的 Preview ID**，不是 3 月 Exp ID。72.9 是两轮之后的评测状态，不是 72.9% 的首答就正确，更不该拿它替换 3 月原图的 68.6 或当作“72.9 单次”。这里仅核作者公布的汇总，没有读取任务文本、运行记录或代码输出。

### 4.2 SWE-bench Verified：取哪一个 Claude 基线，Gemini 的表面符号都会变

[SWE-bench Verified 的原发布](https://openai.com/index/introducing-swe-bench-verified/)从软件仓库任务经人工筛选出 **500 条**更可核验的项；通过的对象是代码修改能满足测试，不是输出解释听起来合理。模型作为部件，要通过代理框架提供的环境与反馈完成修改；框架选择的候选、执行预算和超时等都能改变最后得分。图脚明确说不同机构的 SWE 结果取各家自报，框架与基础设施可能不同；Google 的做法包含**产生多个候选轨迹，再由模型判断重评，提交选出的结果**。所以 63.8 可以是一题只计一个最终成败的流程得分，却不是逐题只生成一次的 pass@1。没有披露候选数、匹配的纯单次设定或当时耗时报表，不能反算单次模型成功概率。

将表上的几个静态点放在一起，问题更清楚：

| 有出处的显示值 | 分数 | 与 Google 63.8 的表面差 |
| --- | ---: | ---: |
| Google Gemini Exp（定制框架、多轨迹与重评） | 63.8% | — |
| Anthropic Claude 3.7 Sonnet（原图普通柱） | 62.3% | Gemini +1.5 点 |
| Anthropic 同名 Claude（原图定制框架） | 70.3% | Gemini −6.5 点 |

Anthropic 原测试图内**同名模型**的两条件差 8.0 点，大于这里两种跨厂差的绝对值；这是比较口径敏感的实证，不等价于能将 Claude 的 70.3−62.3 全部剥离成“一个固定框架加了 8 分”。与不同公开条件比较，排名符号可以翻转。也不能从 Google 报的 63.8 确定恰有 **319/500** 道被解出：它在完整 500 的一轮网格相容，不保证全都采用；另一个官方公告 [GPT-4.1](https://openai.com/index/gpt-4-1/)的 SWE 注明其基础设施未运行 23/500 就是现实反例。那 477 的样本不是 Google 这次的实际分母。要隔离模型差，应尽量同一题集、同场环境、同代理与最终采样/重评预算，记录无法运行、未成功与做对，另外报告每条通过交付的平均成本。当前公开值不是这个对照。[Google 原图脚注](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif)；[Anthropic 发布](https://www.anthropic.com/news/claude-3-7-sonnet)及[原始柱图](https://assets.claude.com/08bba4487fb5ac1ba52540ee656d7e4da10ca1be.png?fit=max&fm=webp&q=70&w=2560)。

“单行提示生成可执行小游戏”是不同形式的证据。它说明存在可展示的输出，不告诉我们尝试了几次、是否经单独挑选、一组随机需求是否都有同样交付成功率，更不是应用代码维护性、任务完成时间或覆盖全开发生命周期的数学结论。[首发 Advanced coding 演示](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)。

## 5｜Arena：能复得首发约 40 分领先，也能验证后来历史导出有缺口

### 5.1 用发布者原图，不用后来排行榜回忆发布日

Arena（当时 LMArena）在 [2025-03-25 原帖](https://x.com/arena/status/1904581128746656099)宣布此前匿名评测的 `nebula` 是 Gemini 2.5 Pro；[公开帖嵌入](https://publish.twitter.com/oembed?url=https%3A%2F%2Ftwitter.com%2Flmarena_ai%2Fstatus%2F1904581128746656099&omit_script=true)记的是约 +40 点。[同帖原图](https://pbs.twimg.com/media/Gm5tt6EagAAcDOU?format=jpg&name=large)首行标的是 **Gemini-2.5-Pro-Exp-03-25，1443，95% 区间 +8/−13，2,540 票**。同图较近的对照是 Grok-3-Preview-02-24 **1404、10,398 票**，GPT-4.5-Preview **1398、10,615 票**。读数即可得到：

| 同一发布原图对照 | 两评分点 | 读者复算 |
| --- | --- | ---: |
| 相对 Grok-3-Preview-02-24 | 1443 对 1404 | **+39** Arena 点 |
| 相对 GPT-4.5-Preview | 1443 对 1398 | **+45** Arena 点 |
| 相对图中 Gemini 2.0 Pro Exp 02-05 | 1443 对 1380 | **+63** Arena 点 |

因此“约 40”有明确参照，接近相对当时更近的一款，不是相对原 Gemini 2.0 的增幅，也不是 +40% 胜率。首行的图示 95% 范围由显示边界可读成约 **[1430, 1451]**，仍是该评分系统的估计；图上给的是各模型进入计分的汇总票数，不是 2,540 场 Gemini 对 Grok 的成对投票。实际对局如何匹配、任务混合、时间窗口、用户评价偏好与样式都会影响评分。Arena 的公开方法/版本史还说明自 2024 年起使用 **Bradley–Terry** 体系；“Elo 点”在发布中常作俗称，不能把它直接乘除成解题百分比。人类偏好维度第一的上下文也不能替代上节 SimpleQA 可靠性结果。[Arena 维护方数据说明](https://arena.ai/blog/arena-leaderboard-dataset)、[方法变更记录](https://arena.ai/company/leaderboard-changelog)。

### 5.2 同日导出为什么没法充当这张图的完整再现？

维护方后来发布 [Arena 历史评分数据](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset/tree/8e9e86d276a5d1c4cce4e28798bf0d486053e2af)。本稿在其公开数据服务器只按 `config=text / split=full / category=overall / leaderboard_publish_date=2025-03-25` 过滤模型级汇总，查了 **100+79=179/179 行**、179 个不同名字。没有 `gemini-2.5-pro-exp-03-25`，按 `gemini.*2[.-]5.*pro` 及 `nebula` 查同样未找到；3 月 26 与 30 日相同切片也分别核了全部 **180、181** 行，仍没有这个标签。不是只截头 100 行造成的漏查。与此同时，能独立核验原图的几条评分锚：

| 条目 | 发布原图：评分 / 票 | 3 月 25 日历史汇总：评分 / 票 |
| --- | --- | --- |
| Grok-3-Preview-02-24 | 1404 / 10,398 | 1403.61146 / 10,398 |
| GPT-4.5-Preview | 1398 / 10,615 | 1398.19304 / 10,615 |
| DeepSeek-R1 | 1360 / 12,772 | 1359.55062 / 12,772 |
| Gemini 2.0 Flash 001 | 1355 / 18,327 | 1354.65645 / 18,327 |

四条共通记录的票数一致，评分至原图精度皆吻合。这使 original figure 与后来导出跨见证的相符位置清楚，也正好暴露了**缺行并非分数低了**。历史导出的发布时间字段只有日期，导出范围、预览评测的纳入、展示时间是否与原图完全同口径，官方数据步骤没有给本文足以解释缺口的记录。不能用该切片站内第一 Grok 倒推出“谷歌首发没登顶”，也不能把原图 1443 补入下载表伪装为导出的数据。报告用两条证据各自能验证的内容，没有下载任何投票事件或聊天。核查时上游仓库指纹见 [该编号入口](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset/tree/8e9e86d276a5d1c4cce4e28798bf0d486053e2af)，服务返回的原两页摘要指纹在文末；主分支编号不是服务响应的可独立验证版本指纹。

## 6｜长上下文：128K 累积与 1M 点值，不是同一曲线的两个等义点

### 6.1 先看 3 月为何需要修订，再问它问了什么

首发宣称当时可装入 **1M token**，把 2M 写成 **coming soon**，没有宣称首发已经实装 2M。原媒体还说支持文本、音频、图像、视频；这是输入能力和窗口边界，遇到多模态数量不同的组合时不保证所有模态同样有效。3 月 26 日新增的 MRCR 是有设计条件的长文本项目：原图写 **128K average**，图脚明确**累积**，作可比的汇总；1M 写 **pointwise**，是到 full length 那个设置的单点运行。它不是把每个 128K 测例扩到 1M 再逐题测对照的证据。[首发正文与 3 月修订说明](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)；[图脚 MRCR 口径](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif)。

在原图 **同一 128K 汇总行**内，Gemini 94.5、o3-mini 61.4、GPT-4.5 64.0，算术差 **+33.1、+30.5 个百分点**，精确到所给每格一位小数。没有两款对照的 1M 值，所以 1M 的 **83.1** 只能说明本模型在该条件的报告表现；它既不是更多模型的胜率，也不能解释为精确下降 11.4 点。原图没给累计覆盖的各档权、题量、信息放置位置分布和与真实用户文档的相似度，不能自己把差值解释成“窗口长 7.8 倍导致固定衰减”。

MRCR 可理解为**在上下文中找到正确的相似对象**，而不是只定位一个相异关键字：[OpenAI 后来公开的同类评估](https://openai.com/index/gpt-4-1/)介绍在多轮文本中放入多个很相似的请求，最终区分应返回的是哪个回答；[其公开评测说明](https://huggingface.co/datasets/openai/mrcr)采用部分序列匹配式打分。这里引用是帮助理解任务家族，不是证明 Google 3 月每一细节必照此实现。Google 首发表只写 “MRCR”，没有对外注明针数、读回判据、按词相似还是整答判对，不能从另一家的晚发布卡反填具体配置。它仍有实用信息：测试的难点包含相似信息之间的**关联与消歧**，比单个唯一的“针”多一步。不足在于答对给定线索的引用不等于能验证一百万 token 以内多个来源是否矛盾、如何更新看法，或对整个仓库做可靠决策。

### 6.2 与里程碑报告对读，同名字不代表同一长上下文测试

[2025-07-07 arXiv v1 Table 4](https://arxiv.org/html/2507.06261v1#S3.SS3)改报清楚标为 **MRCR-V2，8-needle** 的 **≤128K 58.0%、1M 16.4%**，文后定义说明 v2 比 v1 有额外的干扰维度，更难。3 月两数 **94.5/83.1** 与 7 月的 **58.0/16.4** 有不同任务构造、评估版本和模型状态；不能逐格相减宣称 2.5 Pro 的长上下文“退步 36.5 或 66.7 点”。同理，家族论文的 HLE **21.6**、GPQA **86.4**、AIME 2025 **88.0** 是后期工作点；论文的 SWE Verified **59.6（单次）、67.2（多次）** 反倒帮助区分程序，而非证明早期的 63.8 是两者中的某个值。

另一例是 LiveCodeBench：7 月报告 **74.2%** 所用线上时间裁切是 **2025-01-01 至 2025-05-01**，不是 3 月的 **2024-10-01 至 2025-02-01**。两次改动包含任务池及时间窗口，也更换了多款比较模型（例如 7 月表里改用 o3/o4-mini、Claude 4 各档）。如果要主张版本间改进，应拿旧、新快照在同一固定任务集、同窗口长度构造、同计分协议的配对记录；目前报告不同工作点的展示值。家族报告对 Aider 又明示平均三次 trial，那也是**后续方法**，不能用来解决三月 Aider 分母疑问。[家族报告 §3.1、Table 4 及 §8.1](https://arxiv.org/html/2507.06261v1)。

## 7｜多模态、语言与事实评测：能接收某种输入，不代表这种能力已有公平对照

| 首发有报分的项目 | 这个分数关联的对象 | 还没有报告的东西 |
| --- | --- | --- |
| **MMMU 81.7%** | 图文输入下的理解和大学层级题目，作者原数据跨 6 大学科、30 个科目；Google 图用单次成绩与若干可接收图像的模型比较 | 本次具体 split、题级模态与配对；“无多模态支持”条目没有分数，不能当零或拿来算平均优势 |
| **Vibe-Eval 69.4%** | Reka 原基准 269 条开放视觉提示，其中 100 条 hard；原法给回答质量等级，允许部分分。Google 图脚写 **以 Gemini 作裁判**，而 Reka 原评测用 Reka Core | Google 裁判具体版本、是否人类复评、hard/normal 分组分数；本行没有竞品，69.4 不能直接转换成做对题数 |
| **Global MMLU (Lite) 89.8%** | 同源跨语言选择题评估，首发表只列 Gemini；早期作者 datacard 写 15 语种，两类各配 200 样本/语种 | 本次语言清单、实际版本和分组差；作者后来扩充了 Lite 语言，不能拿新版本数反推出首发题量 |

[MMMU 原论文](https://arxiv.org/abs/2311.16502)；[Reka Vibe-Eval 方法](https://arxiv.org/html/2405.02287v1)；[Global MMLU Lite 早期固定版本](https://huggingface.co/datasets/CohereLabs/Global-MMLU-Lite/blob/c455d55f7276089dbbfd9519a043459c8b762755/README.md)、[持续更新的作者版本](https://huggingface.co/datasets/CohereLabs/Global-MMLU-Lite)；[Google 首发图](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif)。视觉结果也不能给音频、视频和长文档交互补数字：原文宣告输入支持，但这两幅首发图没有可对应为与所列竞品以同一语音或视频条件实测的行。用评估选任务时，先挑接近所需的输入和交付物，不从功能表的“支持”推出每类任务同样成熟。

## 8｜深读后的取舍：哪些比较值得保留？

**机制判断**：当时确切 API 设定下，首发示意了不用逐题并行投票也能获得若干高分，且用户偏好表现突出。这支持“该实验版值得在复杂任务上测试”，但不识别改进究竟来自训练、推理量、评估体系的选择，还是使用体验。AIME 的近似点位、SWE 的框架反转与 MRCR 的不同轴，共同说明**模型身份、运行条件与计分**需要分别记录。

若要验证它是否适合正常工作，我会先要求与验收问题对应的三套指标。推理看同题、固定调用和资源下的单次正确及配对误差；软件工作看同仓、明确的可运行分母、固定框架和截止时限下的可验收补丁率；长材料看同长度、同干扰密度、符合真实交付的检索和跨段核对。每类另列截断、输入不支持、无结果与重试等状态。自然语气、首字等待、最终完成与正确性是不同观测量；没有分项，不做统一“智能分数”。

本稿没有取得 03-25 的题级配对、GPQA/AIME 的实际重复数、HLE 的发布运行切片、SWE 完整内部框架、MRCR 的题量及汇总权重，或 Arena 的逐票匹配明细。它们不妨碍转录**已有公开数字**；影响的是能否由这些数字推断统计显著、无训练重合、同预算或复现内部运行。

### 8.1 可引用证据卡

| 卡片 | 能据实写出的命题 | 独立对照点 | 不能推出 |
| --- | --- | --- | --- |
| A · 时间与标识 | 原图实报 AI Studio `gemini-2.5-pro-exp-03-25`；MRCR 是 3 月 26 日补充 | [原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif)和[API 历史日志](https://ai.google.dev/gemini-api/docs/changelog)；04-04／05-06／06-26 明确另名及切换 | `preview-03-25` 永久是一种权重，或 I/O 分数属于 3 月 |
| B · 单次 versus 多次 | GPQA 单次 84.0、AIME 2025 单次 86.7；图中多次设置确有更高数 | [两幅 Google 原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/final_2.5_blog_1.width-1200.format-webp.webp)；[198 题 GPQA](https://arxiv.org/pdf/2311.12022#page=7)与[两份 AIME](https://maa.org/news/aime-thresholds-are-available/)整数网格 | 84.0 对应一个精确题数；思考预算与对照相同 |
| C · 编辑接口 | Aider whole 74.0 与 diff 68.6 相差 5.4；另一来源的 Preview 为 92/225→164/225 | [Google 图](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif) + [Aider 04-12 摘要](https://aider.chat/docs/leaderboards/) | 4 月两轮累计 72.9 就是 3 月 Exp 首答率 |
| D · 系统 SWE 分数 | Gemini 63.8 有多轨迹重评；Claude 同名的 62.3/70.3 两框架让比较符号反转 | [Google 图脚](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif)、[Anthropic 原图](https://assets.claude.com/08bba4487fb5ac1ba52540ee656d7e4da10ca1be.png?fit=max&fm=webp&q=70&w=2560)、[Verified 的 500 题设计](https://openai.com/index/introducing-swe-bench-verified/) | 319/500 已独立核实；换共同框架仍以同幅度排名 |
| E · 偏好独立证据 | Arena 原图 1443、2,540 票，最近对照 1404，相差 39 点；后来同日汇总缺这一行 | [同帖原图](https://pbs.twimg.com/media/Gm5tt6EagAAcDOU?format=jpg&name=large)及[维护方历史数据](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset/tree/8e9e86d276a5d1c4cce4e28798bf0d486053e2af) | 39% 头对头胜率或永久领先 |
| F · 长文本区别 | 94.5 是 128K 累积，83.1 是 1M 点值；7 月 MRCR-V2 的 58.0/16.4 是新任务 | [3 月修订表](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif)对照[7 月 Table 4、Table 11](https://arxiv.org/html/2507.06261v1) | 读出同题退化或 2M 已上线；从 MRCR 推真实长协作 |
| G · 模态和事实 | MMMU 81.7，Vibe-Eval 69.4 用 Gemini 评分，SimpleQA 低于图中 62.5 的对照 | [Google 图](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif)及 [Reka 原方法](https://arxiv.org/html/2405.02287v1)、[SimpleQA 定义](https://openai.com/index/introducing-simpleqa/) | 69.4% 的视觉题都有客观全对；100−52.9 是幻觉率 |
| H · 归因边界 | 这是模型发布兼多项评测，图表脚注提供可复核证据，但不是训练消融报告 | [主文和图脚](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)；[晚期技术报告版本史](https://arxiv.org/abs/2507.06261) | 架构因果已证实；所有产品使用同一快照 |

### 8.2 原件与最小复算

| 固定读物 | 内容范围 | SHA-256 |
| --- | --- | --- |
| [3 月 Google 总表 GIF](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_benchmarks_cropped_light2x_1PPmDuP.gif) | 207,285 字节，1920×2578，单帧，含 MRCR 补充与方法脚注 | `a8f4323681d1a15d132daa9abacad93bee30df8befcb304a7f9d3631113e0de2` |
| [Google 三栏小图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/final_2.5_blog_1.width-1200.format-webp.webp) | 31,158 字节，HLE、GPQA 与 AIME 的两种尝试口径 | `ffe7df30135f23bd1cd32135300cdb490cf9d5b457c2b1935cb3eb707b7afd30` |
| [Arena 03-25 帖附图](https://pbs.twimg.com/media/Gm5tt6EagAAcDOU?format=jpg&name=large) | 182,730 字节，首发布面 1443/2,540 | `d774a83459dd019a76d34efd383a76f69dd89a5f760e2124ed1ca5860d76e988` |
| [Arena 公开汇总](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset/tree/8e9e86d276a5d1c4cce4e28798bf0d486053e2af)，过滤后首 100 行 | 切片 179 行，offset 0；rating、votes 为聚合字段 | `5347b4d24bafb84bde84d69aa62f1a0aaa81f96504b0834b6472ba7ae69e5c3f` |
| 同切片余下 79 行 | offset 100；合计 179 行内没有该 Gemini 或其匿名标签 | `4b3fecdf7800669f01f417432ac1b154dfcb8a59220c5b9340f093c1370b30bf` |

末两项是查询结果 JSON 原字节的指纹，不能保证动态服务以后不更改字段。技术报告中的风险专项或其他敏感任务不在精读范围。下面只复算已抄录的公开聚合值，不接触外媒、模型 API、逐票记录或任何评测题。

```python
from decimal import Decimal as D, ROUND_HALF_UP

def grid(pct, n):
    # 检验单轮二元、统一分母假设，不是在反推私有运行次数。
    return [k for k in range(n+1)
            if (100*D(k)/n).quantize(D(".1"), rounding=ROUND_HALF_UP)==D(pct)]

assert grid("84.0", 198) == []
assert grid("86.7", 30) == [26] and grid("86.5", 30) == []
assert grid("92.0", 30) == []
assert grid("74.0", 225) == grid("68.6", 225) == []
assert grid("63.8", 500) == [319] and grid("63.8", 477) == []
print("Aider Preview first pass, cumulative",
      round(100*D(92)/225, 6), round(100*D(164)/225, 6))

# 图中仅做显示值的差；能否比较机制另问训练、范围与脚手架。
for name, x, y in [
    ("GPQA single", "84.0", "80.2"),
    ("AIME 2025 single", "86.7", "86.5"),
    ("LCB single", "70.4", "74.1"),
    ("Aider closer format", "68.6", "64.9"),
    ("SWE regular", "63.8", "62.3"),
    ("SWE custom", "63.8", "70.3"),
    ("MRCR up to 128k vs o3-mini", "94.5", "61.4"),
    ("MRCR up to 128k vs GPT-4.5", "94.5", "64.0"),
]:
    print(name, "pp", D(x)-D(y))
print("Arena score differences", [1443-i for i in (1404,1398,1380)])

# 比较维护方历史汇总与原图的评分及票数，不是拿缺行来重排名。
common = [
    (D("1403.6114568639828"),1404,10398,10398),
    (D("1398.1930360342262"),1398,10615,10615),
    (D("1359.5506201323337"),1360,12772,12772),
    (D("1354.6564528993408"),1355,18327,18327),
]
assert all(round(exact)==display and export_votes==image_votes
           for exact,display,export_votes,image_votes in common)
```

**归档判定**：作为“实验版发布 / 多种测量口径的早期比较”收录，与 I/O 更新、后续稳定 API 和家族报告分开链接。可用的历史事实是精确到图、时间和单位的若干工作点；不把它们改写成一项通用能力，也不因为数据在图和脚注里就不读取。
