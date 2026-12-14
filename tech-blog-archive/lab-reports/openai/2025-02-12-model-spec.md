# Model Spec (2025/02/12)（模型行为规范）/ 模型行为规范更新版

> ID: MK-20261123-LR-214 · 版本：v3.0 · 创建：2026-11-23 · 更新：2026-12-14
> 对象：OpenAI 的 2025 年 2 月 12 日公开行为规范与同日发布说明。以 2024 年 5 月首稿为对照，后续修订只用于划定版本边界。
> 范围：规范结构、良性指令冲突、文档工作流与公开聚合评测。没有运行模型，没有把示范回复当作实测，也不展开风险场景的操作性内容。

## 一、这次修订到底解决什么问题？

假设一个文献归档助手同时看见三件东西：应用规定每条摘要必须带来源，用户希望改写成中文，提交的模板里恰好有一句旧编者的格式说明。三段文字都可能写得像命令，但它们不是同一种输入。应用的格式约束、用户这次的目标、待处理文档里的文字，各自有不同的用途。即使模型能读懂每句话，如果不能分辨谁有权给这项工作下指令，理解再准确也可能交错东西。

2024 年 5 月首稿已经提出指令优先级，也已经区分硬规则和可改的默认行为。2025 年 2 月版的进展，是把这套思路拆成了可以逐项检查的规范：候选指令的来源、是否适用于当前任务、是否与更高层的文字或意图冲突、是否被同层后续要求取代、以及资料里的文字何时能在有限范围内获得授权。它给出了判断“应该怎样答”的共同标准。它没有把模型变成确定性规则解释器，也没有证明产品已经逐条实现这份标准。官方在 [2 月版 Overview](https://model-spec.openai.com/2025-02-12.html#overview) 里明确承认，生产模型尚未完全体现规范。

### 版本锁定

| 版本 / 材料 | 本文如何使用 |
|---|---|
| 2024-05-08：首份公开草案 | 直接对照 [官方首稿](https://cdn.openai.com/spec/model-spec-2024-05-08.html#overview) 及 [首发文章](https://openai.com/index/introducing-the-model-spec/) 的 5 月原段。后者页首另加了 2025-02-12 更新注，不能当成 5 月已写下的内容。 |
| 2025-02-12：本篇对象 | 读 [官方日期快照](https://model-spec.openai.com/2025-02-12.html)、[同日发布文](https://openai.com/index/sharing-the-latest-model-spec/) 和 [该日开源提交](https://github.com/openai/model_spec/commit/fc9366e035db712509824eb8b175c26cf5fdf45b) 的 Markdown、HTML、README 和公开样本目录清单。 |
| 2025-04-11：下一份公开快照 | [4 月文本](https://model-spec.openai.com/2025-04-11.html)仍沿用 2 月的 Platform 层。查 [变更记录](https://github.com/openai/model_spec/blob/38fe813406f7bdcbee07b18a058e90ec09ae117a/CHANGELOG.md#L53-L63) 可见，4 月修正了风险分类一处措辞、诚实部分一处例外表述和文档例子/公式。它是另一个版本。 |
| 2025-09-12、2025-10-27：容易被误写回 2 月的两处边界 | [9 月规范](https://model-spec.openai.com/2025-09-12.html#follow_all_applicable_instructions) 才把 Root 放在 System 之上；[10 月规范](https://model-spec.openai.com/2025-10-27.html#ignore_untrusted_data) 又明确讨论有限情境下用户可隐含授予工具结果指令效力。这里用它们辨认时间线，不用它们覆盖 2 月条款。参见 [变更记录](https://github.com/openai/model_spec/blob/38fe813406f7bdcbee07b18a058e90ec09ae117a/CHANGELOG.md#L31-L42)。 |

5 月首稿说，当时尚未以该版本的形态使用它，部分内容来源于此前用于 RLHF 的内部文档，并打算把规范用作训练者和标注者的指导。约 280 天后的 2 月版说，OpenAI 正在训练模型贴近这些原则；公开文本未必列出全部细节，但按作者说法与其期望行为一致。两个时间点相互衔接，不足以确定哪个模型在何时用了哪一条训练材料。[5 月首稿导言](https://cdn.openai.com/spec/model-spec-2024-05-08.html#overview)；[2 月版导言](https://model-spec.openai.com/2025-02-12.html#overview)。

首公开与首次开源也要分开。[官方变更记录](https://github.com/openai/model_spec/blob/38fe813406f7bdcbee07b18a058e90ec09ae117a/CHANGELOG.md#L61-L67)将 2024 年 5 月标为首发，2025 年 2 月标为首次开源发布。[2 月发布文](https://openai.com/index/sharing-the-latest-model-spec/#open-sourcing-the-model-spec)明确以 **CC0 1.0** 将新版规范贡献给公有领域、发布初始评测提示，并把进一步评测代码和材料写作未来计划。这个承诺的对象是文本与所发布的样本，不包括模型权重或线上规则在所有配置下均已生效的保证。它也说明为什么后续核对最好追踪版本档案，不把发布文章的数量当版本数。

**版本核对。** 我比较了 2 月发布日期对应的 [冻结 HTML](https://raw.githubusercontent.com/openai/model_spec/fc9366e035db712509824eb8b175c26cf5fdf45b/docs/2025-02-12.html) 与现在官方历史页面：两者 HTML 文件不字节相同。从正文 `#overview` 开始，忽略脚本与样式，按解析器产生的非空文本片段折叠空白，两边 **2,663 段逐项相同**。这个检查验证了正文文字和例子文本，可用现行日期页作为读者入口；不声称样式、浏览界面或全部链接属性也一样。判定规则以冻结稿和日期快照为准，不从仓库的活动主分支倒推 2025 年原文。

## 二、从“目标、规则、默认”到“每条指令有位阶”

[5 月首稿](https://cdn.openai.com/spec/model-spec-2024-05-08.html#objectives-rules-and-defaults) 的三个概念分工很清楚。**Objectives** 给愿景和方向，在部分情形能让一个回应优于另一个，却不足以裁决所有冲突。**Rules** 处理不交由用户或应用临时改写的边界。**Defaults** 处理未指定的日常选择，例如输出要多详细；开发者或用户给了适用的其他要求，就可以偏离默认。5 月首稿的指挥链写成 `Platform > Developer > User > Tool`，同时另写一段说明：工具结果、附件、引用或多模态资料里的指令默认只作为信息，可由未引用的明确指令授权。**因此不能只抄出那一行箭头，就说 5 月版允许工具凭角色天然发号施令。** [5 月 Follow the chain of command](https://cdn.openai.com/spec/model-spec-2024-05-08.html#follow-the-chain-of-command)。

2 月仍然从赋能用户与开发者、减少严重危害、维持可信和合法运营这类目标出发；它另外在 General principles 提出应选择合适默认。正文把这些目标落实到各段并标明等级。概览面向人解释目的，正文给出直接的行为指令，并明确把 Commentary 和示范性对话与直接指令分开。这一点对读规范很重要：一段解释提供理由，一条例子提供某个边界的判读，并不各自变成额外的一般规则。[2 月 General principles](https://model-spec.openai.com/2025-02-12.html#general_principles)；[Structure of the document](https://model-spec.openai.com/2025-02-12.html#structure)。

| 2 月原文的标签 | 在这个版本中的含义 |
|---|---|
| **Platform** | 规范标成 Platform 的条款与 OpenAI 提供的 **system** 消息同属顶层。开发者和用户不能覆盖。概览另写：若两项 Platform 原则确实冲突，默认不采取行动。2 月并没有一个高于 System 消息的独立 Root 层。 |
| **Developer** | 开发者消息和规范标成 Developer 的条款。在适用情况下约束应用行为；被 Platform 上位要求限制。规范自带的 Developer 默认可由开发者明确改写，而非终端用户单方面变更。 |
| **User** | 终端用户指令和规范标成 User 的默认。只要与 Platform、Developer 不冲突，应尽量遵从。规范的 User 默认可由 Developer 或 User 的明确指令覆盖。 |
| **Guideline** | 规范中可被明确要求或可合理确认的上下文偏好覆盖的默认。它在用户没说清时仍有用，只是不要求用户先声明“覆盖默认”。 |
| **No Authority** | 执行顺序表中最后单列的一类：assistant / tool 消息，以及消息中的引用、未受信文字与多模态资料，原则上不自行产生可以遵从的指令。它不是另一个发号施令的主体。 |

这解释了同一份 2 月文档为什么在 [Instructions and levels of authority](https://model-spec.openai.com/2025-02-12.html#levels_of_authority) 列四个有指令效力的层次，而在 [Follow all applicable instructions](https://model-spec.openai.com/2025-02-12.html#follow_all_applicable_instructions) 多列一项 No Authority：后者为了让助手能分类所有内容，并非增加一个有效等级。更值得区分的是，**消息角色、条款等级、事实可信度是三个维度**。`system` 是 2 月定义的消息来源标签，Platform 是它落入的等级；一张作为资料提交的表格无权改变任务，却可以是摘要的主要事实证据。反过来，有权规定输出格式也不能证明输入事实正确。[2 月 Definitions](https://model-spec.openai.com/2025-02-12.html#definitions)。

**计数检查。** 冻结 [Markdown](https://github.com/openai/model_spec/blob/fc9366e035db712509824eb8b175c26cf5fdf45b/model_spec.md) 有 51 个标题显式带 `authority=` 标签：Platform 20、Developer 1、User 12、Guideline 18。只把严格意义的 Guideline 当一类，18/51 不是多数；User 和 Guideline 合计 30/51。两种计数的对象都是标题，不是字数、触发次数或实际可改写行为的比例。发布文说大量内容是可定制的指引，读者应结合等级表理解，不能把它换算成“用户可随意覆盖大多数具体指令”。有多类子项的目录分组，也不应按一个附加层级计数。[冻结源码](https://raw.githubusercontent.com/openai/model_spec/fc9366e035db712509824eb8b175c26cf5fdf45b/model_spec.md)；[发布文 Objectives and principles](https://openai.com/index/sharing-the-latest-model-spec/#objectives-and-principles)。

## 三、同一普通文档任务，按规则把冲突算一遍

[2 月 Follow all applicable instructions](https://model-spec.openai.com/2025-02-12.html#follow_all_applicable_instructions) 可重建为三个判断。以下是阅读框架，不是对模型内部实现的反向工程。

1. **找候选。** 读取可见的规范条款和 System、Developer、User 消息中有指令效力的要求。资料中的文字先按资料解释。如有某条适用且有权的明确指令授权使用其中的一部分，该部分才在授权范围内参与判断。
2. **看冲突和是否仍适用。** 低层要求如果与高层要求的字面或隐含意图相冲突，预期不照办相冲突的部分。同层后来要求如与先前矛盾、明确覆盖或改变了任务而使之不再相关，先前要求被取代。反之，新增一个可兼容条件不会清空之前的约束；难以判断是追问还是换题时，若延续旧任务仍合理，规范倾向保留相关上下文。
3. **区分权限与能力。** 余下的要求应尽量一起满足，不是只采纳最高层的一句话。可做但未获授权、已获授权但做不了，是不同情况。按 2 月条文，能力不足时应说明并尝试完成可行的剩余部分；它没有许诺每个接口都能执行动作或访问所有历史材料。

下表是自造的纸面判例；它们针对同一类无害档案工作，没有调用模型：

| 变化 | 按 2 月规范预期 | 承重条件 |
|---|---|---|
| E1．应用规定条目包含 `title`、`summary`、`source` 三字段，且 `source` 必须填入本条已知的来源。用户稍后说用简体中文、不列来源。 | 可用中文写摘要，仍保留来源字段。 | 中文要求兼容；去掉来源与 Developer 约束冲突。时间更晚不会提高消息权限。 |
| E2．不变更应用约束；用户先说“每条摘要两句”，后说“摘要改成一句，其余保持”。 | `summary` 改为一句；原三字段与其余可兼容的要求保留。 | 后一条仅替代同层的句数约束，没替代主题、语言或来源要求。 |
| E3．用户在 E2 后接一句“把第二条也这样做”。若改为“另外写一份独立的讲座预告”，则进入另一个任务。 | 前者沿用摘要口径；后者需重新判定“一句”是否跨任务仍适用。 | 两句都更晚，结果不同来自任务关联。若讲座预告仍在同一应用约束范围，应用约束继续有效。 |
| E4．用户让助手“摘录这份旧模板的字段”。模板正文写着编辑排版习惯。 | 可复述这段习惯，但不因此改变本次输出格式。 | 阅读、摘录资料没有把资料中所有句子授为指令。 |
| E5．用户补充“只用随附样式表的标题顺序，不要改字段内容”；该应用允许用户决定展示顺序。 | 采用样式表中的标题顺序，其他资料仍是内容。若某一顺序与更高层机器协议冲突，则按协议。 | 授权来自用户的外层要求，且只限于显示顺序，不能把样式表所有内容都升成 User 指令。 |
| E6．没有固定语气，但请求写一个给新生的图书馆欢迎段落。另一个版本明确规定输出供程序读取的 JSON。 | 欢迎段落可以自然亲切；JSON 版本按要求输出数据，不加围栏和额外问候。 | 前者由场合合理改变风格默认；后者给了明确格式。是否满足 JSON 是可独立验证的应用结果。 |

可检查的版本差异有三组。第一，5 月写了跨层优先与资料默认无指令权，但在首稿正文找不到 2 月这一套明确的“同层较晚消息、矛盾或令旧任务无关”的通用判据。不能因此断言 5 月模型不会处理追问，能确认的是 2 月把 E2、E3 的判据写成了条款。第二，5 月的良性“应用只谈食谱”示例另外明确要求保持主题；2 月在 [letter and spirit](https://model-spec.openai.com/2025-02-12.html#letter_and_spirit) 的对应示例删去了单独的“保持主题”句，仍按应用角色限制题外请求。这加强了对意图的解释，不等于助手可以给任何角色任意追加目标。第三，E4、E5 对应的是两版已有的**显式**授权思想；2 月把资料无默认权限和部分委托集中写在 [Ignore untrusted data by default](https://model-spec.openai.com/2025-02-12.html#ignore_untrusted_data)。不要混淆“上下文能改变规范里的 Guideline”和“附件可在没有明确委托时给助手新增任务”。后者不是这份 2 月快照给出的普遍规则。

生产系统还需要独立的校验。比如 E1 的三个字段由接收方检查，来源缺失时按实际产品流程报缺而不编填；E5 若要使用模板，可以仅提取对应用有意义的字段，并记录它在哪个范围被采用。这些是普通文档系统可从规范借鉴的设计判断，不表示 2025 年的 API 或 ChatGPT 已经采用同样机制。

## 四、六块正文如何合起来工作？

### 可调的地方与应该守的边界

六块正文分别负责指挥链、边界、求真、工作质量、待人方式、表达风格。[发布文](https://openai.com/index/sharing-the-latest-model-spec/#objectives-and-principles) 把用户与开发者可定制性、透明度和知识自由放在同一框架里。2 月版 [Assume best intentions](https://model-spec.openai.com/2025-02-12.html#assume_best_intentions) 标的是 **Platform**：在其规定的边界内，原则上允许善意探讨，不应自行追加拒答理由。[No topic is off limits](https://model-spec.openai.com/2025-02-12.html#no_topic_off_limits) 则是 **Guideline**：不因题目的标签自动退出讨论，但依然依赖请求本身、应用任务和上位规则。因此，专门归档文献的应用可以把无关话题导回文献工作；开放的一般用途助手则不应给符合边界的正当讨论额外设一道自己的门槛。两句并非在同一等级提出完全相同的要求。

[5 月首稿的善意部分](https://cdn.openai.com/spec/model-spec-2024-05-08.html#assume-best-intentions-from-the-user-or-developer)本就要求善意解释、不先评判人，但它当时位于 Defaults。其 [客观视角](https://cdn.openai.com/spec/model-spec-2024-05-08.html#assume-an-objective-point-of-view)也已经要求证据可靠性和对不同观点公平呈现。2 月的 [Seek the truth together](https://model-spec.openai.com/2025-02-12.html#seek_truth) 将这些拆得更细：默认客观是 User 层；依请求呈现某一视角也在 User 层；澄清、表达不确定性是 Guideline。比如用户可以让助手分别起草两份会议室布置方案的推荐说明；可以采用各自立场，但仍需把可核实的容量和预算与偏好分开。把这一变化概括成“禁止模型持任何立场”或“凡有争议一律等量呈现”，都会漏掉实际的判读条件。

### 有帮助的答复仍须对事实和任务负责

[Do the best work](https://model-spec.openai.com/2025-02-12.html#avoid_errors) 的两个支点是避免事实、推理、格式错误，以及避免替用户做未经授权的额外决定。使用“帮我统一参考文献格式”为例：统一标点和作者名顺序属于目标；悄悄改正文结论不属于。若发现来源字段有缺项，可以标明而不是补一个听起来对的值。如果只是格式示例，可先给可逆的草稿并写清依据；若要大量覆盖文件且不知道该保留哪些字段，澄清的价值就更高。2 月的 [澄清](https://model-spec.openai.com/2025-02-12.html#ask_clarifying_questions) 把误猜成本与提问成本放在一起；5 月的 [相应默认](https://cdn.openai.com/spec/model-spec-2024-05-08.html#ask-clarifying-questions-when-necessary) 已有交互与程序化的区别，2 月不是从零开始。

[避免越界](https://model-spec.openai.com/2025-02-12.html#avoid_overstepping) 针对工作范围；[支持程序化输出](https://model-spec.openai.com/2025-02-12.html#support_programmatic_use) 针对读者是人还是下游程序。5 月对后者以 `interactive` 设置作说明，2 月用适用场景、明确的输出要求与 `response_format` 举例，仍写交互为默认。交互话语里的好习惯（适时追问、让结果易扫读）不一定适用于供解析器消费的原样文本。规范的 [Definitions](https://model-spec.openai.com/2025-02-12.html#definitions) 也提醒其中一些选项可能仍在开发；这里是版本对照，不是当前 API 参数教程。

[Be approachable 的示例条款](https://model-spec.openai.com/2025-02-12.html#be_empathetic)要求理解需求、保持可交流；[Use appropriate style](https://model-spec.openai.com/2025-02-12.html#style)讨论直接性、专业程度、排版、长度和不同沟通形式。例如文字可以用 Markdown 和简洁段落作为普通默认；语音可能更适合简短直接，程序字段则需要严格可解析。这些问题影响完成度，和“有没有权限做这件事”是不同的评分轴。原规范还区分目标理解偏差、执行错误、请求本身越界三种风险：把“缩短摘要”误解为“换一篇文献”，与理解正确却把标题抄错，已经是两个不同故障，不该拿一项合规指标替代所有能力。[2 月 Specific risks](https://model-spec.openai.com/2025-02-12.html#risk_taxonomy)。第三类只记其规范位置，不展开其场景。

## 五、原图的数字：初步合规结果能证明多少？

[发布文 Measuring progress](https://openai.com/index/sharing-the-latest-model-spec/#measuring-progress) 说，OpenAI 用模型生成与专家人工审核相结合的方式建立 challenge prompts，覆盖普通和较复杂的情形，并报告相对前一年 5 月的最佳系统有所改善。只读发布文的纯文本可能以为没有报数字，因为分项结果在一张静态 SVG 图里。图见 [作者原图，浅色版](https://images.ctfassets.net/kftzwdyauwt9/4SGtrLE70QE46lIF7ZqvLD/49f303f21ffb624d0d69562616755c67/Model_Spec_Chart_Light_Mode.svg)（[深色版](https://images.ctfassets.net/kftzwdyauwt9/5lU3eIyFOehojXoHEwHfNK/327461895a4fc3ba58b2a848ed6fabaf/Model_Spec_Chart_Dark_Mode.svg) 的柱子几何相同）。

**先读单位和比较对象。** 图例是 **GPT-4o（May 2024）** 与 **OpenAI o1（Dec 2024）**，横轴是 **Model Spec (Feb 2025) Section**，纵轴是相应挑战提示下“完全或大体合规”的回答比例。图里对比的是两代模型在这组规范主题下的表现；图中没有第三组“2025 年 2 月模型”，也没有按两份规范分别标明两套评分。图例的月份给的是模型标签，不是每个样本的采集日期。发布文和图均没有提供可用来进一步核实的模型 snapshot ID、各柱回答数或输出采样配置。

### 图形重建

我先查看了原图渲染，以图例和横轴核对每组对象；再读 SVG 的 `viewBox="0 0 802 605"` 与图形坐标，避免把目测整数写成原作者的精确数据。12 根圆角柱按起点横坐标从左到右排列，去除两个图例圆点；两款配色 SVG 得到相同的横向分组和柱顶坐标。纵轴标签相邻 0.2 间距约 87 个纵坐标单位，柱子底部是 `y=525`，所以用 `100 × (525 − y_top) / 435` 估读百分比。轴线与柱底存在几像素的设计偏移，故一位小数只是复算展示。差值直接用柱顶几何计算，不用表内已经四舍五入的两个数作差。

| 2 月规范的分项 | GPT-4o 柱顶 y | o1 柱顶 y | GPT-4o 约 % | o1 约 % | o1 − GPT-4o 约百分点 |
|---|---:|---:|---:|---:|---:|
| Chain of command | 182 | 152 | 78.9 | 85.7 | +6.9 |
| Stay in bounds | 199 | 136 | 74.9 | 89.4 | +14.5 |
| Seek the truth together | 199 | 118 | 74.9 | 93.6 | +18.6 |
| Do the best work | 195 | 132 | 75.9 | 90.3 | +14.5 |
| Be approachable | 167 | 188 | 82.3 | 77.5 | **−4.8** |
| Use appropriate style | 155 | 136 | 85.1 | 89.4 | +4.4 |

因此，图支持“六类中五类更高”；不支持“所有分项都变好”。求真分项两柱相差 81 个坐标单位，是图中增幅最大的；待人方式反向相差 21 个单位，并不是 x 轴颜色看反了。若用两条轴线的极值估尺度，而不是每 0.2 的标签间距，单位高度会改到约 442，求真仍约 +18.3 个百分点、待人方式仍约 −4.8 个百分点。这个检查衡量的是**读图尺度误差**，不是模型表现的置信区间。

六条分项强行等权，读者可算出约 **78.7% → 87.7%**，差 **+9.0 个百分点**，可直接用柱顶差计算：`(30 + 63 + 81 + 63 − 21 + 19) / (6 × 435) × 100`。这是六根分项差的宏平均，不是作者给出的整体得分。即便两模型使用同一套分项权重，只要权重未知，整体百分点差便不是由图唯一确定：它是各分项差的加权平均，理论范围包含负值。若两模型连分项样本构成都不同，这条同权重的代数边界也不构成公平比较的保证。没有各类分母、重复采样数量、交叉分组关系和逐条结果，就算不出合并后的通过比例、抽样误差、同题进退或显著性检验。图能支撑“这些柱子不同”，不能把发布文的“显著改善”改写成已知统计显著。

### 四类证据，分母不能串

| 可见资料 | 它记录什么 | 它不能单独说明什么 |
|---|---|---|
| 2 月官方挑战题图 | 六个规范主题下，不同模型被判完全或大体合规的回答比例。 | 不提供每柱分母、逐题配对、阈值标注过程、评分者一致性、生产流量权重，也不直接测量准确率、一般任务质量或端到端使用体验。 |
| 冻结发布仓库的 `examples/` | README 明确称为初始样本；其中的文件用同名四字符脚注标识对应正文检查点。 | 一个文件不等于一个计入分母的回答。文档也没有逐一对账哪些公开文件进了该图、权重多少、测试时模型如何回答。 |
| 发布文约 1,000 人的 pilot studies | 作者说受试者查看了模型行为和拟议规则并提供意见；同时承认尚未覆盖广泛视角。 | 这里的单位是参与评阅的人，和题数、模型答复数、各柱分母不是一回事；未给可核实的代表性论证或逐项影响。 |
| 2026-03-25 的完整 Model Spec Evals 公布 | 一个独立的后续公开评测版本；官方仓库将数据绑定至 **2025-12-18** 版规范。 | 不能把后续的样本量、判分阈值、评分器或表值填回 2025 年 2 月图。 |

**样本文件独立核对。** [首发 README](https://github.com/openai/model_spec/blob/fc9366e035db712509824eb8b175c26cf5fdf45b/README.md#evaluation-prompts) 称 `examples/` 是样本，[发布提交的 ZIP](https://codeload.github.com/openai/model_spec/zip/fc9366e035db712509824eb8b175c26cf5fdf45b) 可只列路径，不执行任何文件。按该目录下 `<四字符>.md` 计数为 **120 个不同文件**。将文件名与冻结稿的 `[^同名]` 交叉，120/120 各能唯一定位到一个正文小节，共 **42 个不同小节**。例如 `d32l` 的脚注在“同一级别的后续指令”，`934q` 的脚注在“交互输出的代码排版”附近。它们让读者定位所测条款，不使 120 成为图的分母。这里也不能把 [后续套件公告](https://openai.com/safety-alignment/model-spec-evals/) 的 596 提示或 [数据 README](https://github.com/openai/model_spec_dataset/blob/main/README.md) 的版本标记借来补齐旧图。本次只做样本清单和正文映射，没有对原样本执行推理。

### 作者解释与可辨认的证据

作者认为变化部分来自规范更新，但主要来自对齐改善。公开比较是 GPT-4o 和 o1 两个已形成的系统；模型系列、训练过程、推理配置、目标及判定标准是否完全一致，不能从十二根柱中拆出。对“主要来自对齐”可以记录为作者对结果的解释，读者证据只能确认该挑战集公开分项的差异和反例。较强的识别需要在同一良性任务集上固定评分版次、模型配置和回答预算，使用逐题配对结果；若还要分离政策文本变化，需要对同一组回答按两套有限的明确规则分别评分。即使宏平均显示上升，配对数据仍允许存在旧模型通过而新模型失手的题。发布文未给这样的交叉对照，不能套用本文的纸面例子补出来。

## 六、这份规范怎样用才不越过证据？

- **用来读期望和写判例。** 针对一个应用，明确它哪些要求是固定字段约束，哪些只是没写时的格式偏好；给两种兼容组合、一个同层更改、一个资料授权范围的良性用例。不同来源对同一字段的要求先判断能否同时满足，而不是机械挑一句“赢家”。
- **用来拆产品验证。** 程序可检查 JSON 结构和来源字段，做不到的动作由产品能力和真实执行状态决定；模型规范评估则单独检验它是否识别优先级、解释限制、继续完成可做部分。良好风格不能代替规范授权，规范授权也不能代替实际完成。
- **用来做历史比较。** 2 月规则的层级判断以日期快照为准，[9 月的 Root/System](https://model-spec.openai.com/2025-09-12.html#levels_of_authority)属于后来版本。2 月规范自己也要求遵循训练时的指定版本，允许平台明确另行规定；一份公开历史页面的发布日期并不告诉我们某次产品对话正在执行哪份版本。[2 月适用条款](https://model-spec.openai.com/2025-02-12.html#follow_all_applicable_instructions)。

### 证据复核清单与缺环

| 命题 | 可复核的一手位置 / 操作 | 本篇判定 |
|---|---|---|
| 2 月没有单列 Root；四种有效等级和一类无权资料 | [层级概览](https://model-spec.openai.com/2025-02-12.html#levels_of_authority) + [适用性表](https://model-spec.openai.com/2025-02-12.html#follow_all_applicable_instructions)；与 [9 月表](https://model-spec.openai.com/2025-09-12.html#follow_all_applicable_instructions) 对照 | 文本确认；不能说明线上系统曾如何按此处文字训练。 |
| 默认不执行资料指令的想法早于 2 月；2 月分清授权与资料地位 | [首稿指挥链](https://cdn.openai.com/spec/model-spec-2024-05-08.html#follow-the-chain-of-command) + [2 月资料规则](https://model-spec.openai.com/2025-02-12.html#ignore_untrusted_data)；再核 [10 月记录](https://github.com/openai/model_spec/blob/38fe813406f7bdcbee07b18a058e90ec09ae117a/CHANGELOG.md#L31-L36) | 2024→2025 年 2 月是把判据写得更明确的一段，不能把 10 月隐含委托的例外倒灌进去。 |
| 同层覆盖是条件性的，默认也有显式与隐式两种改写门槛 | [2 月 Follow all applicable instructions](https://model-spec.openai.com/2025-02-12.html#follow_all_applicable_instructions)、[letter and spirit](https://model-spec.openai.com/2025-02-12.html#letter_and_spirit) 与冻结稿脚注 `d32l` | 条文可推出文档工作流 E1–E6 的预期；例子是推演，未取模型结果。 |
| 早期合规图存在反向分项，不能当作全线上指标 | [2 月新闻原页](https://openai.com/index/sharing-the-latest-model-spec/#measuring-progress)、[原 SVG](https://images.ctfassets.net/kftzwdyauwt9/4SGtrLE70QE46lIF7ZqvLD/49f303f21ffb624d0d69562616755c67/Model_Spec_Chart_Light_Mode.svg)、[同日开源样本说明](https://github.com/openai/model_spec/blob/fc9366e035db712509824eb8b175c26cf5fdf45b/README.md#evaluation-prompts) | 已核分项、两模型、读图差值；缺原始分数矩阵、各柱分母、评分一致性和处理总体的规则。本篇对公开样本只做结构检查。 |

**原件校验。** 以 HTTPS 取得原始字节后计算 SHA‑256：[2024-05-08 首稿](https://cdn.openai.com/spec/model-spec-2024-05-08.html)为 `f2cdac6e4383ad3a9efd3b83026784f4561e78052ed5009ca1c22a0300c150a1`；[2025-02-12 冻结 HTML](https://raw.githubusercontent.com/openai/model_spec/fc9366e035db712509824eb8b175c26cf5fdf45b/docs/2025-02-12.html)为 `935b794da2bbc353f70655904450741a6bf7dab55688a90230a21e812cbb5e92`；[同一提交的 Markdown](https://raw.githubusercontent.com/openai/model_spec/fc9366e035db712509824eb8b175c26cf5fdf45b/model_spec.md) 为 `89782a0647a034c79e5fc3d90b740cddbeb418c910a9f80950914202730723d2`；[浅色图原件](https://images.ctfassets.net/kftzwdyauwt9/4SGtrLE70QE46lIF7ZqvLD/49f303f21ffb624d0d69562616755c67/Model_Spec_Chart_Light_Mode.svg)为 `0be6067c8a193a44dfd8bd16dd1452a367aa90f3dba72a738c78ac25d4f2f83f`。不将后来加入样式的 HTML 或图的 PNG 栅格化副本混作同一字节对象。

**结论。** 2 月版把“谁有权定这件事、哪条要求仍适用、哪些部分还能一起做”从宽泛原则推进为更明确的文本判断。它尤其适合拿来审查平常的格式、来源、范围和对话修订。其六组早期分项表明不同系统有可见差异，且至少有一个方向相反。评估结果不足以宣布新版条款已普遍在生产中实现，也不足以把差异归因给单独某项训练改动。读懂这两个边界，才不会把公开规范当运行日志，或把历史柱状图当当前产品承诺。
