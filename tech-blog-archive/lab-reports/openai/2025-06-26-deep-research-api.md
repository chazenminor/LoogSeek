# Deep research in the API, webhooks, and web search with o3 / API 中的深度研究、webhooks 与 o3 联网搜索

> ID: MK-20261123-LR-226 · 版本：v3.0 · 创建：2026-11-23 · 更新：2026-12-14
> 原始文献：OpenAI Developer Community 官方公告首帖，2025-06-26。产品及接口发布，不是模型评测报告。
> 核查范围：首帖全文、同日 Python SDK 版本、历史 Cookbook、官方版本与定价资料，以及有明确日期的一手评测。只读公开静态材料；未调用 API、未接收或发送现实 webhook、未连接 MCP、未运行模型或笔记本。

发布真正改变的是**研究任务怎样被交给程序、怎样等到结果、怎样留下出处**。三个变化分别有意义：深度研究从产品功能变成可编程的 Responses API 请求；长任务的 HTTP 连接和任务寿命分开；普通 o 系列推理可以把搜索纳入回答过程。但「API 报完成」「结果回到接收端」「报告的论证成立」是三个不同事件。这篇公告证明新接口存在，没证明这三个事件的端到端成功率。把它们分开，才能判断要补的是系统可靠性、搜索覆盖，还是证据核查。

