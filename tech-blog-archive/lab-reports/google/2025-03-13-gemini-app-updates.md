# Gemini app updates: Deep Research, connected apps, personalization / Gemini 应用更新：Deep Research、互联应用、个性化

> ID：MK-20261123-LR-458 · 发布：2025-03-13 · 精读复核：2026-12-14
>
> 阅读对象：Google Gemini 消费端产品公告及同日发布说明；按 PaperMods Understand/Audit 核对历史版本、一手配套说明、发布图与后续实际换版。所有可用性都带时间语境。只用公开材料，不访问账户、历史记录或配置，不运行模型或连接任何应用。

**这次发布值得跟踪的是入口怎样拆分，而非某个模型赢了几分。** Google 把同一条 2.0 Flash Thinking 实验模型线，放进三种性质不同的体验：带文件的聊天、负责多步公开网页研究的 Deep Research，以及经过单独授权后才可能引用 Search 历史的个性化。与此同时，部分应用接入换到这一思考模型，早已上线的 Gems 扩展到更多人。**“免费试用”“一百万 token”“可以访问某个应用”分别描述额度、规格和权限，不能合并成一个全量开放结论。** 一份同日 Workspace 公告还给出有明确分母的 **每用户每 30 天 10 份报告**，但只适用于它列出的新增版本。〔[主公告](https://blog.google/products-and-platforms/products/gemini/new-gemini-app-features-march-2025/)、[Workspace 同日公告](https://workspaceupdates.googleblog.com/2025/03/gemini-gems-deep-research-available-for-more-google-workspace-customers.html)〕

快速跳转：[来源和边界](#sources) · [模型、文件和上下文](#model) · [Deep Research 的迁移](#research) · [个性化的条件](#personalization) · [互联应用与 Photos](#apps) · [Gems](#gems) · [后续评估](#evaluation) · [引用裁决](#verdict)

<a id="sources"></a>

## 一、先固定时间：产品公告是一份会被编辑的网页

主公告发布者是 Gemini 应用产品管理的 Dave Citron。官网结构化元数据给出 **2025-03-13 16:00 UTC** 的发布日期，以及 **2025-03-25 20:04 UTC** 的修订记录。首日旧路径的 [16:13:47 UTC 网页快照](https://web.archive.org/web/20250313161347id_/https://blog.google/products/gemini/new-gemini-app-features-march-2025/) 与 [3 月 22 日快照](https://web.archive.org/web/20250322022046id_/https://blog.google/products/gemini/new-gemini-app-features-march-2025/) 均实际取到 HTML 对照：模型、文件上传、研究覆盖、Photos 仍将上线等关键措辞已有，但 Photos 脚注比今天的页面多两个地理排除项，详见第五节。修订时间记录的是网页修改，不能当作某地服务实际开始的时刻。同日的 [个性化专题](https://blog.google/products-and-platforms/products/gemini/gemini-personalization/)、[Gemini 应用发布日志的 2025.03.13 条目](https://gemini.google/release-notes/) 和 Workspace 条目是并行的一手渠道，覆盖的账户、功能层次和信息粒度不完全相同。

| 3 月 13 日所指的东西 | 可确认的新增或变化 | 不要随之推断 |
|---|---|---|
| **应用内 2.0 Flash Thinking Experimental** | 改进版逐步推出，模型入口支持文件上传等；Gemini Advanced 在这一模式获得 1M token 上下文；应用接入先从英语开始。 | 不能当作通用 Gemini App 第一次支持文件、免费档也有 1M，或开发者 API 某一个已知检查点。 |
| **Deep Research** | 研究编排换为 2.0 Flash Thinking Experimental，增加免费试用范围，英文明示全球逐步开放、45+ 种语言；Advanced 扩大使用。 | 不是所有地区瞬时可用、免费不限额、任意用户上传文件作研究材料，或已测得报告更正确。 |
| **Personalization (experimental)** | 从 Search 历史开始、明确选择并经许可；个人 Gemini 和 Advanced 的网页先行、移动逐步推出。 | 不是读全部 Google 应用、不是全局自动记忆；不是同日 Workspace 获得该实验。 |
| **Connected apps** | 把一批既有或将接入的应用带进这条思考模型线，发布文本限定初始英语；Google Photos 单列为之后数周的接入。 | 不是各连接器都首次问世、同天覆盖所有平台和语言，也不是端到端写入正确率证明。 |
| **Gems** | 预制 Gem 和自定义 Gem 扩到更多免费用户；桌面管理器可以设置指令并附参考文件。 | 不是首发训练个人模型，也不是从这天才有 Gem 文件、任何语言的每项配置都可用，或已经支持分享。 |

这五项是主博客的五个段落。应用发布日志在同一天另列一条 **显式记住信息（Saved Info）扩展**，不应该把第六条并进 Search 历史或当成同一实验的另一种译名。以上是发布范围校验，不是今天的功能清单。〔[主公告及五个脚注](https://blog.google/products-and-platforms/products/gemini/new-gemini-app-features-march-2025/)、[同日发布日志](https://gemini.google/release-notes/)〕

<a id="model"></a>

## 二、先分“模型更新”“产品额度”和“文件作为哪一层输入”

**应用里的名称已经出现过。** Google 2 月 5 日的[当日发布](https://blog.google/feed/gemini-app-experimental-models/)已分别介绍普通的 2.0 Flash Thinking Experimental 和可联动 YouTube、Search、Maps 的同系版本；网页与移动均是推出范围。3 月 13 日晚了 **36 天**，宣布的是改进版、在该模型入口下支持文件，以及更多应用和更长的 Advanced 窗口。公告说模型擅长拆解提示，并以“更有效率、更快”描述这一更新，没给响应时间、输出速度、总 token、对照模型或任务样本。2 月已有的通用思考展示也不因 3 月深度研究新增过程展示而成为首次公开。

**“1M”是具体情形下的窗口规格，不是质量证据。** [1 月 30 日应用公告](https://blog.google/feed/gemini-app-model-update-january-2025/)已经在常规 2.0 Flash 更新时提过 Advanced 的 1M token 和约 1,500 页文件的示意上限；[应用日志 2 月 20 日条目](https://gemini.google/release-notes/)又说当时普通文件上传扩到所有 Gemini 用户，写着普通窗口 32K、Advanced 继续 1M，二者都有相应的用量规则。**3 月的新点是把 Advanced 的 1M 窗口明确落到这次升级的 2.0 Flash Thinking Experimental。** 不能从 2 月其他入口的 32K 给 3 月免费思考模式指定窗口，也不能拿 1,500 页示意换算任意 PDF、图片或混合材料。公告没有分列输入输出上限、文件预处理、应用返回内容如何计入窗口，亦没有证据说明长输入的每处信息都得到同等使用。品牌名相近也不能从开发者 SDK 型号反推消费端线上精确模型 ID、快照或路由。

| “文件”在不同入口是什么 | 这次发布实际说了什么 |
|---|---|
| 一次思考聊天输入 | 主公告说升级后的 2.0 Flash Thinking Experimental 支持上传。产品既有的上传功能和这一模型入口的扩大支持是两件事。 |
| Gem 的参考材料 | 创建时挂入供未来对话引用的文件，是把资料绑定到自定义配置。并非每次都完整载入整个文件，也没说改动模型权重。 |
| Deep Research 的证据材料 | 3 月 13 日主要描述公开网页研究；不能借用上两条替它宣布本地文件当作研究来源。[5 月 20 日 I/O 公告及应用日志](https://blog.google/products-and-platforms/products/gemini/gemini-app-updates-io-2025/)才明确宣布把自己的 PDF、图片等附进 Deep Research 并用于报告。 |

大窗口能容纳更多输入，文件能增加来源类型，检索系统能发现当前上下文之外的资料。对用户而言三者都像“给 Gemini 更多信息”，但约束各不相同。把某个入口的容量当作另一个入口的工作流准确性，是这篇发布最容易引发的跳步。〔[主公告前两节与 Gems 小节](https://blog.google/products-and-platforms/products/gemini/new-gemini-app-features-march-2025/)、[I/O 日志 2025.05.20](https://gemini.google/release-notes/)〕

<a id="research"></a>

## 三、Deep Research：一条工作流换模型、换入口、换覆盖

12 月已建立过可供人审阅的任务计划、网页搜索、综合与带出处的报告。本条只读三月的增量，首发的工作流和 1.5 Pro 背景见同档案 LR-437。作为过渡锚点，[Workspace 2 月 20 日公告的模型表](https://workspaceupdates.googleblog.com/2025/02/deep-research-available-for-google-workspace-in-gemini-advanced.html)同页明列了 **1.5 Pro with Deep Research** 与单独的 **2.0 Flash Thinking Experimental**，并另称带 apps 的思考模式当时不适用于工作或学校账户。说明“使用 2.0 思考聊天”和“研究模式已改跑 2.0”原本就是两条不同的可用性断言。[消费端 2 月 18 日移动公告](https://blog.google/feed/deep-research-gemini-mobile/)已说 Gemini Advanced 的移动端可用，2 月 20 日的 Workspace 研究公告却仍写网页先行、起始英语；可同时为真，因为主体不同。

3 月 13 日实质变化有三项：

1. **模型归属**：明确将 Deep Research 接到 2.0 Flash Thinking Experimental。Google 用规划、搜索、推理、分析、报告五段描述升级作用，没公布任何阶段的独立通过率、检索召回、引文核验率或控制同一批题的前后对照。模型变更和系统质量改善之间，中间还有工具、排序、上下文管理、预算与报告写作。
2. **可观察的界面**：主公告说网页研究运行中开始展示过程文本。看到进度或概述意味着更容易判断它有没有偏题，不能仅凭页面断定那里是完整的内部运算、实际访问的每个来源、或能够复现结果的日志。**主图确有数字**：公开的金融科技报告样例在状态卡上显示 **85 个网站**的研究进度。它是单个宣传图里的运行状态，不是去重后读完 85 个网页、报告引用了 85 个独立来源、平均 85 个网站或可用性上限。〔[原始宣传图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/03.13_Moment_Still_v05_Opt01.width-1200.format-webp.webp)〕
3. **入口和开放范围**：英文主公告的免费试用是“每月几次”，写的是全球逐步推出、45+ 语言；可从新提示栏或模型下拉进入。支持的界面语言数量不是检索语言和地理覆盖的统计。首日 [拉美西文稿](https://blog.google/intl/es-419/actualizaciones-de-producto/informacion/nuevas-funciones-de-la-aplicacion-gemini-disponibles-para-probar-sin-costo/)把免费开放写作先从美国开始、之后数周推向全球。两者都不证明全球同刻到位，不宜在没有分地区时间表时选一个文案填成实际铺开日。

**复核 A：10 份的分母到底是谁。** [Workspace 同日更新](https://workspaceupdates.googleblog.com/2025/03/gemini-gems-deep-research-available-for-more-google-workspace-customers.html)列出六行版本组：Business Starter、Enterprise Starter、三种 Education 版本、两种 Frontline、三种 Essentials、Nonprofits，按条目展开 **1+1+3+2+3+1=11 个列名**。对这些新增范围，Deep Research 的具体限制为 **每用户、每 30 天、10 份报告**；Deep Research 和 Gems 当时限 18+、网页端，移动端另行安排。快速及定期发布域从 3 月 13 日开始，官方给出 **1–3 天**可见窗口；已经有 Gemini Advanced 的 Workspace/Education 客户则写明不变。不能把这十份算成“全部消费者免费每月十份”，也不能把可见窗口算成某天所有企业账户都验证上线。主博客接入应用及个性化的 Workspace 排除项不取消这两项 Workspace 权益，它们分别约束不同功能。〔[同日公告 Additional details / Rollout pace / Availability](https://workspaceupdates.googleblog.com/2025/03/gemini-gems-deep-research-available-for-more-google-workspace-customers.html)〕

<a id="personalization"></a>

## 四、个性化：先有授权资格，再有“这道题值得用吗”的判断

[同日专题](https://blog.google/products-and-platforms/products/gemini/gemini-personalization/)补上主公告省掉的条件。对 Search 历史，原文列出的三项必要条件是 **选中 Personalization (experimental)、同意 Gemini 与 Search 历史连接、Web & App Activity 已开启**。在网页推出及账户符合条件等前提下，三项同时满足才进入可用范围；Google 还说模型逐次看提问是否可从这种信息受益，因此“接上”不等于“所有提问都取历史”。用读者符号表示，授权资格是 $E\land M\land C\land W$，其中 $E$ 是地区、设备、账户等可用性，$M,C,W$ 分别是模式选择、同意连接和活动设置。资格成立之后的“相关性判断”是另一步；公开文本没有给其命中率、阈值、抽取粒度或检索策略。

看过专题原图的**产品控件**：下拉项把个性化标成实验、附 Search 历史说明；确认窗口提供同意和拒绝两个不同操作，正文还说明使用实验时会显示带撤销链接的提示横幅。观察的是 Google 的公开固定样图，不是实际账户测试。所谓透明度是**界面可以说明按其说法使用了哪些来源**，它本身不足以独立验证每条内容来自哪里，或者回答是否误拼了两个无关片段。撤销的是文中所说的这项连接权限，不应从该按钮顺带推断历史原始记录、已经生成的回复、保留周期或训练用途会如何变化。〔[专题 How it works 与 Privacy and data controls](https://blog.google/products-and-platforms/products/gemini/gemini-personalization/)〕

**复核 B：同样能让答案“更个人化”，不一定是同一个来源。**

| 来源或功能 | 可定位的前后版本 | 与 3 月 Search 实验的差别 |
|---|---|---|
| 直接保存的信息（Saved Info） | 应用日志 **2024-11-19**：英语、Advanced 的显式保存；**2025-03-13**：单列条目，向更多 Gemini 用户和 40+ 语言扩展，工作/教育仍有排除。 | 用户明确给出的信息可以查看、修改、删除。显式保存的扩展不是把所有活动历史纳入个性化。 |
| Gemini 既有对话 | 应用日志 **2025-02-12** 列为优先功能，[The Keyword 2 月 13 日](https://blog.google/feed/gemini-referencing-past-chats/)记英语、Gemini Advanced、网页及移动起步；3 月专题说“未来数周”将扩到更多用户。 | 回看相关旧对话的范围与对话设置有关，不需要先把它和外部 Search 历史叫成同一项功能。这里也不因“未来”已经写上就登记为 3 月 13 日完成。 |
| Google Search 历史 | **2025-03-13** 新的 opt-in 实验，同日专题给出三重必要条件及逐次相关性判断。 | 是个人活动来源的一项实验，不是普通 Google Search 查询，也不是把公开网页研究自动绑定到过去的个人活动。 |
| 普通应用连接及显式提供的材料 | 2 月的应用联动、3 月的连接器扩展、此前就有的文件上传和 Gems 是各自的发布线。 | 某任务下连接器可以检索或完成某种动作；不因此自动得到长期记忆、历史推断或使用其他来源的许可。 |

专题首发适用于符合资格的 Gemini 和 Advanced 网页用户，移动端渐进；排除未满 18 岁、Workspace/教育用户，以及 **欧洲经济区、瑞士和英国**。专题的“超过 45 种语言”与应用日志的“超过 40 种语言”都是下限，不能据二者差算“少 5 种”或断言名单相同。“用户早期反馈说有帮助”没有给样本、题目、盲评、对照或不相关数据的误用率，不能据此估计搜索历史带来的平均效果。专题提到**未来数月**用 Photos、YouTube 扩展个性化，是该实验未来的上下文来源，不同于当日所述 Photos 连接器将分批接入。〔[专题 Availability 及脚注 1–4](https://blog.google/products-and-platforms/products/gemini/gemini-personalization/)、[应用发布日志](https://gemini.google/release-notes/)〕

<a id="apps"></a>

## 五、互联应用：读到同一个名字，不等于同一个推出范围

**先分既有扩展和思考模式支持。** [Workspace 2024-10-21 的公告](https://workspaceupdates.googleblog.com/2024/10/gemini-app-extensions-calendar-keep-tasks-beta.html)已把 Calendar、Keep、Tasks 纳入特定 Workspace 用户的开放 Beta。Gemini 应用日志 **2025-03-03** 说包括 Calendar、Tasks、Keep 的一组既有扩展已经在所有 Gemini 支持语言可用，条目语境为 Android；**3 月 13 日**说的是把更多应用接到 **2.0 Flash Thinking Experimental**，并先从英语开始。通用扩展存在、某个模型能用、某个组织获准用是三个不同条件。主公告说 Notes，3 月 3 日及 Workspace 文档对应服务称 Keep；不要另外计出两个不同的新增笔记连接器。对 Workspace，另有 [5 月 13 日六项应用正式可用的公告](https://workspaceupdates.googleblog.com/2025/05/google-workspace-apps-are-now-generally-available-for-the-gemini-app.html)，只补明这个企业发布阶段，不能证明 3 月的个人实验已经进入企业端。〔[应用日志 2025.03.03、2025.03.13](https://gemini.google/release-notes/)〕

可以用主公告的普通烹饪示例理解边界：找一份菜谱是检索，把材料存进清单是对另一个应用的写入，找门店是第二个检索。用一句话提出三个目标，并非三个目标都完成的回执。实际成功至少要求所需应用受支持、账户权限覆盖每个动作、产出的材料映射正确，且写入的状态如用户预期。博客没发布对照、工具调用记录、错误被检测后如何处理，或整体成功的分母；也没说三步全部成功的比例，不能把模态界面演示说成流程的原子性保证。一个历史上已经公开的边界例子是：2024 年 Workspace Beta 公告写明涉及多个应用时，若一项所需服务未开启，则不会完成这些动作。这只说明老 Beta 的设计，不能凭它给新版思考模式规定同样的失败语义。〔[主公告 Connected apps 及脚注 3](https://blog.google/products-and-platforms/products/gemini/new-gemini-app-features-march-2025/)、[Workspace Beta Additional details](https://workspaceupdates.googleblog.com/2024/10/gemini-app-extensions-calendar-keep-tasks-beta.html)〕

**复核 C：Photos 的首日脚注与今日文案有可定位的改动。**

| 材料 | 真的能从它得到什么 |
|---|---|
| [2024-09-05 Photos 公告](https://blog.google/products-and-platforms/products/photos/google-ask-photos-early-access/) | Ask Photos 本体已经在 Google Photos 应用内对部分美国用户先行。这是产品内图库搜索功能，不是 Gemini 应用已接入图库。 |
| [3 月 13 日英文首日快照](https://web.archive.org/web/20250313161347id_/https://blog.google/products/gemini/new-gemini-app-features-march-2025/)及 [3 月 22 日快照](https://web.archive.org/web/20250322022046id_/https://blog.google/products/gemini/new-gemini-app-features-march-2025/) | 正文是“未来数周”接入 Gemini；脚注 4 把首次推出写为英语、移动端、美国 18+ Ask Photos 用户，**明确排除伊利诺伊州和得克萨斯州（IL、TX）**，不含 Workspace/教育。历史公告中出现过这两州排除，不是对今天范围的判断。 |
| [现行英文公告脚注 4](https://blog.google/products-and-platforms/products/gemini/new-gemini-app-features-march-2025/) | 正文仍写未来数周；脚注仍写美国 18+ Ask Photos 用户、英语和移动端，已不见这两个州的括注。结构化修订时间是文章层记录；仅凭括注消失不能得出两州实际开通的日期或政策原因。 |
| [同日拉美西文公告](https://blog.google/intl/es-419/actualizaciones-de-producto/informacion/nuevas-funciones-de-la-aplicacion-gemini-disponibles-para-probar-sin-costo/)、[应用日志 2025.03.13](https://gemini.google/release-notes/) | 它们在合并列表里用更接近现在时、较少前提的表述列出 Photos。把此表当作产品方向或目标覆盖；首发分母以英文带脚注的明确条件为准，不能从本地化页面的语法推出拉美账户已能使用。 |
| [Search 个性化专题](https://blog.google/products-and-platforms/products/gemini/gemini-personalization/) | 说未来数月 Photos、YouTube 可以帮助个性化。这里讲的是未来丰富上下文的能力，不能用来证明直接照片连接器、个性化取图库数据、或 Google Photos 应用中的 Ask Photos 在同日同范围发布。 |

两个先后保存的网页和同一活页有三处可对比的文字，仍没有运营日志：**已定位原脚注、已定位移除的内容、未定位实际启用范围变化。** 新闻首图把照片示意与其他功能放在同一张图，不构成实测。滚动更新的 [产品帮助](https://support.google.com/gemini/answer/15734842?hl=en)是后来界面及资格的文档，也不可以把如今列的国家表逆推到 2025 年 3 月。以上不引用样图里的个体信息，不访问图库。

<a id="gems"></a>

## 六、Gems：把提示和参考资料变成可重用配置，然后扩大谁能用

[2024 年 8 月 28 日原始发布](https://blog.google/products-and-platforms/products/gemini/google-gemini-update-august-2024/)已经向 Advanced、Business、Enterprise 推出 Gems。按当时与 3 月的描述，用户可以选一个预制助手，也可以给一个持久的 Gem 配置起名、写指令，让多次对话复用这份设定。例如用于数学学习的 Gem 可以固定“先说明变量、给一个最小算例、再问两个自测问题”的处理习惯；附件可以是一份通用课程说明。这样节省的是重复交待任务准则的时间，不涵盖对准确性、学习增益、持续自治执行或个别用户测评的证明。公开发布也没表明每个 Gem 独有训练权重、能继承所有个性化数据，或跨用户传播时具有某种固定授权机制。

**复核 D：三个“新”不在同一天。** 创建自定义 Gem 的首发在 8 月；[Workspace 2024-11-12 文档](https://workspaceupdates.googleblog.com/2024/11/upload-google-docs-and-other-file-types-to-gems.html)和应用日志已明确支持给 Gem 指令附参考文件，从英语开始，例子包括 Docs/Sheets 等 Drive 资料。按发布日差，这比 3 月免费扩围早 **121 天**。3 月将该已存在的入口扩到更多用户、在消费博文说明桌面管理器，并针对网页端新增 Workspace 档位另报。此时消费博文“人人”的脚注仍限定部分语言、18+、有互联网且用浏览器完成设置。Workspace 公告还区分 Gemini 内有资格使用 Gems，与通过 Drive 附文件所需的 Workspace 应用连接；文中说 Gems/研究等是默认可供该合格范围使用，不等于所有 Drive 文件自动授权给 Gem。〔[主公告 Gems 与脚注 5](https://blog.google/products-and-platforms/products/gemini/new-gemini-app-features-march-2025/)、[Workspace 3 月 13 日 Getting started](https://workspaceupdates.googleblog.com/2025/03/gemini-gems-deep-research-available-for-more-google-workspace-customers.html)〕

另两条日期使“全开放”更容易校正：[5 月 2 日 Workspace 周报](https://workspaceupdates.googleblog.com/2025/05/release-notes-05-02-2025.html)才明确记载在所有受支持语言为 Gem 指令附文件；[9 月 18 日分享公告](https://blog.google/products-and-platforms/products/gemini/sharing-gems/)另发布自定义 Gem 分享。可创建、可加文件、可跨用户共享，以及各项可用语言，需要分别落下版本标记，不能用“Gems 已经推出”一次填满。

<a id="evaluation"></a>

## 七、后来的数字能核算什么，不能回填什么

发布日志和 [3 月 18 日 Canvas / Audio Overview 原公告](https://blog.google/products-and-platforms/products/gemini/gemini-collaboration-features/)把文档编辑和音频概览另列在 **5 天后**；音频可用来转述 Deep Research 报告，不因此成为新的原始证据。[3 月 25 日 2.5 Pro 发布](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-thinking-updates-march-2025/)先给 Advanced 试用，[应用日志 3 月 29 日](https://gemini.google/release-notes/)又列为受限地扩到普通 Gemini。这两次是**聊天模型入口**的日期。**4 月 8 日**才有单独公告说 Advanced 可以用 **2.5 Pro Experimental 做 Deep Research**，与本条 3 月 13 日相差 **26 天**；当时写在现行公告里的 Workspace 补充也仍注明其 Deep Research 移动端未可用。到 5 月 20 日又宣布 2.5 Flash 驱动的免费 Deep Research 和研究输入材料扩展。这个顺序足以反对一个常见推断：模型先在下拉菜单出现，就把所有带 Deep Research 名称的结果换成那一版本。〔[4 月 8 日研究模式公告](https://blog.google/products-and-platforms/products/gemini/deep-research-gemini-2-5-pro-experimental/)、[5 月 20 日应用更新](https://blog.google/products-and-platforms/products/gemini/gemini-app-updates-io-2025/)〕

**复核 E：用 4 月研究版本的第一方图，检查“超过 2 比 1”到底是什么。** 4 月 8 日文章的[现行原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/User_Preferences_for_Gemini_vs._.width-1200.format-webp.webp)比较人工评阅者对**研究查询所产报告**的偏好，图中对照明确是 OpenAI Deep Research；正文用的是更宽的“其他领先提供方”措辞，但原图不支持概括到所有对手。任务涵盖专业及个人研究场景；未公布题目、站点快照、预算与逐项票数。图把广度（范围覆盖）、完整性（已涉及主题的深度和透彻）分开，还把遵循要求和写作质量各列。下面只复算图中数字，不是此次 2.0 Flash Thinking 的技术指标。

| 图中评审维度 | Gemini 2.5 Pro Experimental Deep Research | OpenAI Deep Research | 换算：领先百分点 / 偏好比例 |
|---|---:|---:|---:|
| 总体 | 69.9% | 30.1% | 39.8 / 2.322 倍 |
| 遵循指令 | 60.6% | 39.4% | 21.2 / 1.538 倍 |
| 广度 | 76.9% | 23.1% | 53.8 / 3.329 倍 |
| 完整性 | 73.3% | 26.7% | 46.6 / 2.745 倍 |
| 写作质量 | 58.2% | 41.8% | 16.4 / 1.392 倍 |

算术上，$69.9/30.1=2.322$，支持**这个画出的总体比例**。遵循指令和写作质量不到 2 倍，四项维度的等权均值 **67.25%** 也不等于总体的 **69.9%**。因此不可把“超过 2 比 1”扩写成每一项均领先两倍、总体是四栏等权平均，或事实正确率上升了 39.8 个百分点。每行合计 100% 也不能说明一定没有平局，图没有报告投票聚合和平局处理。

分母未知可用一个反算来说明。**条件**是五行同一个整数查询数 $N$，每行每题恰好产生一次二选一有效偏好，各百分比显示到一位小数。令 $a$ 为率的千分数（69.9% 对应 699），整数计数 $k$ 需满足 $|1000k/N-a|<0.5$。逐一考察候选整数，有两组不同的相容分母：

| 假设有效查询数 | 按上表顺序的五个 Gemini 计数 | 检查总体 |
|---|---|---|
| 498 | 348、302、383、365、290 | 348/498 ≈ 69.88%，显示为 69.9% |
| 502 | 351、304、386、368、292 | 351/502 ≈ 69.92%，也显示为 69.9% |

在这个共同分母模型中 498 是第一个相容的整数，但原图没有给出共同分母或二选一计票设计，**498 不是可用的样本量下界**，上面两组也不是恢复出的原始票数。不能据这张图计算显著性、置信区间或通过率。外部的评价方案也另有一套题目、模型版本和量尺，详见 LR-437 的独立评测部分，不把它与这张内部偏好图合在一起。3 月公告缺失的“同题、同时间范围、同网页依据、同规则”的新旧 Deep Research 对照，4 月这幅不同版本、不同对手的图没有补齐。

<a id="verdict"></a>

## 八、这篇文章适合怎样进入综述

**可作为有条件的历史事实：**

- 2025-03-13 的技术事件，是 Gemini 应用把 2.0 Flash Thinking Experimental 接到研究编排，并同时扩大试用、工具入口和自定义配置的可用性。它不是 2.0 Flash Thinking 首次出现，也不是对 Gemini API 检查点的发布。
- 个性化是另一个需要 opt-in 的实验，首发明确是 Search 历史、有设置与地区限制；可以与同日的工具连接和显式保存信息扩展并列，但不能合称“模型获得了全部个人数据”。
- 部分 Workspace 版本扩大到 Deep Research 和 Gems，有独立的网页、年龄及 10 份/用户/30 天的口径；Photos 则是预告和逐步接入，且原始脚注有后来删去的地理限定。它们展示了消费、组织、平台和连接器的发布条件如何交错。
- 对“更快、更高质量、更懂个人”的宣传句，在三月只能引用为厂商定性声称。可数的公开规格和图标不自动变成效益分母。四月可据自己的图报 **另一个版本**在所画偏好对照下的 69.9:30.1，不能据其证实三月任一功能的效果。

**还缺什么。** 没有消费免费档的精确试用次数和用量分布，也没有当日各地移动覆盖和 Photos 首批实际启用日志。没有三月应用检查点 ID、各模式上下文构成、研究任务引用及耗时对照、连接器端到端成功日志，或个性化判断的公开准确率、过度个性化率。若未来做可判别的比较，应把**选择哪条工作流、权限能否取得、来源能否对得上、结果是否正确**分别记为不同的终点，并固定版本、来源时点、题目及审核标准。本稿未开任何功能、未验过任何真实账户的权限、未发起报告请求，不以可用性文案替代实际测量。

**可查的原件指纹。** [首日英文旧路径存档](https://web.archive.org/web/20250313161347id_/https://blog.google/products/gemini/new-gemini-app-features-march-2025/)回放 HTML 358,495 字节，SHA256 `2be737284c6add6b27c479bdd4d74db58d4cb20437e84959ab9b943611059473`；[3 月 22 日旧路径存档](https://web.archive.org/web/20250322022046id_/https://blog.google/products/gemini/new-gemini-app-features-march-2025/)回放 HTML 384,253 字节，SHA256 `6f1cfda115928fec167d1ce854b081bef10851065a0be3a242bc31aee12cd16c`；[四月对照原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/User_Preferences_for_Gemini_vs._.width-1200.format-webp.webp)43,422 字节，SHA256 `db57600c33ad269f6f352f15ae71459b70e3d5cae3f60547ff85fa5614359a11`。SHA 对应此次所读的具体文件，不用于把会更新的活动页面固定成同一版本。
