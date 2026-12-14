# Circuit Tracing: Revealing Computational Graphs in Language Models —— 电路追踪：揭示语言模型中的计算图

> ID: MK-20261123-LR-038 · 版本：v2.0 · 创建：2026-11-23 · 更新：2026-12-14
> 本篇主读：Anthropic 公开导读 *Tracing the thoughts of a large language model*（2025-03-27）；同日 Ameisen 等的方法文 *Circuit Tracing* 是定义、图表和评测依据。同日案例论文 *On the Biology of a Large Language Model* 只在追溯导读证据时引用，另见档案 LR-039。
> 精读范围：普通语言、数学和事实检索；复核作者发布的静态图与 JSON，不运行模型，不展开安全敏感案例。

## 1. 把标题换成一个可验证的问题

宣传标题说“追踪模型的思考”。技术上，更精确的提问是：**对给定提示、给定词元位置和一组候选输出，我们能否建立一个可解释的近似图，并验证其中若干路径是否解释原模型在该处的行为？** 图不是模型运行时排出的一串语句。它把难以直接命名的分布式计算写成特征、边与误差，然后按目标筛选。这意味着同一个前向计算可以有不同画法；真正需要复核的是不同画法保留了哪些可检验关系。

[Anthropic 导读](https://www.anthropic.com/research/tracing-thoughts-language-model)称这类工具为一种“显微镜”；其 **Read the paper** 按钮直达 *Biology* 应用文，正文再单独链接 *Circuit Tracing* 方法文。三份是同一团队的不同文体与证据层级，不能当作三个独立重复。导读枚举的是选取的行为主题，不是同一抽样框里的成功试验。应用导读展示的主要是 **Claude 3.5 Haiku**；方法文路径长度、剪枝对照和多数汇总图的底模是作者的 **18 层内部模型 18L**。导读提到 **Claude 3.7 Sonnet** 是为了交代长文本推理背景，并未把这篇文章呈现的 18L 或 3.5 Haiku 图迁移验证到 3.7 Sonnet。两篇原文都明确刊出于 2025-03-27；并非后来的通用审计工具或产品能力测评。

| 导读的说法 | 回到原研究，核对实际观测对象 | 把量词放回去 |
|---|---|---|
| 多语共用概念，较小模型与 Haiku 的共享程度不同 | [新闻多语示意图](https://www.anthropic.com/research/tracing-thoughts-language-model#how-is-claude-multilingual)是三种翻译提示的特征路径示意；[应用论文跨语汇总](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-multilingual-general)另用段落级特征集合。 | “某些翻译内容和深度存在重叠”有观测指标；语言通用的抽象空间、跨语学习迁移并不是同一个测量。 |
| 逐词元生成仍可能提前形成押韵候选 | [新闻押韵段落](https://www.anthropic.com/research/tracing-thoughts-language-model#does-claude-plan-its-rhymes)举例说明：在真正输出末尾词之前，可辨认到与候选尾词有关的特征。作者有针对普通诗句的局部验证。 | 有先于输出的候选与局部干预证据，比单看最终文本强；证据仍指这类提示和作者研究的几处候选，未测通用规划发生率、平均跨度或长任务覆盖。 |
| 口算图与模型给的讲解不必一致 | [新闻心算图](https://assets.claude.com/8f5ff17bfc6c7e932a7c3f95190a3b9bd7cfe985.png)画的是 36＋59 直接答题的两组路径，另一张公开示例给出标准进位的文字讲解。 | 不同提示、不同输出对象可以产生不同计算：讲解数学上正确，仍不是此前答题过程的观测记录；反过来，一张剪裁图也不足以排除图外的竞争策略。 |
| 可辨认寻址事实时的中间步骤；也可提出幻觉的解释候选 | [新闻多步图](https://www.anthropic.com/research/tracing-thoughts-language-model#multi-step-reasoning)给了从 Dallas 到州再到首府的普通事实实例。[新闻幻觉段](https://www.anthropic.com/research/tracing-thoughts-language-model#hallucinations)讨论实体熟悉程度与是否给出答案的关系。 | 一条路径可以是可检验的假设；它既不给事实类题的中间步骤流行度，也不是错误识别率或校准曲线。本文不代入未公开的内部流程，也不复述敏感素材。 |

图上的意思也要分层看。[多语新闻原图](https://assets.claude.com/8a97fe2ef39b050b1f24e840ed25c9d6e3ac27a5.png)让不同颜色一边流向语言特异的引号特征，一边汇到灰框中的“反义”“小”“大”。这是作者对共享分支与语言分支的解释性汇总，而非中文、英语进了同一根神经元的测量图。连文字也不宜当作正式样本表：图注括号写的是问 “large” 的反义词，列在图上的三条输入和[论文的任务文字](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-multilingual)问的都是“小”的反义词。图中英文输出标签是 **large**，应用正文列的是 **big**，都是合法反义词，但不能把两个页面上的标签直接当同一次采样的精确 top-1 记录。读例题以原研究的提示和证据分母为准。

## 2. 显微镜的观测面：相等的基准前向，近似的变化规律

**Cross-Layer Transcoder（CLT）在什么位置替换？** Transformer 的残差流累积注意力与 MLP 写入；CLT 在某一层、某一位置用稀疏的特征值表达当下可读信号，再由该特征向同一层和后续层的 MLP 输出分量写入。对一个位置、一个层的目标 MLP 输出，可能同时收到同层和更早层的 CLT 特征写入。普通逐层 transcoder（PLT）的写入限制在本层，阈值神经元（thresholded neurons）是保留超过门槛的原模型神经元。CLT 的“跨层”既能压缩同类的连续计算，也改变了分析者看见的基本单位：跨过若干层的一条特征边可能替代逐层图里的多条边。这里拟合的是 MLP 输出，不是把所有注意力选择替换成了可读节点。见[方法：架构与替换](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#building-architecture)。

**Global replacement 与 local replacement 解决不同问题。** 全局替换模型仍正常计算注意力与归一化，但让 CLT 的近似输出进入后面各层，偏差可能累积，且 CLT 在原模型状态上学到的近似未必适用于已经偏开的状态。局部替换模型先对这一条原提示做基准前向，再固定实际得到的注意力权重和归一化分母，同时在每层每位置加回对应的 MLP 重构残差常数。有这些补项，**未改动的提示上**，可配回原前向；把残差作为节点显示，正是承认这部分没有用特征解释。固定权重后仍能追踪经 OV（value–output）路径运输的信息，但不能由这张图解释 QK 如何决定“该注意谁”，或改动后注意力是否改选。归一化常数也不能替代改动后的动态计算。[局部替换模型](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#building-local-replacement)；[注意力局限](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#limitations-attention)。

可以把“原点重合”写成一个不依赖模型的反例：在 $x=1$，$f(x)=x^2$ 和 $g(x)=1+(x-1)/2$ 都为 1，导数分别是 2 与 0.5。补到本点相等的常数不能约束斜率。映射回论文，即使局部图对基准输出配平，也应另外比较变化方向、变化幅度与多步传播。这个逻辑没有宣称作者的图必错；它指出为什么零扰动处精确对齐不是忠实性成绩。

**边、节点、标签与抽象示意。** 对一个编码特征，节点指“该特征在这个位置的具体活动”；嵌入节点是输入，重构误差节点是那条提示上被保留的余项，logit 节点是某一候选词元的分数方向。典型边从已激活源 $s$ 到下游 $t$，以源活动值 $a_s$ 乘在固定线性通路上的有效权重 $w_{s\to t}$，计入下游特征的预激活或候选 logit 分数。从边看正负与贡献，从输出 softmax 看概率；某条边的权重不是概率点变化。附录的 logit 方向还做均值中心化。边是局部替换模型里的直接归因，多个边还可以组成间接影响；未经检验，不能只凭箭头断言原模型有同名、同强度、排他的路径。[构图](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#graphs-constructing)；[归因计算附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-attribution-graph-computation)。

论文使用激活实例、连接模式及任务上下文给节点命名，再把若干节点并成 **supernode**。这是有用的语义压缩：例如新闻心算图的“和落在 88–97”是一组被作者解释为量级的信号，紫色“个位是 5”是另一组，不能据此断言原模型内部存有这几个字符串、彼此完全独立，或严格按伪代码逐行执行。极简图还会刻意省略枯燥而可能必要的部分（比如识别当前是算术问题）。方法作者明确没有给这类手绘子图做充分性评分，也没有定量验证 supernode 分组是否唯一。[分组](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#graphs-tutorial-supernodes)；[评测开头](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating)。

## 3. 选择发生在发布图之前：260、20、5 各在数什么？

[方法附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-eval-details)将图评测限定为 **260 个经过筛选的预训练文本目标词元**。取自去除书籍的 The Pile 短前缀，要求原模型 top-1 就猜到语料下一词元，目标在数据里的密度低于 $10^{-4}$，目标没在当前上下文出现，且目标损失大于 0.2。筛选是有目的的：重复目标容易被注意力直接搬运，容易获得看似高的图分，却受制于当前方法不解释注意力选址的盲点。要求原模型已经猜对，随之排掉原模型本来猜错的提示，因此不能用这批图回答“模型出错时图有多可靠”。若将损失按标准自然对数 NLL 来读，$-\ln p>0.2$ 相当于 $p<0.81873$；方法主文另一段用“低于 80%”描述下一词元替换评估，近似直观相同，不把两段视为逐条一致的筛选或同一个已核样本。

附录的随机预训练示例表实际能看到 **5** 条提示，每条有 CLT、PLT 两份图，是五个输入上的配对展示而非十个独立样本；另列 **16** 条人工挑选的普通能力例，供对照阅读，不是从这 260 条取来的代表性比例。忠实性附录有两项各 **20** 提示的检验，分别针对输出分布和下游特征；没证据认定两批 20 的记录相同，也不把多条边当成独立样本扩充 $n$。作者未随文给出能对齐的 260 条全量候选、逐题效应和误差矩阵，因此下面的复核只复算实际发布的安全静态工件，而不报整批残差、显著性或总体通过率。[示例表](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-all-graphs)；[忠实性附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-lrm-validation)。

## 4. 独立复核 A：图缩得很漂亮，覆盖分数却不该变好

先分清边的原始符号与剪枝排名。方法在每个下游节点 $t$ 将输入边取绝对值（影响分析也允许把负值置零），再按输入总权重归一化为 $A_{t,s}$。沿途权重乘积给一条路径的权重；所有非零长度路径合为 $B=A+A^2+\cdots$，有向无环图中只是有限和。取各候选 logit 对应的行，并用原输出概率加权，即得节点对这些候选的重要度。**归一化按每个目标的入边，不按每个源的出边；重要度是无符号的可见量，不是净推动。** 比如两条 raw 边 $+1$、$-1$ 对同一目标的线性净贡献可以为零，绝对值口径仍分别给 0.5 的输入权重。评估或选择图时有理由不把抑制边当作不重要，但后续不能把这 0.5 解释成“使候选概率提高一半”。[节点影响](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-graphs-influence)。

**覆盖的两个分母。** 作者的 graph completeness score（$C$）按节点对最终 logits 的重要度，计算重要节点的输入有多少来自特征和嵌入，而非误差。它给部分已解释的子段记分。Graph replacement score（$R$）数的是赋给从嵌入经特征到候选 logit 的完整路径的权重；从误差开始的路径不给分。比如造一条四段链，每一站各有 0.75 的入权来自上一站、0.25 来自本站误差。每站入边的解释率都是 0.75，因此任意重要度加权后 $C=0.75$；而一条可完整回溯到起点的路径权重是 $0.75^4=0.3164$。现实图不要求各站独立；这只是由指定的归一化边权相乘的代数例。论文 *telephone* 单词补全的原表也给了方向相同的例子：CLT 的 $C/R=0.80/0.61$，PLT 为 $0.78/0.37$。两者单跳仅差 0.02，端到端差 0.24；两个分数都不是模型正确率或现实因果份额。[覆盖定义及例表](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-graphs-comparing)。

**先选节点，再选边，还要另选输出。** [剪枝附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-graph-pruning)的默认非 logit 阈值 0.8 对应累计节点影响权重，边在节点裁剪后重新算重要度，按“归一化入边权重×边目标重要度”取约 0.98 的累计边影响。嵌入和误差并非按普通特征规则裁掉；剪完之后展示工件仍可能不含某些端点，不能用导出时出现的端点数推回算法内部。候选输出另按概率取，累计想超过 0.95，同时限制最多 10 个。0.8 不是保留 80% 的节点、重构 80% 原网络计算、或解释模型 80% 的回答。原文[平均覆盖曲线](https://transformer-circuits.pub/2025/attribution-graphs/figma/pruning-plot-svg.svg)正是以平均节点数（对数横轴）对平均 $C$，蓝色 CLT 在有共同节点规模的区间比橙色 PLT 有更高覆盖；它不是单提示的误差线，也没有给出同一覆盖下人类省多少小时。

我用方法文原表的 **同一普通缩写提示**及作者发布的四份 JSON 逐一对照。每条边使用 JSON 的有向 source/target 和有符号 weight；节点按 ID 去重。候选 “sg” 四份都只有一个并保存同一概率 $0.9993444085$。较小图的节点 ID 和有向边对完全嵌套于相邻较大的图；共享边权没有变化。下表 $C$ 是**原表**；$\tilde C$ 是本文刻意换一个分母的**对照复算**。

| 节点剪枝阈值 | 发布 JSON 节点数 | 发布 JSON 有向边数 | 方法原表 $C$ | 只归一化当前文件 $\tilde C$ |
|---|---:|---:|---:|---:|
| [0.95](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/iasg-clt-18l-p95.json) | 236 | 3,429 | 0.87 | 0.885 |
| [0.90](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/iasg-clt-18l-p90.json) | 137 | 1,447 | 0.83 | 0.892 |
| [0.80](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/iasg-clt-18l-p80.json)（默认） | 55 | 371 | 0.70 | 0.913 |
| [0.70](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/iasg-clt-18l-p70.json) | 27 | 87 | 0.58 | 0.919 |

从 0.95 到默认 0.80，剩下 $55/236=23.31\%$ 节点与 $371/3429=10.82\%$ 边，原表 $C$ 少 0.17（相对 0.87 少 19.54%）。再紧到 0.70，按 0.95 文件作参照只剩 11.44% 节点、2.54% 边。这个分母是原文发布的最大一份剪后快照，并非完整未剪图，不能拿它去“复现典型 10 倍节点、500 倍边压缩”的正文估计。四份文件保留候选的概率不变，是同一个原始预测量的记录，也不意味着每份子图单独重跑仍能得到 99.9344%。

**为什么 $\tilde C$ 方向会反过来？** 对每个 JSON 内的目标 $t$，按该文件的绝对权重计算 $A$，以 logit 概率为种子沿入边在逆拓扑序传播重要度 $I$；对有入边的目标取 $c_t=\sum_{s\ \mathrm{非误差}}A_{t,s}$，再算 $\tilde C=\sum_t I_t c_t/\sum_t I_t$，目标权重包含种子的 logit。原文计算剪枝成本时把被裁掉的贡献计作误差；我的对照恰恰**不看文件外的入边**，总和重新归一到 1。只看可见残图，部分没解释的贡献从分母消失，这组数据便显得“越剪越完整”。两条趋势相反不是论文分数矛盾，而是一个可复算的分母陷阱。若导读再减掉“枯燥”的节点，画面连贯性会增强，不能反向当作漏失量较少的证据。[原剪枝表](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-graphs-pruning)。

## 5. 独立复核 B：路径更短，压缩了表示，还不能断定原模型少算一步

[原路径长度图](https://transformer-circuits.pub/2025/attribution-graphs/figma/path-length-plot-svg.svg)比较 10M CLT、10M PLT、thresholded neurons，条件是 18L 那批筛选后的 260 个预训练提示和**未剪图**。横轴是边数，纵轴是能追到嵌入的路径贡献质量的累计比例，已经除以总嵌入贡献（即相应的 $R$）；不是原模型 18 层中累积完成的百分比，也不是通过率。图上 3 边以内约占蓝线 0.76、橙线 0.30、灰线 0.27（按图估读）；蓝线到 4 边约 0.95。标题中的 95% Gaussian CI 是作者对该样本汇总的不确定性标示，不给图外任务泛化保证。另一张[字典和稀疏度图](https://transformer-circuits.pub/2025/attribution-graphs/figma/graph-metrics-svg.svg)横轴则是每 token 平均活跃量 $L_0$，面板纵轴为未剪图 $C$ 和 $R$；右图 CLT 与 PLT 的差距更明显。不要把活跃特征数、已剪的图节点数和原始字典的 10M 容量当同一个分母。

普通类比 *Zagreb : Croatia :: Copenhagen : ?* 为同一输入，作者原表平均路径是 CLT 2.3、PLT 3.7。对照两份发布 JSON，不同的字典产生差异巨大的图，却记录了完全相同的首选 “Denmark” 概率 $0.80577284098$。两份都恰有 10 个输出候选，它们的概率之和为 **0.9459622039**，低于 0.95 约 **0.404 个百分点**。这直接检验第 4 节的上限：碰到 10 项封顶，覆盖 95% 不是保证。即使某图为多个竞争候选加权，仍不是整词表的归因。

| 同一 18L 原始预测的表示 | JSON 节点 / 有向边 | 原表平均路径 / 边 | 本文保留边取绝对值 / 边 | 本文保留边只取正值 / 边 |
|---|---:|---:|---:|---:|
| [10M CLT](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/capital-analogy-clt-18l.json) | 74 / 874 | 2.3 | 2.410 | 2.304 |
| [10M PLT（文件名含 slt）](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/capital-analogy-slt-18l.json) | 157 / 4,107 | 3.7 | 3.755 | 3.496 |

**可复算式。** 在发布快照重新算其 $A_{t,s}$，令嵌入处的 $M_{e,0}=1$、其他节点的 $M_{t,0}=0$；对整数边数 $k\ge 1$ 做 $M_{t,k}=\sum_s A_{t,s}M_{s,k-1}$。对候选 $t$ 以其所存原概率 $p_t$ 加权，平均长度为 $\sum_{t,k} p_t k M_{t,k}/\sum_{t,k}p_tM_{t,k}$。分母条件是“图上路径可回到嵌入”，不把误差出发的路径当作零长度输入。改变负边口径，两个表示仍是 CLT 路径较短；但保留边上的同一口径没有同时按原表精度复现 2.3 与 3.7。公开文件经过筛选，原表的逐边计算输入、输出筛选和最终导出之间的对应未给全；这就是复核的精确边界。原文 [路径示例](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-graphs-paths)还链接了 [CLT 高亮](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/capital-analogy-clt-18l-path-highlight.json)和 [PLT 高亮](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/capital-analogy-slt-18l-path-highlight.json)，逐类对照基础 JSON，节点 ID、边 ID 和边权均相同；一个图能在几种界面筛选下讲故事，高亮版不算额外观测。

作者在 PLT 图中解释了一串重复的 Copenhagen 特征与 Copenhagen/Denmark 的相互强化，在 CLT 表示里一部分会折到早层节点或不再显露。这契合图的抽象设计：压缩同类特征让人更容易回溯，也让原模型中的局部强化是否存在难以仅凭短图判断。短路径衡量**给定字典及边口径的解释长度**，并没有模型执行时长、计算 FLOPs、原网络逐层等价性的测量。评价“图好读了”和“对原机制更忠实”需要不同证据。

## 6. 独立复核 C：导读的“两倍以上”究竟除以什么？

导读给了唯一很醒目的倍数：“Haiku 在语言之间共享的特征比例超过小模型的两倍。”其[来源小节](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-multilingual-general)并不数“所有 CLT 特征有多少可跨语”。作者取不同话题的段落及由 Claude 生成的法语、中文译文。对每一条段落、一个语言对和一层，以在**整段文本中任一位置出现激活**的特征 ID 建集合，计算 $J=\lvert F_A\cap F_B\rvert/\lvert F_A\cup F_B\rvert$（IoU / Jaccard）。同语言对换成不同内容的、不相关的段落再算一个基线。比较的是同模型字典内的集合；Haiku 与 18L 各自的字典并不靠相同 ID 对齐。正文也没有把段落 IoU 与三条反义词示意图当作同一个实验。

我用原文[拼版 SVG](https://transformer-circuits.pub/2025/attribution-graphs/figma/multilingual-intersection-svg.svg)找到[原始 4096×1434 PNG](https://transformer-circuits.pub/2025/attribution-graphs/png/img_cd843df7a309e768.png)。按成图对应关系识别语言对，按栅格上共同的索引 0–7 读八个展示深度位置（拼版横轴标为相对层深 0–1，并非相同物理层号），橙色为 Haiku、黑色为 18L；实线是互译段落，虚线是**同语言对的不相关段落**，不是零线。以下截面是**在图上八个点等权平均**，不是参与测量的段落算术均值，不估误差条；分两种倍数，最后一列先各自减去本模型不相关基线再相除。

| 语言对 | Haiku 实线 / 虚线均值 | 18L 实线 / 虚线均值 | 实线均值比 | 扣自家基线后之比 |
|---|---:|---:|---:|---:|
| 英语–法语 | ≈0.1619 / 0.1019 | ≈0.0196 / 0.0108 | ≈8.27× | ≈6.85× |
| 英语–中文 | ≈0.1200 / 0.0521 | ≈0.0123 / 0.0047 | ≈9.71× | ≈8.87× |
| 法语–中文 | ≈0.1099 / 0.0412 | ≈0.0161 / 0.0043 | ≈6.82× | ≈5.83× |

**复核读数。** 可以不下载本文的任何脚本，直接从 PNG 取曲线坐标。把预览缩为宽 1700 像素时，三面板的八个近似横坐标分别为 (92,154,216,277,339,401,462,524)、(662,723,786,847,909,971,1033,1095)、(1233,1295,1356,1418,1480,1541,1603,1665)；在原图坐标乘 $4096/1700$。以原图 $y\approx1266$ 对应 0、$y\approx158$ 对应 0.30，在每个中心左右 17 原图像素用颜色和线型跟踪并取局部中值。以英语–法语橙实线为例，8 个近似读值是 0.0573、0.1764、0.2569、0.2125、0.3166、0.1771、0.0830、0.0152，平均约 0.1619；深度两头实虚线可能几乎重合，这个读图精度不足以辨别微小差异。倍数用未四舍五入均值，此处保留位数只为复算。只取索引 2–5，实线比变为约 8.58、9.93、7.01 倍；减基线比变为约 4.94、7.87、5.51 倍。八点与中间四点、实线与扣基线都支持这两种字典管线在图上有大于两倍的差别，却不能反推出新闻作者原本如何跨语言、跨层或跨段落加权。“超过两倍”不是“实测约等于两倍”，我的倍数也不是为新闻补发一份统计估计。还有一个对原图注有用的校验：若比较两模型各自扣掉基线后的 **IoU 绝对差**，英法、英中、法中依次约 0.0512、0.0603、0.0569，和作者对中西文差异的描述相容；如果按上表的八点**比值**排序，法中反而小于英法。一句话说“跨文字系统的改善尤其大”，必须指明用绝对差、比值，还是别的量。

这里有三个不同程度的推断。**观测：** 两个面板体系在中部出现更大重叠，Haiku 实线普遍高于 18L 实线。**解释：** 互译文本高于不相关段落与语义共享一致，但文本长度、翻译风格、激活密度、字典容量及测量深度也会改变集合与基线。同为 12 个共同特征，若并集从 100 变 30，IoU 就从 0.12 变 0.40；这不等于共同特征增加。**未定：** 两个不同底模与字典的比较未隔离模型规模是唯一原因；未公开完整段落分母、配对方案和逐段激活集合，无法计算抽样误差、按段落长度再加权或分开语义与脚本的因果影响，也不能推出几十种语言、跨语知识迁移成功率或普遍的单一“思维语言”。这比从三个提示的示意图回答“Claude 用什么语言思考”来得窄，但真正能经得住核对。

## 7. 忠实性：一次配平、排序相关、局部因果和系统可靠性

可以按四级依次问，越往后要求的证据越多。

1. **能对齐预测吗？** [全局替换](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#building-replacement)中，作者报最大 18L CLT 约 50% 的下一词元 top-1 与原模型匹配；取的是方法文定义的非轻易预训练预测，单位是同一输入的**一个下一词元是否一致**。即便能对上语料目标，其设计先要求原模型原本猜对，数字也不是任务准确率。局部替换加回准确的余项在基准点配平，属于构造；不能把 50% 与配平当作对同一性能的两个互斥结果。
2. **能给重要性排序吗？** [作者特征→logit 验证](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-lrm-validation-node)在 20 个提示上以干预前后输出分布的 KL 变化为响应，比较了间接影响、直接边和原激活强度与该响应的 log–log Pearson 相关：作者报告间接影响预测更好。另一个[特征→特征验证](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-lrm-validation-edges)在 20 个提示上报告平均 Spearman **0.72**。这里比较的是无符号图影响与“下游变化相对原活动值的绝对值”，并不是 72% 的边方向对、72% 的预测通过或 72% 的模型计算已知。排序接近容许个例错误、强度系统性失真、一个提示内相关的边重复计入；没有逐题数据就不造置信区间。
3. **局部反事实是否接近？** [原文更广的对照](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-lrm-validation-faithfulness)里，局部替换和底模在这项对照都固定了注意力图样，一层下游约 **0.8 余弦相似度、0.4 归一化 MSE**，作者观察跨层传播后偏差累积，幅度比方向更容易失真。这两个数分别看向量方向和均方误差，不能相减、不能当成准确率，同样不度量重新计算注意力时的 faithful 程度。给特征组做局部验证可支持“这个候选信号对这一输出有作用”；若仍有替代路径、合并节点混合多个因素或新特征会被激活，不能推出该路径对整个行为必要、充分或唯一。
4. **可推广到哪种自然任务和分布？** [导读自己限定](https://www.anthropic.com/research/tracing-thoughts-language-model#:~:text=At%20the%20same%20time)只截获简单提示的一部分计算，且人读几十词的图可能仍需数小时；这个是公开经验描述，无平均和方差，不是吞吐基准。作者希望日后扩大覆盖和提高透明度，长对话、每层计算、行为监控覆盖或治理效果仍是未来主张。因为文章针对成功短样本和人工挑选的可读案例，无代表性的失败题分母便无法给灵敏度、误报率或安全保证。

也因此，写“公开解释是否忠实”时，先把新闻里的心理措辞换成结果：“该题图呈现大致范围与末位汇合；另一个公开回答说按标准进位法。”[导读另一普通数学例](https://www.anthropic.com/research/tracing-thoughts-language-model#are-claudes-explanations-always-faithful)称，求 $\sqrt{0.64}$ 时观测到与 $\sqrt{64}$ 对应的特征，与那次公开的中间叙述相符。两个例子提供一致与不一致的可能性，不给发生率；它们都只使用公开文本和作者公开的分析。普通思想实验里，一个系统直接查表答 95，随后按教学流程证明 95；另一个即时进位答 95，复述同样证明。可观察到的输出和讲解相同，源机制却可能不同。没有独立的可检验中间预测，文本无法辨认这两种系统；有一张剪后图，也还要检查替代解释。对地名题，可把“中间州特征真的介导这一个事实映射”与“输入模板同时激活州、城市和首府标签”当竞争解释；两者都能让概念出现在图里。要区分它们，最有信息的是在一批普通地名换写和对应反例上预注册可观察的中间变化和输出变化，并记录在不同字典、候选集、剪枝阈值下它们是否保持。这样的对照设计没有在本次复核执行。

## 8. 阅读卡与材料缺环

| 卡片 | 可以带走的结论 | 原始证据与复查点 |
|---|---|---|
| **机制卡：局部模型不是原模型的透明复印** | 一个提示能加回误差并精确对齐，局部预测仍可能不忠实；QK 选址与变化后的归一化没有被画进同一图。 | [局部替换](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#building-local-replacement)、[忠实性附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-lrm-validation-faithfulness)。 |
| **分母卡：随意归一化可以倒转结论** | 缩写提示 236→55 节点，3,429→371 边；原覆盖 0.87→0.70，重归一化可见图 0.885→0.913。后者不是原分数。 | [原表和四个文件](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-graphs-pruning)，第 4 节列算法、边数和阈值。 |
| **表示卡：短路径是抽象单位的属性** | 同输入同候选分布，模型不变；CLT 与 PLT 的快照平均路径有稳定排序，却无法用整齐的同一快照规则精确复算原表两值。候选封顶可低于 95%。 | [同提示原表和高亮](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-graphs-paths)，第 5 节列条件分母。 |
| **转译卡：强措辞需要原来的量词** | 多语图上的两倍是所选模型、词典、段落任务和深度的描述。读者按明确加权得到另一组相容倍数，不能认作导读的原统计。 | [导读多语](https://www.anthropic.com/research/tracing-thoughts-language-model#how-is-claude-multilingual)、[原方法和 IoU 曲线](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-multilingual-general)。 |

**来源版本。** 均为作者发布页面或其静态资产，2026-12-14 读取，以下 SHA256 用于锁定本稿核对的字节，不代表作者的正式版本号。查阅了导读及配图、研究方法的构图、替换、评测、局限及对应附录；只在必要处回溯应用文章的良性案例与多语数据口径。不把本稿的静态回算写成原模型复现。

| 一手稿或主证物 | SHA256 |
|---|---|
| [Anthropic 导读](https://www.anthropic.com/research/tracing-thoughts-language-model)，221,368 B | 47da57cddcc3a673f68a5e8b43c59dde85696f9058e7e6055c688e6309b373db |
| [Ameisen 等，方法文](https://transformer-circuits.pub/2025/attribution-graphs/methods.html)，276,666 B | a70ce88c09533238154875dbb1320fd2d2aebedfd5fc7e782518385b3d597673 |
| [Lindsey 等，应用文](https://transformer-circuits.pub/2025/attribution-graphs/biology.html)，246,323 B | 0a17caa271974ab39d618b7aa86a650984049bd8c4afd943607dd654314a4c73 |
| 缩写剪枝 p95 / p90 | 82377f0c4edb380185a7eeb23f164887fa04d17326c6b04dcee6db70866c6b28 / c9033af9f26025c6c67cdd3b902381ed3fb144eff47d5579d8d03ca9eede9ec5 |
| 缩写剪枝 p80 / p70 | 03816394cb398dec72fd7c52e19df9a8a36df96851a9c6d52aa56275de2458a0 / cce64b88a3db0c9ef992ab0deebb521555fff1922afdfdcf532e402db85bb8a5 |
| 首府类比 CLT / PLT | f63e248f7c2d13b093db5dfc7542e385d8e85de4aaa4ec0c60276b1e78b8af48 / bc1d0bf95c0f250ca6670b2b30e05f3b5036f75839c95d639b6a9d66af304f18 |
| 多语拼版 SVG / 内嵌原始 PNG | 85dcdad37824cb4ac936ac972d1c87d8a2ccfc908dc549cfdb392ba615bac0c5 / a5b28fbe4341be757d79585c9ad8eda50c9c0bf1563c965862a2fb2c760e1f96 |

**缺环不能略去。** 本次没有完整 260 条的未剪全图和 logits、两项 20 条实验的逐题对照、段落 IoU 原始样本与精确加权、能检验 supernode 分组稳定性的多位标注或长序列机制覆盖。能可靠交付的是方法定义、发布图的选择和聚合怎样改变结论，以及几处静态证据的独立复算。“显微镜”在这组材料里已经能提出比只看回答更具体的机制假设；它的视野、漏失和条件正是这份导读最值得读清的部分。
