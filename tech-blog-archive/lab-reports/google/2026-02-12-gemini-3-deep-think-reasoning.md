# Gemini 3 Deep Think：后发布的 3.1 Pro 分数为什么反而低？

> ID: MK-20261213-LR-543
> Google #173 · The Deep Think team · 2026-02-12 · [Gemini 3 Deep Think: Advancing science, research and engineering](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-deep-think/)
> 产品发布与评测方法精读 · PaperMods 0.5.6 · Understand / Audit / Cards

2 月 12 日，Google 给更新版 Deep Think 报出 **84.6%**。一周后，同一家公司的发布稿说支撑上周进展的核心能力现在放进了 3.1 Pro，报出的却是 **77.1%**。两个数确实出自 ARC-AGI-2 的同一类评测。疑点不在小数点，而在比较对象。

**3.1 Pro 接替的是通用的 3 Pro，Deep Think 是专门的推理模式。** 沿着 Pro 这条线看，31.1% 升到 77.1%；横过来比 2 月的两种系统，Deep Think 高 7.5 个百分点。在 ARC Prize 的这一栏，后者每道任务的列示成本也约为 3.1 Pro 的 **14.52 倍**。两件事同时成立。至于这 7.5 分有多少来自更多推理、有多少来自模型本身或外围程序，公开结果没有把它们分开。

还有一个更值得追问的地方。拿到同一机构公开的另一套题，逐格对答案，能看见两个 Pro 版本第一份答案犯了**完全相同的错误**，最后却是旧版得一分、新版得零分。理解这个反例，才知道一张榜单能回答什么。后文先还原发布与计分，再用公开题复算，最后回到原文最有野心的主张：从答对一道题，到帮研究者做出新发现，中间还要过哪些关？

## 01｜原文为什么先讲审稿，才给分数？ · Reading the release

[发布稿](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-deep-think/)开头把科学研究的难处描述成三个条件：资料不全、约束不清、可接受的解有时不止一个。紧接着写了罗格斯大学数学家 Lisa Carbone 的经历：作者称，模型找出了一篇经过同行评议的论文里遗漏的逻辑问题。再往下，文章列举杜克大学的材料研究试用和 Google 内部的设计案例，随后才转入竞赛和学术评测，结尾又回到设计演示与产品入口。把它看成一篇论证，它需要说服读者相信两件事：

1. 面对有明确验收条件的难题，系统能更常给出合格答案。
2. 面对尚未把问题说清的工作，系统能发现值得人投入时间的新线索，而且复核线索的成本不会抵销收益。

