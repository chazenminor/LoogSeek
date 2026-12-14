# Google Antigravity：代理完成任务后，人究竟需要审什么？

> ID: MK-20261213-LR-535
>
> Google #156 · 2025-11-20 · Google Antigravity Team · [Build with Google Antigravity, our new agentic development platform](https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/)
>
> 主文是开发者发布，不是受控的生产率实验。同期背景用 [2025-11-18 Gemini 3 发布](https://blog.google/products-and-platforms/products/gemini/gemini-3/)；另以官方 Codelab 及之后的产品文档核读审查界面和材料边界，后期示例不充作首发功能或成绩。

## 一、最值得审的是证据与版本之间的关系

后续官方文档里，书签读取示例的两张图给出两组数字。**Walkthrough** 左侧会话报 **3 个文件、+38／−0**，正文嵌有 **5 项测试通过、0 失败**的文字输出；另张 **Review** 图选择 `Uncommitted`，只显示 **2 个文件、+30／−0**，其中实现文件已暂存，测试文件未暂存。两幅图足以把问题说清：会话说改了哪些文件、此刻工作区显示哪些差异、某次验证报告通过了什么，是不同读数。看不见共同的提交或快照标识，就不能把 38−30 的 8 行自动归给某个漏审文件，更不该把 5/5 当作当前合并候选的验收票。[Walkthrough 原图](https://antigravity.google/assets/image/docs/artifacts/artifact-walkthrough.png)；[Review 原图](https://antigravity.google/assets/image/docs/review-changes/review-changes-app-pane.png)；[官方 Review 范围说明](https://antigravity.google/docs/review-changes/)。

Google 的发布把人从持续盯每步动作，部分转成在几个关节点审查计划、差异和验证。其价值是**缩短找证据的路径**；要让整项任务可交接，仍需分开四件事：人准许做什么、候选版本改变了什么、哪些目标已经在那个版本被验证、谁对结果签收。只完成前三件中的任意一件，不能自动替代其余步骤。这个判断来自读者对发布与文档的对照，不是 Google 测过的因果结论。[发布 “Verify with Artifacts, not logs”](https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/)；[后续 Walkthrough 文档](https://antigravity.google/docs/walkthrough/)。

## 二、先分清平台、模型与两个工作界面

11 月 18 日的产品发布已把 Antigravity 作为开发平台推出；11 月 20 日是本篇 Google 开发者说明的题头和结构化发布日期。后者谈的是公开预览时的编辑器、管理界面、工具接续、Artifacts 和可选模型，并不能当成今日套餐、默认权限或版本支持说明。同期 [Gemini 3 发布](https://blog.google/products-and-platforms/products/gemini/gemini-3/) 还分别点名 Gemini 3 Pro、用来控制浏览器的 Gemini 2.5 Computer Use，以及图像侧的 Gemini 2.5 Image。产品把这些能力组织进任务是一项工程职责；其中一个模型的编程或网页榜单成绩，不能拿来当代理任务的验收正确率。

沿正文 “A new way to work” 看，**Editor View** 面向人还在现场的同步工作：补全、行内指令、上下文都围绕手头代码。**Manager Surface** 面向派出并观察多个异步任务，作者称可跨不同工作区。开发者发布的 [原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/editor-open-agent-manager.original.png) 是很具体的边界证据：中央是编辑器欢迎页，顶部有 `Open Agent Manager` 入口，右侧 Agent 面板处于 `Planning`、选择 `Gemini 3 Pro Preview`。它看得见两个入口之间的切换关系；画面中没有并发运行列表，更未显示多个任务互不影响或同一分支自动合并的效果。能跨工作区调度是发布说明，而隔离程度、冲突率和合并正确性在这幅图上不可测。

同步审查和异步审查的区别也不只是窗口换了位置。同步时，人可能看见旧文件如何改到新文件；异步时，人回来面对的是代理的事后记录，如果只收到“已完成”，原任务哪里收紧、测试在哪次修改之后运行、哪个工作区仍未接受会丢失。审查单位因此从“眼前这段代码”扩大到**具有目标、范围、版本和证据的任务候选**。Artifacts 的设计实际是在这个时间差上补回最低限度的上下文。[2025 年开发者发布](https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/)。

## 三、首发图上的绿色勾，究竟勾了什么？

[2025-11-20 发布所附的原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/settings-review-policy-manual.original.png) 上，代理先说已更新卡片配色的**实现计划**；卡片摘要仍是把红黑配色改成每张随机配色。下面绿色勾的标签是 `Proceeded with Implementation Plan`，并标明当时以人工方式继续，旁边显示 `Request Review`。研究该图不能跳过标签直接看勾：图里被确认的是**让方案往下走**。图没有展示最终的卡片、完整差异、测试执行结果，不能证明颜色改了、可读性达标或工作已验收。更不能从一个示例反查当时所有计划/差异/命令的权限默认值。配色图里使用“可读性更好”的措辞，和一组实际验证过的对照色值或对比度结果也不是同一命题。

正文一方面说人可在 Artifact 上就地反馈而不用时时停在现场，另一方面用这张图展示了一个人工继续的实例。两者可以共存：文档式评注是**反馈媒介**，继续或停下取决于任务阶段、授权状态和使用配置。后续 [Artifact review 文档](https://antigravity.google/docs/artifact-review/) 具体区分了需要审查的计划或候选差异，并把某些继续按钮与计划审批联系起来；[IDE Codelab](https://codelabs.developers.google.com/getting-started-agy-ide#6) 也提醒例程有时在形成计划后就进入编码。不同材料的产品表面与时间版次不同，不能拼为“有计划就自动强制等待”或“能评论就永远不会等待”。在事先只允许本地普通开发的情境里，动手许可和事后认可应各自核对，而不是从代理说已经开始倒推许可成立。

这给本篇标题一个可操作但非产品承诺的定义：**审计划**是在核范围和标准；**审实际差异**是在核实现符合性；**审验证**是在核结果能否从明确条件复得；**验收**是对特定候选的判断。发布图证明其中一个关点进了界面，没有证明其余三个关点自动成立。

## 四、三类发布场景，实际上要求三种完成证据

发布正文给出三个正常开发情境，不是三套有对照组的实验：

| 发布举例 | 人与工具各在做什么 | 在本地开发里审到什么才够 |
|---|---|---|
| 新功能从编辑器、终端走到浏览检查 | 代码可能改对，也可能只是服务启动成功；页面另提供运行观察 | 目标行为对应的差异与实际验证，确认运行的是该版本和该配置 |
| 按要求更改 UI，交截图与 Walkthrough | 脚手架把视觉效果和修改说明放在一起 | 对照原需求查看关键状态；若要求交互或保留数据，还需过程与重新读取的证据 |
| 后台维护或一般缺陷修正 | 作者描述复现问题、形成测试、提出修复的接续 | 能区分旧版本未满足和新版本满足的同一验收准则；说明测试与实现各改了什么 |

在第一个场景中，编辑器看到的是候选代码，终端看到的是过程的 exit/输出，浏览器看到的是运行时的一部分。只有三者确实指向**同一个可审版本**，才可联合支持结论。比如修改后曾开过服务却没有确认构建刷新，浏览器里看见的功能是另一轮的；如果基线已有该效果，即使截图真，也不能归因给这一次改动。第二个场景中的截图更适合回答“某个分辨率下，颜色和排版是不是这样”，而不是单独回答“所有状态下仍可操作”。第三个场景里，若同一份修改把测试期望也改宽了，只看新版本通行可能把要求变化误认为缺陷修复。这些是对作者三个举例的证据分析，不表示原演示一定出现了上述问题。[原文 “Practical use cases for your workflow”](https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/)。

同期 [飞行追踪应用宣传片](https://www.youtube.com/watch?v=22B5Yu0oVS0) 的公开描述称代理完成计划、编码与基于浏览器的验证；在 [发布页](https://blog.google/products-and-platforms/products/gemini/gemini-3/) 的 HTML 元数据里它被标为宣传视频，上架日 2025-11-18。实际可读的 [官方缩略图](https://i.ytimg.com/vi/22B5Yu0oVS0/hqdefault.jpg) 显示一个航班卡片的界面构图。本文核的是原文说明、影片身份及公开静态缩略景，不把画面上的航班信息当作实时数据证据，也没有从宣传片复建仓库、测试或剪辑以外的时间线。这个演示能说明作者想让人看见什么样的端到端体验，不能作为任意输入、真实数据源、生产可靠性或独立执行质量的测量。

## 五、第一处可重数的底账：Codelab 的任务列表里还没有验证结果

[官方 IDE Codelab §7](https://codelabs.developers.google.com/getting-started-agy-ide#6) 用一个本地待办应用展示四步体验。规划材料写明用 Flask 与 SQLite 做增删改查；后续应能看到具体代码差异，运行时再做手工检查，最终用 Walkthrough 汇报做了什么。教程里的 [计划卡原图](https://codelabs.developers.google.com/static/getting-started-agy-ide/img/935372be9721a21c.png) 有 `implementation_plan.md` 与允许进入下一步的按钮，没有“待办应用已建成”的运行证据。它示范的是**意图如何提交给审阅者**。教程文字还允许对计划、代码或结果材料发表评论；评注完成与采纳修改并不是由同一个图标证明的。

把 [任务列表原图](https://codelabs.developers.google.com/static/getting-started-agy-ide/img/5eb1f122174855a8.png) 真正数一遍，共 **8 项**。2 个勾，分别是依赖与数据结构；1 个斜杠，对应后端逻辑进行中；还有 5 项是空框。最后两项分别是运行后手工查增删改查、样式和响应布局，以及写 Walkthrough，**这两项在镜头里都未完成**。由此可以很有把握地说图中 2/8 项标为完成，却不能说“完成了 25% 的开发工作”或“已有 25% 的功能验收”。表项不是等工作量，2 项又都是前置；图上也没有通过率分母或测试结果。教程后文说可能启动浏览器尝试操作，材料也可附图或录屏；这仍是教学流程说明，不提供对这张任务表所在工作区的原始后验测试记录。[同一 Codelab 的 Code changes 与 Walkthrough](https://codelabs.developers.google.com/getting-started-agy-ide#6)。

这个例子让发布里的 Artifact 变得可拆解。**Implementation Plan** 是待做的技术主张，适合检查需求是不是理解错了；**Task List** 是代理维护的进度账，适合查哪里还有未知；**代码差异**是某一基线下的内容证据，适合核改了什么；**Walkthrough** 汇总实际改动与声称做过的验证，适合定位附件与向代理追问；**截图或录屏**是对某时刻/路径的观察。把这些材料放在一处是检索上的进步，但它们叠加后也不会自动生成独立验收。如果任务失败，零结果、未执行和仅观察到部分行为也应该在材料里可见，而不是用更多篇幅的摘要补齐。

## 六、第二处硬锚：书签 Walkthrough 的五项结果是什么？

后续 [Walkthrough 文档](https://antigravity.google/docs/walkthrough/) 的 [书签示例原图](https://antigravity.google/assets/image/docs/artifacts/artifact-walkthrough.png) 比发布文的泛称多了可核查的细节。图左依次出现计划、带 **2 条评论**后继续、代理报告实现与验证、Walkthrough 以及打开 Review 的入口。图右按实现文件、测试文件与 README 分别写变动，下面嵌入一次测试运行的文字输出。输入栏显示的是 **Gemini 4 Argon Medium**，而历史发布原图是 **Gemini 3 Pro Preview**；因此这是**后期 App 文档的示范**，不能填回 2025 首发结果。左侧还有代理工作计时的一次“27 秒”显示，它既不含可核的人类审查与测试复跑时长，也不是生产率样本。

中间验证区的 5 行勾与底部 **5 项、5 通过、0 失败**相符。按可见测试名分组，前三项围绕原有风格的列表、基本请求约束与新建条目的校验；最后两项题名才直接指向此次按编号读取：一行查已有编号能取得对应条目，另一行将多类未找到的输入写入**同一条**测试标题。因而能从画面点出五条测试记录，不能把最后一行的几个条件拆成几个独立通过数，也不能断言五项都是这次新增。画面上给的是 Walkthrough 嵌入的文本片段；虽然比“测试全绿”的话好核对，但没有原始运行 ID、完整输出、断言源码、依赖环境或快照号可作独立复验。[原图的 Validation Results](https://antigravity.google/assets/image/docs/artifacts/artifact-walkthrough.png)。

数值的正确用法是区分三个分母：**5**是输出里可见的测试条数；**2**是可见标题中直接指向新读取行为的条数；本次所需验收需求总数并未以同一份可独立核对的清单给出。“5/5”可以给评审者一个检查入口，不是完整功能覆盖率、真实输入下的成功率、也不是五个代码任务均已通过。两条已提交的评论也只证明示例呈现了反馈事件，并不证明每条要求都已落在最后的代码与测试上。

## 七、第三处硬锚：审的是哪份 diff，决定“看过代码”的含义

打开 [Review 原图](https://antigravity.google/assets/image/docs/review-changes/review-changes-app-pane.png)，上方范围是 `Uncommitted`、总计 **+30／−0**。右栏把 `bookmarks.js` 放在已暂存区，把 `bookmarks.test.js` 放在另一组未暂存变更；对应 **+10** 与 **+20**，正好加成 30。主区域能看见新增读取逻辑，但部分上下文折叠，图没有展示完整文件或整个项目。最重要的是，**暂存是收集候选修改的状态，不代表人已签收**。只暂存实现文件的那一刻，连“测试内容进了同一候选提交”都要另证；即使本地工作区的两文件一起跑过，不能自动推给只包含其中一个的提交。

横向再看 [Walkthrough 原图](https://antigravity.google/assets/image/docs/artifacts/artifact-walkthrough.png)：修改摘要明列 **实现、测试、README 共三份**，会话变更卡写 3 个文件、+38／−0。后续 [Review changes 文档](https://antigravity.google/docs/review-changes/) 列明至少几个不同视图：未提交的工作区内容、从分支基线开始的差异、整场对话的代理修改，以及通过某一回合卡片得到的单回合视图。它们回答的分别是“现在还挂着什么”“相对某基线发生了什么”“这个代理碰过什么”“这一回合改了什么”。同一个工作区都可能不同，更不用说两张教程图未给共同提交或拍摄时点。**30 与 38 不矛盾，但不足以对账**：可以假设 README 已在片外提交、已被排除，或这两图根本是不同快照；没有证据选一种，更不能称 README 恰好 8 行。

任务验收最易漏这层范围选择。只审“本次代理修改”会漏合并候选中别的改动，只审“未提交”会漏已经提交而仍在候选里的东西；反过来，把整个工作区全部差异算到本轮代理头上，又会污染责任边界。适合异步交接的是让每条主张都可指回一个明确差异范围和基线，必要时再核最终可采纳的整体，而不是只截图一个漂亮的绿块。

## 八、为什么“用 Artifacts，不用 logs”只能当作界面原则？

长日志不适合作为交接的第一屏，是因为它们按动作时间排，无从直接回答“哪条验收条件有证据”。但日志和机器结果作为**可追索上一层**，正是生成式摘要的约束。这里有三种常被混叫“验证”的东西：

- **代理叙述**：例如说已实现、已验收，或者列出多条操作。它是要审的主张；断言再详细也不产生观察独立性。
- **可追索观察**：例如某份真实差异、运行器产生的输出、特定环境的由工具捕获的画面。有了生成时间、输入条件与版本标识，评审者才知道能用它判断哪个问题。真正执行过检查，也不代表测试设计已覆盖需求。
- **复核后的验收判断**：评审者比对任务、差异与观察，检查遗漏，必要时依据同一准则复核。结论只要还有承重项没有证据，就写“候选待验收”或写明有条件接受。代理和评审者碰巧看到相同文本，不能当作两次独立验证。

于是，我会将发布的主张理解成“**先给可评论的索引，再允许下钻证据**”。作者的 [Walkthrough 页面](https://antigravity.google/docs/walkthrough/) 本身就把验证指令、输出、截图或录屏列为可入文的内容；[后续验证说明](https://antigravity.google/docs/learn/verification-and-guardrails/#build-a-layered-verification-loop) 又把确定性检查、真实运行检查和独立复核分开。这与线程里只留下工作总结有实质差别。好的摘要会说明它选了什么、遗漏什么、点到哪里看原记录；坏的摘要可能只把最大的绿色勾搬到首页。

对审查来说，证据所带的身份至少包括**任务/要求版本、被测候选版本、所在工作区、执行环境与数据条件、检查入口与完整结果**。如果候选包含未提交内容，单一个基线提交号仍不能描述它；若相同代码在不同依赖/夹具下跑，提交号相同也不像同一个试验。这里的身份字段是读者提出的查验规则，不是声称 Antigravity 自动捕获或锁定了这些字段。

## 九、一个反例：截图能诚实而结论仍然错

**读者示例，不是官方演示测量。** 假定要求是“在本地待办应用修改一条标题，保存后刷新仍能看到新标题”。Walkthrough 的最后一屏同时有新标题和绿色保存提示。它可能如实记录了那一帧，却同时兼容两种情况：新标题已写入后端，或界面先更新了显示、实际保存尚未发生。把两个假设区分开需要改变观测条件，不能再拍一张同一状态的照片。

| 待判断的句子 | 有信息量的观察 | 没有排除的情况 |
|---|---|---|
| 数据录入后，完成提示和标题正常显示 | 比对那一帧的文字、界面状态与所选对象 | 只改变了客户端显示，保存未实际生效 |
| 同一条记录刷新后仍是新标题 | 在同一候选版本、已知初态下核刷新前后同一记录的内容，保留连续轨迹 | 刷新同一会话也可能沿用会话侧缓存；如果原要求只写刷新，这已是必要直接证据，不等于跨会话保存 |
| 更高要求：从独立会话读取仍一致 | 明确目标版本和非同会话的读回条件，核记录身份 | 没检查其他数据模式、迁移或大规模情况，不能外推全部 |
| 这次修复造成了效果 | 按相同准则比较旧基线与候选，查实现和断言各自的差异 | 单次过关而未覆盖回归集，或其他同时改变的配置导致差异 |

因此，要求本来只是“同一会话刷新”，就不该凭想象额外要求跨设备部署；要求确实是持久保存，也不能把展示态当结果。把需求中的动词、对象和反事实拆开，便能知道**该补哪项观察、哪项属于新范围**。同理，书签示例五项输出再好也不替另外一个 UI 任务过关。一次源自正确版本的观察可以是好证据，问题在于它证明的谓词被写大了。

[后续官方网页 Walkthrough 图](https://antigravity.google/assets/image/docs/artifacts/artifact-walkthrough-browser-2-29.png) 适合说明这种尺度：图里有官网首页首屏、按钮和标题，文字用它概括可见布局。它可以证明作者示例展示了那些元素的排布，但单帧并不显示导航行为、窄屏的所有变体或按钮目标实际可达。即使是录屏，也只是选定交互序列与环境下的轨迹；对于时序或持久化要求，能不能看到重要的前后条件比“有一段视频”更关键。[官方媒体说明](https://antigravity.google/docs/walkthrough/#screenshots-and-recordings)。

## 十、人负责的三个闸口：做之前、采用之前、宣告完成之前

**做之前，审权限和边界。** 解释任务范围、明确哪些本地文件可改、什么行为需要再问。计划的目标让人同意也不自动扩大授权。首发的人工继续实例是这一阶段的证据。只针对本地普通开发时，介入点应该让人看到具体的工作区和候选动作，而不仅是应用名称。

**采用之前，审差异和副作用。** 文件审核不只盯新增行，还要区分实现、测试、文档及配置各改了什么。测试也属于变更，特别要查有没有放宽断言、换掉失败路径或把应有的一项检查从实际运行里移走。理解过程与核对结果不必由同一个人承担；评审者只需对照同一验收口径，不需要访问不相关的本地记录。候选改动可退回，不应把退回代码候选说成一定恢复所有环境状态。

**宣告完成之前，审证据对应的版本和时间。** 如果测试在最后一段差异之前跑的，就没有覆盖其后变化；如果对两份并行修改单独做过验证，不能推导合在一起必然通过；如果站着等人的反馈后目标改了，旧证据可能依然准确但不再回答新目标。后期官方 [Walkthrough 文档](https://antigravity.google/docs/walkthrough/) 也把它解释为信息摘要而不是阻塞性的批准关卡。对用户来说，一份好的收尾应明说“已核哪一部分、哪个版本、哪项还未核、人现在要决定什么”，而不是用一个“Done”包掉差异。

## 十一、异步并行省下了排队，还可能把成本集中到审阅端

管理界面的理由是让一个人不用盯着多个任务轮流等待。但不同工作区、多个候选与多项验收之间有两种不同的排队：机器生成的排队与人能理解、复核、整合的排队。两个任务即使不碰同一文件，也可能对同一个行为契约作了不同假设；两份测试各自通过并不说明组合后仍满足约束。反过来，两个文件都改过也不等于必须顺序做，若独立条件可以清楚规定，并行仍可能十分划算。源文只报道界面和用例，没有报告两种情况在人群中各占多少，也没有说所有工作区的写入、环境和验证能完全隔离。[Google 发布的 Manager Surface 与运维场景](https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/)。

做一个**完全假设的账目**。三项各用机器 15 分钟、人工验收各 6 分钟；假设所有阶段不能重叠，逐项完成是 $3(15+6)=63$ 分钟，人工实看 18 分钟。若机器能三项一起出候选，机器等待变 15 分钟，但一个人仍逐项审；再花 8 分钟整合、12 分钟处理冲突与返工，墙钟为 $15+18+8+12=53$ 分钟，人工变为 38 分钟。候选阶段少等 **30 分钟**，总交付只少 **10 分钟**，人反多花了 **20 分钟**。这是口径示意，不是 Antigravity 测得的效率；它说明为什么“并行了几个”“Worked for 多久”“向人呈现几个绿色标签”都不能直接回答某研究者是否省了时间。

同理，发布在结尾把可积累有用上下文与代码片段当卖点。省掉重复建立上下文是合理机会，但假设与结论也能被误保存。若要把任务材料积成长期知识，仅留可定位的已核条件、适用版本和决策；不要把尚未验收的 Walkthrough 当成新任务既有事实。原文没有老任务到新任务的迁移对照，不能给节省量。[发布 “Built for choice and speed”](https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/)。

## 十二、怎样量化“任务审阅做得更好”，而不把一次演示误成实证

最有信息量的口径是**每项经独立验收的本地开发任务**。将需求、允许范围、基线版本和独立验收标准在开始前锁定，再把相近复杂度的任务分配给同步协助或异步委托。相同的模型版本、工具权限、资源预算和本地夹具尽量固定。若真正要测的是 Artifacts 而非执行方式，另做一组：同样的候选差异与测试结果，一批评审者用可追溯的 Artifact 索引，另一批用常规交接；对齐可访问的底层证据，避免一组额外获得测试或代码。若人可辨认呈现方式，就不能宣称双盲；可以让最后验收者不知对应的出产条件，降低偏差。

记录两组表，别选看起来最有利的单一值：

| 看哪类问题 | 建议分别记录 |
|---|---|
| 人花了多少、用户等了多久 | 活动分钟拆成需求、在场互动、重建上下文、读证、复测、合并、返工；墙钟从任务受理到独立验收；未收尾任务单列，不能只给成功者均值 |
| 代理说完成时到底准不准 | 首轮验收通过数／所有纳入任务；在声明完成者中，再分经复核通过、经复核失败、证据不足三栏，不把未核验等同失败 |
| 并行收益去了哪里 | 候选产生时长、人工等待队列、冲突与依赖返工、合并后的回归通过率；对确实无共同依赖的任务另做分层 |
| 材料是否降低审阅成本 | 候选版本、实际差异与验证结果能否一跳核对；发现事先约定的界面、逻辑或需求异常所需时间；审阅者最后看漏了哪些条件 |

如果缩短人工查阅，但低质量候选更容易通过，问题在验收门而不是文档写得不够漂亮；如果首轮通过率上升但人工复查需时不变，主张可以收窄为“候选质量更稳定”，未必是“省审阅时间”。同一项目的 10 个小改动与 10 个互不相关项目也不是 20 个等难度、独立样本。发布的截图、辅助演示以及另一篇 [Gemini 3 发布中的模型基准](https://blog.google/products-and-platforms/products/gemini/gemini-3/) 都不能替这样的受控比较交数。

## 十三、证据卡：可独立读图的结论、证据和边界

| 可引用结论 | 第一方原位与静态复核 | 限制 |
|---|---|---|
| 首发区分同步编辑与任务管理；计划可有人审后继续 | [2025-11-20 编辑器与切换入口](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/editor-open-agent-manager.original.png)；[卡片配色计划确认图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/settings-review-policy-manual.original.png) 的计划标题、绿勾与人工继续说明 | 画面不是多个代理同时运行的性能记录；放行计划不等于功能验收或默认权限保证 |
| 任务列表能显示验证是否还未发生 | [Codelab 计划卡](https://codelabs.developers.google.com/static/getting-started-agy-ide/img/935372be9721a21c.png) 与 [原任务列表](https://codelabs.developers.google.com/static/getting-started-agy-ide/img/5eb1f122174855a8.png)：8 项里 2 勾、1 进行中、5 空；运行核验和总结在空框 | 状态由示例展示，不是独立计时，也不是 25% 工时/验收 |
| 后期 Walkthrough 连接说明、反馈、代码与测试摘要 | [书签原图](https://antigravity.google/assets/image/docs/artifacts/artifact-walkthrough.png) 里有 2 条评论的反馈事件、3 个文件 +38／−0、可见五条测试题名和 5 通过 0 失败 | 单次教学画面且输入栏显示后期模型，缺原始运行记录、完整断言和被测快照 |
| 差异总量随查看范围而变 | [Review 原图](https://antigravity.google/assets/image/docs/review-changes/review-changes-app-pane.png) 未提交范围 +30／−0，暂存实现 +10、未暂存测试 +20；[Review 文档](https://antigravity.google/docs/review-changes/) 明列不同视图 | 与 +38 无共同快照可对齐，不能从 8 行差读出某文件或提交结果 |
| 首屏画面对视觉审核有帮助 | [后期浏览器 Walkthrough 原图](https://antigravity.google/assets/image/docs/artifacts/artifact-walkthrough-browser-2-29.png) 与 [同期飞行追踪宣传片说明](https://blog.google/products-and-platforms/products/gemini/gemini-3/) 是不同示例 | 单帧未验证每条路径，留不下数据完整性、稳定性或发布门是否通过的结论 |

## 十四、来源版本、原件指纹和明确的缺口

读取并对照了 Google 开发者正文的两类界面、三个用例、Artifacts、学习/选择及当时预览定位，核看其首发插图；另查 11 月 18 日发布说明及飞行追踪宣传片的公开身份与静态缩略图。用于补实交互的是 [IDE Codelab §7](https://codelabs.developers.google.com/getting-started-agy-ide#6)、[计划](https://antigravity.google/docs/implementation-plan/)、[任务中的审查](https://antigravity.google/docs/artifact-review/)、[Review changes](https://antigravity.google/docs/review-changes/)、[Walkthrough](https://antigravity.google/docs/walkthrough/) 和 [验证说明](https://antigravity.google/docs/learn/verification-and-guardrails/#build-a-layered-verification-loop)。在线文档与 Codelab 会更新；以下按 **2026-12-14** 取得的原件区分，尤其不把后期书签示例或它的模型标签说成首发实测。11 月 18 日发布页的当前 HTML 也记录了后续更新，不是不可变的当日归档。

| 取得并实读的源图 | SHA-256（原件字节） |
|---|---|
| [首发编辑器图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/editor-open-agent-manager.original.png) | `da9bc7bcdaf2e7faee6591a66674077c5cec3239a3dcdeca88774614ccc18ec6` |
| [首发人工放行图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/settings-review-policy-manual.original.png) | `6ee647c2758ea03aa807a6873bb0d458dbc1208c79847bf041c0373ada86992b` |
| [Codelab 任务列表](https://codelabs.developers.google.com/static/getting-started-agy-ide/img/5eb1f122174855a8.png) | `d14b3092a258182b3a0c3a00b5bda602b131f71c027315615d176e9e4deea48a` |
| [后期 Walkthrough 示例](https://antigravity.google/assets/image/docs/artifacts/artifact-walkthrough.png) | `d7e83504ce674ea7b86eb4150ef02e2878ddf3d2976319d1a11f6fe07dc2d84b` |
| [后期 Review 示例](https://antigravity.google/assets/image/docs/review-changes/review-changes-app-pane.png) | `ef3c248de5bb790c8da1817f7c21073e16d4e98a68a5fb8ac13ba1d41741ac74` |

未独立取得发布演示的源仓库、可锁定的版本与完整命令/测试日志；未用视频重建现场时间或成功率；未确认两个书签截图是否来自同一次运行；未核当日全部默认策略、后台隔离强度、独立验收率及审阅工时。**所有定量读数来自公开静态图表或明确标识的读者算例**，没有安装 Antigravity、运行文中示例、派外部代理、运行测试或访问外部业务。实务上最稳妥的收获是：**把 Artifacts 当证据索引，用版本锁定的差异和可追溯的验证来决定能否接手。**