[原帖时间与范围](#release) · [研究输入与 API 输出](#research) · [事件与结果状态](#events) · [搜索、来源与引用](#search) · [公开评测](#evals) · [计费](#cost) · [观测设计](#design) · [证据卡及复算](#audit)

<a id="release"></a>

## 一、正文很短；产品变化必须逐句确定

原帖有一段导语、三个要点（第三项另有选型建议）。站点公开主题记录的首帖是 `post_number=1`、账号 **nikunj**、标有 staff/admin，创建时间 **2025-06-26T22:57:26.610Z**，当前可读记录的更新时刻与创建时刻相同、版本号为 1。显示名只是平台可核账号，不推断个人身份。该时间可随时区变成当地 6 月 27 日；讨论区后续帖子不属于发布正文，也不拿其中用户自报花费作产品实证。[OpenAI 公告首帖](https://community.openai.com/t/deep-research-in-the-api-webhooks-and-web-search-with-o3/1299919/1) · [公开题目元数据（只读首帖）](https://community.openai.com/t/deep-research-in-the-api-webhooks-and-web-search-with-o3/1299919.json)

| 原帖顺序 | 它确立的事实 | 它没有确立的事实 |
|---|---|---|
| 导语及要点 1：Deep research in the API | `o3-deep-research`、`o4-mini-deep-research` 可在 API 调用；可取公开网页与经 MCP 提供的外部上下文；给出两组文本 token 费率 | 同一个模型标识意味着 ChatGPT 与 API 有相同前处理、工具、访问权限、评测成绩或质量 |
| 要点 2：Webhooks | 支持异步事件通知，例子包括 Batch 作业和深度研究、o3-pro 的长请求；厂商建议与后台模式并用 | 回调必达、一次且仅一次、既有请求失败率量化降低、模型结果通过质量验收 |
| 要点 3：Web search | o3、o3-pro、o4-mini 的 API 推理能用网页搜索；给出两类工具调用费，声称 o 系列适合更重效果而 GPT‑4o/4.1 适合更重延迟 | 搜索器本身更强、质量提升的幅度与 p95 延迟、单次完整报告的账单 |

**日期也需保留口径。** API 更新日志现在把覆盖这三件事的合并条目列在 2025 年 6 月的 **Jun 24** 标签下，正文却列两枚 **2025‑06‑26** 模型快照；官方 Python SDK **v1.92.0** 发布页标 **Jun 26** 且明确写加入 webhook 与 deep research。本文用可核的 **6 月 26 日** 给社区公告定日，保留日志的 24 日标签，不从其差两天推断灰度、权限或首批成功请求时间。6 月的模型 ID 是产品历史；2026 年 **4 月 22 日**弃用通知与 **7 月 23 日**下线是后续记录。两个 alias 和各自同日快照均在官方弃用表中，替代列指向 `gpt-5.6-sol`，不证明旧应用可无修改迁移。[API Changelog，June 2025 项](https://developers.openai.com/api/docs/changelog) · [SDK v1.92.0 发布页](https://github.com/openai/openai-python/releases/tag/v1.92.0) · [弃用表及推荐替代](https://developers.openai.com/api/docs/deprecations) · [o3 模型页](https://developers.openai.com/api/docs/models/o3-deep-research) · [o4-mini 模型页](https://developers.openai.com/api/docs/models/o4-mini-deep-research)

另一个容易错位的名词是 `o3`。公告第一项的 **o3-deep-research** 是专用研究模型；第三项同时为 **o3、o3-pro、o4-mini** 增加通用网页搜索。不能把第一项的 $10/$40 费率套给普通 o3，也不能将第三项单轮或多轮检索的选型建议解释成专用深度研究模型强弱排序。

<a id="research"></a>

## 二、同款模型声明并未消除工作流差异

### 2.1 任务的边界先在输入里建立

2025 年 2 月 2 日，OpenAI 在 ChatGPT 发布深度研究，称其基于面向网页和数据分析调优的早期 o3 变体；4 月 24 日的追加更新报告了 o4-mini 轻量路线。6 月公告把相关专门模型开放给开发者，并没有新给出 ChatGPT 与 API 的配对试验。若 ChatGPT 会先让用户澄清目标、时段、口径与输出对象，而 API 接受一条已经成形的请求，比较两个原始回答时，**任务输入本身可能就不同**。官方 Cookbook 将澄清、重写、交给研究模型列成可分开的前置阶段。两个前置阶段也不同：向用户询问能补到真实约束；改写只重排已有信息，不能把未说的地区、时期或预算猜成事实。[ChatGPT 首发及 4 月 24 日更新](https://openai.com/index/introducing-deep-research/) · [Cookbook：Clarifying Questions](https://developers.openai.com/cookbook/examples/deep_research_api/introduction_to_deep_research_api)

用一个纯示例说明其影响：「比较两版地铁公开统计」并不等于「以 2025 全年为界，比较同一城市行政区边界内、按车站进站计次的两份最终年报，版本冲突时保留更订说明」。后者决定了**用哪版、单位是什么、哪些差异应解释**。若没先声明，系统可能强力搜索两份各自正确、但地区或统计口径不同的材料，再写出一条不可比的结论。增加检索条数缓解不了这个问题；有时最省的步骤是确认研究问题中的未知变量。

### 2.2 Cookbook 是接口演示，静态文档能复核到哪里

官方目录给此 Cookbook 的原始登记日期 **2025-06-25**；公开页面目前标 **archived**，目录日期不是它的 API 上线时间，也不证明当前主分支字节等同于那天。静态 JSON 当前快照共 **31 个 cells、17 个代码 cells、0 个保存的执行输出**；有额外写在代码注释里的示意结果。没有模型使用量对象、重试日志或成本收据，因此不能从它恢复一份「实际研究的样本账单」。本文没执行安装、请求、渲染代码，也没访问示意引用中的内部文件。[官方 Cookbook 登记目录](https://github.com/openai/openai-cookbook/blob/main/registry.yaml) · [官方 Notebook 原件](https://github.com/openai/openai-cookbook/blob/main/examples/deep_research_api/introduction_to_deep_research_api.ipynb) · [Cookbook 网页版本](https://developers.openai.com/cookbook/examples/deep_research_api/introduction_to_deep_research_api)

骨架是输入研究范围 → 模型多步查找或读授权材料 → 生成若干输出项 → 从其中识别报告正文和来源。第一例用 `web_search_preview`，可选 Code Interpreter；另一例把 MCP 补充资料接到任务上。它支持的最窄结论是**这些是官方示例组合**。标题下的一句话「required」属于该例设定，不能由它推论所有历史或替代型号的一切研究都必须连接公开搜索，也不能把 MCP 与普通自定义函数、写入业务系统混为一谈。两个旧模型的历史规格页都列 **200,000** 上下文、**100,000** 最大输出，知识截止 **2024-06-01**，通用 Function calling 与 Structured outputs 标为不支持；这些不是首帖给的数。联网能补到更晚日期的具体材料，不是把模型知识截止改成同一天；「一份有标题和引用的报告」也不是强制通过任意 JSON Schema 的保证。[o3‑deep‑research 模型页](https://developers.openai.com/api/docs/models/o3-deep-research) · [o4‑mini‑deep‑research 模型页](https://developers.openai.com/api/docs/models/o4-mini-deep-research)

**工具可见度不是内部推理可见度。** Notebook 识别 `response.output` 中的 reasoning（取 `summary`）、search、代码等输出项，展示可观测的公开摘要和工具状态；它没交付全部内部思维链或检索缓存。更强的静态对照是同日 SDK：`Response.output` 的类型说明内容项数、顺序由具体响应决定。示例取 `output[-1].content[0]` 仅是样例结构，并非接口承诺；SDK 的 `output_text` 聚合能方便读文本，聚合以后若不保留原项与原段落，可能丢失原分块的引用偏移。准确的核查对象应是公开请求结果、报告对应段和工具留痕，不能给未公开推理赋予证据地位。[v1.92.0 Response 定义](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/responses/response.py) · [Notebook：Parse the Response / Inspect Intermediate Steps](https://github.com/openai/openai-cookbook/blob/main/examples/deep_research_api/introduction_to_deep_research_api.ipynb)

**预算也限制什么能被看到。** SDK 的 `max_output_tokens` 同时覆盖可见文本与推理 token；`max_tool_calls` 是同一次响应对内置工具的合计上限，不是「每个工具各有 N 次」。若报告受截断，即使计费与执行记录都在，也未必形成可用交付。历史类型允许这些字段、并披露 `incomplete_details`，但这不能推出各模型当时的服务器硬上限、超时分布或任意配置的兼容性。用不同预算比较搜索效果，就要区分成本受控下的任务成功与把预算开大以后多得的覆盖。 [v1.92.0 请求字段](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/responses/response_create_params.py) · [v1.92.0 响应状态及不完整原因](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/responses/response.py)

<a id="events"></a>

## 三、后台执行、Webhook 送达、研究验收：分别建状态

### 3.1 原始 SDK 直接给出一个同名陷阱

**两个 `response.completed` 长得不一样。** 在首发日的 SDK v1.92.0 中，流式的 `ResponseCompletedEvent` 有 `sequence_number` 和完整 `response: Response`；Webhook 的 `ResponseCompletedWebhookEvent` 有自己的 `id`、`created_at` 和仅携带响应编号的 `data.id`。两者 `type` 同为 `response.completed`，不能以字符串相同推断结构相同。HTTP 回调传来的是一个**哪个响应结束**的通知，不是报告正文或经过验收的结果。现行 webhook guide 的示例也先按响应 ID 取得结果，这和有日期的类型相互印证；公告「听事件」没有承诺把全报告放进回调体。[v1.92.0 流式事件类型](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/responses/response_completed_event.py) · [v1.92.0 Webhook 事件类型](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/webhooks/response_completed_webhook_event.py) · [官方 Webhooks guide](https://developers.openai.com/api/docs/guides/webhooks)

| 层级 | 应读的字段或观察值 | 能确立的事 | 不能拿它代替 |
|---|---|---|---|
| 接收请求 | 响应 ID、请求开始时间 | 确定需要追踪的响应 | 已跑完 / 已付费成功 / 已出报告 |
| 服务端响应 | `queued`、`in_progress` 或终态 | 是否还在等生成；终态可区分 `completed`、`failed`、`cancelled`、`incomplete` | 已送达、可重取、合格 |
| 事件投递 | 事件类型、事件 ID、对应响应 ID、接收结果 | 哪个响应发生何种终止；收到几次投递 | 完整正文、研究正确、业务只处理一次 |
| 消费者取回 | 读取到哪个响应、版本、正文及出错/未完成字段 | 结果在本应用可见、足以开始核查 | 来源具备、与任务一致、能发布 |
| 内容验收 | 主题、时间范围、关键断言与来源质量；检查的分母 | 此交付是否过既定内容门槛 | 所有类似任务都可自动验收 |

第二个独立版本检查：v1.92.0 的状态枚举共 **6** 个（2 个非终态、4 个终态），Webhook 解包类型在响应家族里正好有 **4** 个终态事件：Completed、Failed、Cancelled、Incomplete；该枚举中没有 `queued` / `in_progress` 的 Webhook 事件。不能仅订阅 completed，然后把沉默全当「还在跑」；也不要把 Batch 的同类事件误归到单条响应状态。这里读的是已发布 SDK 的类型清单，并未声称所有 2025 项目均启用了同样事件配置。[v1.92.0 响应状态](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/responses/response_status.py) · [v1.92.0 Webhook 解包类型](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/webhooks/unwrap_webhook_event.py) · [v1.92.0 failed 通知类型](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/webhooks/response_failed_webhook_event.py)

### 3.2 为什么「不再需要同步挂住」与「不会超时」不同

公告建议后台 + webhook，合理的机制是把**客户端等待连接的生存期**和**生成任务的生存期**解耦。异步不消除排队、推理、工具或结果取回的时间；通知也会失败、晚到或重复。现行 OpenAI Webhooks guide 明确：收到后尽快以 **2xx** 表示本次接收成功；非 2xx 或未及时响应会重试，最长尝试 **72 小时**、间隔按退避策略拉长；不跟随 3xx，可能出现同一事件的重复交付，建议以 `webhook-id` 识别重复。这是**现行投递文档**，6 月首帖没有给 72 小时、退避或交付率数据。它也不是「任务会运行 72 小时」「结果必可读取 72 小时」或「第 72 小时必收到」的承诺。[Webhooks：接收、重试与去重](https://developers.openai.com/api/docs/guides/webhooks) · [6 月发布建议](https://community.openai.com/t/deep-research-in-the-api-webhooks-and-web-search-with-o3/1299919/1)

从工程不变量看，以服务方事件为输入的受控应用，应先核对消息归属，再将其对一次结果归档的处理与接收重复数分开记；这仍只保证应用在定义范围内不会重复算交付，并不赋予传输绝对只投一次的性质。若接收端答复成功后自己的处理失败，API 侧可把通知视为送达，应用却仍未取到报告；反过来，报告先通过状态查询可见，回调稍后才到，不能因为回调晚就把研究重跑一次。这是用事件与响应两个身份保持一致，和重试整项研究是两回事。现行背景说明将轮询既列为替代途径，也明确应在离开 `queued`/`in_progress` 后停止等待状态变化；不能把公告「instead of polling」理解为取消所有核对路径。[官方背景模式：轮询、终态与 Webhook](https://developers.openai.com/api/docs/guides/background)

举一个**概念上**可复算的延迟例：若任务在提交后第 181 秒形成可取的终态，5 秒定时检查，从第 5 秒起，忽略网络与运行抖动，需第 **37 次**（第 185 秒）发现它，发现延迟 4 秒。更长轮询周期节约检查次数但增加发现等待；Webhook 理想情况下减少这些周期查询，仍要计算投递和消费积压。任务生成时间没有因此变短。比较「几分钟」要分别记排队、实际生成、终态到通知、通知到结果取得及验收的时间，不用一个总均值推算某一环的改善。

**数据保留属于另一份合同。** 现行数据控制页讨论默认后台窗口大约 10 分钟的临时留存、是否存储的参数及不同组织的数据控制；较新的 2h/8h 处理窗口还有自己的条件。这不是 2025 快照的留存证明，也不该直接写成「所有 API 研究开启后台必保留 X 天」或「后台一概不能用于零保留项目」。结束通知的时效与取回可用期要分别读版本与项目配置。远程 MCP 是又一个数据边界，受服务方记录与访问范围影响；只让经授权的资料进入研究，来源正文按资料核查，不当成可更改任务权限的指令。[现行 Your data：Responses 与 MCP](https://developers.openai.com/api/docs/guides/your-data) · [背景窗口说明](https://developers.openai.com/api/docs/guides/background)

<a id="search"></a>

## 四、网页搜索做了什么，与引用证明了什么

### 4.1 搜索动作、可见来源、行内引用是三层信号

首帖宣称 o3、o3-pro、o4-mini 现在能在推理过程中结合搜索。在概念上，结果可改变下一次搜索，支持从初始关键词找到同名多义、再定位对应版本。不能由这种可组合性断言更高的查全率。同期 SDK 的 `web_search_call` 给了 **search / open_page / find** 三种动作；`status=completed` 最多说明一次工具调用完成，不证明打开页面中的每个事实已核过，也不能把公开 trace 当全部过程。[首发第三项](https://community.openai.com/t/deep-research-in-the-api-webhooks-and-web-search-with-o3/1299919/1) · [同日 SDK 的网页调用类型](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/responses/response_function_web_search.py)

同日 SDK 的网页工具类型是 `web_search_preview` 或 `web_search_preview_2025_03_11`；其 `ResponseIncludable` 枚举未列 `web_search_call.action.sources`。现行 Web search guide 另说明可以获取实际查询的来源列表，通常比行内引用多，并区分 `web_search` 与 legacy preview 的过滤和外部访问控制。**当前文档里的来源列表是被这次查阅的 URL，而不是「全部可能相关文献」**；SDK v1.92.0 没列当前 include 值，只能判断历史客户端契约未以该字段承诺这一能力，不能断言服务端当时从未记录或支持列表，也不要把当前的过滤、缓存控制、查询预算反推到初版。[v1.92.0 工具标识](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/responses/web_search_tool.py) · [v1.92.0 include 枚举](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/responses/response_includable.py) · [现行官方 Web search guide](https://developers.openai.com/api/docs/guides/tools-web-search)

### 4.2 核一次注释的位置：它是链接锚点，不是证据划线

按同日 SDK 的 `AnnotationURLCitation`，公开字段包括 `start_index`、`end_index`、标题及 URL。对 Cookbook 的私有资料**示意**注释，只检查文本结构、不请求对应页面：标注位置 **237–331**，其示意行中被抽取的 Markdown 链接片段有 **94 个 ASCII 字符**，即 **331−237**。Notebook 的切片以这个位置取到链接标记，前面另打印邻近文本。这证明样例的偏移对应**输出文本中链接所在的位置**，不是被引用网页里真正载有测量的段落坐标，更不能据此直接认定相邻句有原文支撑。数字仅针对静态示意和 Notebook 的 Python 切片；不以 ASCII 样例推导 Unicode 偏移、边界包含规则或前端重新排版后的普遍坐标。[Notebook：Access Inline Citations 与 Reviewing your response，示例注释](https://github.com/openai/openai-cookbook/blob/main/examples/deep_research_api/introduction_to_deep_research_api.ipynb) · [v1.92.0 输出文本注释类型](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/responses/response_output_text.py)

以「旧版说明 15 分钟与新版公告 20 分钟」为例。URL 存在、标题可信、报告确实打开过，两份材料也都写了相应数字。但若输出说「2025 当年首发就是 20 分钟」并挂着新版链接，**链接有效、摘录正确、结论仍错**。逐条核查应分开记：是哪个来源与日期；能否读到原段；它支持整句还是只支持一个字段；样本、单位与版本匹配不匹配；是否还有重要反证未见。多个媒体转载同一份公告只是多个 URL，不能算多项独立证据。没被查阅的其他数据库、需授权的全文以及未披露的失败检索，同样不会因为引用列表长而消失。

<a id="evals"></a>

## 五、有外部实测，但不能移植成 6 月 API 的成绩

### 5.1 从短答与综合问题得到的结论更窄

2 月 ChatGPT 首发页报 Humanity’s Last Exam **26.6%**，标注有浏览和 Python 工具。其展示的一些对照明确为纯文本子集或没有同样的工具条件；后来 HLE 一手论文报告 **2,500 道公开题**及另外的保留题，而首发文字说当时的测试涵盖超过 3,000 道。后来的公开题数不是当时这一行可直接配用的分母。这仍是厂商对早期研究模型作答能力的同期证据，不能外推到 6 月两个 API 快照、原稿引用准确率，或把对比分差单归于搜索。[2 月首发 HLE 表与脚注](https://openai.com/index/introducing-deep-research/) · [HLE 基准论文 §3](https://arxiv.org/html/2501.14249)

同一首发的 **GAIA** 报 Deep Research **67.36**（pass@1）及 **72.57**（cons@64），差 **5.21** 个百分点，Level 3 则从 47.6 到 58.03。pass@1 表的三档均分 74.29、69.06、47.6 若等权是 **63.65**，并不能还原 67.36；汇总不是简单三档等权，不能用 GAIA 全集的 466 题硬反推那行成功题数。GAIA 原论文设计的是有确定短答案的多步骤任务、近似精确匹配评分；多个设置得分不等价于报告通过源文检查，更不能把多样本选择的得分当作一次 API 调用的表现。[OpenAI 首发 GAIA 表](https://openai.com/index/introducing-deep-research/) · [GAIA 原始论文 §3.2–3.3](https://arxiv.org/html/2311.12983)

4 月 BrowseComp 给了另一测量单位：**1,266 道**难找但短答案可核的问题。发布表里 GPT‑4o 无浏览 **0.6%**、加浏览 **1.9%**、Deep Research **51.5%**；作者特注 Deep Research 经过针对这类任务的训练。若假设每题只有一个二元结果且等权汇总，一位小数显示的 1.9/51.5 与 **24/1,266** 和 **652/1,266** 分别相容。这里只是在公开分母上反推**可能的计数尺度**，不是读到了原始成败向量；公开文还有每题 64 次抽样的另一套分析，不能拿来补这个表的运行条件。尤其不能据 51.5−1.9 算出 6 月中第三项「o3 加搜索比 4o 更好」的增益：专用模型、训练与脚手架同时变了。[OpenAI BrowseComp 原发布及注释](https://openai.com/index/browsecomp/) · [BrowseComp 原论文](https://arxiv.org/html/2504.12516v1)

### 5.2 报告质量与引用质量有真正不同的分母

同期 **DeepResearch Bench v1** 将 **100 个任务（中文 50 / 英文 50），22 个领域**用于评估完整研究报告；Appendix D 记 OpenAI Deep Research 的产物采集期为 **2025-04-01 至 05-08**，早于本公告。它不是 6 月 API 的同快照配对测试。作者用参考报告及动态标准作 RACE 评分，并用 FACT 判断正文断言和 URL 的配对是否被来源支持。RACE 的参考是另一系统生成的研究报告，评判由模型完成，另外有对人类评判一致性的校验。引用配对的抽取、同义去重、可读网页版本和判断器仍可能影响结果；不能把 46.98 理解为某个绝对的人类报告正确率。[DeepResearch Bench v1：§2–4、Table 1、附录 D/E](https://arxiv.org/html/2506.11763v1)

| 该研究的被测系统（按原表标签） | RACE 总体 | FACT 引用匹配率 C. Acc. | 每任务有效断言–URL 对 E. Cit. |
|---|---:|---:|---:|
| OpenAI Deep Research | 46.98 | 77.96% | 40.79 |
| Perplexity Deep Research | 42.25 | 90.24% | 31.26 |
| GPT‑4o‑Search‑Preview (high) | 35.10 | 88.41% | 4.79 |

在该定义下，OpenAI 行每任务比 Perplexity 多 **9.53** 对成功匹配，同时引用匹配率低 **12.28** 个百分点。若表按完整的 100 个任务计，则 40.79 对应合计约 **4,079** 个通过的去重断言–URL 对，**不是 4,079 份独立出处**。附录 E 的 C. Acc. 先在每份报告算「获支持配对 / 被判配对」，无配对按 0，然后各任务等权平均。E. Cit. 是对获支持配对数作任务均值。二者的分母关系不同。例如报告 A 支持 1/1、B 支持 40/80，任务均匹配率 **75%**，全体配对一起算却是 **41/81≈50.62%**，每报告平均有效配对数仍是 **20.5**。因此不能用 40.79÷0.7796 反推出原表平均引用量，再把它拿去评估其他模型。同一份报告也可能 100% 的引用都对，却漏掉决定性的反例。这种方法提供有来源的质量观察，但仍需另外测**必需证据覆盖率**和**无引用的断言**。[DeepResearch Bench Table 1、§3.2、Appendix E 公式（4）–（6）](https://arxiv.org/html/2506.11763v1)

<a id="cost"></a>

## 六、首发报价可直接重算；每份合格报告的成本不能从它还原

公告第一项与第三项给两种单价。第一项的数字是**指定研究模型的文本输入/输出价格**，第三项是**工具调用次数的价格**。按公告在 2025‑06‑26 公开的单位：

| 类别 | 原帖费率 | 可直接计算的单位 | 不能直接算的单位 |
|---|---|---|---|
| o3-deep-research | $10 / $40（输入 / 输出，各每 100 万 token） | 已知文本用量的基础价格 | 一份典型研究报告实际多少 token |
| o4-mini-deep-research | $2 / $8（输入 / 输出，各每 100 万 token） | 同口径文本用量的基础价格 | 相同任务、相同质量需要多少重试与审阅 |
| GPT‑4o / GPT‑4.1 网页搜索 | $25 / 1,000 次工具调用 | 每次工具调用 **$0.025** | 该次请求总价或每个有效来源的价格 |
| o 系列推理模型网页搜索 | $10 / 1,000 次工具调用 | 每次工具调用 **$0.010** | 总费用、达到同质量所需调用次数 |

o 系列工具费用在这一报价下较另一类低 **60%**，换算差为每次 **$0.015**。网站现行 Pricing 把非 preview、推理 preview、其他 preview 明分三行：前两行搜索内容 token 按模型费率，其他 preview 搜索内容免费；另有个别模型的固定内容计费规则。它说明为什么单看工具项会漏掉搜索内容的成本，**不证明该页今天所有细则都在 6 月首发每个模型与工具组合已同样适用**。模型规格页列为历史价的缓存输入 $2.50 与 $0.50 同样不在公告正文；不能用旧文章报价向已下线模型估现在购买费用。[6 月原始费率](https://community.openai.com/t/deep-research-in-the-api-webhooks-and-web-search-with-o3/1299919/1) · [现行工具价格表的版本区分](https://developers.openai.com/api/docs/pricing) · [o3 / 缓存输入模型页](https://developers.openai.com/api/docs/models/o3-deep-research) · [o4-mini / 缓存输入模型页](https://developers.openai.com/api/docs/models/o4-mini-deep-research)

把账本拆开可以避免重算：普通非缓存输入、缓存输入、输出（其中可含 reasoning token）、若另计的搜索内容及可收费工具次数。v1.92.0 SDK 的 `ResponseUsage` 把 `reasoning_tokens` 放在输出明细、`cached_tokens` 放在输入明细；不应把细目再当成独立总量加一遍。同理，若实单已把检索 token 纳入输入计价，就不能重复加检索项；若旧轨迹无明细，也不要假设没有搜索内容成本。开启 Code Interpreter 等工具时，还要核当时适用的其他价格条款，不能借现价补算历史。[历史 ResponseUsage](https://github.com/openai/openai-python/blob/v1.92.0/src/openai/types/responses/response_usage.py) · [官方价格口径](https://developers.openai.com/api/docs/pricing)

**合成算例，不是收据。** 给一份任务设普通输入 100,000、另有 40,000 搜索内容按普通输入费计（两桶不重复），输出 20,000（例如含 12,000 推理 token），无缓存，假定两种模型的 30 次搜索均适用原帖的 **$0.010**。则 o3‑deep‑research 的条件账单是 **1.40+0.80+0.30=$2.50**，o4‑mini‑deep‑research 是 **0.28+0.16+0.30=$0.74**，比例约 **3.38 倍**，不是文本费率的 5 倍。若只比较工具项每次省 $0.015，且新增检索内容按每百万 $10 计，一次多 **1,500 token** 就抵消这项差价；这是保持其他费用不变的边界值，不是对真实请求账单的估计。应用里最终应将**所有付费尝试**作为成本分子，以经协议核查过的交付数为分母；失败尝试、截断和反复补证不能从账本消失。

<a id="design"></a>

## 七、该怎么检验发布承诺：三种对照，各据一条证据线

**一，交付链的可靠性。** 问题是通知是否减少「响应明明可取但应用没发现」与同步等待连接中断，而不是模型答题是否变准。只考察已提交的同一批任务，分别给提交、进入终态、收到通知、取回正文、保留可查证副本记时；按**唯一响应**计可取回率，按**唯一事件**计通知送达与尾延迟，收包次数另作运营分母。比较纯状态查询与事件通知辅助时，用同一批响应记录可先离线对齐观察差，只改变发现渠道，不重跑模型。窗口要足够覆盖归档、延迟抵达和未完成；如果只统计 completed 事件，就不能估计未结束和失败的总比例。遇到相同记录重复出现，不把重传当第二份研究。公告没有提供这种分母，不能量化其可靠性收益。

**二，检索与证据收集。** 取有公开历史版本且答案稳定的普通任务（例如公开交通统计、图书馆历年馆藏报告），固定截止时间、可用来源清单、访问范围、成本或时间预算。在等约束下比较普通搜索回答与多步研究，再区分做的是「换模型」「换前置澄清」还是「换工具」。每篇报告盲查三件事：

- **引证支持**：已配对的断言有多少确由原段支持，注明〈版本、单位、样本〉是否相合。
- **覆盖**：预先列出的必查主题、关键来源与实质反证有多少被找到并正确使用。分母是任务事先定义的必需项，并非现有引用数。
- **面向判断的有效性**：答案能不能在指定范围内下结论；若证据不够，是否指出不可比较或不能判断。看主要无引证断言的漏报、错误结论和需要人为补证的次数，不能用引文格式或篇幅代替。

这种设计可以区别「被查到的链接审得准，但遗漏多」和「链接很多，引用支持稀薄」。实证数据最好同时报告任务等权与断言–URL 对加权、分主题与截止期变化，避免一个长文以数十个引用淹没其他任务。

**三，用户目标是否被正确接住。** 对原始模糊问题、仅改写问题、取得用户补充再研究三组作同任务对照。评判先看声明的目标、时间和覆盖是否与用户需要一致，再看依据匹配；让澄清用时单列。若差距主要来自更合适的输入，不能只换个更贵模型就算解决。若文档检索覆盖不足，但报告提前表达不确定并指出缺的证据，业务上可能比一篇「看似确定」的报告更好。技术对照的目标是定位这个瓶颈，不是争一条更好看的通用排行榜。

最小可验收数量例（**虚构、未运行**）：100 个已经受理的研究中，92 个达到 completed，90 个得到可核的完整输出，72 个通过事前的研究验收。端到端验收是 **72/100=72%**；若只抽到报告的人来看，验收变成 **72/90=80%**；若售后只报告已结束任务的成功，会遗漏研究中不同环节的淘汰。一般地，相对于同一批受理任务，完整交付率可写成「到达指定服务端终态 × 在此前提下取回完整结果的比例 × 在此前提下通过内容验收的比例」。这是条件概率的分解，不假设各环节独立。无论比较成功、延迟或价格，都先说明是在哪个分母上观察到的。

<a id="audit"></a>

## 八、证据卡与离线复算

| 待归档的结论 | 可重查锚点 | 证据边界 |
|---|---|---|
| 6 月 26 日的三个并列发布 | 首帖元数据；SDK v1.92.0 的 Feature 说明；更新日志有 Jun 24 标签但快照同日 | 定的是公告与版本记录，不是逐账号可用性 |
| 流式完成和回调完成同名、不同结构 | 同版本两个 `response.completed` 类型，前者带 `response`、后者带 `data.id` | 回调未携带整份报告，也不构成交付或质量 SLO |
| 引用注释可以定位，但不能代替核查 | Cookbook 注释 237–331 的 94 字符链接片段；SDK 注释起止字段 | 所在位置是报告文本的索引，不是原始资料中的证明坐标 |
| 可用的公开能力数据有其他实验单位 | 2 月 GAIA pass@1/cons@64、4 月 BrowseComp、DeepResearch Bench 4–5 月采样 | 不是 6 月两个 API 研究快照，也不是普通 o3 对 GPT‑4o/4.1 的受控检索对照 |
| 发布价有确定算术，实际每份费用未知 | 25/1,000 与 10/1,000；文本标价、SDK 用量明细、现行版本价格表互证 | 缺同批原始通话账单、可收费检索量、失败、重试、评审和人力 |
| 模型生命周期终结 | 2026-04-22 通知，2026-07-23 两组别名和快照下线；两独立模型页文字 | 旧接口、功能、费率和研究能力不自动继承到建议替代模型 |

以下代码仅计算已列公开数字及两个例子，不访问网络，不执行作者 Notebook，不模拟模型、检索工具或外部事件。

```python
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from math import ceil

# GAIA 首发表：三档简单宏平均并非作者的 Avg.。
assert round((74.29 + 69.06 + 47.6) / 3, 2) == 63.65
assert round(72.57 - 67.36, 2) == 5.21

# BrowseComp：给定满样本、等权且仅一次二元判断时的相容计数。
def candidates(score, n=1266):
    return [k for k in range(n+1)
            if (Decimal(100)*k/n).quantize(
                Decimal('0.1'), rounding=ROUND_HALF_UP) == Decimal(score)]
assert candidates('1.9') == [24]
assert candidates('51.5') == [652]

# FACT：任务平均的精度与合并断言–URL 对的精度不同。
assert 100*(1/1 + 40/80)/2 == 75
assert round(100*41/81, 2) == 50.62
assert round((1+40)/2, 2) == 20.50
assert round(90.24-77.96, 2) == 12.28
assert round(40.79-31.26, 2) == 9.53

# 静态示意注释长度、轮询模型及公告费率换算。
assert 331-237 == 94
assert (ceil(181/5), ceil(181/5)*5-181) == (37, 4)
assert round(1 - (10/1000)/(25/1000), 2) == .60
def example_cost(input_rate, output_rate):
    return Decimal(input_rate)*Decimal('.14') + Decimal(output_rate)*Decimal('.02') + Decimal('.30')
assert example_cost(10, 40) == Decimal('2.50')
assert example_cost(2, 8) == Decimal('.74')
assert (date(2026,7,23) - date(2026,4,22)).days == 92
print("Historical rates, GAIA, BrowseComp, FACT and delivery examples: arithmetic checked.")
```

**余下的证据缺口。** 6 月原帖没有逐任务成功率、版本一致的端到端对照、平均及长尾延迟、回调到达或重复分布、完整用量、当时的逐项目限额；也没有准备足够的材料证明 API 与 ChatGPT 两入口检索或证据质量相同。相关论文和文档可以校准怎么问，不能给这些未知量填数。最稳妥的历史结论是：发布把研究请求、事件发现与证据落位分成了可观察部件。要让输出有研究效力，仍需在任务约束下检查资料是否覆盖、归因是否成立，以及整个结果有没有实际到达并通过验收。
