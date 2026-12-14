# New tools for building agents: Responses API, web search, file search, computer use, and Agents SDK / 发布构建智能体的新工具：Responses API、网络搜索、文件搜索、计算机使用与 Agents SDK

> ID: MK-20261123-LR-217 · 发布：2025-03-11 · 类型：OpenAI 产品及工程发布
>
> 精读对象：首发 Responses API、三项工具及 Python Agents SDK。以首发公告、同期存档、发行包、原始基准和作者补充资料互证；后续功能单列，不补入首日规格。

## 一、不是一个“万能 Agent”，而是把三类循环放进可区分的接口

这篇文章解决的是一个工程问题：模型会生成答案、使用工具之后，应用仍须处理状态、调用后续步骤、观察执行、处理失败。**2025 年 3 月 11 日首发把一部分模型与托管工具的循环放到 Responses API，将应用内的跨 Agent 编排交给 Python SDK，并用类型化的输出项把消息、工具和引用区分开。** 它把部分胶水代码变成平台能力，却没有把所有外部动作、权限和验收转交给模型。原始[发布正文](https://openai.com/index/new-tools-for-building-agents/)标题上方明列 2025-03-11，[次日存档](https://web.archive.org/web/20250312111221id_/https://openai.com/index/new-tools-for-building-agents/)同样显示该日期和核心分数。没有必要再用媒体日期逆推。

| 谁持有该循环 | 首发能做什么 | 最容易误解的边界 |
|---|---|---|
| **Responses API 服务端** | 一个 Response 请求可以包含多个模型步骤与托管工具调用；搜索公开网页或指定文档库，再把结果带入回答。返回的是一组有类型的输出项，不保证第一个就是最终答复。 | “一次 API 请求”不等于一次模型推理、一次工具查询或一项全链路事务。声明可用工具也不等于模型每次使用。 |
| **调用应用及其环境** | 自定义函数、电脑上的实际操作及其结果，仍需由应用环境负责。模型发出请求项，应用确认作用范围并提供实际结果；程序还须判断任务是否真的完成。 | 一个模型生成的动作请求或一句“已完成”不是环境状态改变的证据；托管搜索也不同于让模型直接控制调用方的电脑。 |
| **进程内 Agents SDK** | Python runner 跟踪当前 Agent、工具、后续输入和转交。可以搭独立的多 Agent 流程，也可以只用一个 Agent；可以保留执行轨迹。 | Agent 是带配置的运行单元，不一定是不同训练的模型；handoff 是执行权转交，默认不是多模型投票、并行共识或权限审批。 |

### 1.1 开发者究竟能在对象上看到什么

对照同日 [OpenAI Python v1.66.0](https://github.com/openai/openai-python/tree/v1.66.0) 而非今天的 SDK：该版 [PyPI 发行记录](https://pypi.org/project/openai/1.66.0/#files)首个 wheel 上传于 2025-03-11 16:37:16 UTC。下载其原始 wheel 到内存核对 SHA-256，并与 tag 中本篇取读的 10 个对应 Python 文件逐一比较，内容均相同；没有安装或发 API 请求。

1. [Response 的类型与辅助属性](https://github.com/openai/openai-python/blob/v1.66.0/src/openai/types/responses/response.py#L75-L84)及[输出项联合类型](https://github.com/openai/openai-python/blob/v1.66.0/src/openai/types/responses/response_output_item.py#L45-L55)把文本消息、文件搜索、网页搜索、函数调用、界面操作等区分开。[`output_text` 的实现](https://github.com/openai/openai-python/blob/v1.66.0/src/openai/types/responses/response.py#L190-L204)只是拼接文本块，无文本返回空字符串。它不等于“所有输出”，更不代表工具已实际执行、来源得到核验或最终任务成功。
2. [文本块的标注类型](https://github.com/openai/openai-python/blob/v1.66.0/src/openai/types/responses/response_output_text.py#L12-L36)提供 URL、文本区间、文件 ID 等元数据；如果只拿便捷文本字段，显示链接和审计原始证据仍需读取结构化对象。引用具备来源定位，**不直接保证来源支持相邻断言**。同样，一次工具调用标记为完成，不等于找到正确证据。
3. [首日的请求参数](https://github.com/openai/openai-python/blob/v1.66.0/src/openai/types/responses/response_create_params.py#L49-L106)已有 `previous_response_id`、`store` 等；源码说明使用上一响应 ID 时，上一响应的 `instructions` 不随它自动带入下一响应。**延续上下文不等于延续规则**。是否存储响应、是否写入 trace、谁可以访问，以及数据是否用于训练，是不同问题。首发声称默认不以业务数据训练，并非所有内容都未被处理、保存或记录。

Chat Completions 没有随此发布被废弃；公告也给它一条直接用搜索专门模型的路。Assistants 当时仍是 beta，已经有文件搜索；官方希望补上相近的对象能力与 Code Interpreter 后迁移。把文章说的“结合两种接口”读作工程方向是合理的；把它读作首日全功能对等、性能已经通过对照验证，则超出了证据。见[首发旧接口说明](https://openai.com/index/new-tools-for-building-agents/#what-this-means-for-existing-apis)。

## 二、三项工具：输出不同，信任边界也不同

| 2025-03-11 对象 | 官方入口、开放与当时价格 | 产生的证据、没有给出的指标 |
|---|---|---|
| **网页搜索** | Responses 以 `web_search_preview` 工具供 GPT‑4o、GPT‑4o mini 使用，向开发者预览；Chat Completions 另有 `gpt-4o-search-preview`、`gpt-4o-mini-search-preview` 专用模型。起价每千查询分别 $30、$25。 | 文本与指向公开来源的引用。SimpleQA 衡量最终短答案，不是来源覆盖、页面支持力度、特定新鲜度或所有 API 路径与配置的表现。 |
| **文件搜索** | Responses 的 `file_search` 向开发者开放，Assistants 路径仍保留；存储 $0.10/GB/日、首 GB 免费；查询 $2.50/千次。向量存储新增可直接查询的端点。 | 已索引文档的候选文本及来源，可把检索与生成分开量。公告没有给文件检索的召回、排序、延迟或终答事实性对照。 |
| **计算机使用** | `computer-use-preview` 模型与 `computer_use_preview` 工具，限部分 API usage tiers 3–5 的开发者，研究预览；$3/百万输入 token、$12/百万输出 token。 | 输出与环境有关的结构化请求；系统须对实际界面状态、环境隔离和确认负责。三组 CUA 分数是已有基准实验，非客户部署完成率。 |

价格均为[该日公告口径](https://openai.com/index/new-tools-for-building-agents/#introducing-built-in-tools-in-the-responses-api)，查询数既不等于用户提问数，也不等于模型 token 数；Responses API 不单独收费，仍可发生模型、工具、存储费。这些不是现价。

### 2.1 文件搜索为何是很适合验证的例子

查普通产品说明时，上传与索引是准备，**召回到哪个版本的哪一段**是检索，**把它解释成可用的回答**才是生成。同日 [固定 SDK 的 file_search 参数](https://github.com/openai/openai-python/blob/v1.66.0/src/openai/types/responses/file_search_tool_param.py#L29-L45)能看到指定文档库、属性过滤、返回条数、排序设置；[文件搜索结果类型](https://github.com/openai/openai-python/blob/v1.66.0/src/openai/types/responses/response_file_search_tool_call.py#L11-L51)有查询与可选结果，包含片段及相关性分值。首日 `include` 类型就能要求返回 `file_search_call.results`；[向量存储独立搜索](https://github.com/openai/openai-python/blob/v1.66.0/src/openai/resources/vector_stores/vector_stores.py#L334-L389)则不要求先写一个面向用户的长答案。相似度是排序信号，不是“答案正确的概率”。

实际差异可用一个读取场景看懂：用户问某个部件适用的保修期，如果候选里只找到旧版政策，问题发生在检索/权限/版本选择；若新版正确段落在候选里但最终引用了旧文档或写错时长，问题在选择、归纳或引用。这样一个故障不能只用“模型幻觉”概括。属性筛选是应用的选材机制之一，不是单独的访问授权；权限要由应用在提供可读范围时校验。公告称 Navan 用分组文档库搭建差旅政策问答，说明有这种用法，但没有公布文本候选、召回率、基线或实际节省工时。**“几行代码接上”只缩短了调用路径，不等于数据准备、授权和评估已完成。**

### 2.2 界面工具为何仍归应用负责

官方叙述是从界面观测到模型意图，再由应用收到实际环境的结果；研究预览不是 OpenAI 获得开发者电脑的泛权限。模型决策、环境执行、任务验收至少有三个不同的事件。在普通文档任务中，模型说“已整理”，和目标目录中确实出现预期文件、文件内容经核对，各自需要不同证据。3 月的[系统卡 API Availability 增补](https://openai.com/index/operator-system-card/#api-availability)也区分 Operator 客户端与 API 的部署表面，强调隔离、敏感操作确认、开发者监督，并坦承非浏览器环境误操作风险。**有这些控制项不等于安全性已由 38.1% 测过**；该数字只衡量任务成功。本文只讨论只读检索与普通文档案例中的责任和证据，不复现研究样例中的风险情形。

## 三、Agents SDK 是应用编排的可核查实现，不是“智能保证”

[PyPI 的 `openai-agents 0.0.2`](https://pypi.org/project/openai-agents/0.0.2/#files)首个 wheel 上传于 2025-03-11 17:17:23 UTC；同日稍后另有 0.0.3，0.0.1 的包记录反而在 3 月 4 日。因此固定分析 **首日 0.0.2**，不把最小版本号或当前 main 当首发。核对发行包、[固定 tag](https://github.com/openai/openai-agents-python/tree/v0.0.2)及其依赖 `openai>=1.66.0`；6 个实际读取的源码文件与 wheel 一致。此前 [Swarm](https://github.com/openai/swarm)已把 Agent 和 handoff 做成抽象；此次增量可在 runner、输入/输出检查、标准模型适配和追踪上看到，不应把 handoff 说成全新能力。

- **终止、转交、继续。** [固定文档的运行循环](https://github.com/openai/openai-agents-python/blob/v0.0.2/docs/running_agents.md#L24-L35)说每轮按当前 Agent 请求模型；有最终输出结束，有 handoff 更换当前 Agent，工具调用则带结果继续。[`run.py`](https://github.com/openai/openai-agents-python/blob/v0.0.2/src/agents/run.py#L205-L263)将这些分支写明，[默认 `max_turns` 为 10](https://github.com/openai/openai-agents-python/blob/v0.0.2/src/agents/run.py#L45-L51)，不是所有系统的步数、时限或工具调用数量。发布样例用分诊转购物或支持；演示中的退款函数是开发者填入真正业务操作前的占位，不是已经执行了退款流程。
- **模型入口可换，工具语义不一定可搬。** [v0.0.2 Model Provider](https://github.com/openai/openai-agents-python/blob/v0.0.2/src/agents/models/openai_provider.py#L52-L65)分出 Responses 与 Chat Completions 的适配器。第三方兼容接口能接在适配层，不说明它自动获得 OpenAI 的托管工具，也不说明不同后端能共享相同的状态与追踪语义。
- **护栏要看覆盖位置。** 该版非流式 runner 将首轮输入检查和首轮推理并发安排，最终输出检查配置在返回结果前。它不是所有工具调用各自具有前置审批，更不是取消已经发生的应用侧动作。有没有批准、是否真的执行、何时应停，应由独立的应用记录说明，不由“通过了最终文本检查”反推。
- **Trace 是观察，不是授权或证明。** [0.0.2 tracing 文档](https://github.com/openai/openai-agents-python/blob/v0.0.2/docs/tracing.md#L26-L37)能跟踪运行、生成、函数、转交、护栏等事件；[源码配置](https://github.com/openai/openai-agents-python/blob/v0.0.2/src/agents/run.py#L71-L84)默认允许记录可能敏感的数据，[文档的敏感数据与输出段](https://github.com/openai/openai-agents-python/blob/v0.0.2/docs/tracing.md#L75-L89)给出配置和默认后端输出。观察到函数项及其返回值，只说明运行过程记录了这些信号，不证明检索文本获准跨用户传递或真实外部状态符合意图。真正要核对的不是“能不能看见模型思想”，而是“日志能否对齐一次用户任务的步骤、来源和验收，以及哪些字段可以保留”。

## 四、读回首发图：SimpleQA 六根柱子，一个更窄的结论

原稿遗漏的比较并非不可读：[2025-03-12 的首发原站存档](https://web.archive.org/web/20250312111221id_/https://openai.com/index/new-tools-for-building-agents/)和[官方网页的 Web search 节](https://openai.com/index/new-tools-for-building-agents/#web-search)都保留 SVG 柱顶标签和内嵌图表数据。下表是图中 **Accuracy** 的百分值，**不是召回率或引用准确率**。网页正文仅把最后两项再写了一遍。

| 原图标签 | 显示分数 | 怎么使用 |
|---|---:|---|
| GPT‑4.5 | 63% | 对照柱。 |
| GPT‑4o | 38% | 对照柱。名字相近不构成搜索版的同权重、同设置关工具实验。 |
| OpenAI o1 | 47% | 对照柱。别替换成原始论文中的 o1-preview。 |
| OpenAI o3-mini | 15% | 对照柱。不要按产品名倒填任意其他推理强度。 |
| GPT‑4o search preview | 90% | 搜索预览整套答题路径的作者报告值。 |
| GPT‑4o mini search preview | 88% | 比大版本显示值低 2 pp；没有配对题级记录来估计差异的稳健性。 |

[2025-02 GPT‑4.5 发布页的另一幅原始图](https://openai.com/index/introducing-gpt-4-5/)给四个对照名相同的值 62.5、38.2、47、15，取整数便得到 63、38、47、15。这是**显示口径吻合**，不证明 3 月图中四柱被原样复用、各配置完全一致或实验为同一天重跑。3 月图的 90−38 = **52 pp** 是两个公开配置的显示分差，可能包含模型调优、搜索、指令和运行设置差异；没有同一搜索版挂同一快照、只切换检索的一对结果，不能写成“加搜索使同一个模型提高 52 pp”。同理，88% 也不能减去另一个时点、另一设置的裸 GPT‑4o mini 分数去归因。

### 4.1 原始样本核对和评分对象

[SimpleQA 原论文 §2–3](https://cdn.openai.com/papers/simpleqa.pdf#page=5)及[作者公开评分代码](https://github.com/openai/simple-evals/blob/main/simpleqa_eval.py)把答案分为答对、答错、未作答；overall correct 分母是全体问题，答过的题中有多少正确是另一个量，另有二者调和平均的 F-score。公开 grader 的输入是题目、参考答案与模型回复，不是逐条验证网页是否支持用户看到的每句断言。源于静态短事实的正确答案，并不能回答搜索最新新闻是否覆盖充分、某段链接是否真的支持该结论、长报告是否逐项忠实或工具究竟查了多少次。

在内存中解析[原始 CSV](https://openaipublic.blob.core.windows.net/simple-evals/simple_qa_test_set.csv)：**4,326 个数据行，4,326 个不同题目字符串**；日期类 1,418、人名类 1,041，合计 2,459/4,326 = **56.84%**，说明这不是开放研究报告抽样。如果 3 月两模型全部跑原始 4,326 题、每题等权二元成功且图按整数四舍五入，90% 可对应 3,872–3,915 题正确，88% 可对应 3,786–3,828 题正确。**这些区间只是兼容性算术**：首发未给逐题预测、精确运行分母、重复次数或错误条，不能从柱图还原正确题号、确切成功计数或关联的置信度。原始论文的数据构造另见 [SimpleQA 专篇](2024-10-30-simpleqa.md)。

一个有用的后验反例，不用回填首发：4 月的 [BrowseComp 作者论文表 3](https://cdn.openai.com/pdf/5e10f4ab-d6f7-442e-9508-59515c65e35d/browsecomp.pdf#page=6)明确用 `gpt-4o-search-preview-2025-03-11`，在难找的多步事实题上只有 **1.9%**，普通 GPT‑4o 为 0.6%。这是**不同任务及条件**，不是 90% 回退到 1.9%；恰说明短答案检索能力不能替代长程、有策略的来源查找。它也不是对 3 月首发分数或检索开关的重复实验。

## 五、计算机使用分数：对基准是任务级，对产品发布不是端到端

3 月表中的 **38.1 / 58.1 / 87.0** 和所有对照格，在 [2025-01-23 的 CUA 研究公告](https://openai.com/index/computer-using-agent/#evaluations)已出现；3 月仍链接同一份[标注 2025 年 1 月的评估补充](https://cdn.openai.com/cua/CUA_eval_extra_information.pdf)。所以不是“没有评估协议”，也不是“3 月新建了独立的 API 复现实验”。应区分首发 Operator 产品、CUA 研究结果以及 3 月首次推出的 API 表面；[系统卡 3 月修订](https://openai.com/index/operator-system-card/#api-availability)所补的是 API 的适用性与额外监测讨论，不是一张新的性能表。相关产品发布见 [Operator 专篇](2025-01-23-operator.md)。

| 基准与任务类型 | CUA | 通用界面此前最佳（表列） | 浏览专用 Agent 此前最佳（表列） | 人（表列） |
|---|---:|---:|---:|---:|
| OSWorld，桌面任务 | 38.1% | 22.0% | — | 72.4% |
| WebArena，自托管网页任务 | 58.1% | 36.2% | 57.1% | 78.2% |
| WebVoyager，真实网页任务 | 87.0% | 56.0% | 87.0% | — |

**同一个基准里也要分环境、评分器、样本和预算。** [补充 PDF，物理页 1、6](https://cdn.openai.com/cua/CUA_eval_extra_information.pdf#page=6)记载三组为自回归 pass@1，默认温度 0.6、最高 200 步，若另有说明除外。这是一次完整任务尝试中可包含许多步骤，不是一步准确率，也不等于 SDK 的默认 10 轮。网页测评用了 Operator 浏览器界面，不是对照方法必然使用同一观测空间；OSWorld 在作者分发的 VMware Ubuntu 虚拟机中运行，补充明确说调整了界面布局且认为结果略有变化；WebArena 有按网站定制的辅助说明和答案格式，WebVoyager 则直接给任务描述。不能只靠“通用界面”标签就假定各列的工具信息、提示、步骤和时间预算相同。

- **OSWorld：** 对 22.0% 的显示差为 **+16.1 pp**，比表列人类低 **34.3 pp**。[基准原论文](https://arxiv.org/html/2404.07972)主集 369 个 Ubuntu 任务（另有 Windows 分析集），报告人类 72.36%。若按 369 道各给一个 0/1 直接汇总，140/369 = 37.94%、141/369 = 38.21%，都不能四舍五入成 38.1%。这说明**不能从发布日期的 38.1% 反推精确成功数**，不是说分数错误：还欠任务列表、实际分母、是否有部分得分或怎样聚合。对应的 1 月主文还说多给步骤分数会上升；这把预算纳入结果的条件，不是“强模型与基线在等预算下相差 16.1 pp”的验证。
- **WebArena：** 对通用界面前列差 **+21.9 pp**，对网页专用前列差 **+1.0 pp**。它测自托管站点环境是否完成指定功能任务，不是模型回答一条搜索问题。[原论文 §3、§4 的人类实验](https://arxiv.org/html/2307.13854)有 812 个任务实例；报告人类从 170 个模板各选一题、由五位计算机科学研究生操作，78.24% 对应 133/170 的舍入值，不是 CUA 所跑的每一道题都有同协议的人类结果。若以 812 个任务等权二元计，58.1% 与 472/812 兼容；仍不等价于获得 CUA 逐题结果。1.0 pp 的显示差没有同任务配对明细或重复运行方差，不能当作稳健排名。
- **WebVoyager：** [作者原论文](https://arxiv.org/html/2401.13919)收集 15 个网站的 643 题；OpenAI 说删除了 **35** 个失效任务，用 **GPT‑4o 自动评判**，因此若只作这一步排除，名义剩 608，529/608 与 87.0% 的一位小数兼容；不知道逐题结果。首发两列此前最好还来自不同分母：[Kura 自报](https://www.trykura.com/benchmarks)的 **87.0%** 用 **602** 道，**56%** 则是 Kura 抽取 **50** 道比较另一通用界面系统（同批 Kura 自报 90%）。所以这里的“持平”只是显示值持平，不是同题、同时间、同判分的竞赛；“领先 31 pp”也不是配对进步。原始站点内容会变化，排除条件、日期和计分方式需要与分母一起引用。

结论不是这些成绩“不端到端”。对于评测对象，WebArena 和 OSWorld 等可以看**完成任务后的结果**，与仅评分下一步点击不同；WebVoyager 在该次评估也看流程后的输出。但它们不是 3 月产品从业务目标、权限、API 编排到可交付结果一起验证的端到端研究，更不是测试 file search、web search、CUA 和多个 Agents 在一条链路中的组合可靠性。两种“端到端”只有任务粒度相似，部署边界不同。

## 六、客户故事、首发承诺和后来交付，不用同一把尺

- 公告里的 Hebbia、Navan、Box，分别说明网络资料、内部政策、混合来源可以接入工作流，Luminai 的“几天原型/实施 vs 旧方案数月困难”是单一试点叙述。Coinbase 的“几小时”、Box 的“几天”也不是随机分配的开发用时，不含统一人力、范围、既有集成、失败和质量口径；Unify 的案例只证明它尝试用 UI 承接先前缺接口的信息，不说明覆盖面。这样的用例有助于辨认应用需求，不能折算平台普遍节时或合规保证。见[首发各工具与 Agents SDK 节](https://openai.com/index/new-tools-for-building-agents/)。
- **3 月**可核的事实是三项工具和 Python SDK。虽然公告演示有 JavaScript Responses 调用，但 JavaScript API 客户端不是 **Agents SDK for TypeScript**；后者见[2025 年 6 月官方更新](https://community.openai.com/t/updates-to-building-agents-typescript-agents-sdk-a-new-realtimeagent-feature-for-voice-agents-traces-for-realtime-and-speech-to-speech-improvements/1277152)。
- **2025-05-21**[另一期发布](https://openai.com/index/new-tools-and-features-in-the-responses-api/)称 Responses 加入远程 MCP、图像工具、Code Interpreter、后台模式、推理摘要与加密推理项，并拓展文件搜索的模型与能力。早期类型可以传入多个文档库 ID，不单独证明首日后端对每种跨库组合的实际执行；5 月公告中的增强也不意味着此前没有文件搜索或属性过滤。3 月的流式事件不是 5 月异步后台处理。
- **Assistants 路线**：3 月文把完成对等之后再正式弃用、目标 2026 年中作为计划；[正式弃用记录](https://developers.openai.com/api/docs/deprecations)给出通知 **2025-08-26** 与停用 **2026-08-26**，[迁移说明](https://developers.openai.com/api/docs/assistants/migration)确认实际停用并引向 Responses 与 Conversations。迁移中的 Conversations/Prompt 不能用来定义最初的 `previous_response_id` 路径。
- **同名陷阱**：[后续官方网页搜索指南](https://developers.openai.com/api/docs/guides/tools-web-search)把当前工具 `web_search` 与历史 `web_search_preview` 分开，并记录 Chat Completions 的两个初代搜索**模型**于 2026-07-23 停用。后者不代表同名含 `preview` 的 Responses **工具**在同一天停用。历史分数和价格不应用于选定当前 API 版本。

## 七、想知道这批工具有没有让系统更可靠，应怎样比

以“根据给定版本的普通产品文档回答问题，并给出可核引用”为范围，更有信息量的设计不是再列几个模型分，而是把出错的环节标出来：

| 问题 | 对照与验收 |
|---|---|
| 是资料没找对，还是有资料却解读错？ | 固定用户可读文档版本和正确证据，比较直接检索的证据命中、生成答案、引用是否蕴含结论。把没查到、选出错段、来源不支持、问无答案仍作答分别编号；保留不可答样本。 |
| 是应用更容易写，还是功能集合变了？ | 用同一允许的模型、同一冻结语料及工具预算；对照“应用自己编排＋等价检索”与“托管检索／SDK”。记录实现与调试时间、人工复核量、逐题质量、墙钟时间和每个**正确交付**的成本。代码行较少不替代长期维护数据。 |
| 一个环节的强分能不能外推到整个链路？ | 固定任务和失败规则，同一任务存记录：开始、真正检索、使用有效来源、交付、验收。未按时、需人工补正、引用错且答对分别结算。不把组件各自的命中率直接相乘，因为出错常来自同一模糊问题或输入。 |

**可以引用的结论：** 这次发布把托管检索、类型化响应、客户端编排和观测放进同一产品路线；它给出了两类可回查但不同层级的基准分数。**仍然留空：** 首发 SimpleQA 的私有跑分明细、真实应用的引用正确率、CUA 三组分数到任意 API 客户环境的迁移、费用和人工监督对交付的净影响。分开这些对象，比“当时已进入全自动智能体时代”更能说明发布的技术价值。

### 复核入口与证据边界

- **首发原件**：[OpenAI 主文](https://openai.com/index/new-tools-for-building-agents/)、[2025-03-12 OpenAI 原站快照](https://web.archive.org/web/20250312111221id_/https://openai.com/index/new-tools-for-building-agents/)。快照解压后 HTML SHA-256：`36b9664c63126b2c4abfe3a6f902373cc2803996a65083f8db7d16acf8c305f5`。六根柱通过 SVG 与原始图表值核对，不把会变的整页 HTML 当永久文件指纹。
- **公数与样本**：[SimpleQA 原论文](https://cdn.openai.com/papers/simpleqa.pdf)及[CSV](https://openaipublic.blob.core.windows.net/simple-evals/simple_qa_test_set.csv)（SHA-256：`feee3f7e7db3617e94e8fcf1977b756ec420ef8568f4e0fcbbe0e92e9d5fc032`）；[CUA 1 月原文](https://openai.com/index/computer-using-agent/)、[补充 PDF](https://cdn.openai.com/cua/CUA_eval_extra_information.pdf)与三篇基准论文。计数与点差由本篇复算，未重跑任何模型或行动环境。
- **同日 SDK**：[Python API v1.66.0](https://github.com/openai/openai-python/tree/v1.66.0) / [wheel 发行记录](https://pypi.org/project/openai/1.66.0/#files)，wheel SHA-256 `43e4a3c0c066cc5809be4e6aac456a3ebc4ec1848226ef9d1340859ac130d45a`；[Agents v0.0.2](https://github.com/openai/openai-agents-python/tree/v0.0.2) / [wheel 记录](https://pypi.org/project/openai-agents/0.0.2/#files)，wheel SHA-256 `3d0340b55e1b78f7d67d951c984d16e235ceac7bb367f8a3363ebfa901e0df00`；静态核对，未安装、执行或调用付费接口。按 PaperMods Understand 将服务与应用分层，Audit 校对图表、版本及分母，Cards 让三组可引用结论分别回到原件与限定条件。
