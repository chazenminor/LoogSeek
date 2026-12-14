# NotebookLM Audio Overviews：把上传资料变成两个人主持的音频讨论

> ID：MK-20261123-LR-424
>
> 对象：Biao Wang 代表 Google Labs 发布的 [2024-09-11 公告](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)。本文按首发版本阅读，并把[公告脚注附的官方文字稿](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf)和它明确引用的[2024-06-06 输入文章](https://blog.google/innovation-and-ai/products/notebooklm-goes-global-support-for-websites-slides-fact-check/)配对核查。没有下载或播放音频、运行 NotebookLM 或生成样本。
>
> 核心判断：首发新增的是一种**围绕指定资料生成、可以带走的双人对话成品**。最能说明边界的不是宣传文，而是宣传文附的那份样例：稿件保留了原材料的多项主干信息，也把“可提交网页链接”“点击引文回到支持段落”说成范围更强的话。早期文字问答有引用，不等于音频里的每句话都能回到原句。

## 一、NotebookLM 已经做了什么，9 月又改变了哪一环？

NotebookLM 在 2023 年公布时，就把用户指定的材料当作问答、提炼和构思的出发点，并承认有来源也仍需回资料核查。2024 年 5 月 I/O 的[同期回顾清单第 9 条](https://blog.google/innovation-and-ai/products/google-io-2024-100-announcements/)把 Audio Overviews 列为已展示的**早期原型**，所以 9 月是本次功能发布，不是技术从未公开出现。6 月的 NotebookLM 更新具体说了三件后来常被混进音频功能的事：产品使用 Gemini 1.5 Pro；可加 Slides、网址等来源并回到支持段落；Notebook guide 已能做 FAQ、简报或学习指南。那是先有的资料工具和文字入口。 [2023 年官方初介](https://blog.google/innovation-and-ai/technology/ai/notebooklm-google-ai/)；[6 月升级正文](https://blog.google/innovation-and-ai/products/notebooklm-goes-global-support-for-websites-slides-fact-check/)。

9 月公告的用户动作更窄：在 NotebookLM 新建笔记本，至少有一份来源，在当时的 **Notebook guide** 点 **Generate**；输出是两位 AI 主持人归纳、关联和讨论材料的成品，公告说它可以下载。它让人不必坐在资料面前才能先了解主线，也把浏览材料时由读者自己决定的顺序，换成系统替读者预先排好的一段讲述。“一次点击”是已准备好笔记本之后的发起动作，不是零准备、零等待，也不是处理任意来源的服务保证。首发明确为实验功能：大型笔记本可能等数分钟，主持人只说英语，可能引入不准确内容，当时不能让听众插话改向；另外，单靠所提供的材料不能给出话题的全面或客观覆盖。 [9 月作者正文中的用法与限制](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)。

技术上可确认产品此前用了 Gemini 1.5 和其多模态能力；发布没有披露这次成品使用的具体模型版本号、脚本生成与朗读是否分为两个服务、如何选取多来源证据、是否逐句验证，或失败时如何处理。把可观察流程画为“用户选资料→系统生成讲述→从应用中播放或下载”足以解释这个产品；把它画成固定检索器、独立的两套推理模型再互相验稿，或者声称音频由 Gemini 1.5 Pro 单模型端到端生成，就会把推测画成架构。两名主持人在这份材料中是表达角色，不是两个独立来源。产品宣称不将用户个人数据用于训练的措辞也属当时的政策陈述；它与生成时使用输入、资料保留期限或音频观点是否正确是不同问题。这里不以历史公告回答现行条款。 [首发正文](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)；[6 月产品模型口径](https://blog.google/innovation-and-ai/products/notebooklm-goes-global-support-for-websites-slides-fact-check/)。

## 二、核查一：同一张发布页放了两套演示，计数和计时不可串用

| 可见原件 | 直接读到的东西 | 不能由它估计什么 |
| --- | --- | --- |
| [首发的界面原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Audio_Overview-UI.width-1200.format-webp.webp) | 笔记本叫 *Science in motion*；左侧是物理资料，底栏明确写 **12 sources**；Notebook guide 里有同名的 Audio Overview，播放器为 **1:41／3:01** | 12 是该笔记本的来源计数，不是支持上限。1:41 是播放位置、3:01 是该成品显示的总长度，不是服务端生成等待时间，也不是本文配对文字稿的长度 |
| [首发末段给出的样例与脚注](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/) | 音频样例标题注明讨论的是 6 月那篇 NotebookLM 产品更新，脚注单独链接[文字稿 PDF](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf)；正文把被用来生成的输入指向那一篇文章 | 不是上方 12 源物理笔记本的输出，不检验多源冲突处理；网页播放器静态显示的初始 0:00 也不能据此读成实际时长 |
| [6 月文字界面示例](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Citations_-_Light.width-1200.format-webp.webp) | 阿波罗 11 号主题的文字稿段落可见 1、2、3、4 号引文，第 4 个引文旁展示的是 Google Slides 来源卡 | 这是**问答／文字撰写**的查源证据，不是 9 月音频成品逐句有可点击引文的证据 |

这项核对纠正了两个容易信以为真的读法。第一，物理演示画面顶部的 Share 属笔记本级界面，不能据此给 9 月 11 日补出“公开分享音频链接”的功能；[9 月 26 日公告](https://blog.google/innovation-and-ai/products/notebooklm-audio-video-sources/)才把直接生成公开音频链接列为新变化。第二，文章的 [HTML 发布元数据](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/) 实为 2024-09-11，与页面日期一致；正文两处（暑期功能回顾和样例来源）指向[同一个 6 月 6 日官方帖子](https://blog.google/innovation-and-ai/products/notebooklm-goes-global-support-for-websites-slides-fact-check/)。因此可以做下面的成品对齐，无须猜输入，也不用把旧稿所谓“只有一个音频链接、没有可核文字”当材料缺口。页面顶端标“由 AI 生成”的摘要也不与 Biao Wang 的作者正文混作两份独立证言。

## 三、核查二：把官方文字稿放回它唯一指明的输入

先按版面确认样本单位。[PDF 原件](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf)有五个物理页，正文在第 1–4 页，第 5 页为空白。将连续正文按出现的两种 Speaker 标签计数，不把 PDF 分页时的折行另算说话：**30 段属于第一个标签、29 段属于第二个标签，58 次相邻切换全部交替**。这是一个片段的文字轮次计数；59 段既不等于 59 个可核事实，也不是 59 次独立生成。交替本身只显示一个双人对话的组织样本，没有把两种角色变成各自查证对方的证人。

随后按发布页指明的[6 月输入](https://blog.google/innovation-and-ai/products/notebooklm-goes-global-support-for-websites-slides-fact-check/)逐项对齐。下面有意保留**同段中一部分复述正确、一部分外推过头**的情况；判的是文本的支持关系，不是对朗读表现的评分。

| 可定位的样本内容 | 对照输入后的判断 |
| --- | --- |
| [第 1 页](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf#page=1)：新版产品用 Gemini 1.5 Pro，新支持 Slides 和网页链接 | **直接支持。** 两项均在 6 月输入的开头与功能表。它们说的是被介绍的 NotebookLM 产品，不证明生成这份对话的具体模型或语音组件 |
| [第 1 页](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf#page=1)：新版在全球可用 | **方向对，分母被略去。** 输入明确是 200 多个国家和地区，标题本来也写推广到全球。未覆盖地区或账号条件不能从口语概括中补全；这个数字说的也不是 9 月 Audio Overview |
| [第 2 页](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf#page=2)：从接受网页链接推成可以学习整个网站 | **扩大了输入边界。** 原文只宣布网页 URL 可以当作一个来源，未保证顺着链接把整个站点都读进笔记本。无须看后来产品设置，也能判定这一步未由输入支持 |
| [第 2 页](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf#page=2)：点击内联引用能找回来源；随后说每条信息都能准确追溯 | **前半支持，后半多了全称量词。** 原文给的是点击回到支持段落的功能，不提供所有主张都有引文、指得对或能证成全部叙述的结果。样例也不逐条列原段；复核这份 PDF 的链接清单，未检出外部 URL 注释 |
| [第 2 页](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf#page=2)：笔记本可整理 FAQ、简报、学习指南；用会议已结束后整理笔记举例 | **功能直接支持，会议是说明用的场景。** 已有笔记的再组织不能读成应用亲自参加并记录了会议；这段对白用拟人提醒读者，它不是新权限或采集能力的证据 |
| [第 2–3 页](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf#page=3)：社区新闻和销售训练的应用 | **保留了原文案例主干，增加了推演。** 输入提的是用公开社区材料及销售电话转录找主题；稿件又提到数小时的通话材料与促成交易的短语；原文说的数小时是节约的手工分析时间，没给输入时长或特定短语的成效；听到谈录音也不能当成 9 月 11 日已推出上传音频输入的证明 |
| [第 3–4 页](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf#page=3)：桌面角色扮演中的虚构世界设定及结尾前景 | **用途源自原文，具体设定是例子。** 这不需要删掉一切想象性对白；需要让听者分清它举了一个假想查询，还是在报告某项已测的能力。尾声对用途的乐观没有新的事实或对照 |

**覆盖核对也能独立成立。** 只按输入原文的功能陈述划四组：①新增 Slides／URL；②内联引文；③Notebook guide 的文字成品；④围绕源中的图、图表、示意图提问并给视觉引文。文字稿明确覆盖前三组，第四组没有被专门讲述；原文关于上传材料不参与模型训练的说明也未在这段示例展开。这里的 **3／4** 只表示这套可回查分组的内容取舍，绝不是该稿 75% 正确、或者所有 Audio Overview 平均可覆盖 75% 的测验。多说了一些案例细节、少说一项功能、把有条件的话说得过满，是三种不同现象；把它们全塞到一个“有没有幻觉”的计数里，反而失去可用的边界。 [6 月输入的功能与案例段](https://blog.google/innovation-and-ai/products/notebooklm-goes-global-support-for-websites-slides-fact-check/)；[官方成品文字稿](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf)。

## 四、怎样读 source-grounded：四个问题，不能用一个“有依据”全回答

1. **生成时参考了什么？** 发布所说的范围是用户添加的资料；这个例子能确定的是一篇公开输入被指名，成品明显沿用了它的话题和案例。仅看公开文本，不能进一步判断产品每句话用了哪段上下文、有没有外部知识参与措辞，或系统如何处理同名术语和互相矛盾的附件。
2. **断言能否从材料得出？** 查的是主张和证据之间的关系。主语、范围、数量、比较对象、前提都要对。一句话主题对了，删掉“超过 200”“可能”“在此条件下”，就可能变成不同的断言。例子：素材说明等比数列在公比绝对值小于 1 时趋于零；概览若留下“等比数列趋于零”，主题和术语都来自材料，逻辑范围已经改变。
3. **听到后能不能回去找？** 这是可追溯性。六月文字界面给支持段落的跳转，能减少查找成本；九月示例开头交代了一篇输入，但[公开文字稿](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf)没有为每个要点配原段位置。指名一篇来源证明的是出处级关联，不是逐断言证据链。就算看到了某个链接，也要检验那一段是否真能支持这一句。
4. **输入本身是否真、是否全？** 摘要即便一字不错，也可能忠实转述过期讲义、把相关性当因果的教材，或只有一派意见的材料。要判断外部事实，仍须查独立证据。要判断遗漏的是不是致命，也要先定义学习者最需要保留哪些条件。首发自己提醒概览不等于对题目的全面、客观呈现。 [首发的框定](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)；[六月文字引文原图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Citations_-_Light.width-1200.format-webp.webp)。

所以这项产品变化最值得注意的并不只是“语音读起来像播客”，而是**预先固定了一条新的讲述路径**。文字问答可以随某个歧义改变下一问，打开源段、对照定义与反例。首发音频是先生成再播放的成品，不能向主持人即时追问；同样一句误导性概括，在文字中可以马上看上下文，在一段流畅的叙述里更容易被带过去。另一方面，两位角色的追问、承接和举例有机会降低入门的阅读负担。哪一边占上风是需要测的设计权衡，并非通过读出 59 段就能回答；文字稿尤其不能测语调、节奏、声学可懂度或辅助可及性。 [首发交互边界](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)；[官方文字示范](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf)。

## 五、核查三：时间线里至少有四种不同的“可用”

| 日期和原始公告 | 当时可确认的变化 | 不可倒填进 9 月 11 日 |
| --- | --- | --- |
| [2024-05，I/O 官方回顾第 9 条](https://blog.google/innovation-and-ai/products/google-io-2024-100-announcements/) | 展示 Audio Overviews 的早期原型 | 已向普通用户发布、已有稳定功能或评测 |
| [2024-06-06，NotebookLM 扩展](https://blog.google/innovation-and-ai/products/notebooklm-goes-global-support-for-websites-slides-fact-check/) | NotebookLM 服务扩大到 200 多个国家及地区，文字查源功能升级 | 同一覆盖清单之内的每种账户或每种语言都可使用 9 月音频生成 |
| [2024-09-11，Audio Overview 首发](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)；[2024-09-18，Workspace 公告](https://workspaceupdates.googleblog.com/2024/09/notebooklm-now-available-as-additional-service.html?hl=en) | 前者发布英语实验功能；后者宣布整个 NotebookLM 作为 Workspace 附加服务可用，举出 Audio Overview，并写明受管理员开关与当时 18+ 范围约束 | 9 月 11 日各企业或教育域已同一时刻打开；9 月 18 日说的服务整体有 100 多语言就是音频支持 100 多语种 |
| [2024-09-26，新增输入与链接分享](https://blog.google/innovation-and-ai/products/notebooklm-audio-video-sources/) | 开放把公开 YouTube 链接、音频文件当来源，另新增音频概览的公开链接；公告当时明确排除 Workspace 用户的这一分享途径 | 9 月 11 日已支持这些输入；首版可下载就等于可以生成公开链接 |
| [2024-10-17，自定义与后台听取](https://blog.google/innovation-and-ai/products/notebooklm-update-october-2024/) | 新增**生成前**的主题与听众程度设置；播放不中断时仍能在文字区查源；移去的是产品整体的 Experimental 标签 | 边听边问主持人，或移标就代表经过准确率验证 |
| [2024-12-13，Interactive mode](https://blog.google/innovation-and-ai/models-and-research/google-labs/notebooklm-new-features-december-2024/)；[2025-04-29，多语言公告](https://blog.google/innovation-and-ai/models-and-research/google-labs/notebooklm-audio-overviews-50-languages/) | 前者才开始推出针对新成品的加入对话测试；后者正式宣布音频概览扩至 50 多种语言并加入输出语言选项 | 12 月的实验交互、次年的多语言、当前界面或任何后续模型版本是首发条件 |

这不是对现行版本的使用指南。它把一时的**产品在某地开放**、**域管理员可启用**、**音频在某种语言可生成**、**生成后可下载／分享／在播放中互动**分别定位到原始声明。新版满足其中一项，也不能据此替旧版的准确性或学习收益补一项结果。

## 六、有没有可引用的评估？首发、一手回顾、后续实地研究要分开

**首发的直接证据是展示，不是评测。** 一张界面图能证明 Google 当时展示了何种效果，一份挑选过的样稿能证明这种组织形式可见。两样本的输入都由发布者挑选，没有随机样本集、独立评审怎么判、重复生成的方差、与人工朗读或文字摘要的对照、可比的生成延迟测量。公告说大型笔记本可能等几分钟，并未定义大到什么程度、典型值或分位点；同样也没有给内容忠实度、完整度或学习增益的数值。不要用“一键”“有时出错”这类产品措辞暗填频率或成功率。 [发布原文](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)；[示例文字证据](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf)。

**有后续官方材料，但测的不是同一个量。** Google 2025 年的[负责任部署报告](https://storage.googleapis.com/gdm-deepmind-com-prod-public/media/documents/ai-responsibility-update-published-february-2025.pdf#page=15)回顾 NotebookLM 的分阶段开放，提到 **50 名**可信测试者参与日记反馈；所列在候补发布之前，是整个 NotebookLM 的早期试用，不是 50 名听众对 2024-09-11 Audio Overview 进行对照测验。2025 年[团队开发回顾](https://blog.google/innovation-and-ai/products/developing-notebooklm/)确实把原型演示、上线后用户反馈和语言扩展分别放在时间线上，但讲的是开发过程与使用，不是逐句准确率。2026 年的[另一篇 NotebookLM 升级文章及其评测脚注](https://blog.google/innovation-and-ai/products/notebooklm/better-research-notebooklm/)是新旧系统在五类产品任务上的比较，范围含问答、长文理解、产物制作和研究等，没有把 2024 初版 Audio Overview 的音频事实分数、留存或教育收益单列出来。公开原件里未找到**版本锁定到该首发、带分母与基准的官方量化评估**；这不声称厂商内部没有做过测试。

**一项确实研究后续用法、但不能代替首测的独立原始研究。** Benner 等于 [CHI EA 2025](https://doi.org/10.1145/3706599.3719957) 发表了一项大学课程探索性日记研究。作者 §2 使用课程材料、自己编选主题和生成前自定义指令（并报告收窄输入前曾离题和出现不准确内容），所以他们实际试的是**教师筛选材料、迭代指令后的教学制品**，并未报告后台型号，也不是首发无自定义的英语默认成品。§3 记载四周、两次课堂课，招募 9 人，8 人提交日记。另有 **41 名**学生访问课程播客、177 次访问、1,337 分钟串流；作者明确非日记参与者也能用。$8/9$ 是完成日记的比例，不是理解题正确率；$1{,}337/41\approx32.6$ 分钟是课程可访问人群中**已访问学生的总量商**，不是每份音频时长，更不是个体完成率。论文观察到有人重视在通勤等场景复习，也有人认为节奏快、缺少图示，难以跟上抽象内容。课堂可以自由取用，没有与等内容文字的随机比较，因此最有用的结论是发现使用情境和待测障碍，而不是“听比读好”。 [作者原稿 §2–3](https://pubs.wi-kassel.de/wp-content/uploads/2025/04/JML_1017.pdf#page=4)；[课程使用分母](https://pubs.wi-kassel.de/wp-content/uploads/2025/04/JML_1017.pdf#page=5)；[作者的结论与样本限制](https://pubs.wi-kassel.de/wp-content/uploads/2025/04/JML_1017.pdf#page=7)。

## 七、如果要为学习用途做判断，分别测资料忠实度和实际学到什么

首发最值得追问的是对话的编辑价值：能否用适当的次序让人更快找到问题，又不把论文或讲义中至关重要的限定说丢。这里给出两个不混淆量尺的审查思路，**不是本次执行过的试验**。

- **对成品先做“材料账本”。** 从公开素材预先列一组不可丢的定义、关键结果、适用条件以及冲突。逐条核对成品文本的可验证断言：源支持、需加限定、与源冲突、源未交代；把明确标识的比喻或假设例子单列。分开报告“支持的断言／可核断言”和“保住的关键要点／预先定义的关键要点”。前者可识别讲了多少对的，后者可识别选择性省略；一句都没说错的很短概览仍可能漏掉最重要的反例。再单独看能定位到具体源段的覆盖比例，不拿一个笼统来源标题充当逐句引文。
- **对听者再做“学习账本”。** 先用**同一份讲述文本**比较听取与阅读，尽量使时间预算、是否能回看和补充图示相同；再用**同一批要点**比较对话式组织和单人说明，避免“内容多了两条”被误认作对话形式有效。不同主题适当平衡初始熟悉度和顺序；分别问即时理解、隔数日保留的条件、能否把原理迁移到新题，再另问喜欢程度或是否听完。首发的“有些人更容易听进去”说明产品动机，不能预设某类人固定用一种媒体学得最好。 [首发的学习动机](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)；[后来课程研究暴露的图示与负担问题](https://pubs.wi-kassel.de/wp-content/uploads/2025/04/JML_1017.pdf#page=5)。

用于复习时，我会让它做**材料导航**：先定位该补哪段原文、哪张图和哪一个定义，再把关键数字、适用条件及争议带回原文核对。这个用途不要求音频完整代替材料，却能用到它降低入门阻力的地方。要在报告里引用一个结论，引用它能回到的原文，而不是从对白的流畅程度判断证据可靠。

## 八、资料锁定与可复核范围

| 核查入口 | 本次实际验证 | 已知缺口 |
| --- | --- | --- |
| [2024-09-11 发布](https://blog.google/innovation-and-ai/products/notebooklm-audio-overviews/)与[当日静态界面](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Audio_Overview-UI.width-1200.format-webp.webp) | 页面日期和 HTML 发布字段一致；正文的操作入口、输出语言和局限；12 源物理演示及独立的博客音频样例被分清 | 无首发地区×账号×开关的完整表，无同时期服务版本号和延迟分布 |
| [6 月单篇素材](https://blog.google/innovation-and-ai/products/notebooklm-goes-global-support-for-websites-slides-fact-check/)与[首发文字稿](https://storage.googleapis.com/gweb-uniblog-publish-prod/documents/NotebookLM_Audio_Overview_Sample_Transcript.pdf) | 已通读两者、复数 59 个轮次标签，逐项校对可证成的复述、缩减和外推；最终空白页和没有外部 URL 注释均从 PDF 原件复核 | 发布者未说明输入在系统内如何清洗或切段。官方为这一个宣传样例提供 PDF，不等于首发支持为任意音频导出带引用文字稿 |
| [Workspace 当时的口径](https://workspaceupdates.googleblog.com/2024/09/notebooklm-now-available-as-additional-service.html?hl=en)及 [分享](https://blog.google/innovation-and-ai/products/notebooklm-audio-video-sources/)、[生成前自定义](https://blog.google/innovation-and-ai/products/notebooklm-update-october-2024/)、[播放中互动](https://blog.google/innovation-and-ai/models-and-research/google-labs/notebooklm-new-features-december-2024/)、[多语言](https://blog.google/innovation-and-ai/models-and-research/google-labs/notebooklm-audio-overviews-50-languages/) 原公告 | 核对各自上线声明的条件及时间，未向新版账户渲染或登录 | 不把公告日期当所有地区和账号已经看到开关的逐日分发日志 |
| [后续官方部署回顾](https://storage.googleapis.com/gdm-deepmind-com-prod-public/media/documents/ai-responsibility-update-published-february-2025.pdf#page=15)及[独立课堂论文](https://doi.org/10.1145/3706599.3719957) | 回查官方泛产品测试与后来教师定制的小组观察；没有把总访问量、参与人数或产品比较胜率混成音频学习指标 | 未见针对 2024 年首发版本可复核的主张级正确率、完整率、延迟分布或对学习迁移的因果测量 |

**原件校验。** Google 公开样稿 PDF 的 SHA-256：`b9af67d13e35d14850b608dc60c8c16b59231167c0e63cca94a562c7dfc647ed`；9 月公告的原界面图：`0e87a30e1057758da9afdff032432053a7e8f5c5d0b7e24317f5315f580760a`；6 月原文字引文界面图：`7f952cf98a3673e22fc0403d365c35f97870de651e0d0666978477219a55e96f`。标识锁定的是本次查到的公共材料，不是服务代码或 2024 运行环境。结论来自原文、静态图和已发布的文字稿，没有用音频、用户资料或产品重跑替代。
