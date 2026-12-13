# Introducing the Model Context Protocol —— 模型上下文协议介绍

> ID: MK-20261123-LR-022 · 版本：v2.0 · 创建：2026-11-23 · 更新：2026-12-13
>
> 主文：[Anthropic 产品公告，2024-11-25](https://www.anthropic.com/news/model-context-protocol)。主读版本：[2024-11-05](https://modelcontextprotocol.io/specification/2024-11-05)；回查首发附近的规范、客户端表和服务器目录，再用后续版本检验哪些推论今天仍成立。版本对照止于 [2026-07-28 正式规范](https://modelcontextprotocol.io/specification/2026-07-28)；生态数字另标统计日期。
>
> 方法：PaperMods 0.5.6 · Understand / Audit / Cards。下文区分公告陈述、规范要求、产品自述、文件复核与教学假设。只查公开静态材料，不运行模型、客户端、服务器或项目代码；没有把示例记成真实执行记录。

**MCP 公布当天，Zed 和 Sourcegraph Cody 都被列作支持它的开发工具，却没有一项共同打勾的可选功能。** [当天的客户端支持表](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/4cee64bb2d92fecb4906bfabde824bdb68824243/clients.mdx?plain=1#L8-L15)中，前者勾的是 Prompts，后者勾的是 Resources。它们都能把原本散落在聊天框以外的东西带到用户面前，但把一套只提供提示模板的服务从前者搬到后者，并不能据此期待同样的入口。

这个差异恰好解释了开放协议能做什么。MCP 把“**双方如何描述和交换所需内容**”从每一对应用的私有约定中拆出来。它不替应用决定取哪份数据，不承诺同名概念有相同含义，也不负责把两个比率合成一个正确的统计量。后文会让两间自习室的数字走一遍这条路：消息都可以完全符合规范，答案却可能是 **45% 或 60%**。差别在协议以外。

**跳读**　[首发到底交付了什么](#launch) · [版本考古](#date) · [架构与协商](#roles) · [三类接口](#primitives) · [只读算例](#rooms) · [规范交叉核对](#audit) · [传输与授权](#change) · [无会话后怎么协作](#modern) · [生态数字](#evidence) · [复习与来源指纹](#cards)

<a id="launch"></a>

## 1　按公告本身的论证顺序读

### 1.1　作者把障碍从模型参数移到数据接口

[开篇三段](https://www.anthropic.com/news/model-context-protocol)并没有比较两代模型。它先让读者接受一个现实：再强的语言模型，也无法凭空知道某个团队今天修改了什么。随后把障碍往前推一步：若每个应用为了取得同一份资料，都要单独适配相同的外部系统，增加一个数据源会同时增加好几处工程工作。最后才提出统一协议。

这中间有三个不同的问题。**没有资料**时，最有用的动作可能是让应用拿到它；**有多份资料**时，难点变成检索、时效和冲突；**拿对了资料**之后，仍要判断模型是否理解了它。MCP 主要改变第一个问题的接入方式，也给第二个问题提供发现和读取手段。它不规定索引、召回排序、上下文取舍、长期记忆，也不更新模型参数。把可读材料交给模型和让模型学会一条知识，时间尺度与验证办法都不同。

首发附近的[规范总览](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/_index.md)明确提到 Language Server Protocol 的启发。[Zed 同日文章](https://zed.dev/blog/mcp)给了更具体的类比：不必让每种编程语言分别为每款编辑器重写一层通用服务。这里可迁移的思想是**找到值得复用的分界线**。语法检查器仍须懂具体语言，资料服务器仍须懂具体资料；能共用的是外层交互约定。

### 1.2　产品段、伙伴段、路线图段分别证明什么

| 公告落点 | 当时可核的内容 | 证据停在哪儿 |
|---|---|---|
| 发布清单 | 规范与 SDK、Claude Desktop 连接本地 MCP 服务器的产品支持、开放的服务器仓库，合计三项 | 第一项是契约与开发库，第二项是一个消费方，第三项是可供参考的实现。不是三个协议层，也不是三项性能实验 |
| 开发体验 | 举出 Google Drive、Slack、GitHub、Git、Postgres、Puppeteer；称 Claude 3.5 Sonnet 能较快搭建服务器 | 六个是例子。没有给定需求、时间起止、一次通过率、维护成本或人工对照 |
| 早期使用者 | 公告把 Block、Apollo 写成已有集成，把 Zed、Replit、Codeium、Sourcegraph 写成在合作推进的平台 | 不能相加成六个同等上线、覆盖全功能的生产客户。Block 技术负责人 Dhanji R. Prasanna 的引语说明参与意愿，不是结果表 |
| 应用前景 | 编程助手可取得更相关的资料，设想跨工具保留上下文、减少反复尝试 | 未给同模型、同任务、同资料可见范围下的尝试次数或正确性。跨工具连续性还需要主机选择、保存和转交信息 |
| Getting started | 公告称当时所有 Claude.ai 套餐可在 **Desktop** 连接；Claude for Work 可先做本地测试。组织级远程生产部署工具包用的是将来时 | 产品范围不能扩大为所有终端、所有托管方式或今天的套餐承诺；规范写有网络传输，也不等于某个产品已经交付远程管理 |
| 开放社区 | 安装现成服务器、照入门资料做实现、参与贡献，是三种参与路径。文末将创建工作归于 David Soria Parra 和 Justin Spahr-Summers | 创建者、网页署名、后来的项目治理是三件事。页面没有另列个人作者；后来的基金会不应倒填为首发方 |

对应位置：[主文 Model Context Protocol、Getting started、An open community](https://www.anthropic.com/news/model-context-protocol)；[同日开发文档入口](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/4cee64bb2d92fecb4906bfabde824bdb68824243/introduction.mdx)分列 Python 与 TypeScript 的首个服务器教程，[服务器仓库当日说明](https://github.com/modelcontextprotocol/servers/blob/d82412122134a85e8044ba31df1254a18b0ecf31/README.md?plain=1#L1-L20)也分别指向两种 SDK。SDK 是对规范的一种封装；实现了同一规范不要求共用同一份库。公告的“规范与 SDK”链接实际指向[项目组织](https://github.com/modelcontextprotocol)，不是锁定日期的协议文件。

### 1.3　数一次目录：六、十、十四为什么可以同时成立

以 [2024-11-25 的服务器提交](https://github.com/modelcontextprotocol/servers/commit/d82412122134a85e8044ba31df1254a18b0ecf31)为固定截面，分别看公告举例、[README 的 Featured Servers](https://github.com/modelcontextprotocol/servers/blob/d82412122134a85e8044ba31df1254a18b0ecf31/README.md?plain=1#L7-L19)和 [src 直接子目录](https://github.com/modelcontextprotocol/servers/tree/d82412122134a85e8044ba31df1254a18b0ecf31/src)。以下是读者按名称作的集合核对，不是运行验证。

| 分组 | 目录名 | 数目 |
|---|---|---:|
| 公告和精选名单都有 | gdrive、github、postgres、puppeteer、slack | 5 |
| 公告有，精选名单没有 | git | 1 |
| 精选名单有，公告六例没有 | brave-search、fetch、filesystem、google-maps、memory | 5 |
| 上面两份名单都没有，目录有 | everything、sentry、sqlite | 3 |

所以公告是 5＋1＝6，精选是 5＋5＝10，目录是 5＋1＋5＋3＝14。**Git 与 GitHub 不能合并，Postgres 与 PostgreSQL 则是这里同一项的两个写法。** 六例均能对应到目录，但“目录存在”弱于“可安装”，后者又弱于“在指定客户端完整可用”。仓库还自述包含社区贡献，不能把 14 写成经过同等级验证的官方托管服务数。

### 1.4　最有用的反事实：对接工作真的从乘法变成加法吗

设有 H 种主机应用、S 种资料服务。假如每一对都要单独实现，共有 H×S 个适配关系。若所有主机只需各实现一次公共消费端，每个服务只需各实现一次公共提供端，适配端数是 H＋S。举个**自设的稠密网络**：3 种主机、4 种服务，12 对变成 7 个端。少了 5 个实现单元，前提是接口覆盖、复用程度与“一个实现单元”的代价都可比较。连计数本身也只在 (H−1)(S−1)＞1 时严格减少。

反过来，原本只需要 4 条连接，要求所有 7 个端都改造就未必划算。即便通用层已经写好，12 对上的界面、权限、内容表示和回归检查仍可能各不相同。**协议改变了重复工作发生的位置，不能从 12 和 7 算出工期或可靠性。** 这解释了为什么下文要去看兼容矩阵，而不只数服务器。

<a id="date"></a>

## 2　先把四个“日期”拆开

公告标注发布于 2024-11-25，当前页面结构化元数据的 `dateModified` 为 2026-10-06。没有逐字修订史可据此判定哪段发生变化。更关键的是，**当时消息里自报的协议日期是 2024-11-05**。按[历史版本规则](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/versioning.md)，日期标识最近一次向后不兼容的变更，兼容性修订可沿用同一标识。需要分别记录协议版本、对外宣布日、文件提交日与当前网页更新时间。

| 要回答的历史问题 | 本文固定的证据 | 选择原因 |
|---|---|---|
| 公告所指的那代协议长什么样？ | 沿[历史规范线](https://github.com/modelcontextprotocol/modelcontextprotocol/commits/0d63bea927001bedf3be3e59be735c979ba0aacb/?since=2024-11-01&until=2024-11-25)回到 [9d3c21d，提交记录为 11 月 24 日](https://github.com/modelcontextprotocol/modelcontextprotocol/commit/9d3c21d9a9384c080ae7de308a6f8116bbf2c801)；查 [schema.ts 第 8 行](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L8)和[初始化请求与响应](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/lifecycle.md?plain=1#L53-L103) | 常量、请求、响应三处均为 2024-11-05；例子里的 1.0.0 是客户端或服务器实现版本。此为能定位的邻近快照，非当天网页逐字存档 |
| 公告日文档如何写产品与示例？ | [文档 4cee64b](https://github.com/modelcontextprotocol/modelcontextprotocol/commit/4cee64bb2d92fecb4906bfabde824bdb68824243)、[服务器 d824121](https://github.com/modelcontextprotocol/servers/commit/d82412122134a85e8044ba31df1254a18b0ecf31)，均为 11 月 25 日的提交 | 两者和上一行不是同一棵目录，不拿今天的列表冒充当日兼容性 |
| 直接下载同名标签能还原当日吗？ | [标签索引](https://github.com/modelcontextprotocol/modelcontextprotocol/tags)中，`2024-11-05` 指向 [0d63bea](https://github.com/modelcontextprotocol/modelcontextprotocol/commit/0d63bea927001bedf3be3e59be735c979ba0aacb)，目标提交为 2025-01-03；`2024-11-05-final` 指向 [4823482](https://github.com/modelcontextprotocol/modelcontextprotocol/commit/48234828288ec5e5011398f17b8736f61645f130)，目标提交为 2025-03-26 | 这里报的是目标提交的时间，**不是打标签的时间**。两个快照已包含首发后的修改，见第 6 节 |
| 复习时应拿哪一份判断新行为？ | [现行版本标记](https://modelcontextprotocol.io/docs/2026-07-28/learn/versioning)、[2026-07-28 发布文](https://blog.modelcontextprotocol.io/posts/2026-07-28/)与[固定提交 5f5440b](https://github.com/modelcontextprotocol/modelcontextprotocol/commit/5f5440bb26a62e2cf3440b92da5a667efa03b267) | 只将正式规范及其变更与历史版本对照，不用草案、候选版或会滚动变更的 latest 链接推断旧行为 |

项目[两周年时间线](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)也把公开启动与 2024-11-05 这版联系起来。但历史标签里还有更早的日期，不能将“配合公开启动的版本”写成“此前没有过规范”。[整理后的历史站点](https://modelcontextprotocol.io/specification/2024-11-05)适合查概念；当目标是核对当时一个例子究竟写了什么，优先看固定提交。

<a id="roles"></a>

## 3　把公告的“双向连接”拆开看：一张拓扑图、两种方向、三条消息

### 3.1　谁真正看见完整问题

公告把应用简称为客户端。打开历史[架构原图及角色说明](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/architecture/_index.md?plain=1#L10-L71)，图里有一层容易被这句简称省掉的结构。下面按原图重排，箭头仅表示对应关系：

~~~text
一个应用进程 Host
  ├─ Client 1  ── 本地 Server 1（文件与 Git）── 本地资料 A
  ├─ Client 2  ── 本地 Server 2（数据库）   ── 本地资料 B
  └─ Client 3  ── 远端 Server 3（外部接口） ── 远端资料 C
~~~

**主机 Host** 有用户界面、模型入口和完整任务背景。它负责创建客户端、安排连接、汇合不同来源，执行用户的选择与访问策略。例如要比较两处记录，主机可以只把两份相同时间点的统计摘要放在一起，不必让两个来源交换所有原始记录。

**客户端 Client** 是主机内面向某个服务器的协议端。按这一代架构，每个客户端实例对应一个隔离的服务器会话，负责版本与能力交换、消息配对、订阅。图中的 1∶1 说的是一个客户端实例面向哪个服务器，不能倒推出一台共享服务器在全世界只服务一个用户。

**服务器 Server** 把所掌握的资料或计算包装成可发现的接口。它不是模型本身，也不等于下面的数据库。一个运行在本机的服务器仍可能面向远程来源，另一个只读本机资料的服务器也不决定主机是否把选中的片段交给外部模型。传输位置、数据位置和推理位置需要分开记录。

这张图最重要的地方是**没画出的线**。服务器之间没有默认的互访关系，也没有从服务器直达整段会话的通路。历史文档把隔离和最少上下文列为设计原则，要求主机承担执行责任；[总览的实施说明](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/_index.md)也承认协议本身不能强制落实这些原则。因此，“模型看到了两份资料”与“资料 A 的提供方看到了 B”是完全不同的命题。

### 3.2　先认消息，再看箭头

[历史基础规范](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/_index.md)把底层消息和生命周期列为必需，其他组件按需要采用。消息沿用 JSON-RPC 2.0。一次请求有方法名和用于配对的标识；成功响应带同一标识与结果，失败响应带错误对象；通知没有请求标识，不要求回一条响应。[当时的类型文件](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L53-L109)将请求标识写作字符串或数字，容器里另有协议层的 `jsonrpc`。这个 2.0 既不是 MCP 日期，也不是某款产品的版本。

读[架构的第二张时序图](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/architecture/_index.md?plain=1#L111)时可以用这三种消息拆解三段循环：

1. **正向**：用户或模型提出需要，主机交给客户端，客户端向服务器请求某项内容，结果回到主机。图里最后是更新界面**或**返回给模型。前者已经是有效的应用行为，并非所有结果都要送去生成。
2. **反向**：这代服务器也可以请具备相应能力的客户端代为请求一次模型生成。请求先回到主机，由主机控制模型交互。服务器并没有因此获得用户当前对话的所有权。
3. **通知**：一方告诉另一方某事改变，不以得到业务结果为目的。图把它们另画成一段循环，恰好能解释为何看到一条“有变化”不能直接说已经拿到了新数据。

这里的两个方向有具体的历史含义。到 2026 年，补要信息的需求还在，但独立发起请求的权力和消息走法已变，不能拿这个时序图说明新协议。

### 3.3　会话如何建立：第三条不是第二个请求

读[早期生命周期图和例子](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/lifecycle.md)，再核对[类型定义](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L148-L251)。一次正常初始化只需区分下列三条协议消息：

| 先后 | 发送者与类型 | 它补全了哪块信息 |
|---|---|---|
| ① | 客户端发 `initialize` 请求 | 自己支持的一版协议、客户端能力、实现名和版本。例子里客户端提供根目录信息和模型采样能力 |
| ② | 服务器返回匹配的响应 | 同意或另报一版、服务能力、实现信息；可有补充使用说明。例子里资源支持变更订阅和目录通知，提示与工具可通知列表变化 |
| ③ | 客户端发 `notifications/initialized` 通知 | 告诉对方自己准备好了；它没有独立的请求标识，不应期待一条第四消息充当协议确认 |

为什么不是双方各报一个最新日期后取较小值？客户端必须先提自己支持的一版，通常是它的最新版；服务器若支持必须照原样回应，否则答复另一受支持版，通常取自己的最新版。客户端若不支持答复的版本，按当时文档应断开。日期并不编码一个连续的支持区间，流程也不是自动求交集的算法。

**一个静态反例。** 假设甲支持 2024-11-05、2025-11-25，乙支持 2024-11-05、2025-06-18。甲报自己支持的较新日期 2025-11-25，乙依自身最新可用版回 2025-06-18。甲不能按这一答复继续。双方其实还有 2024-11-05 这一共同版，说明“这一轮谈不拢”不等于“没有任何共同版”。这是用三版都采用的旧式顺序作的构造，不代表某两款产品的真实支持表。[2025-06 生命周期](https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle)、[2025-11 生命周期](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle)可交叉核对。

早期规范建议在初始化响应到来前客户端除连通性检查外先不发普通请求；服务器在收到就绪通知前也有对应限制，留出连通性检查和日志的例外。结束依靠底层传输收尾，不另定义通用 shutdown 请求。**建立会话是强制项；这并不让每个可选功能都变成强制项。**

### 3.4　“支持某项能力”为什么不是两边各报一张同名清单

初次见到 `capabilities`，很容易写成“客户端列表 ∩ 服务器列表”。但在[原版的两个类型](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L188-L258)里，客户端报 `roots`、`sampling`，服务器报 `resources`、`prompts`、`tools`、`logging`，双方另有实验性扩展入口。两个集合本来就负责**相反方向的供给**。消费资源的客户端无需用一个同名的客户端供给字段来反向提供资源。

因此要把下面几个问题分开：

- **接口存在吗？** 目标端声明支持某一类能力。
- **有想要的对象吗？** 目录还能为空，或者当前可见的项目里没有目标。能列出资源不代表有昨天那一份。
- **应用会用它吗？** 主机是否实现了该入口，能否理解返回内容，用户是否希望采用它。
- **这一次允许吗？** 能力声明不替代授权、数据范围和用途限制。能读给用户看，也不自动等于同意转交给另一个系统。

最小例子是资源能力里的两个可选开关。[原文](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/server/resources.md)把 `listChanged` 与 `subscribe` 分开：前者管目录成员变化，后者管订阅具体条目。二者单独有无共有 2×2＝4 种，不含根本不支持资源的情况。新增“C 室”影响目录；“B 室今天从 9 人改为 12 人”可以只改内容、不改目录。只会刷新目录的应用，即便每次都按规格接收通知，也可能仍显示 B 的旧值。

<a id="primitives"></a>

## 4　资源、提示、工具：相同的一句话，可以走三条不同的路

[原始控制关系表](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/server/_index.md)把资源称作应用主导、提示称作用户主导、工具称作模型主导。这里的“主导”描述典型的选择发起方式，**不是权限等级，也不是强制某一种界面**。不妨把以下三个对象都命名为“自习室占用情况”，只看点开后得到什么。

| 原语 | 目录告诉你什么 | 选中后返回什么 | 谁还要做决定 |
|---|---|---|---|
| Resource · 资源 | 当前能找到哪些记录、各用什么标识读取 | 内容块，例如两个计数及其时间 | 主机挑选版本、决定是否附入上下文 |
| Prompt · 提示 | 可以选哪种任务模板、需要补哪些参数 | 一组已经按参数填写、带角色的消息，可含资料 | 用户选择用途，主机决定如何展示或交给模型 |
| Tool · 工具 | 可请求哪些计算及其输入约束 | 此次计算的结果或业务错误，例如按总座位数加权的占用率 | 主机决定是否准许；调用方检查统计口径与结果 |

### 4.1　资源：看到目录和取得正文是两次不同的观测

[Resources 的原图与例子](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/server/resources.md)按发现、访问、订阅、更新分段。`resources/list` 返回描述：URI 是标识，name 是名称，还可附说明和媒体类型。`resources/read` 指明 URI，响应的 `contents` 是数组，可以是文本或以编码表示的二进制内容。能解析一个文本块不代表取到了全部内容；能看到标题也不代表正文可读。[原始结构](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L321-L369)把目录对象和内容数组分成两套结果。

还有一个常被混淆的入口：`resources/templates/list` 列出**参数化的资源地址**。若自习室有按日期组织的历史值，地址模板说明怎样定位某天的记录；它不会帮人写“请解释今天相比昨天的变化”这条消息。后者是提示模板。两者都能带参数，但一个生成定位符，一个生成对话材料。

看原图最后三根箭头：收到 `notifications/resources/updated`，接着客户端重新读，服务器才回新内容。通知指示旧观测可能失效，不是新内容本身。若关注的是集合而非元素，应看 `notifications/resources/list_changed` 并重查列表。两种变化常同时发生，协议并未让它们互相替代。

### 4.2　提示：取得问题的表达形式，不等于得到了答案

[Prompts](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/server/prompts.md)先展示 `prompts/list`，后展示 `prompts/get`。前者可列出参数名称、说明和是否必填；后者按名称和可选字符串参数映射取得 `messages`。按[首发附近定义](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L515-L615)，消息的角色可以是 user 或 assistant，内容可以是文本、图像或嵌入的资源。即便模板返回一条 assistant 角色的示例，也不能据此把它当成本轮模型刚生成的回答。

这个结构解释了开篇的 Zed 现象。用户选用一条编辑器命令，模板把数据库结构等背景带进会话，**交互效果上**是在取资料，**协议入口上**却可以走 Prompts。看到对话里出现了数据，无法仅凭画面断言应用执行了 `resources/read`。同样，能用模板也不等于服务器能替用户发起模型采样。

### 4.3　工具：收到响应与完成任务不是一个成功率

[Tools 时序图](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/server/tools.md)把发现、模型选择、调用、处理结果分成四步。`tools/list` 暴露名称、说明和输入结构；`tools/call` 才带着名称与参数请求具体计算。在[当时的类型](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L628-L699)中，输入约束是对象形状，调用的参数值不只限于字符串。结果以 `content` 数组返回，可有 `isError`。不能把后来才出现的专用结构化输出字段写进这张首发图。

把成功分成三层，就能避免评估时偷换分母：

1. **消息成功**：请求得到了匹配的标准结果，而不是 JSON-RPC 错误。例如目标工具名不存在，早期规范示为协议错误。
2. **计算成功**：一个格式正确的结果仍能用 `isError: true` 表达本次业务未办成。例如所选时刻没有有效的容量数据。若把它计入“拿到结果即成功”，会高估可用性。
3. **任务正确**：工具完全可以成功算出两个比例的等权均值，而用户问的是所有座位中被占的份额。前两层均成功，第三层仍错。

原版错误章节把参数问题分列在不同例子里；[2025-11 的修订说明](https://modelcontextprotocol.io/specification/2025-11-25/changelog)又明确了输入验证失败的工具级处理。跨版本统计时要先固定错误分类。工具“通常由模型挑选”也不意味着模型能自行批准一项操作；原图画了选取过程，许可与用途仍由外围应用落实。

### 4.4　反方向的两个入口：根目录与采样

[Roots 原图](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/client/roots.md)中先发请求的是服务器，客户端返回获准表示的工作区列表；原版要求根用 file URI 表示。若客户端支持列表变化通知，方向反过来，服务器据此再取列表。它与资源不同：**根提示服务器工作范围在哪里，资源由服务器告诉客户端有哪些内容可读。** 声明一个范围也不等于操作系统已替程序实施了隔离。

[Sampling 的四泳道图](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/client/sampling.md)值得把中间两次停顿读出来。服务器发出生成请求，客户端可在交给模型前让用户查看、修改或拒绝；生成后又可在交回服务器前让用户查看或修改结果。第一次回答“这段内容可否给模型”，第二次回答“模型生成的哪些内容可否给这个来源”。服务器能表达成本、速度、能力偏好及模型提示，实际选择在客户端一侧。图给的是一种人工参与的示范，不是规定所有产品都弹出两个相同的窗口。

### 4.5　不显眼的辅助机制，决定怎样读一份记录

| 历史原文 | 能读到什么 | 不能顺推什么 |
|---|---|---|
| [分页 Pagination](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/server/utilities/pagination.md) | 服务器决定页大小，下一页靠不透明游标续取，不能从游标推页号 | 第一页不满某个自定长度不代表结束；分页也不保证多页处于同一业务快照 |
| [参数补全 Completion](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/server/utilities/completion.md) | 可对提示参数、资源地址变量给候选，每次最多 100 项 | 不是模型生成答案的 sampling，也不是全库恰好 100 个值 |
| [连通性 Ping](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/utilities/ping.md)、[进度 Progress](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/utilities/progress.md) | 一次应答可表明对端响应；请求方可提供关联标记，若发送进度则数值须递增，总量可未知 | 收到应答不能证明有目标数据；进度值 50 没有总量就不一定是 50% |
| [取消 Cancellation](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/utilities/cancellation.md)、[日志 Logging](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/server/utilities/logging.md) | 取消是通知，可能与正常响应交错；旧版允许按级别选择日志。这些都与任务结果分离 | 取消不是回滚证明，日志不是任务的正式响应；也不能靠条数反推出完成数 |

<a id="rooms"></a>

## 5　只读纸面实验：所有消息都对，为什么最后会差 15 个百分点

这是**自造数据的反事实比较**。假想一台电脑内已有两张只读统计卡，没有人员身份信息；一个主机通过一个协议客户端面对一个资料服务器。这里不访问真实文件，不发请求，也没有让模型实际回答。问题是：“09:00，两间自习室的所有可用座位合在一起，有多少比例已被占用？”

| 同一时刻，同一修订 r1 | 已占座位 | 可用座位总数 | 该室占用率 |
|---|---:|---:|---:|
| A | 9 | 10 | 90% |
| B | 9 | 30 | 30% |

### 5.1　先写出不依赖协议的判据

从全部座位中均匀抽一个，所问概率为 (9＋9)/(10＋30)＝18/40＝**45%**。先均匀抽一间房，再在该房均匀抽一个座位，答案是 (90%＋30%)/2＝**60%**。后者给了 A 室一半权重，前者只给它四分之一。15 个百分点不是舍入误差，是抽样单位从座位变成了房间。

再构造另一个世界：A 有 27/30，B 有 3/10。两个房间显示的百分比分别仍为 90% 与 30%，总容量还都是 40 个座位，但总体变成 30/40＝**75%**。所以若只把两个百分比甚至外加总容量交给下游，原问题没有唯一答案。**这比说“模型有时会算错”更强：任一只见这些输入的算法，在两个世界中至少有一个不能唯一答对。** 正确行为是补取分项分母或报告信息不足。

### 5.2　固定原始数字，逐个替换协议入口

| 纸面路径 | 主机真正拿到的观察量 | 可以检查什么 | 尚缺什么 |
|---|---|---|---|
| 资源给两份明细 | 每份均有房间、时点、修订号、分子、分母 | 可独立算出总体 45% 和房间等权 60%，还可查重复与时点 | 需要主机理解各列含义，明确用户的问题 |
| 提示只带任务措辞 | “先加总人数与容量，再求比例”一类消息 | 把目标量表达清楚，减少误读 | 没有资料，仍算不出本次值。若模板嵌入了明细，那是额外取得数据，不能把改进全归因于措辞 |
| 只读工具只回 45% | 一个已算好的标量 | 固定口径下能直接报告 | 无从仅凭标量反查是哪两间房、是否重叠、分母有没有改 |
| 只读工具回 18、40、时点、范围、修订号及 45% | 两个总数及计算上下文 | 可以验算目标比值，保留了这次任务所需的核心量 | 如果改问“哪间更拥挤”，仍要重新取分项；这是针对原问题有效的压缩 |

这里没有一种原语天然胜出。把明细藏在提示里也可能充分，把明细写成资源却删掉容量也可能不充分。**要比较两种接法，应先固定它们真正交付了哪些信息。** 否则看到答案更好，分不出是接口、数据、任务描述还是计算位置起作用。

### 5.3　把一次具体会话逐笔记账

为便于复算，约定资源列表分两页，每页恰好一室；提示目录只占一页，模板只给措辞，不夹带明细；没有重试、订阅、额外生成、缓存命中或工具调用。按第 3、4 节的旧版规范走一遍：

| 步骤 | 单个客户端与单个服务器间的协议消息数 | 走完后已经知道什么 |
|---|---:|---|
| 初始化请求、响应、就绪通知 | 3 | 对应版本和能力，还没有任何人数 |
| 资源列举两页 | 2×2＝4 | 第一页 A 和下一页游标，第二页 B 且无后续游标；仅得到标识 |
| 分别读取 A、B | 2×2＝4 | 取回 r1 两张卡，可校验时点和分母 |
| 提示列举一次、获取一次 | 2×2＝4 | 用户选定按总座位口径组织回答 |
| 合计 | **15** | 7 对请求与响应加 1 条通知，主机本地算术不另算协议消息 |

同一路径若额外列举一次工具并调用一次只读核算，再加 4 条。第 8 节的新规范没有旧握手，若已知双方能力、同意版本、无须预先发现，其余 6 对合计 12 条；若另做一轮发现则为 14 条。这里比较的是**指定路径的 JSON-RPC 消息个数**，不含传输握手、流事件、界面、模型调用，也没规定两次读取是否并行。15 变 12 不等于时间缩短 20%；新请求还会重复携带元数据。

### 5.4　不改消息形状，只改一条业务记录

若 B 对同一时刻的校订 r2 把 9 改成 12，A 不变，新的合计是 21/40＝**52.5%**。一份仍用 r1 的回答是 45%，少了 7.5 个百分点。此时资源目录完全可以不变。要判断哪份答案成立，至少要说清是“按当时首次发布的数据”还是“按截至现在的最新校订”。

这也说明三种一致性不相同。请求标识可以保证**响应配对**，缓存有效期可以表达**可暂时复用的时间窗口**，但只有数据提供者的版本约定或主机的交叉校验才能支持**两条记录属于同一统计截面**。算例中的 r1、r2 是业务字段，不是 MCP 赋给任意资源的通用快照保证。

<a id="audit"></a>

## 6　回到证据：三次静态交叉核对

### 6.1　发布日兼容表：同样写“支持 MCP”，实际承诺了什么

按[4cee64b 的原表](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/4cee64bb2d92fecb4906bfabde824bdb68824243/clients.mdx?plain=1#L8-L15)重排。前面三列是应用可消费的服务器原语；后两列是客户端向服务器提供的能力。保留这种方向区别，才不至于把“应用能让用户看见数据”误写成“应用向服务器开放工作区”。

| 2024-11-25 文档列出的应用 | 资源 | 提示 | 工具 | 采样 | 根 | 逐行合计 |
|---|---|---|---|---|---|---:|
| Claude Desktop App | 是 | 是 | 是 | 否 | 否 | 3 |
| Zed | 否 | 是 | 否 | 否 | 否 | 1 |
| Sourcegraph Cody | 是 | 否 | 否 | 否 | 否 | 1 |
| 逐列合计 | 2 | 2 | 1 | 0 | 0 | 5 |

横加 3＋1＋1，纵加 2＋2＋1，均为 5。若只看三类服务入口，是 **5/9** 个格子；加上两类客户端能力，是 **5/15**。三款应用共同打勾的列为零。分母严格是**该表的应用数乘所选列数**，不是市场应用总数，没有版本测试样本、流量权重或成功次数。没有共同打勾的可选列，也不意味着它们连基础消息都不共享。

原文件有两处值得保留的张力。Claude Desktop 的备注笼统说全支持，两个格子却明确为否；[Zed 的文字说明](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/4cee64bb2d92fecb4906bfabde824bdb68824243/clients.mdx?plain=1#L38-L46)提到工具集成，表中工具列却为否。不能挑两个对自己方便的表述合在一起。Zed 的 Richard Feldman 于[同日产品文](https://zed.dev/blog/mcp)写明，用户能通过斜杠命令把外部资料带进会话，模型主动使用工具仍列为下一步设想。它支持对首发交互的窄解释，不能据此升级为所有工具能力已经上线。Cody 一行写的是经 OpenCTX 支持资源。对照表仍是当时文档口径，不是本文对三个发布包的实测认证。

**可检验的推论**：若某服务器只有 Prompts，按表中声明，Zed 有相应入口，不能据此替 Cody 保证同一入口；只有 Resources 时反过来。把同一份资料另行包装成两类接口可能改善覆盖，但也增加了维护两种表示及验证两者一致的成本。第 1 节加法模型遗漏的，正有这一项。

### 6.2　时序图、示例和正式类型不总是逐字相同

早期[基础规范的 Schema 段](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/_index.md?plain=1#L53-L57)说明，当时消息结构以 TypeScript 定义为准，JSON Schema 由其生成。这个优先级可以解决一个实际的阅读歧义。

- [近首发的生命周期示例](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/lifecycle.md?plain=1#L103-L112)把第三条消息的方法写成 `initialized`。而[同一提交的类型](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L181-L183)已经是 `notifications/initialized`。两者指向同一就绪动作，字面值却不同。
- 核对[后来同名标签](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/0d63bea927001bedf3be3e59be735c979ba0aacb/docs/specification/basic/lifecycle.md?plain=1#L103-L112)和 [final 版](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/48234828288ec5e5011398f17b8736f61645f130/docs/specification/2024-11-05/basic/lifecycle.md?plain=1#L105-L114)，两个例子均已写全前缀。只读整理后的历史网页，会错过这个时间差。
- 同一批[提示](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/server/prompts.md)、[工具](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/server/tools.md)的图内箭头也简写了列表变更名，但各自消息例子和[类型定义](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L620-L678)保留了通知前缀。图适合看先后与方向，不宜逐字抄作方法表。

这能确认**文档层存在差别**，不能声称某款 SDK 实际发出过错误消息，更不能从中估算连接失败率。要做那样的判断，还缺当时构建的实现及相应运行证据。

### 6.3　一个更隐蔽的分歧：有单项定义，汇总类型却少了它

沿着“能不能列出参数化资源”这一个问题查三层证据：

1. [资源正文的 Resource Templates](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/server/resources.md?plain=1#L145-L167)有该操作和例子。[同一提交第 332 至 341 行](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L332-L341)定义了列举资源模板的请求与结果。
2. 到[文件末尾](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L1066-L1112)看总表：`ClientRequest` 联合类型漏了这一请求，`ServerResult` 也漏了对应的结果。联合类型相当于“这些具体类型中任一种”的总目录。单篇说明书在，目录中却未列名。
3. 另取[同提交生成的 JSON Schema](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.json)，按 `definitions` 下同名联合类型中直接引用的分支数核对：单项定义仍在，汇总也缺这两项。生成文件与 TypeScript 同源，能核对传递到了哪一层，**不是独立实验复现**。

| 固定快照 | 客户端请求分支数 | 服务器结果分支数 | 模板列举请求 / 结果是否明确列入这两组 |
|---|---:|---:|---|
| [9d3c21d，11 月 24 日](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L1066-L1112) | 12 | 9 | 否 / 否 |
| [6c4e8b9，12 月 16 日先补结果](https://github.com/modelcontextprotocol/modelcontextprotocol/commit/6c4e8b9d4d083f157351b940ec8094b54bb9465a) | 12 | 10 | 否 / 是 |
| [201903b，随后补请求](https://github.com/modelcontextprotocol/modelcontextprotocol/commit/201903b54c356db299673d64921170cc6b134892) | 13 | 10 | 是 / 是 |
| [2024-11-05-final 的类型](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/48234828288ec5e5011398f17b8736f61645f130/schema/2024-11-05/schema.ts#L1074-L1122)与[生成文件](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/48234828288ec5e5011398f17b8736f61645f130/schema/2024-11-05/schema.json) | 13 | 10 | 是 / 是 |

两次补充的[中间文件](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/6c4e8b9d4d083f157351b940ec8094b54bb9465a/schema/schema.ts)和[后一个文件](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/201903b54c356db299673d64921170cc6b134892/schema/schema.ts)可以直接对照；后者与[日期标签的 schema.ts](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/0d63bea927001bedf3be3e59be735c979ba0aacb/schema/schema.ts)原始字节摘要相同。近首发和 final 两份 JSON 的定义总数恰好都是 **79**。看文件有多少定义甚至看方法名数，都看不出这项修正。反过来，汇总类型缺少显式列名也不等于所有语言的解析器一定拒收它，不同实现可能根本不用该联合类型。

还有两个防止误判的检查：

- [2025-03-26 标签中的单项](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9236eb1cbfa02c17ab45c83a7bdbe55c450070be/schema/2025-03-26/schema.ts#L357-L366)仍在，但[标签的汇总](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9236eb1cbfa02c17ab45c83a7bdbe55c450070be/schema/2025-03-26/schema.ts#L1205-L1251)和[同标签 JSON](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9236eb1cbfa02c17ab45c83a7bdbe55c450070be/schema/2025-03-26/schema.json)又是 12/9；在复核时另行固定的[仓库历史版目录 f440e1e](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/f440e1ea5997b8d47a736435652f99ccb7b5eeed/schema/2025-03-26/schema.ts#L1212-L1258)里，则已是 13/10。**这不是证明协议取消后又重新增加了资源模板**，而是同一版本路径在不同提交中存在差异。
- [2025-11-25 标签的内部常量](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/38c84e9f93ad191d9eb26d92b945d17bd0efcaf3/schema/2025-11-25/schema.ts#L13-L15)留有 `DRAFT-2025-v3`，但[该版正式生命周期示例](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle)双向均报 2025-11-25，[后来固定的同版文件](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/f440e1ea5997b8d47a736435652f99ccb7b5eeed/schema/2025-11-25/schema.ts#L12)也已是相应日期。不能拿一个标为内部用途的常量证明产品在使用草案协议。

这组核查给出一条实用的文献习惯：**谈语义时写版本，谈某个拼写、分支或异常时再写提交。** 两种标识解决的是不同问题。

<a id="change"></a>

## 7　协议后来到底改了什么：把传输、会话和授权放在三条线上

### 7.1　同样写着 SSE，下面可能是三种不同安排

SSE（Server-Sent Events）可以先理解成一条让服务器向客户端连续送出事件的通道。它解决如何流式送达，不说明谁先发业务请求，更不说明是否保存会话。比较[首发两张传输图](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/transports.md)、[2025-03 图](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports)、[2025-11 图](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)和[2026 传输总览](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)，最清楚的是沿着一次返回值往回找它属于谁。

| 版本与原文 | 一条消息走哪条路 | 不能混同的状态 |
|---|---|---|
| [2024-11-05](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/transports.md) | 标准选项之一是 stdio，本机子进程与客户端通过标准输入输出收发按行分隔的消息，日志可另走错误流。另一选项 HTTP＋SSE 分两个端点：客户端建立收取事件的流，另向指定的 POST 入口发送消息 | 有两个方向，不等于一对请求须独占两个物理连接。应用的资料来源和模型位置也不由 stdio 决定 |
| [2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/changelog) | Streamable HTTP 取代原来的双端点方案。核心是一个 MCP 端点，发出的请求可以收到普通 JSON，也可以由 SSE 流送回；另可用 GET 开单独的接收流，服务端可以不提供这条流 | SSE 仍然存在。服务器可在初始化时选择发会话标识；没有此标识，不等于可以省去初始化 |
| [2025-06-18](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports)、[2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports) | 保留 Streamable HTTP。6 月要求后续 HTTP 请求携带协议版本头；11 月进一步说明流的轮询与恢复 | 这两版仍有会话期的能力约定。短 HTTP 连接、可恢复的事件流、协议会话不是同一个寿命 |
| [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http) | 标准 Streamable HTTP 仍用单一端点；客户端的请求或通知经 POST，具体请求接收 JSON 或与之关联的 SSE。原本独立的 GET 通道、协议会话标识与旧式事件重投语义退出这一版核心 | 服务器可以持续送出被请求的通知，不再借这条流独立发起反向 RPC。流中断不应推定会自动补齐历史 |

主机在本机用的 [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio) 并没有随这些网络改动消失。它仍可维持一个进程，而每个业务请求按新规范各自携带版本和能力。进程还活着、通道还开着、对端记得上一条协议消息，是三种不同的主张。

### 7.2　授权解决“允许谁取得什么”，能力解决“会做什么”

首发[基础规范的 Auth 段](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/_index.md?plain=1#L47-L52)明说身份认证与授权还不属于核心，双方可另作安排；[总览](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/_index.md)却已经强调用户知情、数据用途和采样控制。两者并不矛盾：前者陈述线上共同机制的边界，后者陈述实现者应承担的责任。不能把公告里的“安全连接”当成每个具体实现都通过验证的证据。

| 正式版 | 授权层增加了哪一种约束 | 放回只读例子 |
|---|---|---|
| [2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/authorization) | 引入基于 OAuth 2.1 的框架。授权在 MCP 实现层面是可选组件；支持这一框架的 HTTP 实现应遵循相应安排，stdio 不宜照搬 HTTP 流程 | 本机只读统计卡的可见范围仍应由本机与主机策略限定，不能凭“没有远端授权流程”推断没有权限边界 |
| [2025-06-18](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization) | 将受保护的 MCP 服务器明确为资源服务器。提供资料的一方与负责授权的一方可分属不同角色；可借受保护资源元数据识别对应授权方，明确授权所指向的资源 | 获准读某个资料服务里的汇总，不等于获得其他服务的访问权。资源服务的身份也不同于“B 室 09:00”这条记录的业务标识 |
| [2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization) | 扩展授权方发现，支持 OpenID Connect Discovery；增量同意使新增范围可以与原本已获准的范围分开处理 | 只需公开汇总就不必假定有明细权限。后续任务若改变用途，不能沿用初始选择来解释一切 |
| [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) | HTTP 授权框架继续区分资源归属、授权方身份与具体操作所需范围；[变更说明](https://modelcontextprotocol.io/specification/2026-07-28/changelog)进一步明确与签发方的一致性 | 协议会话被取消不表示用户的访问约束消失。是否可读、能否与别人共用结果、能否转交模型仍须分别判断 |

这里有个容易混淆的词：OAuth 讨论的资源服务器是**受保护服务的角色**，MCP 的 Resource 是**一种可读原语**。只提供提示或工具的受保护 MCP 服务也可以承担前一种角色。“不提供 Resources”并不推出“不涉及授权”。

### 7.3　版本演进并不是功能逐项叠加

**例一，批量封装只在一段时期出现。** [3 月的消息联合类型](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9236eb1cbfa02c17ab45c83a7bdbe55c450070be/schema/2025-03-26/schema.ts#L6-L24)明列批请求和批响应；[该版生命周期](https://modelcontextprotocol.io/specification/2025-03-26/basic/lifecycle)还排除了把初始化塞进批次。[6 月的修订项](https://modelcontextprotocol.io/specification/2025-06-18/changelog)移除了批量支持，[同版类型](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/f5ccad944fdf2b7d9cc70cf817f66ca5a8aa03a4/schema/2025-06-18/schema.ts#L6-L12)也不再有这两个分支。批量封装、并发处理、一次列举返回多条记录、长任务异步取回，是四个不同的设计选项。去掉第一个不能推出其余三个都消失了。

**例二，同一个工具名后来能表达更多可检查的内容。** [3 月引入的工具注解](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9236eb1cbfa02c17ab45c83a7bdbe55c450070be/schema/2025-03-26/schema.ts#L721-L743)可提示只读等属性，定义本身就提醒读者这些只是提示。到 6 月，[调用结果](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/f5ccad944fdf2b7d9cc70cf817f66ca5a8aa03a4/schema/2025-06-18/schema.ts#L707-L741)可有结构化内容，[工具描述](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/f5ccad944fdf2b7d9cc70cf817f66ca5a8aa03a4/schema/2025-06-18/schema.ts#L827-L850)可声明输出形状，结果也可含资源链接。原来只能从一段说明里人工辨认的“分子、分母、计量单位”，现在能约定为不同字段。**结构检查能发现少了分母，发现不了把房间平均误写成总体占用率。** 一个资源链接也只给出了引用，不等于已经取得被引用的正文。

**例三，不显眼的情态动词也改变了契约。** 对运行阶段“遵循谈定的版本、只用协商过的能力”这两条，[3 月原文](https://modelcontextprotocol.io/specification/2025-03-26/basic/lifecycle)写 SHOULD，[6 月原文](https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle)改为 MUST。[6 月变更表](https://modelcontextprotocol.io/specification/2025-06-18/changelog)还新增由客户端向用户询问补充信息的 elicitation；[11 月版](https://modelcontextprotocol.io/specification/2025-11-25/changelog)扩展其表现形式，并引入实验性的 Tasks 以跟踪需延后取结果的请求。它们分别处理**缺输入**与**等结果**，都不是请模型代答的 sampling。

### 7.4　一个时间线争议：哪一年才真正取消握手

[Anthropic 2025-12-09 的捐赠公告](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation)回顾 11 月修订时使用了“无状态”的宽泛措辞。直接看[2025-11-25 生命周期](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle)，初始化仍被规定为第一次交互，就绪通知仍必需；[当时的 HTTP 传输](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)只是允许服务器自行决定是否分配会话标识。前者约束应用层交互，后者约束特定传输的会话管理。

[2026-07-28 正式发布文](https://blog.modelcontextprotocol.io/posts/2026-07-28/)和[对应变更第 1 至 3 项](https://modelcontextprotocol.io/specification/2026-07-28/changelog)才明确把协议级会话、初始化握手去掉。可以承认较早就有不依赖特定 HTTP 会话标识的部署，却不能用它把取消协议握手的日期提前。**怎样实现一个服务**与**协议是否允许首次业务请求不经过初始化**，证明材料不一样。

<a id="modern"></a>

## 8　没有协议会话，如何维持上下文？读 2026 版的四组交互与一张差分表

把[旧架构图](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/architecture/_index.md)与[新架构图](https://modelcontextprotocol.io/specification/2026-07-28/architecture)并排，主机下仍然可以是三个客户端、两个本地服务和一个远端服务。只看方框几乎看不出变化。真正改变的是**一次请求得以成立，需要从上一次对话继承什么**。[新版基础规范](https://modelcontextprotocol.io/specification/2026-07-28/basic)把基础消息、版本与消息交互模式列为必需部分。以下只谈该版核心，不把可选扩展算进来。

### 8.1　版本图：从“先谈好整场会话”到“一次请求自带说明”

旧式客户端先交代自己是谁、支持什么，后面的操作引用这次会话的共同背景。新版在每个请求的 `params._meta` 中带协议版本和与该次请求相关的客户端能力；客户端实现信息属于建议提供而非必填项。用 HTTP 时协议版本头与消息体要一致。[版本与兼容性原图](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)里，不支持该版本时，服务器会给出支持清单，双方才有明确依据选择共同版本。

`server/discover` 有一对不对称的要求：服务器**必须实现**，客户端**可以**预先使用，并非每次业务调用前都必须另做一次发现。它返回身份、协议版本和能力摘要，不等于列出所有资源和工具，更不等于批准读取。发现适合回答“是否值得继续问”，具体目录回答“能问哪一项”。

[规范的兼容矩阵](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)把仅旧式、兼容两代、仅新式各列一种客户端和服务器。按原表的方向重排如下。“旧”或“新”表示有相应交互方式，不保具体业务功能。

| 客户端＼服务器 | 仅旧式 | 两代兼容 | 仅新式 |
|---|---|---|---|
| 仅旧式 | 旧 | 旧 | 不通 |
| 两代兼容 | 旧 | 有共同新版可走新式 | 新 |
| 仅新式 | 不通 | 新 | 新 |

3×3 中有两格是两端都只会各自那一代、彼此相反。其余格仍以存在共同具体版本和适配传输为前提。不能把 7/9 写成现实兼容率，更不能把这张矩阵和第 6 节的 5/15 相乘：前一张描述抽象实现类别，后一张是当日三项产品的功能声明，样本和问题都不同。

### 8.2　多轮图：服务器不再独立发请求，仍然可以追问

[消息模式](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns)规定客户端发起交互，服务器回结果或错误，中间可发与该请求关联的通知。那如果自习室统计模板缺少“按首次公布还是按最新校订”的选择呢？按[多轮往返图与适用表](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)，在客户端支持向用户补问的条件下，可以这样读：

| 阶段 | 纸面事件 | 状态由哪里表达 |
|---|---|---|
| 第一轮请求 | 客户端请求取得统计提示 | 已给参数、版本、能力随本次请求到达 |
| 第一轮响应 | 服务器表示仍缺输入，而不是编造默认口径 | 返回的 `resultType` 是 `input_required`；可列补充输入项，也可带由服务器解释的不透明状态，两者至少有一项 |
| 主机作决定 | 用户选择“最新校订”，或不愿继续 | 得到中间结果并不迫使用户回答；服务端也不能假定一定会再来一轮 |
| 第二轮 | 客户端以新的请求标识重提原请求，带相应的补充回答及适用的延续信息 | 新请求独立配对。服务器可以返回 `complete`，也可能仍缺输入 |

几个限制比示意图更重要。第一，允许这一中间结果的核心操作只有 **`prompts/get`、`resources/read`、`tools/call`**，不是所有 list 或 discover 操作。第二，服务器不能要求客户端提供未声明的输入能力。第三，新的请求标识与服务器解释的业务延续信息各有用途，前者用于配对，这一轮重试不得复用原请求标识。第四，[新基础规范](https://modelcontextprotocol.io/specification/2026-07-28/basic)要求普通结果给出完成类型，为兼容更早实现又要求客户端把缺省的旧字段按完成处理；这不等于新实现可任意省略必填字段。

**同一个补问需求，从“服务器发一个独立请求”变成了“服务器在回答中指出还缺什么”。** 客户端可以不继续；若继续，语境由新的请求显式带回。主机依旧可以保存对话，服务器也可以维护自己的资料和业务记录。去掉的是协议必须依赖的隐式会话记忆，不是禁止应用记忆。

### 8.3　订阅示例：不靠常驻会话，如何知道 B 室数字改了

[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)用一个由客户端发起的长时请求 `subscriptions/listen`，承载明确选择的变更通知。可选类型分为工具目录、提示目录、资源目录和一组指定资源。对同一订阅标识，服务端第一条相关消息须确认实际接受的过滤范围，可能只是请求的子集。一次请求的进度仍属于那次请求，不属于这个变更订阅。

设主机同时请求资源目录变化和 B 室记录变化，确认里却只有目录。此时“已经订阅”这句话不够精确：它足以提醒主机新增 C 室，却不能由此承诺更新 B 室的已占人数。判断是否能依靠通知，应该比较**申请了什么、确认了什么、收到的通知指向什么、最终重读了什么**。

订阅示例还有一个小细节：确认是针对该订阅标识的首条消息；若多路订阅共享通道，别的订阅可以先出现。连接中断后也没有靠旧流自动重放全部变化的保证。[新传输条款](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)和[变更表](https://modelcontextprotocol.io/specification/2026-07-28/changelog)都应与订阅示例一起读。长时间开着一个请求，与所有其他请求都必须依赖同一个会话，逻辑上并不等价。

### 8.4　缓存图：省掉重读，代价是先定义“还算同一份吗”

[缓存规范的操作清单及失效图](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)列出六类普通完成结果。用[官方类型](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.ts#L1078-L1107)反查哪些结果继承 `CacheableResult`，再看[同版生成定义](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.json)中的必填字段，可以把这个“六”复算出来。

| 哪些结果携带缓存提示 | 类型文件位置 | 为什么区分 |
|---|---|---|
| 服务器发现 1 项 | [DiscoverResult](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.ts#L675) | 能力摘要不同于具体目录 |
| 资源和资源地址模板的列举 2 项 | [ListResourcesResult](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.ts#L1130)、[ListResourceTemplatesResult](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.ts#L1166-L1167) | 目录和模板可以各有自己的新鲜度 |
| 读取资源 1 项 | [ReadResourceResult](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.ts#L1226) | 目录未变，正文仍可能变 |
| 提示和工具目录 2 项 | [ListPromptsResult](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.ts#L1575)、[ListToolsResult](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.ts#L1776) | 能缓存名称、说明，不代表可以复用某次生成的提示或计算结果 |

1＋2＋1＋2＝6。[GetPromptResult](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.ts#L1631)与 [CallToolResult](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.ts#L1806)不在此列。`ttlMs` 是毫秒计的新鲜度提示，0 表示应立即视作陈旧，不是要求每隔这么久后台轮询。`cacheScope` 约束可复用范围，私有结果只宜在相同授权上下文中复用；缓存范围不能替代实际访问检查。收到对应变化通知时，旧缓存可在到期前失效。

“具备缓存字段”也不是“一概可存”。方法和影响结果的参数必须相符，分页游标也算在内。缺输入的中间结果不可缓存；带补充回答或延续状态的多轮重试结果也不得缓存，即使原操作是可缓存的资源读取。官方还指出不同页可有不同有效期，页间资料变化可能造成缺漏或重复。这正是为什么两张都没过期的卡，仍未必构成同一截面的总数。

### 8.5　静态复算：为什么从 31 个名字变成 21 个，不是“能力少了三分之一”

以下是本文对固定文件的**读者计数**。先在每版 TypeScript 定义中取 method 被限定为某个具体字符串的声明，去重，不计泛型的 `method: string`、注释、外部扩展或例子。再按 `notifications/` 前缀数通知名，最后看每个方向汇总类型中明确列名的分支。右侧几列不是互斥桶，不能直接相加。各行另列相应 JSON；在首发至 2025-06 的文件里找 `definitions`，后两版找 `$defs`，数同名联合类型下的 `anyOf` 直接分支。

| 取样文件（标签所指提交，首行除外） | 不同方法字面量 | 其中通知 | ClientRequest | 独立 ServerRequest | ServerResult |
|---|---:|---:|---:|---:|---:|
| 近首发 [TS](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts) / [JSON](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.json) | 24 | 9 | 12 | 3 | 9 |
| 2024-11-05-final [TS](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/48234828288ec5e5011398f17b8736f61645f130/schema/2024-11-05/schema.ts) / [JSON](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/48234828288ec5e5011398f17b8736f61645f130/schema/2024-11-05/schema.json) | 24 | 9 | 13 | 3 | 10 |
| 2025-03-26 [TS](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9236eb1cbfa02c17ab45c83a7bdbe55c450070be/schema/2025-03-26/schema.ts) / [JSON](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9236eb1cbfa02c17ab45c83a7bdbe55c450070be/schema/2025-03-26/schema.json) | 24 | 9 | 12 | 3 | 9 |
| 2025-06-18 [TS](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/f5ccad944fdf2b7d9cc70cf817f66ca5a8aa03a4/schema/2025-06-18/schema.ts#L1387-L1440) / [JSON](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/f5ccad944fdf2b7d9cc70cf817f66ca5a8aa03a4/schema/2025-06-18/schema.json) | 25 | 9 | 13 | 4 | 10 |
| 2025-11-25 [TS](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/38c84e9f93ad191d9eb26d92b945d17bd0efcaf3/schema/2025-11-25/schema.ts#L2501-L2578) / [JSON](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/38c84e9f93ad191d9eb26d92b945d17bd0efcaf3/schema/2025-11-25/schema.json) | 31 | 11 | 17 | 8 | 14 |
| 2026-07-28 [TS](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.ts#L3150-L3194) / [JSON](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.json) | 21 | 8 | 10 | 不再列此联合类型 | 12 |

**从类型往上加一遍。** 以 2025-11 为例，两个请求方向有 17 和 8 个分支，连通性检查和四个任务方法在两边重叠，故请求名是 17＋8−5＝20，再加 11 个不同通知名，合计 31。2026-07 的 10 种客户端请求之外，有 8 种不同通知（取消通知在两侧重复，只算一次），再加[嵌在响应里的三种 InputRequest](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.ts#L534-L539)，得到 10＋8＋3＝21。三者是采样、列根、向用户征询信息。名称保留，出现位置和可发起的时机却变了。用新口径数到 21，**绝不能理解为有 21 种可独立调用的远程过程**。

**再直接做两个名字集合的差。** 两版交集为 18。旧集合中有 13 个不再出现在新核心的这份声明表里：

- 初始化请求与就绪通知 2 个；
- 连通性检查、设置日志级别、根目录变化通知 3 个；
- 旧的资源订阅及取消订阅 2 个；
- 四个任务方法加一条状态通知 5 个；
- 原有的用户征询完成通知 1 个。

新集合多出服务器发现、统一订阅监听、订阅确认通知 3 个。于是 **31−(2＋3＋2＋5＋1)＋3＝21**。对照[变更逐项说明](https://modelcontextprotocol.io/specification/2026-07-28/changelog)，任务能力转入正式扩展并有重新设计，日志级别改为按请求表达，订阅改走新流。不能从核心中少几个名字推出用户能完成的任务少了几个。

还有一个不同的状态叫**弃用**。[官方登记表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)列出的根、采样和日志在该版仍有定义，新实现不宜再依赖它们；最早可移除的版本不等于承诺删除的日期。把“保留但不建议新用”“改成嵌套形式”“退出核心转到扩展”“方法完全不再出现”写成同一个“删除”，就会把这张表读反。

<a id="evidence"></a>

## 9　把镜头移回公告：后来证实了哪一半愿景

### 9.1　能证明开放合作，不等于能证明模型变得更准

[Anthropic 的捐赠说明](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation)与[Linux Foundation 同日公告](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)都在 2025-12-09 记录了 MCP 加入 Linux Foundation 体系下的 Agentic AI Foundation（AAIF），与 goose、AGENTS.md 同属创始项目。这是项目归属与治理演进的直接证据。它不能替代某个实现的质量审核，也不说明同一能力已经在所有宿主中等价。

[一周年版本说明](https://blog.modelcontextprotocol.io/posts/2025-11-25-first-mcp-anniversary/)关心的是协议更新；[两周年回顾](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)把扩展、社区与规范历程放在一起。读这些材料时，最好像读首发时的 6、10、14 那样，先问每个数的对象是什么。

### 9.2　两张后续原图，不能拼成一条采用率曲线

**图一：[One year of MCP 时间线原图](https://assets.claude.com/a056db8301f67466de34a19181e7428ec6b6e17f.png?w=2560&q=70&fm=webp&fit=max)，随[2025 年 12 月公告](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation)发布。** 这是按时间段分组的里程碑图，不是以天或月连续采样的折线。2024 年 12 月至 2025 年 2 月段写着 2,000+ 个活跃公开服务器；2025 年 3 至 5 月段为 4,000+；8 至 10 月段为 10,000+。11 至 12 月段的 97 million+ 换成了 Python 和 TypeScript 两种 SDK 的月下载量。公告正文又另报 Claude 目录有 75 个以上连接器。最后两项都不能充当公开服务器总数的分子或分母。

**图二：[两周年下载量原图](https://blog.modelcontextprotocol.io/posts/images/mcp-turns-two/mcp-sdk-downloads.png)，随[项目两周年文](https://blog.modelcontextprotocol.io/posts/mcp-turns-two/)发布。** 横轴从 2024 年 11 月到 2026 年 11 月；图内标出一周年 90 million+，末端标为过去 30 天 700 million+。脚注截止日为 2026-11-23，覆盖 Python、TypeScript、C#、Rust、Ruby，其中 **C# 与 Rust** 仅在有相应月度数据时计入。图上没有可逐点读取的数值纵轴，不据线条高度反推中间月份。

一周年图的 97 million+ 与两周年图回标的 90 million+ 都是门槛值，时间窗和纳入范围也不能直接对齐。它们没有必然矛盾，但不能把 700 除以 97 就声称同口径增长了某个精确倍数。同一个使用者可能重复安装、在构建环境中下载或更新版本，多个使用者也可能共享一份安装。公开服务器、目录条目、软件下载、活跃用户、实际完成任务的次数分别属于不同统计单位。

**本文的判断**：项目吸引了多种产品与语言生态参与，这是有材料支撑的。公告设想的减少重复开发、让回答更切题、减少编程尝试，需要各自的结果变量。上述两张图都没有以同等任务为分母测量其中任何一个效果。

### 9.3　若要验证首发的效果主张，最有信息量的对照是什么

以下是读者提出的评估设计，**不属于作者做过的实验**。仅以同一批无个人信息的合成只读记录为对象，先保留每条题目的配对关系。

| 需要分开的效应 | 最小有意义对照 | 该报的单位及可能推翻的解释 |
|---|---|---|
| 取得资料本身有多重要 | 同一问题，不给相关记录与提供同一份冻结明细；允许回答“缺少信息” | 每道题是否可识别、答案正确或恰当保留。若缺分母却猜中 45%，换成第 5 节 75% 的世界即可揭示巧合 |
| 是接口还是信息增量 | 原生只读接口和 MCP 接口交付逐字段一致的观测，固定模型、模板、可见范围和预算；再另设直接给同一份材料的对照 | 逐题记录是否找到对象、取得同版数据、正确合并。若最终给模型的内容不同，先报告差在哪里，不能把差异都记为模型推理提升 |
| 能否减少重试 | 预先定义一次尝试的起止、固定停止条件和预算，保留每种方式所有已分配任务，包括始终未完成的任务 | 分开报首次正确、预算内完成、未完成及配对差；只在成功者中求平均次数会偏向放弃困难题更快的一组 |
| 复用能否节省工程 | 在相同验收要求下，分别看首个接入、第二款主机复用、来源字段变化后的维护 | 记录每项验收通过所需人时、覆盖的主机与功能、返工量。若节省的适配工时被语义映射和兼容检查抵消，加法模型就没有转成净收益 |

最有辨识力的是第二行：若最后给模型的材料完全匹配，原生接口和协议接口给出同样好的答案，未必是协议失败。**协议完全可能在不提高单题正确率的情况下，显著降低把同一份正确资料送到另一款应用的边际成本。** 要证实这个价值，要去看第四行，而非反复追问模型得分。

<a id="cards"></a>

## 10　复习卡与证据索引

| 遮住右列，先自己解释 | 答案与回查位置 |
|---|---|
| Zed 能把外部资料带进会话，为什么资源列仍可为否？ | 提示模板本身可带入内容。用户看到的是资料，协议使用的入口却可以是提示。[同日 Zed 文章](https://zed.dev/blog/mcp)与[支持表](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/4cee64bb2d92fecb4906bfabde824bdb68824243/clients.mdx?plain=1#L8-L15) |
| 服务器说支持资源，客户端没在自己的能力中写同名字段，是否矛盾？ | 不矛盾。双方分别申报面向对方提供的能力；主机仍须实现消费路径并取得适当许可。[早期能力类型](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts#L188-L251) |
| 按两次正确的百分比为什么可能算不出总比例？ | 相同 90%、30% 和总容量 40 可对应总体 45% 或 75%。缺少的是各组分母。见[只读算例](#rooms) |
| 为何规范中已有列举资源模板，旧总表却只有 12 个请求分支？ | 单项已定义而联合类型漏列；提交历史可见先补结果后补请求。见[静态核查](#audit) |
| 2025 年底无 HTTP 会话标识，能否据此省去初始化？ | 不行。该标识可选，当时握手必需。2026-07-28 正式版才改变协议级规则。[旧生命周期](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle)、[新版本规则](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning) |
| 服务器不能主动发 RPC 后还能请用户补充资料吗？ | 可在三类指定请求的响应中要求补充输入；后续取决于客户端，重提时是新请求。[多轮图](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr) |
| 缓存有效期内收到 B 的变化通知，还能把旧比例称为最新值吗？ | 不应如此。对应通知使旧缓存失效，还要重新取得内容并校验时点和修订。[缓存与通知](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching) |
| 两周年的 7 亿以上是什么？ | 指定 SDK 统计范围内、截至 2026-11-23 的近 30 天下载量，不是用户数、部署量或成功任务数。[图注](https://blog.modelcontextprotocol.io/posts/images/mcp-turns-two/mcp-sdk-downloads.png) |

### 可复核文件与取样边界

主文完整读到社区段，配套核读历史架构和时序图的原始 Mermaid 描述、类型、消息示例、发布日产品表与仓库目录；后续按传输、授权、版本、交互、缓存和弃用逐项对照，并查看上文两张里程碑与下载原图。主文没有对照实验、性能图或评测附录；文中的算术与表格均已说明原始来源或合成前提。各版本的变更以正式版和固定标签为界，**不等于审核了全部 SDK、产品构建、扩展或第三方服务**。

以下 SHA-256 针对链接所指的**原始文件字节**，不是 GitHub 渲染网页，也不是这篇笔记的摘要。查代码行请看固定提交的源文件；站点说明页供复习语义。

| 样本 | SHA-256 |
|---|---|
| [近首发 schema.ts](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/schema/schema.ts) | `7b7f6fa98057744e62e2adfcf91799d9aecba7596db0a12aa611decd0829ab0d` |
| [近首发生命周期](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9d3c21d9a9384c080ae7de308a6f8116bbf2c801/docs/specification/basic/lifecycle.md) | `05d8b460c521f51032d3bbc2defada33b29e842b1321a2cbe7dc1e8cd2c00bb8` |
| [发布日客户端表](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/4cee64bb2d92fecb4906bfabde824bdb68824243/clients.mdx) | `0dc629820b1d6598bcfca510e658f1468adba53ac1c99e3311b83086e5e6167f` |
| [发布日服务器说明](https://github.com/modelcontextprotocol/servers/blob/d82412122134a85e8044ba31df1254a18b0ecf31/README.md) | `ed71a6dd9ca5f065f2f870e0d71ce9cfb9776657f2e246b1c3f3c73677bf320d` |
| [2024-11-05 标签 schema.ts](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/0d63bea927001bedf3be3e59be735c979ba0aacb/schema/schema.ts) | `3cc60f4f2ab5d6129d2bab47954d534546be6f3f1920ffb9ff9a60cb04339586` |
| [2024-11-05-final schema.ts](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/48234828288ec5e5011398f17b8736f61645f130/schema/2024-11-05/schema.ts) | `ad3264cdc22c5091b8ae96c5f5c769a2c7388473d84ca3de6fd55a4feeadfb1e` |
| [2025-03-26 schema.ts](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/9236eb1cbfa02c17ab45c83a7bdbe55c450070be/schema/2025-03-26/schema.ts) | `d76b5f653af272c2d58681c68bde24cece1bea7216debedeb108b60a0116d6cc` |
| [2025-06-18 schema.ts](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/f5ccad944fdf2b7d9cc70cf817f66ca5a8aa03a4/schema/2025-06-18/schema.ts) | `0838332b90a9188c09fecddcaced2cd2d626126925d181bef8fc4785884706cf` |
| [2025-11-25 schema.ts](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/38c84e9f93ad191d9eb26d92b945d17bd0efcaf3/schema/2025-11-25/schema.ts) | `0845473b20273dae35df6651b831540be3d5866a42d0ad324e4a06caaa398a07` |
| [2026-07-28 schema.ts](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/5f5440bb26a62e2cf3440b92da5a667efa03b267/schema/2026-07-28/schema.ts) | `742750af0bb8c716e7030c4977c992b55d1adc4407e9e66997db5846baedc2cd` |

**仍缺的证据**：发布当日公告的不可变逐字快照；当时各产品精确构建与实测兼容日志；同等范围与维护周期下的工程成本；固定任务与模型下的逐题结果；统一覆盖、可去重的采用统计。本篇不从规范的要求推断产品已经做到，也不从统计缺口推断协议没有价值。

回到首发的核心：一个应用不必先了解另一项服务内部如何存放资料，就能询问它提供什么、需要什么、能返回什么。**应用与服务可以各自换掉内部实现，只要双方仍能读懂同一份约定。** 但当读者要回答“这两间房一共坐满了多少”时，每间房的座位总数、记录时间和用户真正想比较的对象，一样也不能省。
