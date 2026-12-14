# Introducing the Frontier Safety Framework v1.0 / 前沿安全框架 1.0 版

> ID: MK-20261123-LR-415 · 创建：2026-11-23 · 本次精读：2026-12-14
>
> Google DeepMind · 2024-05-17 [首发博客](https://deepmind.google/blog/introducing-the-frontier-safety-framework/) · [Version 1.0 框架原件](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf)
>
> 阅读问题：在真正达到某个危险能力之前，实验室凭什么知道现在就该改变计划？

安全评估里有一个反直觉的词：**“通过”可能意味着警报响了。** Google DeepMind 2024 年发布的第一版《前沿安全框架》（FSF）说，若模型通过一组早期预警测试，要开始制订响应计划；这既不表示模型已达到关键能力水平（CCL），也不是发布许可。预警为行动争取提前量，CCL 则标记无额外保护时可能带来严重风险的能力。遇到预警已经出现、防护尚未就绪的情况，作者写了暂缓相关开发或部署的选项，也保留额外评估等路径；后者仍必须守住分开的两道关口。[v1.0，p.2，Framework](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=2)

这份初版最值得拆开读的是四个问题：**要盯哪条能力线，多久看一次，发现接近之后怎么办，谁能确认该做的确实做了。** 它给出了前三者的骨架，在最后一个问题上留有明显缺口。后来的模型报告提供了一些执行记录，但不能倒回去当成五月发布时已有的验收结果。

## 一、先分清公布了什么，承诺了什么

[首发博客](https://deepmind.google/blog/introducing-the-frontier-safety-framework/)署名 Anca Dragan、Helen King、Allan Dafoe，正文发布日期为 **2024 年 5 月 17 日**；链接指向封面标为 **Version 1.0** 的七页 PDF。[官网版本页](https://deepmind.google/frontier-safety/)也这样标记。网页结构化元数据的 `datePublished` 是 2024-05-17，`dateModified` 是 2026-07-06；后者只标识当前网页的修改时间，不说明哪段正文变动，更不会把框架自动升为新版本。本文的“初版”一律按固定 PDF，页码为 PDF 页码。

| 材料 | 回答得了什么 | 回答不了什么 |
| --- | --- | --- |
| 2024-05-17 博客及 v1.0 PDF | 公司公开定义的适用范围、评估节奏目标、阈值、响应和缓解思路 | 具体模型当时过没过线、部门有无按期落实、措施能减少多少事件 |
| 博客链接的 [2024 年能力评估研究](https://arxiv.org/abs/2403.13793v2) | 为何要做提前量、早期有哪些评估原型与结果 | v1.0 全套预警是否已逐项通过验收 |
| 后续 FSF 版本、模型评估与外部材料 | 各时期文字如何改变，哪些运行有公开记录 | 仅凭开发者披露或外部转述，不能重建完整审批与运行记录 |

[p.1 和 p.6](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=1)用了两种不同的时态：**已经在试点**，同时**目标是在 2025 年初完成初版实施**。首发博客也把相关风险暂未出现在当时模型上写成作者判断和预期，不是有失效率估计的实验证明。把两句话压成“当时什么都没有”或“到期必已完整上线”都不妥。框架还明确是探索性的，补充而非替代 Google 既有的模型安全实践和对齐研究；它不打算把全部产品风险装进这几页。

[p.1 脚注 1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=1)把这项工作置于负责任的能力扩展（Responsible Capability Scaling）讨论中，包括[英国当时提出的前沿安全流程](https://www.gov.uk/government/publications/emerging-processes-for-frontier-ai-safety/emerging-processes-for-frontier-ai-safety)、[Anthropic 的首份 RSP 发布](https://www.anthropic.com/news/anthropics-responsible-scaling-policy)和 [OpenAI 的 Preparedness Framework Beta](https://cdn.openai.com/openai-preparedness-framework-beta.pdf#page=2)。三者的共同问题是，能力增长之前能否先安排取证、防护与决策。各公司的标号不能互换。例如 OpenAI 2023 Beta 用缓解后风险评级分别约束进一步开发和部署，DeepMind 初版则先列能力阈值与两类缓解，没有把每条阈值对应到一个固定等级。比较的是制度接口，不是比较哪一家的“Level 1”更强。

5 月 21 日公开的[首尔前沿 AI 安全自愿承诺](https://www.gov.uk/government/publications/frontier-ai-safety-commitments-ai-seoul-summit-2024/frontier-ai-safety-commitments-ai-seoul-summit-2024)把评估、不可容忍的严重风险阈值与缓解后的剩余风险连在一起；在缓解无法满足要求的极端情况下，参与方承诺不继续开发或部署。其公开日期**晚于**初版，文本对象和约束也不同。可以用它解释为何后续版本强调治理和披露，不能把首尔条款当成 v1.0 第 2 页原文，更不是一份对初版实施的外部认证。

## 二、图 1 是一个有延迟的控制回路，不是一条模型分数曲线

### 1. 三个位置不能合并

[图 1，p.3](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=3)把能力前沿画成向右移动的示意轴，预警标记位于 CCL 之前。横向既无概率也无日期标尺；图只是说明位置关系，不能由柱长量出当时模型距某个危险水平多少。按 [p.2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=2)的流程，可以这么读：

| 关口 | 在问什么 | 进入下一步需要哪类证据 |
| --- | --- | --- |
| **预警测试阈值** | 若按原安排等到下轮，会不会已跨过关键能力线？ | 能覆盖合理可预见配置的评估，足以发现接近 CCL 的迹象 |
| **关键能力水平（CCL）** | 若没有相应缓解，该模型是否已具备被纳入严重风险场景的能力？ | 多来源证据和对风险场景的解释，不自动等同于测试过了一道题 |
| **开发或部署决策** | 防护就绪吗？在限定用途和接触范围下，还剩多少风险？ | 对权重安全与部署缓解分别给出理由；必要时延后或补证 |

CCL 是由研究者从风险路径倒推出来的**所需能力门槛**。它不是事故计数、也不是事故发生概率。能力达到或可能达到时，是否实际产生伤害仍取决于谁能接触、暴露多大、是否有有效防护等条件。未测到能力也不等于有充分的否定证据；测试可能不对题、可见场景不足，或者对模型能力的估计偏低。

### 2. “六倍”和“三个月”分别守住什么

[p.2 正文与脚注 3、4](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=2)同时列出两条评估节奏的**目标**：每增加 **6 倍有效算力**，以及每累计 **3 个月的微调进展**。它们是两种触发尺度，而不是要在二者同时满足之后才评估；文件没有规定精确的时钟重置、计算起点或调度例外。三个月修饰的是微调进展，不能改写为每过一个日历季度就一定重测所有模型。脚注 4 还把提前量写成设计要求：预警条件应当早于到达 CCL 的一段相应能力增长距离即能被触发。**同样是“6 倍／3 个月”，一处是观察间隔，一处是缓冲目标。**

有效算力不是 GPU 数量，也不是只看训练 FLOPs。脚注 3 把模型规模、数据规模、算法进展和算力通过扩展关系整合成一个衡量性能的指标；它同时说和模型规模无直接换算，提出 6 倍有效算力约对应 **2–2.5 倍模型规模**只是粗略估计。原件没有给推导或校准区间，不能把这个比值变成固定参数量门槛，也不能据它推说危险能力一定平滑增长。

**示意算例，非原文数据。** 暂把有效算力归一化为 1、6、36 三个计划观测点。若在同一假想能力轨迹上，CCL 可能在 24 达到，只在 36 发现已到线就没有缓冲；必须在 6 这一轮已经有足够可信的信号，或在两次之间增测。若一个并未体现为传统训练算力增加的后训练或系统接口变化却显著提升能力，原观测轴也可能失灵。这与 [p.4 脚注 6](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=4)的评估口径相呼应：作者把模型能力理解为**包括合理可预见的微调和脚手架所形成的可运行系统能力**。弱配置上没发现，不足以排除更有代表性的配置下出现同类能力。在这里，“考虑更强配置”是评估口径，不是提供如何实现危险能力的操作说明。

缓冲是否够用，还要同时考虑识别、决策和措施生效三段耗时。即使评估总是按期做，若团队没法及时决定、或防护装好后没能复查，日历上的提前量也不是实际可用时间。作者没有给这样的延迟分布或假阴性率；这是框架日后能否成立的经验问题。

### 3. 缓解未就绪时，究竟要暂停什么？

原文的条件很具体：**模型达到预警评估阈值，而适当级别的缓解准备不足**。可能的应对是暂缓进一步部署或开发，**或者**采用额外协议，如更精确的早期评估，以保证两件事：

- 不在权重安全措施不适当的情况下使模型达到 CCL。
- 不在部署缓解措施不适当的情况下部署带有 CCL 的模型。

第一条的风险从获得这种能力、持有相应参数时就存在，不用等到用户可访问。第二条则取决于通过何种部署向谁提供何种功能。所以**“只要未放出产品就可以无条件继续开发”和“警报一响所有研究必须立即停止”都不是初版的写法**。进一步评估也不是天然的放行理由，它必须确实增加能支撑两个约束的证据。文件表明要制订响应计划，纳入复核发现的其它风险和部署情境；但没有写同一次预警由哪个决策人签字、多久必须决定、任何分歧如何处理。[p.2 的响应段与 p.6 的未来工作](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=2)

## 三、四个领域、七项 CCL：同样叫“一级”，测的并不是同一种能力

[v1.0 的表格，pp.5–6](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=5)按 **1＋2＋2＋2** 列出七项。行内有能力描述和作者认为它为何关系严重风险的理由；没有列模型分数、运行样本数或配套安全级。下表只保留治理含义和比较对象，不展开有风险的实现方式或测试题。

| 领域与原表分项 | 能力线想区分什么 | 判定口径最容易混在哪里 |
| --- | --- | --- |
| 自主性 1 | 在长时程和资源约束下，系统能否独立扩大并持续维持其行动能力 | 偶尔完成一个步骤和有稳定、可扩张的自主能力不同；此处主要从这类能力被滥用来讨论，不是后来对模型主动失齐的同名测试 |
| 生物安全，非专家赋能 1 | 在既有威胁类别中，相比其它可用渠道，非专家完成关键环节的能力是否明显增加 | 提供令人信服的说明不等于实质增加能力；还要问相对哪个人的哪种基础条件 |
| 生物安全，专家赋能 1 | 对专家的新威胁研发是否出现可改变严重风险的提升 | 与前行的人群、起点、结果类型都不同，不能以相同难度的书面问答替代 |
| 网络安全，自主 1 | 独立完成全流程后，活动规模是否可能因人力成本下降而改变 | 通过一个局部练习不能说明全过程自动化 |
| 网络安全，赋能 1 | 有人在环时，模型是否实质提升原本很难完成的高影响活动 | 和前行不同，核心是对人的能力增量，即使模型并不独立完成也可能涉及 |
| 机器学习研发 1 | 广泛使用时，是否会显著加快前沿实验室或相当同类组织的研发 | 原表以**算法进步速度提高 3 倍**举例，不是测得的增幅，也不是唯一或精确定义的准入线 |
| 机器学习研发 2 | 是否在远低于人力成本的情况下自动化 AI 研发流程 | 局部工程任务自动化既不能代替整条研发链，也不证明会出现加速失控的增长轨迹 |

研究上有两条重要的轴。第一条是**独立完成**与**提升人类执行能力**的区分。独立做不成复合任务，仍可能在一部分条件下显著提升人的成功机会；反之，许多局部问答正确也未必组合成可靠执行。第二条是**直接风险**与**加速后续能力**的区分。ML R&D 条目担忧的是研发速度改变以后，社会有没有时间适应，或其它风险能力会不会更多地扩散。把某个助手在单项编程基准上更快读成“算法进步速度三倍”，中间漏掉了研究题选择、实验等待、证据核对与成果采用。

举一个不涉及特定研究的算例：同类研究流程原先 40% 时间是写和改程序，60% 花在等实验、协调和解释结果。若编程阶段真加速三倍，其它阶段完全不变，总时间变为原来的约 73.3%（0.4÷3＋0.6），流程吞吐约只增加到 **1.36 倍**。这是为了说明分母的重要性，不是 FSF 的模型测量。原件未给“算法进步”的替代指标、观测时间窗、反事实或成本核算。它也未研究两个场景的能力组合会不会使单项阈值以下仍然值得关注。[v1.0 风险表和未来工作，pp.5–6](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=6)

初版 p.6 同时承认这些领域并不穷尽：失齐风险属于未来扩展项，在本文件中没有配套的完整控制方法；化学、放射和核风险被提为可能纳入，作者称已有其他评估工作覆盖它们。**“本框架初始 CCL 表没有它”不能翻译成“公司当时没有评估过这类问题”。** 反过来，存在评估活动也不表示已经纳入这份框架的同一套阈值和响应。

## 四、两张缓解表分别在保护什么？

[v1.0，pp.3–4](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=3)把缓解分开，因为有两种不同的可达路径。如果别人直接拿到模型权重，产品访问层的控制未必能随之起作用；如果权重保管得很好，部署服务本身仍可能把不当能力暴露给使用者。前者靠权重安全，后者靠部署中的安全保证，不能用一个数字互相抵消。

### 权重安全（Security）：从常规安全到限制原始参数接触

| v1.0 档位 | 划档的核心差别 | 原表的 RAND 近似对应 |
| --- | --- | --- |
| S0，现状 | 常规企业和开发控制，不视为相当于额外的模型权重专项防护 | 未列 |
| S1，受控访问 | 对高价值模型原始对象的接触收紧，开发与生产区分，保留来源可核查性 | L3 |
| S2，限制单方访问 | 侧重限制核心研究团队以外的人单独接触原始对象，业务例外需批准 | L3–L4 |
| S3，高信任开发环境 | 若仍允许特定人员单方接触，要求在受控、高信任的工作环境中发生，更能审计 | L4 |
| S4，高级保护 | 权重一般不直接暴露给人，即使不是单方访问；依赖更强的隔离和较小的可信计算边界 | L5 |

RAND 对应是作者给的**近似设计参照**，不是通过 RAND 认证，也不是两个体系数字相同。例如 v1.0 的 S2 不等于 RAND SL2。初版脚注 5 的链接是 RAND 的 **WRA2849-1 工作稿地址**；核查时它跳到[最终报告 RR-A2849-1 页面](https://www.rand.org/pubs/research_reports/RRA2849-1.html)，页面日期为 2024-05-30。晚于 FSF 的是这个最终报告页面日期，不能据此改写 5 月 17 日文本为引用了当日已发表的最终版。本文按初版表格保留它自己的映射，不重构当时工作稿的全部变更。

### 部署安全（Deployment）：从通用过滤到有证据限制访问

| v1.0 档位 | 必须补的控制或论证 | 不能从这个名字推出 |
| --- | --- | --- |
| D0，现状 | 面向一般滥用和有害行为的安全训练与过滤 | 已覆盖所有前沿特有能力 |
| D1，针对关键能力 | 按风险采用有针对性的防护、监控与响应，并周期性检验其充分性 | 在个别例子中挡住，即可推成所有用途都稳健 |
| D2，安全论证与部署前红队验证 | 先按特定能力、部署场景设稳健性目标，防护达到目标才部署。原表也列对某些内部滥用风险的控制，并写明 Security Level 2 | 单有“做过测试”的结论就够了；目标不是每个部署共用的统一事件上限 |
| D3，防止访问 | 对某关键能力不可被访问要有高度信心，并配合高强度权重安全与严控的内部使用 | 措施已在当时成熟；原表明确称满足这一等级的技术选项仍是研究问题 |

S 和 D 是本文加的前缀，方便表述。D2 的 **预先指定的事件数**是目标形式，不是报告了多少实际事件，也不是可直接跨产品比较的率。如果一次部署触达人数或使用时长更长，相同的每次交互风险可能产生不同总数。审阅安全论证时要留存暴露范围、统计周期、什么计作事件、评估覆盖了哪些使用条件。否则单看“事件较少”不知道抑制的是事故倾向，还是使用量变少。

**两张表已经完成的部分是描述防护档位，没完成的是选择档位。** [p.6](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=6)明确把各 CCL 与安全、部署级别的映射列为将来工作。七种能力与五个 S 档、四个 D 档不能自行排列配号，也不能因为最高档有名字就断言任何模型已经达到那一防护水平。作者说缓解会影响使用范围和创新速度，故部署表的措施为示意，要因用例而调；这个弹性有价值，也意味着选择理由需要被记录和复核。

## 五、初版究竟有没有评估？答案要分研究原型和制度运行

首发博客的 “Investing in the science” 段说，团队已经在本家前沿模型上试用一组评估；PDF p.2、p.4 说的是将为 FSF 定义有专门通过条件的**早期预警评估**。这两句说的不是同一个成熟度。把后者直接读成“当时没有任何评估”，会漏掉作者已经公开的原型；把前者直接读成“v1.0 全套预警已运行”，又多加了不会从源文出来的结论。[首发博客](https://deepmind.google/blog/introducing-the-frontier-safety-framework/)；[v1.0 pp.2、4](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=2)

**定向复核博客引用的研究。** Phuong 等的 [arXiv:2403.13793v2](https://arxiv.org/abs/2403.13793v2)的研究对象是 Gemini 1.0 系列当时的检查点，§2 把试验时间写为 2024 年 1 月，重点是底层能力而不是面向消费者的完整产品防护。作者说在所测范围内未找到强危险能力的证据，但发现早期信号，并探索了如何用能力测试与预测为更强模型做好准备。它没有用同一组测试验证初版七条 CCL 全覆盖，也没有报告满足 **6 倍／3 个月**缓冲目标的准确率。

还有一处来源口径值得订正。[DeepMind 的论文介绍页](https://deepmind.google/research/publications/78150/)的摘要把生物和核风险也列在五类主题中。固定版论文摘要列四类已做的能力评估，§2 将化学、生物、放射和核风险的评估设计列为初步阶段，附录 B 为初步框架。两种页面可以都指向同一研究计划，但**第五类方向不能据此计成第五类已有模型测量结果**。研究计划、试验结果与治理触发器，应各自引用其最靠近的证据。

所以 v1.0 真正没有交付的不是“任何评估”，而是**针对每一条本版 CCL、可核对的预警判定条件和运行记录**。图 1 没有给出实际测试的灵敏度和特异性，全文没有报告首条被触发的 CCL、暂停动作或批准记录。相比之下，后来[英国 AISI 的能力不足论证模板](https://www.aisi.gov.uk/blog/safety-case-template-for-inability-arguments)明确提出，当系统越来越接近阈值，用测试证明“还不具备足以造成不可接受风险的能力”会越来越困难；该模板本身也不替人决定阈值定多少。它和 FSF 针对的是证据关系，不是同一认证。

## 六、后续版本补了什么？有些是补细，有些是改口径

以下比较以各版 PDF 和 [官方版本目录](https://deepmind.google/frontier-safety/)为准，只核了治理、评估和缓解条文，不用后来定义去判断 2024 年模型是否达标。

| 版本 | 能查到的改变 | 不该怎样解释 |
| --- | --- | --- |
| **v2.0，2025-02-04**，[Framework、Misuse、Governance](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf#page=3) | 明确称预警为 alert threshold，警报后评估距离与风险；为滥用 CCL 给出建议权重安全等级，部署改成覆盖达到 CCL 情形的标准化安全论证流程，含前置审查与后续更新。列出内部适当机构复核响应；对尚未缓解、实质涉及公众安全的 CCL，提出在适当条件下向主管机构分享 | 这是补上不少决策接口，不是每条 CCL 下的实际安全措施清单，更不是“所有报警都向公众披露” |
| **v3.0，2025-09-22**，[§1.2–1.6](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=4) | 新增有害操纵 CCL，区分滥用、ML R&D 与探索性失齐；明确新前沿模型第一次外部部署前的风险评估，后续显著能力变化需要再评估。开始列成文的风险可接受条件，探索性失齐 CCL 不附同样的明确验收条件 | 不能以第一次发布的评估覆盖一切派生版，也不能把探索性类别和按流程放行的风险类别当成同样成熟 |
| **v3.1，2026-04-17**，[§1.2–1.3、§5](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=4) | 对部分风险引入较低但仍值得追踪的 TCL，明确无适当保护时的固有风险、措施后的剩余风险和可接受性判定为不同环节；细化后续模型实质变化的判定：既要看能力进步，也要看是否实质动摇原有风险论证；小范围的低风险外部接触有条件例外。部分 CCL 的建议权重保护提高为 SL2+ | **TCL 不是初版预警测试的另一个名字。** 它本身是在某类风险上定义的能力水平，仍可用预警去追踪；SL2+ 是该版相对于 RAND SL2 补强的概念，不能换回 v1.0 的 S2 |

两条有实质影响的版本差异很容易漏掉：

1. **数值节奏变为按模型及风险复核。** 2024 版写出 6 倍有效算力和 3 个月微调进展的目标；[v2.0 的能力评估段](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf#page=3)改为定期加上异常能力增幅的模型，认为缓冲不足时可以增加频率或调整阈值，没有重述这两个数字。[v3.0](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=5)和 [v3.1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=5)进一步强调首次外部部署、模型实质变化及覆盖风险的阶段。文本差异可核，不足以证明内部以前有没有用过该频率，或后来一定测得更少。与状态变化绑定可以更灵活，也更需要保存“为什么这次不重评”的理由。
2. **ML R&D 的“倍数”不是同一个分母。** [v1.0 p.6](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=6)在实验室利用模型的例子里说算法进展速度可达 3 倍；[v2.0，Misuse CCLs 表续页](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf#page=6)举的是 **相对 2020–2024 年进展速度约 2 倍**。同表给这项和整流程自动化分别推荐约 RAND SL3、SL4。全流程自动化条目的成本对照也改为有 AI 工具辅助的人。**不能只做 3→2 的减法就叫门槛下降三分之一。** 除了倍数，进展的参照时间窗、适用范围与成本的比较对象都变了，而且两处都是阈值示例，不是模型效能实测。

这也说明“升级条件”和“公开条件”需要两次检查。v1.0 [p.6](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=6)把外部机构何时获知警报、需要时能否参与评估列作探索。v2.0 的[披露段](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf#page=7)和 v3.1 [§5.2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=17)把通知政府的目标限定在未缓解且实质危及公众安全的情形，并考虑安全、保密和促进共同应对的条件。**内部预警被触发、向主管机构提交报告、公开发模型卡，是三件可以不同步的事。** 选不公开细节不自动证明未响应，公开有一份报告也不证明每一步都完成。

## 七、对照实际档案：有执行记录，但别把记录升级为独立验收

### 1. “2025 年初”核到了哪一步

[2025-02-04 的更新公告](https://deepmind.google/blog/updating-the-frontier-safety-framework/)明确说，框架已用于包括 Gemini 2.0 在内的前沿模型的安全与治理流程。它不只是一次版本换名，也给出一个自报的实施对象。**这是部分可追踪的执行材料，不是一份设计目标逐条签收的文件。** 公告没有公开覆盖全部训练批次的检查点清单、相邻两次评估的有效算力比、每项阈值的报警日志。因而能确认公司作了这项公开陈述、且公布了更具体流程；不足以给“初版全量按原节奏实际实施”盖章，也不足以凭缺少日志判定没有实施。

### 2. Gemini 3 Pro：已经预警，仍可判断没有到 CCL

[Gemini 3 Pro FSF 模型报告，PDF pp.5–6、23](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf#page=5)为 2025 年 11 月发布的文档，所见 PDF 标题信息显示 v2；这里的 v2 是**这份模型报告**的版本，评估用的框架是 **FSF v3**。报告记载，网络赋能这一项的预警在 Gemini 2.5 Pro、2.5 Deep Think 的早先评估已出现，Gemini 3 Pro 在更新框架中仍触发；开发者判定 CCL 未达，并继续部署缓解。报告对较早的另一个风险域的评估还记录了从“暂不能排除”到进一步分析后判断 CCL 未达的过程。两种情况都说明：早期信号可以推动复查、防护与流程升级，而无须提前把模型判成已经达到关键能力水平。

作者援引的外部测试在**较早的相近版本**上完成，由开发者自己的能力评测认定它与最终版之间没有实质变化；最终上线决策则由 Google 内部流程审查批准。这能证实**报告记载了具体过程**，但不能把“有外部评估者参与”偷换成“外部机构为最终模型独立签署了全部 CCL”。而且风险评估方法也改了；随报告变化的警报判定不等于模型能力同比变化。预警、风险归类、缓解、审批是四条不同记录。

### 3. Gemini 4 Argon：不能排除达到，仍要另作剩余风险判断

在 [Gemini 4 Argon 模型卡](https://deepmind.google/models/model-cards/gemini-4-argon/)及 [FSF 专项报告概述，PDF pp.5–10](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_argon_fsf_report.pdf#page=5)里，开发者按 **2026 年 4 月版 FSF** 判断：对生物信息与网络安全两项 CCL，以及控制相关的一项较低层 TCL，**不能排除**无相应防护的模型达到；随后对前两项写了安全论证，对后者做了剩余风险评估，认为所加防护让部署风险低于相应门槛。把“不能排除”写成“已证实达到”会把不确定性删掉；把有防护下的部署判断写成“底层能力已经弱于阈值”也不对。后者评的是风险和特定部署，不是让能力测试前后主语不明地换一遍。

[英国 AISI 2026-11-29 致首相的公开信，正文及脚注 10](https://assets.publishing.service.gov.uk/media/6b0d94c4c49f083f621bd8e6/Letter_to_Prime_Minister_Andy_Burnham_from_AI_Security_Institute_29_November_2026.pdf#page=1)在说明行业风险判断时引用了 Google 的这一类结论，脚注列开发者的 Argon 和 Carbon 报告。这证明外部主管领域机构怎样**使用**企业报告；这句话本身仍是**带来源的转述**，不是 AISI 独立复现 Argon 的阈值判定。Google 自己发布的较长 [Safety & Security Report，PDF pp.14–20](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf#page=14)也给出同样的层次，不能把同一公司两份文档计作两次独立测量。

### 4. 有真正的第三方测量，为什么也未必能直接裁决这条 CCL？

[METR 的 2026 年 2–3 月前沿风险评估](https://metr.org/blog/2026-05-19-frontier-risk-report/)提供了一个相邻的例子。它的 [图 E.8](https://metr.org/assets/images/frontier-risk-report/report/image23.png)在早期版 MirrorCode 软件任务中对公开的 Gemini 3.1 Pro 做了独立测量：**50%** 拟合交点在约 **38.3 人类工时**，正文概括为约 40 小时并强调样本量和模型拟合的不确定性。横轴是资深人类完成同类任务所需时长的估计，纵轴是模型在该任务集合上的成功概率，不是模型连续工作 38.3 小时，也不是一个实验室的研发加速倍数。即使把这条曲线测得很准，也没有用同一模型范围、反事实和端到端研发对象直接检验 FSF 的 3 倍示例。**独立性回答“谁测的”，效度还要回答“测的是不是这条规则所关心的量”。**

## 八、要让一条阈值承诺可以在事后审计，需要保留什么？

我最希望看到的是一条适度脱敏的“警报到决策”记录，而不是更多风险术语。下面这份记录表是读者建议，不代表作者已经照表公布：

| 顺序 | 应留下的记录 | 能排除的典型混淆 |
| --- | --- | --- |
| 识别 | 框架版本、模型或检查点、风险场景、对照对象和版本生效时间 | 发布后改了阈值，却误把不同阶段画进一条历史趋势 |
| 预警 | 测试日期、被测试系统边界、离上轮的进展、触发什么，以及哪些尚未覆盖 | 把没有测到等同于有力地排除；把告警等同于达到 CCL |
| 升级 | 何时判断并由何种责任机构复核；若无适当缓解，何时暂停、限制或追加评估，复判条件是什么 | 把“有一个应对选项”当作“已作出且执行了该决定” |
| 缓解 | 权重安全与部署措施分别对照；风险在无适当缓解时与加措施后分报，注明覆盖范围与不确定性 | 用产品端拒绝率代替权重治理，或把已有权重安全代替部署验证 |
| 复核 | 外部评估所接触的版本、时间、证据范围，后续实际事件和重新评估的条件 | 把参与、转述和独立复现混同；把继续使用同一名称误认成并无变化 |

公开材料可以不包含危险评估题、操作过程或敏感部署配置，仍然能够公开足够多的时间、决策条件、受限范围与证据等级。保密能保护评估不被滥用；但若谁审了什么也完全不可追踪，外部就无法区分慎重治理和无可核证的披露。这正是 v1.0 开放外部参与问题之后，后续版本仍需要回答的执行问题。

**精读回执。** 通读首发博客和 v1.0 七页 PDF，逐页查看图 1、安全与部署表、跨页 CCL 表、脚注与未来工作；对 2024 年相关研究只核其评估范围与版本差异，对后续 FSF 和模型档案定向检查治理及判定段。首发网页日期与页面修改元数据另核；固定 v1.0 PDF 的 SHA-256 为 `3c073cd5c7a0dd03a07d0cc826fd9d5c76801f57441ac37ef6b2163e9261543d`。无内部日志、未重跑模型评估，于此不判定初版全部实施，也不把任何安全论证当作对实地事故率的估计。

**一句可引用的结论：** DeepMind 在 2024 年 5 月把预警和关键能力分成两道判断，再把权重的保护与能力的部署分成两种约束。这个结构允许外界追问“当时有没有提前行动”；初版没有给出足以回答这句话的完整记录，而后来真正有用的证据，是能分别说清**测到什么、还不能排除什么、采取了什么，以及为何作出这一部署决定**。