第一件事有图、有题集、有计分规则。第二件事的分母却不是“试用了几个人”，而是所有被检查的论证、提出的疑点、随后证伪的误报，以及人最后花掉的时间。比如，报出一处真正的错误，同时还报了两百处无效疑点，和只报这一处，在成功案例里读起来完全一样。[罗格斯数学系的记录](https://math.rutgers.edu/component/content/article/2282-professor-lisa-carbone-featured-on-use-of-ai-gemini-3-deep-think-in-mathematical-research?Itemid=682&catid=189)能确认采访及其主题，未给出可供逐步核验的涉事证明、所有质疑和独立裁定。材料和设计例子同样能说明试用发生在哪个环节，不能据此计算项目成功率、节省的工时或交付可靠性。

这个区分也适用于产品。2 月 12 日，AI Ultra 用户可在 Gemini 应用里使用更新后的模式；API 面向特定研究者、工程师及企业开放早期试用申请。报道的是当时的入口，不能改写成“所有开发者拿到了一模一样的评测系统”。

## 02｜两次发布、两类对象、四个容易混淆的名字 · Identity

| 时点与来源 | 发布或测试的对象 | ARC-AGI-2 | HLE 无工具 | 当时能确认的条件 |
|---|---|---:|---:|---|
| [2025-11-18 首发](https://blog.google/products-and-platforms/products/gemini/gemini-3/) | Gemini 3 Pro 预览 | 31.1% | 37.5% | [旧图](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/final_dt_blog_evals_2.gif)中 ARC 为实色，图例标为工具关闭 |
| 同日介绍，[12-04 上线](https://blog.google/products-and-platforms/products/gemini/gemini-3-deep-think/) | 早期 Gemini 3 Deep Think | 45.1% | 41.0% | ARC 明说开了代码执行；12 月沿用这一对数值 |
| [2026-02-12 本篇](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-deep-think/) | Gemini 3 Deep Think，2 月更新 | 84.6% | 48.4% | [评测说明](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_deep_think_model_evaluation.pdf)写明 ARC 为 v2 半私有集，经 ARC Prize 核验 |
| [2026-02-19 对照](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-pro/) | Gemini 3.1 Pro 预览，Thinking High | 77.1% | 44.4% | [新表](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_3-1-pro__benchmarks.gif)与[方法页](https://storage.googleapis.com/deepmind-media/gemini/gemini_3-1_pro_model_evaluation.pdf)把判断基准放在 3 Pro 上 |

11 月的旧图很有用：Deep Think 的 45.1 柱用斜线填充，旁边 3 Pro 的 31.1 是实色。忽略图例，就会把同时切换了工具与模式的 14.0 分写成模式的纯增益。到 2 月，ARC 对应位置写的是核验来源，没有沿用那对开关图例。不能因两列没有工具标记就认定都关了工具，也不能把旧版开关直接抄给新版。

12 月的入口更直观：先在型号里选 3 Pro，再在输入框选 Deep Think。2 月 19 日的稿子把 3.1 Pro 称为更强的通用起点，同时把它与前一周产品的核心能力联系起来。这足以说明技术有继承关系，不足以确认两个服务指向逐位相同的权重快照、只差一个推理次数参数。尤其不能把表头的 **Thinking High** 当作 **Deep Think** 的缩写：2 月 12 日的表恰恰把 3 Pro High 和 Deep Think 分列。

## 03｜一个回答里，究竟做了几层工作？ · Model, mode and harness

[3 Pro 模型卡，第 2–3 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf#page=2)把 Deep Think 列为可选的推理时设置；[3.1 Pro 模型卡，第 2 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-1-Pro-Model-Card.pdf#page=2)说明它建立在 3 Pro 上。这里有一个版本陷阱：[模型卡目录](https://deepmind.google/models/model-cards/)显示 3 Pro 的日期为 2025 年 11 月 18 日，实际可下载的卡片内页注明最后更新于 2026 年 5 月。它适合解释产品关系，但不是 2 月实验的原始配置记录。本次在该目录找到了 2.5 Deep Think 单列卡，未找到与这篇 2 月更新一一对应的独立 3 Deep Think 模型卡；具体实验优先用[这两页专用说明](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_deep_think_model_evaluation.pdf)。

用一道图形归纳题来拆开这些概念。几个例子里，一种颜色的边框盖住了别的线条。新输入里多了一条双色相间的线。你既可能猜“裁出边框以内的原图”，也可能猜“重建被盖住的线，再去掉边框”。只要示例里没有能区分两种规则的地方，想得更久也不保证知道哪条才对。

- **网络内部。** 模型卡所说的稀疏混合专家（MoE）是对一个 token 的计算动态选择部分参数。“专家”不是几个各自交卷的数学家，专家数量不能换成候选答案数量。
- **推理模式。** [12 月说明](https://blog.google/products-and-platforms/products/gemini/gemini-3-deep-think/)与[更早的数学报告](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)描述了并行探索和综合不同思路。放在这道题上，可以设想同时考虑裁剪和遮挡复原，再看哪种更符合示例。这是帮助理解的例子，未观测到本题服务端怎样分支，更不知道分支数。
- **外围程序（harness）。** 应用还可以把候选交给检查器，核对尺寸或用已有例子反查规则，必要时改写。这些都改变了系统。校验器只看得到示例时，两条同样拟合示例的规则仍可能无法区分。后文的数学代理有公开流程图；不能倒推出它就是这次 ARC 配置。
- **评分程序。** 若允许交两张图，判题者拿着标准图，只要其一吻合就给分。由判题者命中任一答案，与系统在不知道真值时自行挑出正确答案，是两种能力。

所以，“一次调用”“只收一次最终回答”“只取第一份提交”“只跑一遍题集”是四种不同约束。模型卡写出的上下文上限 1M 和文本输出 64K 也不等于一次任务所有分支、工具和重试的总预算。

## 04｜把两张图放回各自的评测说明 · Figure and table audit

本篇的[四组柱图](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_3_deep-think_evals_charts_1.gif)和[完整表格](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_3_deep-think_evals_table_1.gif)不是两次实验。柱图选了四组：第一组的两款 Gemini 相差 53.5 个百分点，第三组只差 0.5；最后一组没有百分号，且只有三根柱。下面把完整表的两列 Gemini 与一周后[3.1 Pro 表](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_3-1-pro__benchmarks.gif)对齐。最后一列只有在后一张表确有对应行时才填；默认单位为 %。

| 测量对象 | 2 月 Deep Think | 3 Pro High | 3.1 Pro High | 读这一行首先要看什么 |
|---|---:|---:|---:|---|
| ARC-AGI-2 | 84.6 | 31.1 | 77.1 | 外部核验，半私有集，任务得分 |
| HLE 全集，无工具 | 48.4 | 37.5 | 44.4 | 含图文题；自测与外部榜单并存 |
| HLE 全集，搜索和代码 | 53.4 | 45.8 | 51.4 | 搜索有屏蔽名单；与上一行不是同一配置 |
| MMMU-Pro，无工具 | 81.5 | 81.0 | 80.5 | 标准十选项版和视觉版的均值 |
| IMO 2025 | 81.5 | 14.3 | 未列 | 六道题，四轮平均，专家参照标准解评阅 |
| Codeforces，无工具 | 3455 | 2512 | 未列 | Elo 评分，不能当正确率 |
| 物理竞赛理论部分 | 87.7 | 76.3 | 未列 | 三道理论题，八轮平均 |
| CMT-Benchmark | 50.5 | 39.5 | 未列 | 所有模型按 `pass@8` 汇总 |
| 化学竞赛理论部分 | 82.8 | 69.6 | 未列 | 九道理论题，八轮平均 |

[Deep Think 方法说明](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_deep_think_model_evaluation.pdf)的默认规则是 Gemini 未另行说明时用 `pass@1`、默认采样，小题集可跨轮取平均。[3.1 Pro 方法说明](https://storage.googleapis.com/deepmind-media/gemini/gemini_3-1_pro_model_evaluation.pdf)特别限定，标为 single attempt 的设置不允许多数投票或并行测试时计算。不能把后一份文件里特定标签的规则套给 Deep Think，更不能让默认规则覆盖专门注明来源的外部榜单。

表里还混有提供商自报和 Google 通过对方接口补测的结果。比如，ARC 上另两家是 Opus 4.6 Max 68.8 和 GPT-5.2 xhigh 52.9；这些档名描述各自的产品选项，没有跨厂商的统一算力刻度。竞赛类缺项也有实际原因：方法页写明 Claude 在数学与化学两项竞赛返回空答，GPT 在 Codeforces 遇到持续超时。表里的短横线既不是零分，也不足以宣布任何一方在所有参赛者中胜出。

## 05｜把 84.6 和 77.1 找回 ARC Prize 原表 · Score versus cost

[ARC-AGI-2 的题集页](https://arcprize.org/arc-agi/2)把 1,000 道公开训练任务与三套各 120 道的评测集分开。公开集可以查看网格，半私有集用于前沿服务的核验，私有集用于比赛最终评定。三套都经过难度校准，要求每道至少有两人能在规定尝试内解出；这不表示每个人都能得满分，也不表示三套题逐题相同。向第三方 API 发送题目会带来有限暴露的可能，这正是组织者使用“半私有”一词的原因。[政策页](https://arcprize.org/policy)还区分了一次完整跑榜与多轮跑榜取平均。一次完整跑榜里面，单题仍可能有不止一份答案。

回到[官方榜单](https://arcprize.org/leaderboard)，需选 ARC-AGI-2，而非默认显示的其他代。下表按页面内的模型 ID 对齐，分数分别取 `v1_Semi_Private`、`v2_Semi_Private`，价格只取后者的 `costPerTask`，单位为美元/任务。价格是本次读取的榜单字段，多保留几位便于核算，并非 2 月实际结算单。

| 模型记录 | v1 | v2 | v2 列示成本 |
|---|---:|---:|---:|
| `gemini-3-pro-preview` | 75.00% | 31.11% | 0.810916 |
| `gemini-3-deep-think-preview` | 87.50% | 45.14% | 77.163096，暂估 |
| `gemini_3_deep_think_022026` | 96.00% | 84.58% | 13.621300 |
| `gemini-3-1-pro-preview` | 98.00% | 77.08% | 0.938185 |

这四行里有两个容易抓错的字段。旧的 Deep Think Preview 与带 `022026` 的条目在所读榜单数据中显示同一个 2 月发布日期；应结合 ID、45.14 与 84.58 两个数、Google 旧图和下文 11 月的公开提交记录辨认，不能靠日期合并。旧条目还有暂估价格脚注，不能据此宣布服务实际降本多少。另一个易错点是把 3.1 Pro 的 **0.5223** 美元抄到 v2，那是 v1 的价格。

**读者复算。** 在 v2 上，3.1 Pro 比 3 Pro 高 45.97 个百分点，得分比为 77.08/31.11 ≈ 2.48，列示成本约上升 15.7%。这就是“超过两倍”的参照系。换成 2 月 Deep Think 对 3.1 Pro，得分多 7.50 个百分点，价格比约 13.6213/0.938185 ≈ 14.52。若只看 v1，方向反过来，3.1 Pro 高 2 个百分点。用一个普遍的“谁推理更强”概括两套题，会丢掉这个反例。

再把两种 2 月系统的价格各乘 120，相差约 1,522 美元；分数差乘 120，净差约为 9 个满分任务的分值。两个量都只是按整套题折算，不是买到九个指定新解的报价。价格包含服务定价与所用资源，不能代替 FLOPs、内部分支数或用户等待时间。即使模型在一组题上收益很大，也没有证据表明能预先找到那组题，只给它们加预算。

## 06｜多出九分，为什么不能说多解了九道？ · Scoring

ARC 给出若干输入与输出作为示例，再给一至数个新输入，要求预测每幅输出图的高度、宽度和每个格子的颜色。**逐格判定是严格的，跨图汇总却可以给部分分。** 这两句话并不矛盾。

[固定版题库说明第 25 行](https://github.com/arcprize/ARC-AGI-2/blob/f3283f727488ad98fe575ea6a5ac981e4a188e49/readme.md#L25)把解出完整任务定义为所有测试输入都答对，并写每个输入允许两次尝试；同一文件[第 46 行](https://github.com/arcprize/ARC-AGI-2/blob/f3283f727488ad98fe575ea6a5ac981e4a188e49/readme.md#L46)又写了三次。[发布说明](https://arcprize.org/blog/announcing-arc-agi-2-and-arc-prize-2025)讲的是两次。碰到这种冲突，与其默默选择一个口径，不如看实际提交了什么，以及程序按什么给分。

[公开评分器第 39–129 行](https://github.com/arcprize/arc-agi-benchmarking/blob/82d20e6859f5e1bf7ebca20870d74d6929d9714f/src/arc_agi_benchmarking/scoring/scoring.py#L39-L129)按测试输入的索引找到标准图。每个输入的候选只要有一份和标准图完全一致，这个输入就得 1；随后除以该任务原定的测试输入数。记任务 $i$ 有 $m_i$ 个测试输入，第 $j$ 个输入收到的候选集为 $A_{ij}$，标准图为 $y_{ij}$，那么在索引无重复时：

$$
s_i=\frac{1}{m_i}\sum_{j=1}^{m_i}\mathbf{1}\{y_{ij}\in A_{ij}\},\qquad
S=\frac{100}{N}\sum_{i=1}^{N}s_i .
$$

[第 154–235 行](https://github.com/arcprize/arc-agi-benchmarking/blob/82d20e6859f5e1bf7ebca20870d74d6929d9714f/src/arc_agi_benchmarking/scoring/scoring.py#L154-L235)遍历已有任务文件，排除汇总文件；写入 `results.json` 的 `score` 是各任务的**分数之和**，再除以 `total_tasks` 乘 100 才是百分数。于是会出现三个区别：一幅图错一个格还是错几十个格，都不给这幅图的分；有两幅测试图的任务只对一幅，得 0.5，但没有整题解出；整份任务文件不在汇总里，与某道在册任务缺一个测试输入，对分母的影响也不一样。

再回到半私有榜。即使假定两个系统面对完全相同的 120 道、按上式打分，记 Deep Think 相对 3.1 Pro 在得分更高的题上共多得 $G$，在更低的题上共少得 $L$。榜单只告诉我们 $G-L\approx9$。一种可能是多九分、没丢分；另一种是多十五分、同时丢了六分。两者对“遇到什么题该切换模型”的含义完全不同。按公布精度，Deep Think 自身总缺分约 $120(1-0.8458)=18.5$，所以连 $L$ 从零到约 18.5 分的余地，单看边际总分都排除不了。这是数学上的范围，不是对私有题错题数的猜测。

## 07｜换一套能看见答案的题，逐格复算 · Public-set reconstruction

这里必须换题集。[ARC Prize 的公开评测存档](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/tree/026789c1c12a4c34580a32e84dcaf5630d7e8f31/)在所核版本含两款 Pro 和早期 Deep Think Preview，没有找到 `gemini_3_deep_think_022026` 对应的公开逐题目录。**以下核的是公开集，不是把 84.6 或 77.1 重新跑了一次。** 它能检验计分的含义，能观察通用 Pro 的跨代变化，不能告诉我们 2 月新版 Deep Think 究竟在哪九分上获益。

### 先看覆盖，再算均值

分别读取三份 `results.json` 的 `task_results`，按任务 ID 与[公开题目目录](https://github.com/arcprize/ARC-AGI-2/tree/f3283f727488ad98fe575ea6a5ac981e4a188e49/data/evaluation/)对齐。三份合并去重刚好覆盖 120 个 ID，各自都不完整。以每个任务的分数重新求和，和文件顶层总分相符。

| 可核原始汇总 | 在册/缺档 | 满分、部分分、零分任务数 | 总分 | 在册任务等权 | 若按完整 120 道计，缺档全错至全对 |
|---|---:|---|---:|---:|---:|
| [3 Pro](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-pro-preview/results.json) | 116 / 4 | 28、10、78 | 32⅚ | 28.30% | 27.36%–30.69% |
| [早期 Deep Think](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-deep-think-preview/results.json) | 117 / 3 | 48、15、54 | 55⅓ | 47.29% | 46.11%–48.61% |
| [3.1 Pro](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-1-pro-preview/results.json) | 109 / 11 | 92、8、9 | 96 | 88.07% | 80.00%–89.17% |

以 3.1 Pro 为例，92 道满分加上 8 道半分，才得到 96。它既不是 96%，也不是解完 96 道。对 11 个缺失任务，每个暂按 0 至 1 界定，就得到 $96/120$ 到 $107/120$。这是缺档敏感性范围，不是置信区间。即使把所有缺项都朝有利于旧 Pro 的方向补齐，公开题上新旧 Pro 的排序也不会反转。至于为什么少了这些文件，公开汇总没有给出可靠解释。

### 早期 Deep Think：320 次不等于 320 份有效答案

[早期样例](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-deep-think-preview/a6f40cea.json)的请求时间在 2025 年 11 月 17 日。把这个目录的 117 道全部与标准图重对，可以重建 55⅓ 分，还能看到三种缺失是怎样分开的。

- **缺任务。** 有 3 个题号不在这份汇总中，故在册均值除以 117 而非 120。
- **任务在，缺测试输入。** 这 117 道按题库应有 163 个测试输入，提交只覆盖了 160 个。[5dbc8537](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-deep-think-preview/5dbc8537.json)只有索引 1 的一组提交，其中有答对的；[原题](https://github.com/arcprize/ARC-AGI-2/blob/f3283f727488ad98fe575ea6a5ac981e4a188e49/data/evaluation/5dbc8537.json)有两个测试输入，故仍只得 0.5。另两个有此缺口的题号是 `4c7dc4dd` 和 `e12f9a14`。
- **输入在，缺某一次提交。** 160 组各有两个槽，合计 320 个，其中 15 个值为 `null`，只有 305 份非空记录。比如 [135a2760](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-deep-think-preview/135a2760.json) 第一槽为空。程序[先按槽数累加，后跳过空值](https://github.com/arcprize/arc-agi-benchmarking/blob/82d20e6859f5e1bf7ebca20870d74d6929d9714f/src/arc_agi_benchmarking/scoring/scoring.py#L91-L117)，另外统计的“空列表”并不是空槽。于是汇总同时写 320 次尝试、0 次空列表，并不意味着有 320 张可判的图。

以上记录足以核分，不足以判定缺口源于服务失败、数据导出还是别的环节。这份旧档的成本栏全零也不能作“免费推理”的证据。尤其不能拿这里的 47.29% 与 3.1 Pro 的 88.07% 去反驳 2 月榜单；它们换了测试集、Deep Think 版本和覆盖范围。

### 固定两款 Pro 都有记录的 107 道

其中 69 道只有一个测试输入，36 道有两个，2 道有三个，合计 $69+36\times2+2\times3=147$ 个输入。逐一核对两份提交的 `pair_index` 与 `answer`，每个输入各有两份答案，每个系统共 294 份。直接比较预测矩阵与标准矩阵，再回查 `correct` 和任务得分，**588 份判定与 214 个任务分都能对上**。另核了只出现在其中一侧的记录：旧 Pro 独有的 9 道全是零分，新 Pro 独有的 2 道都得满分。取交集会改变比较幅度，不能只报交集而隐去缺档。

| 147 个测试输入，按文件标签区分两份答案 | 两份都对 | 仅第 1 份对 | 仅第 2 份对 | 两份都错 |
|---|---:|---:|---:|---:|
| 3 Pro | 23 | 13 | 8 | 103 |
| 3.1 Pro | 96 | 18 | 14 | 19 |

这张表马上能导出**四种都算得通、但问题不同的百分数**：

| 同一批原始答案，改变汇总方式 | 3 Pro | 3.1 Pro |
|---|---:|---:|
| 只计 `attempt_1`，仍先按任务求均值 | 24.61% | 79.60% |
| 每个测试输入两份中任一命中，147 个输入直接等权 | 44/147 = 29.93% | 128/147 = 87.07% |
| 每个输入任一命中，任务内取均值，再让 107 道任务等权 | (32⅚)/107 = 30.69% | 94/107 = 87.85% |
| 必须所有测试输入都命中才算解出整题 | 28/107 = 26.17% | 90/107 = 84.11% |

只截取第一份到允许任一份命中，任务等权分分别增加约 **6.07、8.26** 个百分点。这里的第一份是文件标签，并不保证生成顺序或独立抽样；这项重算也没让系统在只剩一次机会时重新分配预算。能得到的判断是，按第一份计，新旧 Pro 已相差约 54.98 分；允许第二份后差约 57.17 分。两份取中对两个版本都有帮助，但解释不了这里的大部分跨代差距。

还有一个能用现成记录回答的问题：假如 3.1 Pro 每个输入只能交一份，而且不会挑，随机等概率选两份之一，期望能命中多少？两份全对的 96 个输入一定中，只有一份对的 32 个平均中一半，故期望是 $(96+32/2)/147\approx76.19\%$。拿着标准图的裁判却能认出 $128/147\approx87.07\%$。中间约 10.88 个百分点，量的是这批候选在**随机选择与知道真值的选择**之间的差距，并非某个真实验证器已经实现的收益。这里两边都按输入等权，不能拿其中之一与 87.85% 的任务均值直接做差。

## 08｜找出那道退步题，看错误到底错在哪 · Paired cases

在 107 道的任务分上，3.1 Pro **69 道更高、37 道相同、1 道更低**。其中 55 道从零到满分；其余进步来自 7 道半分到满分、6 道零到半分、1 道三分之一到满分。于是净增分可以独立验算：$55+7/2+6/2+2/3-1=61\frac16$。它比“净增 61 道”多保留了一件重要事实：对某些题，新系统并不能替代旧系统。

**唯一退步的任务：[a6f40cea](https://github.com/arcprize/ARC-AGI-2/blob/f3283f727488ad98fe575ea6a5ac981e4a188e49/data/evaluation/a6f40cea.json)。** 对照三个示例，一种与标准解相符的读法是：找到挡在前面的框，把原本延伸到它背后的轮廓补出来，只输出框内部。测试图是 24×24，目标图是 8×10。麻烦在右下角：一条 4、9 交替的折线被遮挡，补线时不光要找到拐角，还要接对交替的起点。以下截的是标准图与两版共同第一答的最后三行，数字代表颜色：

```text
标准图       两版第一答
7770777494   7770777949
7770777977   7770777477
7770777477   7770777977
```

两份第一答的尺寸和前五行都对，后面错了 3+1+1 个格。也就是说，80 格中已有 75 格相同，按像素算有 93.75%，按本题仍是零分。[旧 Pro 的第二份](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-pro-preview/a6f40cea.json)把五格全部改对；[3.1 Pro 的第二份](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-1-pro-preview/a6f40cea.json)只有 7 行，连形状都不匹配。第一份并没有代际差异，最终整题却是 1 比 0。图形说明的是错误位置和结果，不能反推模型内部一定表示了“交替相位”，更不能认定第二份看到了第一份的反馈。

**换一道题，退步的定义也会换。** [135a2760](https://github.com/arcprize/ARC-AGI-2/blob/f3283f727488ad98fe575ea6a5ac981e4a188e49/data/evaluation/135a2760.json) 的目标图为 29×29。[旧版](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-pro-preview/135a2760.json)第一份全对、第二份错两格；[新版](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-1-pro-preview/135a2760.json)恰好先错两格、后全对。若只看第一份，这是 107 道中新版唯一更差的题；允许任一份命中，它就变成平局。两种口径居然都有“唯一退步题”，但指向完全不同的 ID。

**再看半分：[e12f9a14](https://github.com/arcprize/ARC-AGI-2/blob/f3283f727488ad98fe575ea6a5ac981e4a188e49/data/evaluation/e12f9a14.json)。** 两个测试输入对应两张 30×30 的标准图。[3.1 Pro 的四份答案](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-1-pro-preview/e12f9a14.json)依次错了 0、69、108、131 个格。四份中只有一份完全正确，计分却不是 1/4：第一幅图命中，第二幅图没有，任务得 $(1+0)/2=0.5$。[旧 Pro](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-pro-preview/e12f9a14.json)两幅都没命中。这就是为什么既要读原始输出，也要知道判题者把哪几次尝试放在了一起。

## 09｜提交份数相同，预算就相同吗？ · What the logs do and do not show

同样的 107 道、同样的 294 份提交，能排除“只因为多交了答案”这一种解释。回到[3 Pro](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-pro-preview/a6f40cea.json)与[3.1 Pro](https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval/blob/026789c1c12a4c34580a32e84dcaf5630d7e8f31/gemini-3-1-pro-preview/a6f40cea.json)在退步题上的第一次请求记录，`max_output_tokens` 分别为 65,536 和 128,000；在上一节的半分题上抽查也如此。后者甚至大于通用模型卡所列的 64K 文本输出。这里看到的是评测客户端记录的**请求字段**，不是服务器实际接受的上限、返回的文本长度，也不是并行思考的总 token 数。不能由这两个样例宣布产品上下文或实际推理预算翻倍。两篇 Google 发布表的列标题都标 High，但所查 ARC 记录的推理强度（effort）显示为短横线，上述请求样例也没有直接给出推理档名。两套公开样例与半私有测试的精确配置是否逐项相同，仍无法确认。

为了不靠两道个案下结论，再按这 107 道的汇总字段配对。以下为**读者按公开任务数据重算**，与第 05 节半私有榜的成本分开列。

| 每道公开任务的指标 | 3 Pro | 3.1 Pro | 对 107 个 ID 逐一比较 |
|---|---:|---:|---|
| 平均列示成本，美元 | 0.8214 | 0.9838 | 新版 83 道更高、24 道更低 |
| 平均 `total_tokens` | 85,338 | 98,512 | 新版 82 道更多、25 道更少 |
| 平均 `output_tokens` | 5,757 | 3,406 | 新版 104 道更少、3 道更多 |
| `duration` 的均值，秒 | 619.4 | 590.0 | 新版 64 道更低、43 道更高 |
| `duration` 的中位数，秒 | 519.0 | 528.9 | 比较两个分布的中位数，非逐题差的中位数 |

最后两行提醒我们，按平均值和按中位数甚至会说出相反的“速度”故事。更重要的是，[评分器第 91–110 行](https://github.com/arcprize/arc-agi-benchmarking/blob/82d20e6859f5e1bf7ebca20870d74d6929d9714f/src/arc_agi_benchmarking/scoring/scoring.py#L91-L110)把每次尝试的结束时间减去开始时间，再把各段相加。若两段重叠，累计时长会大于墙钟时间。两个版本又在不同日期评测；这些数据不够回答应用用户等多久。

同样，新版在大部分题上报出的输出 token 更少，总 token 反而更多。3.1 的汇总把提示、推理和输出分列，3 Pro 的这份汇总没有相同的分列；不能把后者的总量减去输出就全算作推理。能站得住的结论是**提交机会匹配，账面资源没有匹配**。本表比较的还只是两款通用 Pro，不能把它们的 token 比套给 2 月 Deep Think。

## 10｜无工具的 48.4 是更干净的证据吗？ · HLE and aggregation

从 2025 年 11 月到 2026 年 2 月，Deep Think 在 HLE 上从 41.0 升到 48.4，增加 7.4 个百分点，名义上都关闭外部工具。比旧版 ARC 的阴影柱更容易解释：至少不会把是否开放搜索直接当成模型进步。但加了工具以后，差距会变。

| 系统 | 工具关 | 搜索和代码开 | 后者减前者，百分点 |
|---|---:|---:|---:|
| 3 Pro | 37.5 | 45.8 | +8.3 |
| 3.1 Pro | 44.4 | 51.4 | +7.0 |
| 2 月 Deep Think | 48.4 | 53.4 | +5.0 |

两种设置下，Deep Think 领先 3.1 Pro 的幅度分别是 4.0 和 2.0 个百分点。只拿 53.4 和 44.4 比会变成 9.0，平白混入工具差异。完整表里 Opus 4.6 在开工具条件为 53.1，离 53.4 只有 0.3 个百分点。没有逐题交集、运行方差和统一复评，不能由列的粗体得出稳定优势。Gemini 的开工具测试使用搜索屏蔽名单，意在减少直接搜到测试答案的机会；这不是封闭环境，也不能保证完全消除已有材料的影响。

**同一个 37.5，来源却变了。** [11 月 3 Pro 方法页](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_model_evaluation.pdf)称 3 Pro HLE 自测；[2 月 Deep Think](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_deep_think_model_evaluation.pdf)与[3.1 Pro](https://storage.googleapis.com/deepmind-media/gemini/gemini_3-1_pro_model_evaluation.pdf)的文件把 3 Pro 基准归给 Scale，新发布的对象各自自测。文件没有给出两种工具状态下每个旧数的原始逐题回执。重复出现的 37.5 不能算两次独立复现，表内开关差值也未必是只改变工具的随机对照。

[Scale 的原版 HLE 榜及方法](https://labs.scale.com/leaderboard/humanitys_last_exam)把 2,500 道公开题、较早的 Preview 和后来的 Rolling 修订版分开。原版包括图文题，答案形式封闭；该榜在可设时默认温度为零，并用 `o3-mini-2025-01-31` 提取和比对终答。所读榜单中，3 Pro 预览是 37.52±1.90，约成一位小数就是 37.5；3.1 Pro 预览 High 却是 46.44±1.96，不是 Google 的 44.4。后两者差 2.04 个百分点，单靠保留小数位解释不了。也不能拿一个榜的误差条去检验另一次自测。要先拿到实际模型快照、题集版本、提示、工具状态、裁判及逐题输出，才能诊断差异。本文保留发布时的 44.4，不用后来查到的数替换。

**同一张表里还有几种不同的“平均”。** MMMU-Pro 对标准十选项版和视觉版的分数取均值。若两者题数不同，这与合并所有作答再算准确率不同；均值 +0.5 也可以由一边 +3、一边 −2 产生。3.1 Pro 在这行甚至低于 3 Pro 0.5 分。与它恰巧同为 81.5 的 IMO 分数，分母是另一回事。

物理与化学理论竞赛两行取八轮平均，以 Gemini 对照标准解判分，并由独立领域专家验证金牌水平的判断；这不是另有一套公开的逐题人工重跑，也不涉及实验环节。CMT 行对各模型均按 `pass@8`、由 Gemini 判分。假设一道题八份答案只有一份合格，平均命中率是 12.5%，问“八次中有没有答中过”却是 1。后一个数没有告诉我们系统能否自己认出那份正确答案。不能把 50.5% 当作任意一次回答的可靠性。

最后，3455 是 Codeforces 的 Elo。公告的测试范围是 2025 年 4–10 月、题目评级严格高于 1500 的 222 道题，无工具，单次尝试。与 3 Pro 的 2512 相差 943 个**评级点**，不是多答对 943 题。3.1 Pro 表里 2887 对 2439 的那行写的是 LiveCodeBench Pro，题源与评分体系换了，不存在由 3455 减去 2887 得出的同榜退步。

## 11｜“金牌水平”和 81.5% 可以同时成立吗？ · Three mathematics evaluations

这里至少有三场不同的考试。把它们拆开，比从一串“金牌”里猜强弱更有信息量。

**第一场，2025 年 7 月的正式题。** [IMO 官方当年成绩页](https://www.imo-official.org/editions/2025/)给出的金牌线是 35 分。[Google 当时的说明](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)写明，一个专用高级版本由 IMO 协调员按正式标准评分，六题中五题满分，得 35/42。这个版本另有数学训练、精选解答材料和提示条件。35 分对应一次有明确裁定的表现；这不会自动成为每个后继产品的保底分。

**第二场，2 月发布表重测同一届六题。** [方法页](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_deep_think_model_evaluation.pdf)写的是团队自行组织、独立专家参照标准解判题、四轮平均。81.5% 若按当年 42 分制折算，均分约 34.23，低于 35；发布文仍称达到金牌水平。怎样解释才不超过证据？

做一个有明确前提的反推。如果每轮都是整数分、每轮等权、最后将总得分率四舍五入到一位小数，那么在 168 个可得分中，唯一兼容的整数是 137，因 $137/168\approx81.548\%$。四轮可以是 35、34、34、34，也可以是 35、35、35、32。两者表里都是 81.5%，达线次数却分别是一次和三次。在这些假设下，至少一次达到 35，且不能四次都达线。**这是相容的示例，不是找回了四张真实成绩单。** 方法页没公开各轮分数或如何把本次平均映射到金牌称谓。不能将 81.5% 写成平均已过线，更不能把上年正式评分移植到本轮。

**第三场，IMO-ProofBench Advanced。** 这是 30 题证明集，并非上述六题。按[正式论文表 6](https://aclanthology.org/2025.emnlp-main.1794.pdf#page=7)和[发布的题源列](https://github.com/google-deepmind/superhuman/blob/40c1a885f5c9a8fee7fd857fce1d661ceb8210d9/imobench/proofbench_v2.csv)逐项清点，前 18 题为新编，随后 6 题改自 IMO 2024，末 6 题来自 USAMO 2025。每题 0–7 分，满分 210。成绩是所获分数占比，不是写出完整无误证明的题数。

这里有一次值得留档的复核。[项目榜](https://imobench.github.io/)及[固定网页源码](https://github.com/imobench/imobench.github.io/blob/a85789064a90939855abcf0735673ed98786263c/index.html#L270-L342)同时列出了总分和分组分数。将三个组按 18∶6∶6 加权，得下表。查询日期是榜单给出的日期，不能当作同日同预算的头对头测试。

| 系统与查询日期 | 新编 | 改编 IMO | USAMO | 用显示值加权 | 网页总分 |
|---|---:|---:|---:|---:|---:|
| 3 Pro，01-14 | 31.0 | 23.8 | 40.5 | 31.46 | 30.0 |
| 3 Deep Think，02-04 | 75.4 | 73.8 | 83.3 | 76.66 | 76.7 |
| Aletheia，02-09 | 92.1 | 100.0 | 83.3 | 91.92 | 91.9 |
| 3.1 Pro，05-25 | 60.3 | 23.8 | 40.5 | 49.04 | 49.0 |

四行均为 2026 年、单位 %。3 Pro 一行的 $0.6\times31.0+0.2\times23.8+0.2\times40.5=31.46$，与所列 30.0 差 1.46 个百分点。若是同一批题、同一套评分，只在最后各自保留一位小数，加权项与总分的舍入误差合起来最多约 0.10 个百分点。尚未找到可逐题对上的该轮人工评分，不能确定是分项、总项还是版本口径有异。保留原值和疑点，不擅自替作者改表。这个问题也不能反过来否定另一套题上的 84.6%。

## 12｜增加推理计算，与改变解题组织方式 · Test-time scaling

本篇提到的[研究代理说明](https://deepmind.google/blog/accelerating-mathematical-and-scientific-discovery-with-gemini-deep-think/)链接到 [Feng 等的数学研究稿，图 1–2、§2.1–2.2](https://arxiv.org/pdf/2602.10177v3#page=3)。本文所读为 3 月修订的 v3，属于事后补充材料。这组材料比产品表更接近“为什么”：作者对不同高级版 Deep Think 改变推理计算量，禁用工具，每题在每档只跑一次，由人类专家评分。它提供相关的机制证据，但对象不是拿两个 2 月商用接口直接做受控消融。

**先读图 2 左边。** 横轴是以 2 的幂标出的相对推理计算量，纵轴是 30 道证明题的得分率。按图估读，2025 年 7 月版在 $2^{10}$ 附近约 68%，2026 年 1 月高级版在 $2^3$ 附近已约 67%。相近高度的两点横向相隔七档，对应约 128 倍，与作者所说的等分所需计算量下降约两个数量级相符。它不是精确等分插值，更不表示一次产品请求快了 100 倍。新曲线在 $2^8$ 附近约 90%，下一档反而约 85%，再往后约 89%、88%。各档只采一次，不能认定某个峰就是固定最佳预算。

**再读右边。** 在内部博士难度练习 FutureMath Basic 上，1 月高级版从 $2^4$ 附近约 30% 降到下一档约 19%，到 $2^{11}$ 约 38%。总体趋势向上，高位仍远低于竞赛题。两图纵轴刻度不同，不能直接比曲线斜率；[作者另设的 FutureMath 目录](https://github.com/google-deepmind/superhuman/blob/40c1a885f5c9a8fee7fd857fce1d661ceb8210d9/FutureMath/README.md)自述收集成功结果，也不能代替这条曲线所需的完整分母。研究稿脚注 5 还提醒，部分赛事题可能已见过，连公开半年的 IMO 2025 也不主张严格未见。

**最后读红星。** Aletheia 在 Deep Think 之上把起草、验证、修订分给不同角色。把待核查的最终论证与起草时的中间思路分开，意在减少验证者被生成过程牵着走的风险；小缺口退给修订者，关键步骤不成立则重新起草，达到上限仍可不交解。作者提出的解释包括先前思路可能强化错误结论，尚非单独证实的机制。验证者使用自然语言判断，没有形式化证明内核的保证。重试次数动态变化，作者也明确说无法精确控制总计算量。

在同一底座的对照中，Aletheia 在 30 道证明题上无工具总得分约 93%，提交了 29 道，已交部分约 96%。若未交按零分，$0.96\times29/30=92.8\%$，与总分相容。FutureMath 上，它答了不到 60%，已答部分超过 82%，图上总体约 46%。这些不是“能解决八成博士难题”的证据。高条件分可能既来自修好错误，也来自把最难的题留空；要分开，需比较相同覆盖率下的得分和人工复核负担。

上节网页是 91.9%，这张图及正文是 93%，研究稿脚注 6 换 2 月底座又报 95%。它们分属不同记录，不能只挑最高值，也不能当作三次独立重复。研究稿展示了把预算用在不同地方的可能收益；它没告诉我们本篇 ARC 系统究竟有多少分来自验证器。

## 13｜当题意本身不确定，谁来判定“答对”？ · Research validity

现在回头看原文首段。ARC 的第二张图即使换了思路，只要和答案像素一致，裁判总能认出来。但审稿时没有标准图。一个论证可以每一步都合法，却偷偷把问题换成了一个容易得多的问题。作者团队公开的另一组数学记录恰好量到了这种落差。

[同系列研究稿 §3.3、表 2](https://arxiv.org/pdf/2602.10177v3#page=8)与[独立成文的案例报告 §1.1–1.2](https://arxiv.org/pdf/2601.22401v3#page=3)描述的是**同一次**试验：2025 年 12 月 2–9 日，Aletheia 使用 11 月版 Gemini 3 底座处理当时标为开放的 700 个 Erdős 问题。它既不是 2 月更新系统的直接成绩，也不是由另一团队独立复现的结果。细读原始报告，能把“解决四个问题”还原成下面几种判断：

| 在哪一步计数 | 结果 | 不能跳过的条件 |
|---|---|---|
| 系统留下可能正确的回答 | 212/700 | 其余 488 没进入这批候选，不等于全被人判错 |
| 人能够明确裁定 | 200/212 | 另 12 个有歧义；不能把 200 当作最初输出总数 |
| 技术上成立 | 63/200 = 31.5% | 另 137 个有根本问题；正例仍容许少量人工补正 |
| 真正回答原问题 | 13/200 = 6.5% | 63 个技术成立的结果中，50 个没有切中原意 |
| 进一步区分新颖性 | 2 个完整解决、2 个部分解决、4 个重新发现、5 个定位已有答案 | 作者说的“四个”对应前两类，不是四篇独立新论文 |

若分母换成最初 700 道，最终确认切题的比例约为 1.86%。这是这套生成、筛选、人工判读和查重流程的产出率，不是无条件的模型准确率。案例报告还提到，第一轮人工筛选曾留下 27 个重点候选。那是决定把专家时间花在哪里的数字，不是上表中 63 个技术成立回答的分母。把它们串成“212→27→63”就读错了流程。

有两个细节最能解释为什么研究比考试难。其一，[报告第 5 页](https://arxiv.org/pdf/2601.22401v3#page=5)说，团队没有把原站的定义约定全部告诉系统；一种术语按另一个也说得通的定义来解释，问题就可能变得平凡。部分问题的表述还要追溯到早期文献。团队曾把多达 9 项归入自主新解，追查文献与外部意见后降至 4 项。缩减的原因是查新与释义，不是又发现了五份推导错误。

其二，[第 4 页脚注 3](https://arxiv.org/pdf/2601.22401v3#page=4)记录了第 1051 题的争议：五位数学家里四位接受最初答卷，一位认为关键推导不够严格。讨论后仍未一致，写作时该题改用另一轮消融中得到的解，作者声明两份记录都保留。这种处理有助于给读者一份更稳的证明，但不能再把论文中展示的证明当作首次输出原封不动的样本。

这正是原文的审稿故事值得继续验证的地方。一个好的研究助手，可能最有价值的功能是指出“这个词有两种解释，按第二种解释命题不成立”，即使它最后没有交出完整证明。评价它时，除了正确率，还要统计经人确认的有效质疑、误报带来的工时，以及哪些结论只是重新找到了旧文献。

## 14｜回到标题：哪些已知，哪些实验还缺？ · Evidence cards

**可以直接引用的判断。** 2 月的两个发布数可与 ARC Prize 半私有 v2 的原始记录对应。后发布的 3.1 Pro 在这一列低于专门模式，却比上一代通用 Pro 高出 45.97 个百分点。它在 v1 上反而高于专门模式。两篇稿子的参照系不同，数字没有互相否定。

**有证据支持、但不能定量拆分的解释。** 数学研究中，增加推理计算能改善一部分问题；改变验证和重试方式也可能在相近计算范围内提高得分。公开图形题中，同样的外部提交数仍伴随不同资源消耗。由此看，把 Deep Think 的高分理解为整套系统的表现是合理的。把 7.5 分全算给并行搜索、某个验证器或模型升级中的任何一个，依据都不够。

**最能改变结论的对照。** 如果目标是研究机制，先冻结同一底座、同一组未见过的良性图形题、工具和总计算预算，比较单路求解、并行后由系统选一份、并行后再加验证修订。三者都只能交一份，另报“裁判若知道真值，候选中可命中多少”。后者提升、前者不动，瓶颈就在选择；二者一起提升，才说明多找的解也能被系统利用。再固定求解方式切换底座，才能估计代际差异。若只能买到黑箱服务，就改问相同费用或相同等待上限下谁能交付更多合格答案，别把价格相同写成算力相同。

如果目标是节省数学审稿时间，则应让评审者在不知道来源时判定疑点是否成立，保留无错误稿、含已知缺陷稿和真正待解决的稿件，记录发现、排除、修补和查重的总人时。若每百小时确认的新问题没有增加，再高的试题分也不能替代那项缺失的证据。

**复核范围与版本。** 本文核读了主发布稿全文、两张发布图和评测说明，交叉检查 11 月首发、12 月上线、2 月 19 日对照、两份模型卡及相关测评方法。ARC 对齐了官方榜单、固定版题库、计分源码和三组公开提交：合计 **342 条模型×任务记录，927 份非空提交记录**（324+305+298），按标准图重算，不把同题不同系统当作 342 道独立问题。题库、计分器与提交档版本分别为 `f3283f72`、`82d20e68`、`026789c1`，上文链接固定到完整提交号。[Deep Think 评测 PDF](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_deep_think_model_evaluation.pdf) 的 SHA-256 为 `39ffc2b2aab4afb864716b1b6701b188208885415aa3631cc33d8de7d3cb12d0`。

研究侧按关联性核对数学研究稿和案例稿的上述图表、方法、脚注与官方题源，未独立验证全部数学证明。未运行模型，未获得半私有题的逐题作答、2 月 Deep Think 的完整服务配置、四场 IMO 重测的逐轮打分或真实审稿项目工时。跨领域实例仅讨论评测范围和可支持的结论。
