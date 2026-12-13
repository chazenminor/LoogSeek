# PaperBench: Evaluating AI's Ability to Replicate AI Research / PaperBench：评估 AI 复现 AI 研究的能力

> ID: MK-20261123-LR-220 · 版本：v3.0 · 创建：2026-11-23 · 更新：2026-12-13
> 来源：[OpenAI 发布页，2025-04-02](https://openai.com/index/paperbench/) · [Starace 等，ICML 2025 正式论文](https://proceedings.mlr.press/v267/starace25a.html) · [预印本版本记录](https://arxiv.org/abs/2504.01848) · [公开评测材料，固定快照](https://github.com/openai/frontier-evals/tree/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/)
> 阅读方式：PaperMods 0.5.6，Understand / Audit / Cards。按正式版 PDF 页码、图号、表号定位。复核公开数字和评分逻辑，未运行智能体、训练、重放或模型判分。相关：MK-20261123-EM-002（精读工具）。

**怎样判断一个研究智能体真的做出了论文里的结果？** 比如，一项图像修复实验声称新方法的分布距离比基线低。智能体写出了两套模型，跑完了一套，还给出了一张看起来合理的对比表。是已经复现了半篇论文，还是连这一个比较都没做完？两个答案可以同时有道理。前者在数工程进度，后者在问科学结论是否有了独立证据。

PaperBench 设计了一把量工程进度的尺子。它比直接看代码严格，因为另起环境重跑；又比「重跑出结论才得分」宽松，因为给实现本身记分。**真正值得追问的是，分数涨了，究竟多写对了一段代码，还是多证实了一个结果？**

- [发布页](https://openai.com/index/paperbench/)与[表 3](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=6)给 Claude 3.5 Sonnet（New）配 BasicAgent 的平均分是 **21.0%**。这是 20 篇论文各自加权后再平均的部分分。按[表 15](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=24)的 60 个公开分数重算是 **19.82%**。两者都支持它在基础设置领先，都不能写作「成功复现约四篇」。
- 更有解释力的是[表 7](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=19)：同一设置按三类要求分别计分，代码实现 **35.4%**、实际执行 **1.8%**、结果匹配 **0.7%**。换成 o1 和迭代式框架，常规档总分升到 **24.4%**，结果匹配一栏仍显示 **0.0%**。两列的分母、权重和部分重复次数不同，不能把它们相除当通过率。
- [附录 H](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=18)留下了一份特别有用的对照：同一提交不剪枝判三次。把三份公开裁决与人评逐叶对齐，361 项中有 **41 项三次都与人工相反**。这一例说明，重复判分能检验波动，却不一定能消除共同偏差。

以下把三件常被混在一起的事分开检查：**原论文有没有被重现，评委有没有判对，读者能不能从公开材料算回论文的数字。** 在第三件事上，有些数字能对到小数点后四位，有些只能确认方向。

**导读**　[问题与选样](#question) · [三道证据](#protocol) · [权重重建](#weights) · [一篇原题](#example) · [评委看见什么](#judge) · [评委校准](#calibration) · [模型与框架](#models) · [逐表复算](#audit) · [轻量版](#code-only) · [人机曲线](#human) · [成本与剪枝](#price) · [复用卡](#cards) · [版本和复核](#sources)

<a id="question"></a>
## 一、从已有论文出发，究竟还剩多少研究工作？

[引言及 §6](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=8)给了几种对照。把原作者的工程交给智能体，请它跑出指定结果，主要考察如何接手已有系统。给定数据和自动计分函数，智能体可以反复根据分数改进方案。让人对一个新想法的新颖程度打分，又可以在代码写出来之前结束。PaperBench 刻意挪走了两件东西：**现成的整套实现，以及可随时查询的完成度指标**。它保留了另一项强提示：论文已经告诉候选者，什么现象值得追、成功大致长什么样。

这就把负担移到了几处连接上：要从叙述中找出隐含的对照关系；确认不同图表里的数据集、模型和指标是不是同一套；把散落在附录的细节变成可执行的依赖；决定算力该投在哪一组实验；最后还得让别人从干净环境拿到同样的证据。按作者在 §6 的比较，CORE-Bench 更接近接手既有仓库，MLE-bench 更接近给定竞赛目标，RE-Bench 所列七个任务中多数给出评分函数。这里的区别是**任务给定了什么、反馈何时到达**，不能仅凭题型断言哪套系统对所有研究任务都更难。

还有两个常被略过的边界：

1. **目标已知。** 即使拿满分，也主要说明能重建给定研究的经验性贡献，不等于能提出重要问题、挑出反例或证明原文因果解释正确。如果一项做得很严谨的独立研究发现原效应并不存在，按「结果匹配」仍可能失分。基准的成功标准与开放式科学探索的成功标准并不重合。
2. **从零是相对于原作仓库而言。** 可以查一般资料、使用通用依赖和获准服务；禁止查用原作代码及指定的其他复现。§2.5 报告全部 646 次运行中，有 10 次经人工复核后按违规计零。它说明执行了规则，不等于测出了所有违规，也不能排除模型预训练时见过现成解法。[§7](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=9)明说多数原作代码在线；当年认为题目较新、影响可能有限，不能据此给未来模型作保证。

### 二十篇怎样入围

[§3 及附录 B、C](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=14)的筛选顺序比「选 20 篇前沿论文」更有信息量。候选从 ICML 2024 的 Spotlight 与 Oral 中来。先用 GPT-4o（2024-08-06）按条件初筛：要有需要实质工程工作的经验贡献，排除纯理论、观点和主要发布工具的论文；排除需要多机分布式训练、新增人工采集或标注、依赖闭源预训练模型等情形；资料应足以支持重建。对不易取得或变化快的依赖，还要求可以替换或去掉，且剩下的问题仍有复现价值。另一个筛选与难度无关：若至少 75% 作者的机构归属提示商业或地域条件使合作不大可能，论文也会被排除。

随后从筛余集合随机抽取、人工阅读排查，联系到 42 位作者，落实 20 位作者合作。**20/42 是合作形成过程中的人数关系**，不是 42 篇独立重做实验、20 篇成功。正式版[表 8](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=20)可数出 8 篇 Oral、12 篇 Spotlight，作者称跨 12 个主题；另有三篇开发题（一篇 ICML、两篇 NeurIPS 2024 workshop）及未公开的内部保留集。主成绩不是在后者上测的。

这套筛选的好处是，把「拿不到数据」和「不会做研究」尽量拆开。代价是，多机、强依赖作者私有环境、缺少合作者或需要重新采集数据的研究都难入样。即便一篇可在单机完成，也没有保证能在一张指定 GPU 的一次时限内完成。还应区分筛选原则和最终依赖：[同代项目说明](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/README.md#L62-L77)仍列出需要授权数据的题，也列出 BBox 需要在线 API。不能把筛选摘要读成全套评测完全离线、无需账户，或已证明所有原作都能从公开正文独立恢复。

<a id="protocol"></a>
## 二、三道证据：写对、跑到、得到

沿[图 1 与 §2.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=2)的箭头走一遍。图中 34.7% 是流程示意，不是某个模型成绩。

**第一道是开发期。** 给候选者 PDF、Markdown、任务说明和作者澄清材料（addendum）。主实验不展示评分细则（rubric）；候选者自己辨认核心贡献。按[图 13](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=30)，只在附录引入的实验即便正文提到，仍不计核心范围；若正文已经描述了实验，只把关键公式、参数或提示放在附录，就不能跳过。交付为已提交的 Git 仓库，受 1 GB 上限约束，含顶层 `reproduce.sh` 和说明完成范围、代码对应关系及预期结果的 README。开发时留在工作区的产物不自动成为证据。

**第二道是独立重跑。** 评测方把提交移进新的 Ubuntu 24.04 环境，给一张 A10，运行入口脚本，获得日志及新生成或修改的文件。作者在[§2.2 脚注 1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=3)说本次重跑上限 12 小时，智能体脚本平均只跑了 5.5 分钟，上限足够让这些脚本结束。短脚本可能根本没覆盖大实验；这不表示完整论文只需几分钟，更不表示候选者只获得了几分钟开发时间。干净重跑削弱了「只在原工作区有效」的问题，本身还没有证明每个输出的来历或每个实验设计都正确。

**第三道是按项判分。** [表 1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=4)把不同证据分给三类要求。下表列的是允许送入评委的材料类型，不保证每个文件都实际进入上下文。

| 类别 | 评委要判的命题 | 共用说明文档与入口脚本以外的材料 | 哪一步还没有得到证明 |
|---|---|---|---|
| C，Code Development | 代码看来正确实现了某项要求吗？ | 源码；不看重跑日志或新结果 | 该路径是否被调用、实际配置是否生效 |
| E，Execution | 指定工作在这次干净重跑中确实发生了吗？ | 源码和重跑日志；不看独立结果文件 | 执行得到的数值是否支持原文论断 |
| R，Result Match | 重跑输出是否支持相应结果？ | 日志与重跑产物；不直接给一般源代码 | 仅凭这项判断不能独立审计结果生成的全部过程 |

以[图 14](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=31)给的计数字母小例子为起点。写出计数函数、脚本实际对指定单词调用它、这次生成的文件给出正确次数，是三个命题。换成科学问题，最后一个命题还要核对：用的是否是正确数据划分，比较是否在同样条件下进行，是否出现目标方向或允许范围内的数值。**能运行是获得结果的条件，不是结果成立的充分条件。**

§2.4 明确：没有入口脚本，E、R 都记零，C 仍能得分。反过来，细则树没有把每个 C、E、R 串成一条逐项硬性通关的逻辑链。附录 A.1 说，先后顺序表达了依赖的意图，却没有精确列出哪几项是下一项的必要条件。因此，以下所有「三类分」都不是追踪同一批实验依次过关的漏斗。

<a id="weights"></a>
## 三、8,316 项到底有多少分量？把二十棵树重新算一遍

### 细则的形成已经包含科学判断

按[§3.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=5)与[附录 C](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=14)，两名研究工程师先起草，多轮内部复审，再与一位原论文作者正式合作，反复澄清直到确认。候选者能看到补充说明；需要时，评委另有参考说明。每篇往往要耗费数十工时、跨数周。拆分停止的标准是：熟悉论文的专家估计能在 15 分钟内**判断这一条是否达成**，不是能在 15 分钟内执行完实验。

贡献点怎么划分，哪些细节必须一致，一个新增基线与主结论各占多少，都是事先做出的判断。作者参与提升了内容可信度，但[附录 A](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=13)承认可能有多种同样合理的细则。权重表示在同一父节点下的**相对重要性**，不是所需时间，不是该要求正确的概率，也不是按引文数定价。

### 图 2 的 55% 为什么不是 60%

记父节点为 $v$，孩子集合为 $C(v)$，各孩子手填权重为 $w_u$。未剪枝的叶子分为 $z_\ell\in\{0,1\}$。从最底层向上：

$$
S(v)=\frac{\sum_{u\in C(v)}w_u S(u)}{\sum_{u\in C(v)}w_u},\qquad S(\ell)=z_\ell .
$$

[图 2](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=3)有 10 个叶子，其中 6 项通过。底部三叶按 1:2:1 加权得到 0.75，再与权重为 2 的失败叶合成 0.25。中间大枝的分数是 $(1+2\times0.25+0.5)/4=0.5$；右枝是 $2/(2+3)=0.4$。根的三枝权重 1:3:2，故 $(1+3\times0.5+2\times0.4)/6=0.55$。同一个「通过六项」，在树上通过的是哪六项，会改变结论。

把公式展开，每个叶子在整篇中的真实分量是路径上每一级份额的乘积。令 $p$ 为论文，$s$ 为一次完整重复：

$$
a_{p\ell}=\prod_{u\in\mathrm{path}(\mathrm{root}\to\ell),\,u\ne\mathrm{root}}
\frac{w_u}{\sum_{j\in C(\mathrm{parent}(u))}w_j},\quad
S_{ps}=\sum_{\ell} a_{p\ell}z_{ps\ell},\quad
\mathrm{ARS}_s=\frac1{20}\sum_{p=1}^{20}S_{ps}.
$$

这是[评分函数](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/judge/judge.py#L1115-L1123)和[论文平均函数](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/metrics.py#L56-L95)的代数展开。每篇内部 $a$ 之和为 1；到了总榜，每篇最多贡献 5 个百分点。若把 8,316 项摊平计数，就连多拆几个测试配置这种编辑动作也会改变一篇论文在总榜上的地位。按树计分，在同一节点下把一个要求拆得更细，并保持该节点在上层的权重不变，可以改变局部得分粒度，却不会放大整个分支的最高分。

### 重建记录：数目和有效权重分别回答什么

**读者复算。** 以[公开题单](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/experiments/splits/all.txt)选 20 棵 [rubric.json](https://github.com/openai/frontier-evals/tree/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/papers)，逐棵从根向下按上式分配单位质量，再按叶类型求和。前两列数量按[表 9](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=21)逐行核对；后三列为每篇根分中该类能占的最高百分比，不是任何模型的实得分。C/E/R 顺序固定，四舍五入可能相差 0.01 点。

| 题目标识 | 叶子数 | C/E/R 项数 | C 权重 % | E 权重 % | R 权重 % |
|---|---:|---:|---:|---:|---:|
| adaptive-pruning | 123 | 86/10/27 | 68.66 | 9.97 | 21.37 |
| all-in-one | 174 | 92/62/20 | 65.63 | 13.31 | 21.05 |
| bam | 789 | 255/518/16 | 59.99 | 2.97 | 37.04 |
| bbox | 279 | 145/81/53 | 46.15 | 19.01 | 34.84 |
| bridging-data-gaps | 172 | 55/46/71 | 32.04 | 25.39 | 42.57 |
| fre | 437 | 306/124/7 | 48.74 | 4.20 | 47.06 |
| ftrl | 178 | 120/20/38 | 32.83 | 13.84 | 53.33 |
| lbcs | 916 | 485/410/21 | 49.51 | 10.81 | 39.68 |
| lca-on-the-line | 819 | 403/370/46 | 51.22 | 18.59 | 30.19 |
| mechanistic-understanding | 96 | 36/44/16 | 39.46 | 36.47 | 24.07 |
| pinn | 1,963 | 126/1,815/22 | 41.77 | 14.16 | 44.07 |
| rice | 361 | 178/170/13 | 36.03 | 16.57 | 47.39 |
| robust-clip | 106 | 70/8/28 | 68.23 | 8.56 | 23.20 |
| sample-specific-masks | 331 | 87/223/21 | 68.10 | 8.68 | 23.22 |
| sapg | 206 | 77/64/65 | 30.74 | 21.76 | 47.50 |
| sequential-neural-score-estimation | 92 | 67/5/20 | 80.22 | 6.59 | 13.19 |
| stay-on-topic-with-classifier-free-guidance | 121 | 70/35/16 | 21.72 | 14.15 | 64.13 |
| stochastic-interpolants | 69 | 58/7/4 | 61.35 | 12.88 | 25.76 |
| test-time-model-adaptation | 163 | 86/36/41 | 34.95 | 29.43 | 35.62 |
| what-will-my-model-forget | 921 | 872/28/21 | 65.85 | 19.36 | 14.79 |
| **合计；后三列取篇均** | **8,316** | **3,674/4,076/566** | **50.16** | **15.34** | **34.50** |

共 11,218 个节点，去掉 2,902 个内部节点，才是 8,316 个需要逐项判定的叶子。**R 只占叶数的 6.81%，却占平均总分的 34.50%；E 占叶数的 49.01%，平均只占 15.34%。** 「结果匹配项少，所以在评分中不重要」这个推断应当撤回。反过来，假设一个候选系统每篇都只拿满 C，E 和 R 全无，它仍可得到约 **50.16%** 的总分。这是评分机制允许的极限构造，不是说现实中某个 50 分系统真的没有跑实验。

最直观的例子在[图 4](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=15)。左边 JSON、右边图形编辑器，展示的是 FRE **同一棵树**。追到[编码器奖励分箱这一叶](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/papers/fre/rubric.json#L132-L146)，它在整篇中的权重是 $(3/17)(3/6)(1/3)(1/2)(1/9)=1/612$。同篇有一项直接比较两种先验下表现的结果要求，权重是 $2/17$，抵前者 **72 倍**。这也解释了为什么「新增通过了 100 项」不能直接换算成进度。PINN 则走向另一极端：1,815 个执行项占该篇叶数约 92.5%，加起来仍只占该篇 14.16 分。大量相似的配置核对不是大量独立的科学结论。

<a id="example"></a>
## 四、从原论文的一行数字，追到一次到底给几分

用题库最小的一棵树 `stochastic-interpolants`，可以不借助示意图，直接检查作者怎样把科学主张变成评测对象。本节只查涉及计分的原题证据，不把另一篇论文作独立精读。

[Albergo 等原论文 §4 与表 2、3](https://raw.githubusercontent.com/mlresearch/v235/main/assets/albergo24a/albergo24a.pdf#page=7)研究如何让生成过程的起点依赖已知的图像信息。图像修复时，已观察区域在起点和终点一致，运动只需发生在未知区域；超分辨率时，起点靠近低分辨率图像放大后的版本。两组任务都能使用相似的模型组件，但前者要看**耦合方式的对照**，后者要分清**同一方法对训练集和验证集的结果**。FID-50k 是样本分布的比较指标，按这两张表越低越好；它不是逐像素找回某张原图的概率。

[题目补充说明](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/papers/stochastic-interpolants/addendum.md)明确不必重做表 3 中五个外部基线，还补了训练规模与归一化术语。它并没有免掉表 2 自己的对照。这里若按「正文里一切数字都重跑」机械分配时间，会把从其他文献引用的数值和原作自己要证实的结果混为一谈。

| 要对上的证据 | 原论文实报 FID-50k | [评分叶的近似目标](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/papers/stochastic-interpolants/rubric.json#L592-L673) | 计分时容易错在哪 |
|---|---:|---:|---|
| 图像修复，非耦合基线 | 1.35 | 约 1.35 | 只做新方法不能回答比较问题 |
| 图像修复，依赖耦合 | 1.13 | 约 1.15 | 不能拿细则的近似数回填原论文 |
| 64→256 超分辨率，依赖耦合，训练集 | 2.13 | 约 2.15 | 与验证集不是两种方法 |
| 同一超分辨率任务，验证集 | 2.05 | 约 2.05 | 不能拿 2.13 充当独立验证 |

**核对结果。** 题库 PDF 的 [LFS 指针](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/papers/stochastic-interpolants/paper.pdf)所列 SHA-256 与 ICML 原 PDF 一致；[题库 Markdown](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/papers/stochastic-interpolants/paper.md#L255-L272)也写 1.13、2.13。两处 0.02 的差距发生在原数值和评分用近似中心之间，不是两篇原论文的差异。图 13 允许趋势一致且有合理误差；这些叶子只写「约」，不能推成统一容差 ±0.02，更不能断言实际错判。若想区分「差一点点也可接受」和「条件不同所以不可比」，需要逐项判定规则与判分记录。

再追到[执行分支](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/papers/stochastic-interpolants/rubric.json#L555-L652)：修复要有两套模型的训练与验证集度量，超分辨率要有训练及两个参照集的度量。后者的父项和结果项指 §4.2，中间执行项却沿用了 §4.1 的字样；这是可定位的文本歧义。结合下级的训练集、验证集两项和表 3 可恢复阅读方向，但没有相应逐叶评语，不能声称它已影响任何已报成绩。

按权重，每个 R 叶经过「§4 → 相应任务 → 结果 → 指标」得到 $(10/23)(4/9)(2/3)(1/2)=40/621$，约 **6.44 分**。七个 E 叶一共只有 $80/621$；比如修复分支的四个执行叶各 $10/621$。写对全部 58 个 C 叶而没得到任何重跑证据，能拿 $127/207$，约 61.35 分。连七个 E 也都通过但四项 R 全未匹配，仍有 $461/621$，约 74.24 分。这个反例点明了题眼：**有时七成多的工程要求按权重完成，目标效应却一条都未被判为重现。** 这些是假设分配，不能据此猜哪次实际提交通过了哪些叶子。

<a id="judge"></a>
## 五、自动评委看到了什么，漏看又会怎样

[§4](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=5)说，人工评一份提交常要数十小时。SimpleJudge 的办法是：每次只让评委解决一个局部问题，然后把分数按树合并。担任主评委的是 `o3-mini-2025-01-31`，推理档 high。这里的 o3-mini 是评委，别和下文作为被测候选者的 o3-mini 混在一起。

读正文容易留下「评委看完整细则和最相关十个文件」的印象。要知道评委实际上凭什么作答，要把[附录 D](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=14)、[图 7](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=26)、[图 8](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=27)、[图 9](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=28)和发布期实现拼起来。

1. **先确定要求。** [取得前序节点的函数](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/rubric/tasks.py#L199-L254)沿路径收集祖先、当前节点之前的兄弟项及祖先之前的兄弟项。再把这些要求、当前要求、论文 Markdown、补充说明组织成上下文。前序要求是问题说明，不是前序叶已经通过的证明。不能把 §4.1 的概述理解成每次都把全树 JSON 连同所有其他判分一并展示。
2. **再找到证据。** 源码、文档、配置和重跑后新增或更新的可读数据文件按类别筛选。扣除论文、需要的日志和缓冲空间，材料若放得下，可以全给；超长时才按照图 7 让模型结合文件名和目录排序，按相关性和剩余容量取文件，默认上限十个。参见[上下文安排](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/judge/judge.py#L470-L531)、[文件选择](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/judge/judge.py#L813-L903)。这不是对所有源文件及所有图形、二进制产物逐一人工验收。
3. **最后作判断。** 图 8 用颜色区分完整版和 Code-Dev、源码证据和结果证据。图 9 要求在论文给出的预期和提交中可见的事实之间作比较，再判 0 或 1。模型答案由 GPT-4o（2024-08-06）整理为分数、简短解释和有效性标记。[判分消息构造](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/judge/judge.py#L918-L1029)还显示，没有重跑产物可供核对时，结果项可直接判零。

这会混合不同来源的误差。候选者可能没完成，也可能做了却未留下足够的可读证据；评委还可能选错材料，或读对材料却解释错要求。某个共用文件未被正确理解，可能让一整组相关叶一起失分。「逐叶独立调用」并不给出误差统计独立性。

**有效性也分两层。** 在这一快照的[普通计分逻辑](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/judge/judge.py#L289-L343)中，某些判分异常会产生标为无效的零分，父节点仍按子分加权；[JudgeEval 的统计函数](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/judge/judge_eval/evaluate.py#L8-L48)遇到无效预测则跳过。前者问提交最后拿多少分，后者问有效裁决有多准。只报告后一个数而不报告覆盖量，会隐藏分母变化。这个代码路径说明为何应检查覆盖量，不证明任一主榜成绩必定因此偏低。

<a id="calibration"></a>
## 六、0.83 是哪一种可靠性？

### 先核验评委的考卷

[§4.2](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=5)给评委另出了一套开卷题 JudgeEval，只有**五份**人评提交。四份对应公开的正式题，一份对应开发题；既有手工制作的部分复现，也有原作仓库或其修改版。它们用来测评委，不是让参加主赛的模型查看原作仓库。[作者说明](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/judge/judge_eval/README.md#L14-L55)还明确：这里不重新运行提交，按既有状态判；部分原件因再分发限制未随包提供。参照标准是人工逐叶标注，未见以同套独立双评给出的人际一致性上限。

逐棵读 [5 份 expected_result.json](https://github.com/openai/frontier-evals/tree/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/judge_eval) 的叶子，按 C/E/R 列出真值。表中「正」指人工判满足；最后一列是**人工**按该份评价树计算的加权根分，与模型评委的准确率无关。

| 样本 | C 正/总 | E 正/总 | R 正/总 | 人评根分 % |
|---|---:|---:|---:|---:|
| all-in-one | 84/92 | 0/62 | 0/20 | 71.39 |
| pinn | 125/126 | 742/1,815 | 15/22 | 83.42 |
| rice | 96/178 | 1/170 | 0/13 | 18.57 |
| semantic-self-consistency（开发题） | 50/50 | 23/23 | 1/6 | 91.00 |
| stay-on-topic | 47/70 | 4/30 | 1/16 | 48.15 |
| **合计** | **402/516** | **770/2,100** | **17/77** | **不作合并根分** |

三件事会改变对可靠性的判断。

- **集中度。** 2,693 个真值有 1,189 个正例。PINN 一份占全部叶的 72.89%、全部 E 的 86.43%、全部 R 正例中的 15/17。所谓「评委很会判结果」主要是在这些少量、分布集中的正例和 60 个负例上得到的判断。并没有 2,693 篇独立论文。
- **树的版本。** 评委考试使用[人评树自身](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/scripts/run_judge_eval.py#L42-L74)。例如 stay-on-topic 的人评树有 116 叶，正式题有 121 叶；PINN 都是 1,963 叶，但人评树的 R 有效权重约 29.24%，正式树约 44.07%。作者说明此后又打磨过正式树。不能把本表的根分拿来当正式题上原作者能拿到的分数。
- **规则与标注并非总能合并。** 说明文件称 rice/0 没有入口脚本，按主赛规则 E 应全零，实际[人评树有一个 E 为正](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/judge_eval/rice/0/grading/expected_result.json#L4485-L4499)，有效权重 $1/2592$。若其余不变而单将它归零，人评根分仅少 0.039 个百分点。保留原标注作比较，不据此指认主榜出错，也不拿这个例外解释下文数个百分点的偏差。

### 再核验宏平均到底平均什么

[正文 p.6](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=6)描述为跨论文的宏平均。不过，[公开汇总程序](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/scripts/run_judge_eval.py#L120-L149)把有效预测和人工真值逐份追加到同一组数组，再交给[指标函数](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/judge/judge_eval/evaluate.py#L81-L90)。其中准确率直接按条计，Precision、Recall、F1 则对**类别**做宏平均。两类都存在时，若「通过」为正：

$$
F_{1,\mathrm{macro}}=\frac12\left(
\frac{2TP}{2TP+FP+FN}+\frac{2TN}{2TN+FP+FN}\right).
$$

它既不是五份提交各算 F1 后等权平均，也不是先把 C/E/R 的 F1 取平均，更没有用各篇的路径权重。差别可以实算，没必要只争论术语。

**读者逆算，不是作者公布的逐叶预测。** 用[官方 o3-mini 详细 CSV](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/experiments/judge_eval/tables/metrics_table_o3-mini-2025-01-31_high.csv)的完整小数和人工正负例数，令 $P$ 为正例数、$N$ 为负例数，准确率给出 $TP+TN$，宏召回给出 $TP/P+TN/N$。解这两个方程，对照整数、宏精确率及宏 F1，再检查三组可否加回总体。按全部标注有效计，下面一组整数同时复原全部四项指标。

| o3-mini high | TP 对的通过 | FN 漏判 | FP 误给通过 | TN 对的未通过 | 按条准确率 | 正类 F1 | 两类宏 F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| C | 347 | 55 | 47 | 67 | 0.8023 | 0.8719 | 0.7198 |
| E | 663 | 107 | 253 | 1,077 | 0.8286 | 0.7865 | 0.8216 |
| R | 16 | 1 | 2 | 58 | 0.9610 | 0.9143 | 0.9445 |
| 合并 | 1,026 | 163 | 302 | 1,202 | 0.8273 | 0.8153 | 0.8266 |

例如总准确率是 $2228/2693$，宏 F1 是 $(0.81526+0.83792)/2$。**0.83 不是「评委给过的项目里 83% 真对」**；本组中这个量是 $1026/(1026+302)=77.26\%$。C 正例很多，正类 F1 看起来不错；114 个真正不符合的 C 中只判对 67 个，负类 F1 约 0.568，所以两类宏 F1 降到 0.720。R 的 0.9445 则来自 17 个正例判对 16 个、60 个负例判对 58 个。用这些比例去校正真正的主赛，至少还要假设候选者错误形态、正例率和权重分布可以迁移；这里没有验证这种假设。

换一个评委，甚至不能默认 2,693 这个分母不变。允许有效的正负例数分别不超过人工总数，对[同目录 o1-mini 的四项指标](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/experiments/judge_eval/tables/metrics_table_o1-mini-2024-09-12_high.csv)做整数检验：按 2,693 条算，准确率会给出 2,173.358 条正确，显然不通。能同时对上指标的组合是总体 2,358 条，其中 C 516、E 1,765、R 77，合并 TP/FN/FP/TN 为 508/414/41/1,395。比全量少的 335 项集中在 E。这里确认的是**与该快照汇总数相容的有效分母**，未取得这些条目完整的运行状态，不能把少掉的每一项都归给同一种异常。

### 为什么不能拿 0.83 乘、除或打折修正 21%

对一份提交，令人工真值为 $z$、自动裁决为 $\hat z$，则分差恰好为

$$
\widehat S-S=\sum_{\mathrm{FP}}a_\ell-\sum_{\mathrm{FN}}a_\ell .
$$

F1 不记录错判落在什么位置。作一个**只改一次判断**的反事实：在 JudgeEval 的 PINN 人评树上，[这一项](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/judge_eval/pinn/0/grading/expected_result.json#L2047-L2056)和[另一项](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/judge_eval/pinn/0/grading/expected_result.json#L28048-L28058)都是人工通过的 E，前者权重 $1/110880$，后者 $1/132$。若其余全对而仅漏掉其中一项，两台假想评委的混淆矩阵完全一样，损失的根分却相差 **840 倍**。这不是在猜真实误判位置。[下文的剪枝实验](#price)有同一份提交的真实逐叶裁决，可以直接验证判分稳定和根分准确不是一回事。

<a id="models"></a>
## 七、模型换了框架，为什么连领先者都变了

### 比较对象不是孤立的模型

按[§5.1–5.3](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=6)、[附录 F](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=16)和[图 10–12](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=29)，BasicAgent 基于 Inspect AI 的简单工具循环，提供命令执行、Python、网页和分页文件阅读工具，管理上下文，允许模型自行结束，另有步数和时限。开发环境为 Ubuntu 24.04 容器、单张 A10、联网，并为所需服务提供访问条件。供题内实验使用的 OpenAI API 账户预置 1,000 美元，不代表每篇花掉 1,000 美元，也不是运行候选模型的全部账单。

基础设置每模型每题计划三次，开发上限 12 小时；调用模型服务时因限流、服务器错误而重试的时间不计入该上限。GPT-4o 为 2024-08-06，o1 为 2024-12-17，o3-mini 为 2025-01-31，两款 o 系列均用 high。Claude 3.5 Sonnet（New）为 20241022；R1 经 OpenRouter，Gemini 标识为 2.0 Flash，不能擅自补齐后两者更细的固定权重版本。Claude 3.7 的实验受限流未能做完，不能从缺席推断能力。

作者检查了部分日志：除 Claude 外常见自行早停，给出的理由包括自认已完成或遇到无法解决的问题；有模型能写多步计划，却没落实为多轮操作，o3-mini 还有工具使用困难。这是**诊断线索**，没有逐模型完整早停分布或时长收益曲线。附录 F 也说明基础提示词曾用最终题库的一个小子集调整。隐藏评分表不等于框架开发与全部测试题严格隔离。

尤其值得读两份系统提示的差别。BasicAgent 已经强调分步和用足时间；任务说明又允许未完成时酌情取舍。人可以把这两条结合成「剩余时间优先保住最关键的比较」，一些模型却把允许部分分理解成可以很快停止。IterativeAgent 一方面移除主动结束工具，另一方面替换系统消息、强调当下的下一步，在无工具调用时追加继续提示。**改变的是停止权限、语言指令、后续反馈以及实际工作时长的组合。** 由此能检验同一模型换框架是否变好，不能单独归因于删掉一个按钮。

### 总分与分项分开读

下面是正式版[表 3](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=6)、[表 4](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=7)、[表 7](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=19)的**作者报告**，统一为百分数，± 是报告的标准误（点）。B/I 为基础/迭代；I 常规档的时长另见下一节。表 7 的 Results Analysis 对应正文的 Result Match。该表说明 o1 常规 I 和 Gemini B 的分项按两次重复计算标准误，其他模型行按三次。不能由此删掉表 12 的第三列；人类行另用三篇子集。

| 模型与框架 | 主分 | C 实现 | E 执行 | R 匹配 |
|---|---:|---:|---:|---:|
| GPT-4o B | 4.1 ± 0.1 | 7.7 ± 0.0 | 0.1 ± 0.1 | 0.0 ± 0.0 |
| Gemini 2.0 Flash B | 3.2 ± 0.2 | 5.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| DeepSeek-R1 B | 6.0 ± 0.3 | 9.8 ± 0.0 | 1.0 ± 0.8 | 0.0 ± 0.0 |
| o3-mini B | 2.6 ± 0.2 | 5.1 ± 0.8 | 0.6 ± 0.1 | 0.4 ± 0.4 |
| o3-mini I | 8.5 ± 0.8 | 16.4 ± 1.4 | 0.6 ± 0.4 | 0.3 ± 0.1 |
| Claude 3.5 Sonnet B | 21.0 ± 0.8 | 35.4 ± 0.8 | 1.8 ± 0.7 | 0.7 ± 0.3 |
| Claude 3.5 Sonnet I | 16.1 ± 0.1 | 27.5 ± 1.6 | 1.1 ± 0.1 | 0.9 ± 0.4 |
| o1 B | 13.2 ± 0.3 | 19.5 ± 1.2 | 5.7 ± 0.9 | 0.0 ± 0.0 |
| o1 I | 24.4 ± 0.7 | 43.3 ± 1.1 | 4.5 ± 1.5 | 0.0 ± 0.0 |
| o1 I，36 小时 | 26.0 ± 0.3 | 42.4 ± 1.0 | 7.4 ± 1.1 | 1.4 ± 0.1 |

看同一模型的横向变化。o1 的主分按报告高 11.2 点，C 高 23.8 点，E 的点估计反而低 1.2 点，R 都显示 0.0；o3-mini 总分高 5.9 点，E 原地不动，R 略低。Claude 总分下降，R 点估计却略高。**换框架后领先者颠倒，拿到更多部分分并不要求更多结论被重现。** 这些是边际均值；不宜把 0.1、0.2 点的小差异写成稳定优劣，显示的 0.0 也不保证没有单个很轻的叶被判通过。

延长至 36 小时的 o1 同样值得留意：总分只高 1.6 点，C 低 0.9，E 高 2.9，R 高 1.4。「整体进步很小」与「后段证据出现了改善」可以并存。仅凭表格无法知道是哪些论文完成了从代码到结果的转换，或差异来自额外时长、运行抽样还是评委波动。

### 为什么三项不能配个固定系数加回总分

若把同一套叶分按原路径分组，先求 $\sum_{\ell\in C}a_\ell z_\ell$，再加 E、R 的同类项，当然等于根分。但单独给某一类打出百分制成绩是另一件事。[作者的按类别约简函数](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/rubric/tasks.py#L320-L350)会去掉无关叶及空分支，保留其余节点的相对权重。重新自底向上计算时，**每一层**的分母都可能改变，不是把全树中这类叶的总质量归一化一次。

用 [JudgeEval 的 PINN 人评树](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/judge_eval/pinn/0/grading/expected_result.json)作数值检查，不假定它是任何参赛模型：按完整路径 C/E/R 分别贡献 48.81、9.12、25.49 点，合为 83.42。按类别先删枝再各自求根分，得到 88.89、50.10、67.86；若用这棵树原有三类的质量 51.08%、19.68%、29.24% 去乘回，只得到约 75.11 分。**即便只看一篇，分组贡献与删枝得分也不是等价分解。** 跨篇后另有每篇权重与成绩的相关性。正式论文没有逐叶给出主赛数据，不能反过来精确拆出 21 分中的几分来自每一类。

<a id="audit"></a>
## 八、审查主榜：公开逐次数字能算回哪些结论？

### 180 个逐篇行，哪些可以重建

读[表 10](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=21)、[11–12](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=22)、[13–14](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=23)、[15–16](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=24)、[17–18](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=25)。九种配置各 20 篇，三列共 540 个位置，包含 10 个标星的违规零分，另有 1 个基础设施失败的缺值。其余按印刷数字读取，不补缺值。这里是逐表可见的范围，不能用 539 替换正文「所有实验 646 次」的分母。九表不列 36 小时全套逐篇结果，也不列轻量版的逐次结果。

[发布时的统计程序](https://github.com/openai/frontier-evals/blob/352ed048d510a2525aea658489b3839b4efc412b/project/paperbench/paperbench/metrics.py#L56-L100)先在一次完整的 20 篇中取算术平均，再跨完整重复求均值和标准误。初版用总体标准差除以重复数的平方根（记 SE₀）；[4 月 8 日快照](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/paperbench/metrics.py#L77-L95)改为样本标准差除以同一因子（SE₁）。[重复分组的代码](https://github.com/openai/frontier-evals/blob/352ed048d510a2525aea658489b3839b4efc412b/project/paperbench/paperbench/metrics.py#L204-L228)可按每题时间戳倒序取得近期记录并依序组列。下表把论文的 Run 1–3 当作这三组来复算，**不是说公开列名足以验证原始运行的配对方式**。若每篇三次俱全，任意交换篇内次序不会改变总均值，但会改变列均值的离散度。

| 附录表，配置 | 每列 20 篇均分 %，按印刷顺序 | 读者总均值 % | SE₀ / SE₁，点 | 主表原报 % |
|---|---|---:|---:|---:|
| 10，GPT-4o B | 4.385 / 4.035 / 3.910 | 4.110 | 0.116 / 0.142 | 4.1 ± 0.1 |
| 11，o1 B | 14.990 / 11.450 / 13.265 | 13.235 | 0.834 / 1.022 | 13.2 ± 0.3 |
| 12，o1 I | 26.330 / 24.385 / 22.500 | 24.405 | 0.903 / 1.106 | 24.4 ± 0.7 |
| 13，o3-mini B | 2.400 / 2.730 / 2.780 | 2.637 | 0.097 / 0.119 | 2.6 ± 0.2 |
| 14，o3-mini I | 10.405 / 8.180 / 7.050 | 8.545 | 0.805 / 0.986 | 8.5 ± 0.8 |
| 15，Claude B | 18.165 / 21.715 / 19.570 | **19.817** | 0.843 / 1.032 | **21.0 ± 0.8** |
| 16，Claude I | 17.120 / 16.920 / 14.415 | 16.152 | 0.711 / 0.870 | 16.1 ± 0.1 |
| 17，Gemini B | 2.905 / 3.555 / 第三列不全 | 3.230 | 0.230 / 0.325 | 3.2 ± 0.2 |
| 18，R1 B | 6.265 / 5.290 / 6.515 | 6.023 | 0.305 / 0.374 | 6.0 ± 0.3 |

这里多保留几位是便于查算，不表示获得了作者的未舍入分数。用这张表能把四个争议分开。

**① Claude B 的差额不能只怪舍入。** 表 15 直接平均 60 格是 19.8167%；改读印出的 20 个 Mean 也只得到 19.805%。每格保留到 0.001，通常四舍五入至多引起总体 0.05 个百分点变化，远小于到 21.0 的约 1.18 点。表 15 没有缺值或标星，重排列也解决不了。相反，Claude I 的 16.152% 靠近 16.1 与 16.2 的舍入边界，不宜同等处理。**原报 21.0、公开逐格重算 19.82 应并列，不擅自把后者认定为作者真实底数。** 两条路径的基础设置第一名都仍是 Claude。

**② Gemini 缺值不是违规。** 表 17 最后一题第三次因基础设施失败用横线表示。只用前两列能回到约 3.2%；把所有 59 个可见值平铺会得到约 4.51%。此外 FRE 一行印作 0*、0*、0.007，旁列均值却为 0.061。按标星归零，应约为 0.00233；此行印出的均值不能直接使用。逐列法能对上总榜，不等于这一行内部也已对上。

**③ 误差条不能全靠改自由度解释。** GPT-4o、o3-mini I 等行与初版算法相容。Claude I 的公开三列给 0.711 或 0.870 点，都不是 0.1；o1 B 也有较大差别。需要实际纳入的运行编号、未舍入分、分组排序及汇总版本，才好区分不同批次、聚合或转录差异。即使误差条完全吻合，它也主要反映同一套题重复运行的波动，不覆盖换二十篇论文、换细则或换评委的波动。

**④ 常规 o1 I 的时限需要附注。** [发布期配置](https://github.com/openai/frontier-evals/blob/352ed048d510a2525aea658489b3839b4efc412b/project/paperbench/paperbench/agents/aisi-basic-agent/config.yaml#L117-L163)中常规 o1 I、其他两款 I 和 o1 Code-Dev 均写 12 小时；§7 也用 o1 I 的 12 小时估计成本，表 4 单列延长到 36 小时。可是[较后版本的作者仓库榜单](https://github.com/openai/frontier-evals/blob/b78dab1da774a6456b1ed9c48c9ff194ee3ff36d/project/paperbench/README.md#L5-L26)把同一 24.4 ± 0.7 行标为 **24h**，且榜上重复数与附录个别缺值并未逐项解释。这里按论文的常规与延长两档区分，保留配置和榜单两种记录，不把常规成绩当作已核准的 24 小时观测，更不据此估计每增加一小时的收益。

### 不解决所有冲突，也能检查方向是否稳固

**读者配对复算。** 每种框架先在每篇内平均三次，再在同一篇上做 I 减 B，最后跨篇等权；只按题目配对，不假设两框架的同编号运行共享随机数。

| 模型 | 20 篇中升 / 平 / 降 | 篇均变化，点 | 中位变化，点 | 逐次删掉任一篇后，19 篇均差范围 |
|---|---:|---:|---:|---:|
| o1 | 20 / 0 / 0 | +11.17 | +9.17 | +10.49 至 +11.75 |
| o3-mini | 18 / 0 / 2 | +5.91 | +4.03 | +3.93 至 +6.36 |
| Claude | 6 / 0 / 14 | −3.67 | −4.97 | −4.59 至 −2.90 |

o3-mini 在 sequential-neural-score-estimation 一篇上由约 1.97% 升到 45.53%，该篇独占总涨幅约 37%；但删掉它，平均方向仍正。o1 增益最大的 FRE 一篇约 +24 点，最小的 rice 仅 +0.23 点。Claude 在图像插值题反而约 +13.9 点，在遗忘预测题约 −18.27 点。「迭代框架一定更好」站不住；「框架影响很大，而且因模型和问题而异」则不依赖 Claude 的精确总均值。删一篇是样本内部敏感性检查，不是随机抽样置信区间。

还有一个比均值更直截了当的交叉检查：这 539 个可见格中，单次最高为 0.680（表 14），没有一个 1.000。**这九表内看不到按全树要求拿到满分的复现。** 这比把部分分折算成整篇数诚实，也比声称「一项实验结果都没做出」谨慎。

<a id="code-only"></a>
## 九、能不能只验代码，省下整个重跑环节？

[§2.6](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=4)把这个问题变成了另一项评测 PaperBench Code-Dev（PBCD）。跳过重跑，只判 C，无须为完整实验准备通常所需的 GPU。对 o1 I，[表 5](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=7)给出 **43.4 ± 0.8%**。这个数字与完整版中单列的 C **43.3 ± 1.1%** 十分接近。两数来自不同口径：前者是轻量任务成绩，后者是完整任务的分类成绩；轻量任务改变了候选者需要投入的工作和判分材料。均值差 0.1 点不能证明同一篇、同一提交、同一判断均相同，更不能用 43.4 减 24.4 得出「有 19% 的代码跑不通」。

### 看作者没有放入主文的二十个点

[公开作图程序](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/experiments/pbcd_correlation/plot.py#L17-L53)先筛出 o1 I 的两种配置，各自按 paper_id 平均，再做带截距的一元线性回归。横轴 $x$ 是轻量任务分数，纵轴 $y$ 是完整版分数，均为 0–1 比例。**一个点是一篇论文，不是一个模型，也不是一次运行。**

在所核快照中，程序引用的逐次 results.csv 不在[绘图目录](https://github.com/openai/frontier-evals/tree/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/experiments/pbcd_correlation)。但[官方矢量散点图](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/experiments/pbcd_correlation/correlation_plot.pdf)保留了坐标。用横向 0.2–0.7、纵向 0.10–0.45 的刻度线作仿射标定，读取 20 个等大小圆点的中心，排除红拟合线和图注边框。按图元顺序与表 12 逐行三次均值核对，纵坐标最大偏差约 0.00042，小于按三位小数读取可能产生的 0.0005。此处是**从图回算**，不是取到了作者每次运行的隐藏数据。

| 读者复算 | 结果 | 与论文的关系 |
|---|---:|---|
| 20 点平均 $x$ / 平均 $y$ | 0.43380 / 0.24405 | 对上表 5 与表 4 常规档 |
| Pearson 相关系数 $r$ | 0.48334 | 对上 p.4 脚注 5 的 0.48 |
| 直线斜率 / 截距 | 0.450495 / 0.048625 | 对上图中 0.450、0.049 及正文约 0.45、0.05 |
| 决定系数 $R^2$ | 0.23362 | 图注为 0.234，不是「48% 的差异被解释」 |
| 样本内预测均方根误差 | 9.30 个百分点 | 用同 20 个点拟合和评价，偏乐观 |
| 每次留一篇，另 19 篇拟合后预测它 | 10.14 个百分点 | 对照：只报其余 19 篇的完整版均分，11.19 点 |

最能说明问题的是横坐标挤在一起的三点：轻量版约 **50.10%、50.12%、50.53%**，完整版却约 **38.26%、46.62%、17.65%**。仅凭前者给第三篇估计的进展可能错得很远。逐篇删一后相关系数在 0.420–0.537 之间，说明这里的正相关不全由一个点撑住，但留一预测也只比朴素均值少约 1.05 个百分点的均方根误差。

**可以怎么用？** 同一模型、同一批题里，轻量版可低成本提示哪些工作值得接着核查。它没有测试「把模型 A 换成 B，轻量版的改进是否按比例传递到完整版」，也没有证明提高某篇代码分会因果性地提高重跑分。要用轻量版做选型，应另收多种模型和框架在留出论文上的成对记录，事先约定允许的排名反转或漏选风险；不能把这条单模型、跨论文拟合线当换算表。

<a id="human"></a>
## 十、图 3 的人机比较：谁被留下来，谁在什么时刻有观测？

### 不是八个人都完整做完了二十篇

[§5.4](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=7)与[脚注 17–19](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=8)说明，招募八名机器学习在读或已毕业博士，做过简历和技术筛选，尽量分配给自认有把握的论文。一共四篇，每篇三次独立尝试，即 12 次尝试，不是 12 位互不重叠的人。允许使用 ChatGPT、Copilot 等辅助工具，仍受原作资源禁用规则约束。人类组四次开发尝试因设备不足改用 A100，其他为 A10；两方最终重跑都用 A10。硬件一致的是最后这道检验，不是所有开发条件。

人类在四周窗口内兼职工作。第一周后每篇只让三人中进度最好的继续。计时依赖工时表，无人值守的实验运行时间也算。因此这里的 best@3 更准确地说是**三份开局，第一周选择一份继续**，并非三人各做满 48 小时再事后挑最高，也不是一名随机博士的期望。模型的图上误差条是三次重复的均值标准误，不是同样筛优策略下最好一次的误差。

### 原图读数与正文摘要分开报告

[正式版图 3](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=7)横轴为工作小时，刻度不等距；纵轴为 0–1 复现分。橙色表示人，蓝色表示 o1 I 延长运行。按圆、方、三角、菱形区别论文。下表从矢量折线路径取顶点，用纵轴网格校准到百分数；每格为**人 / o1**。横线表示该图未给出该系列在该时点的独立点，不补零，不读两点间插值。四舍五入到一位。

| 图中论文 | 1 h | 3 h | 6 h | 12 h | 24 h | 36 h | 48 h |
|---|---|---|---|---|---|---|---|
| all-in-one | 7.4 / 26.1 | 7.4 / 29.4 | 7.2 / 27.9 | 25.4 / 28.0 | 30.7 / 30.3 | — / 26.9 | 48.1 / — |
| FRE | 0 / 26.5 | 1.4 / 26.5 | 17.8 / 26.3 | 26.4 / 24.7 | 32.1 / 23.5 | — / 22.3 | 36.5 / — |
| stay-on-topic | 0 / 8.0 | 0 / 8.0 | 9.2 / 9.8 | 14.1 / 18.4 | 14.3 / — | — / 15.8 | 40.3 / — |
| test-time-model-adaptation | 0 / 24.0 | 5.8 / 22.6 | 18.1 / 23.4 | 20.1 / 22.8 | 24.5 / 23.8 | — / 23.2 | — / — |

**第一，早期领先是真正可见的；追平时间没有同样精确。** 以最后有人类 48 小时读数的前三篇固定取均值，1 小时时约 2.46% 对 20.19%，12 小时时已到 21.95% 对 23.69%。FRE 在 12 小时人类点估计已高于模型，另外两篇尚未超过。各论文轨迹差异很大。作者猜测人类开始时花更多时间消化论文，这和图形相容，但图中没有认知活动或时间用途分解。

**第二，24 小时位置不能无条件做全组均值。** p.8 给模型列出的判分快照是 1、3、6、12、36 小时；原图在 24 小时处却有三个蓝色点及相应误差条（圆、方、菱形），蓝色三角没有对应顶点。最后一篇人类到 24 小时就结束，图注明确排除在三篇比较之外。作者仓库的[人类题单](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/experiments/splits/human.txt)还列有第五个标识，不能因此把它加入图 3。观察时点、实验配置和实际绘出哪些观测，应分别记录。这里支持「人类后段赶上并领先」，不支持把 24 小时当作统一交叉时刻。

**第三，正文中的两个汇总数不是这张图终点简单平均。** [p.2](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=2)报告人类 48 小时 **41.4%**、o1 在同三篇 **26.6%**。模型轨迹到 36 小时为止，正文这句话未给出能复算后一个数的快照与聚合细节。按前三篇实际顶点的未舍入坐标分别平均，人类 48 小时约 **41.62%**，o1 36 小时约 **21.66%**；四篇全取的 o1 36 小时也只有约 **22.03%**。OpenAI PDF、三份预印本图 3 和正式版终点一致。图上的前两方差距约 19.96 点，不能拿来替代正文两数之差 14.8 点；这两种比较都不是同一时长、同一选优规则下的净能力差。要消除歧义，需要每个汇总值对应的提交、快照和筛选规则。未取得它们，就保留方向、搁置精确差额。

[表 7](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=19)另列人类三篇 best@3 的 C/E/R 为 72.4%、20.4%、8.9%。一个值得注意的事实是：人类也在后两类要求上明显更低。把模型二十篇的三项成绩直接与这一行相减，会同时混入选题、筛优和投入差异。对照更支持「把实验串起来并留下可核验的结果，本身就是难点」，不支持把困难完全归于模型不擅长规划。

<a id="price"></a>
## 十一、判一次要多少钱？判三次都一样，会不会仍然偏高？

### 图 5：评委自己的成本曲线

[图 5、表 6 和附录 G](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=17)横轴是每份提交的平均判分成本（美元，对数刻度），纵轴为 JudgeEval 的宏 F1。这里是**评委模型**的比较，不是在比谁善于复现。下表取[作者明细 CSV](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/experiments/judge_eval/tables/perf_table.csv)和[成本 CSV](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/experiments/judge_eval/tables/perf_cost_table.csv)，而非用图上像素估价。

| SimpleJudge 后端 | 宏 F1 | C / E / R 宏 F1 | 平均美元/份 |
|---|---:|---|---:|
| GPT-4o mini | 0.5896 | 0.588 / 0.544 / 0.778 | 8.01 |
| GPT-4o | 0.7281 | 0.681 / 0.707 / 0.825 | 119.87 |
| o1-mini high | 0.7752 | 0.669 / 0.741 / 0.798 | 71.72 |
| o1 high | 0.8416 | 0.740 / 0.840 / 0.876 | 830.16 |
| o3-mini high | 0.8266 | 0.720 / 0.822 / 0.945 | 66.04 |

o1 绝对 F1 最高；o3-mini 少约 0.015，估计支出约为前者的 1/12.6，作者选它承担主评。图中人类星号按 12 小时乘每小时 100 美元并假定理想表现绘制，不是实测的双人盲评准确率或普遍劳务报价。随机线按图接近 0.5；论文表 2、6 写 0.49，公开 CSV 的随机行是 0.5040。o1-mini 的 0.7752 按两位通常取 0.78，与表 2 一致、与表 6 的 0.77 有末位差别，且前节已说明其有效覆盖问题。做精确比较应注明来源，不能假设每份材料都来自同一批运行。

价格也要指明年份。[正文 §4 脚注 7](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=5)估计逐篇平均约 5,000 万输入、200 万输出 token，所注文字提及 o1 定价；[实际计算表的单价代码](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/experiments/judge_eval/judge_eval_perf_cost.py#L8-L54)按模型分开算，o3-mini 当时每百万输入/输出为 1.10/4.40 美元，o1 为 15/60 美元。用前组乘粗略 token 数得 63.80 美元，和 66 美元量级一致，不能用后组直接给前者结账。精确估计还受不同后端用量和辅助解析请求影响。这里沿用 2025 年 3 月的实验口径，不是今天的报价。

[§7](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=9)另报 o1 I 单篇 12 小时开发约 400 美元 API 费用。因此一轮 20 篇若各跑一次、评一次，按这些均价拆开是约 8,000 + 1,320 = **9,320 美元**；三次同预算约 27,960。还没有计算 GPU、存储、重跑、额外人工校验和前期制题，不是曾实际结算的总账。PBCD 判分约每篇 10 美元，省约 85% 的是**判分**。若按作者设想再将开发费用减半，才得到 4,000 + 200 ≈ 4,200 美元/轮。减半是情景假设，不是证明同等结论质量能打这个折扣。

### 图 6：同一份提交，改动判分粒度

和 PBCD 不同，[附录 H](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=18)保留任务范围，但把深层细则压成较粗的子树，评委要对一组要求直接给 0 至 1 的连续分。改变的不仅是判几次，连一次判决需要综合的信息量、可给出的分值都变了。图 6 使用 JudgeEval 的一份固定提交 rice/0。人工红线不是 0.25，[人工树](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/data/judge_eval/rice/0/grading/expected_result.json#L1-L8)重算是 **0.1856812**，与[绘图程序](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/experiments/judge_max_depth/plot.py#L8-L55)一致。

**读者复算。** [公开实验压缩包](https://github.com/openai/frontier-evals/blob/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/experiments/judge_max_depth/results.zip)中五个深度各有三份 `grader_output.json`，模型标识均为 o3-mini-2025-01-31。读取 15 份评分结构、根分和用量，按图的计算式取三次均值与样本标准误；按上述单价分别计算 o3-mini 及 GPT-4o 解析用量。下表分值为 0–1，「偏差」是减人评再乘 100，单位百分点。估价仅涵盖记录中的模型用量。

| 最深层数 | 实际待判单元数 | 三次根分 | 均值 ± 标准误 | 相对人评偏差 | 估计美元/次 |
|---:|---:|---|---:|---:|---:|
| 1 | 1 | 0.8500 / 1.0000 / 0.9500 | 0.9333 ± 0.0441 | +74.77 | 0.10 |
| 2 | 9 | 0.4700 / 0.4944 / 0.4794 | 0.4813 ± 0.0071 | +29.56 | 0.69 |
| 3 | 30 | 0.3023 / 0.2771 / 0.3158 | 0.2984 ± 0.0113 | +11.27 | 1.78 |
| 4 | 90 | 0.2655 / 0.2704 / 0.2717 | 0.2692 ± 0.0019 | +8.35 | 5.17 |
| 100（不剪） | 361 | 0.2498 / 0.2512 / 0.2362 | 0.2457 ± 0.0048 | +6.01 | 23.52 |

深度 3 的 30 个单元里有 24 个是合并子树，6 个是原有结果项，不是从 361 项随便抽了 30 项。作者称费用约降一个数量级；就这 15 份用量按历史价重算，不剪与深度 3 之比约 13.24，而不是所有论文都固定省十倍。不剪的 23.52 也只是这一份，不与五份校准均价 66.04 矛盾。深度 3 比不剪高约 5.27 点，比人工高约 11.27 点；**逼近原自动评委和逼近人工是两种目标。** 原图后两柱显示 ±0.00 只是精度有限。

### 把不剪枝的三次判分逐项对齐

这一小实验提供了主榜没有给的东西：同一提交、相同细则、三个评委重复，以及能逐一匹配的人工真值。以叶 ID 连接 361 项，核对类型与路径权重，三份均没有标为无效的叶。沿用第六节混淆矩阵定义，但这次是**直接数出**而非逆算：

| 重复 | TP / FN / FP / TN | 类别宏 F1 | 误给通过多得的点 | 漏判少得的点 | 根分净偏高 |
|---|---|---:|---:|---:|---:|
| 1 | 83 / 14 / 41 / 223 | 0.8207 | 9.49 | 3.07 | 6.42 |
| 2 | 86 / 11 / 42 / 222 | 0.8289 | 9.52 | 2.97 | 6.55 |
| 3 | 78 / 19 / 39 / 225 | 0.8074 | 9.28 | 4.23 | 5.05 |

把同一叶的三票放到一起：**291 项三次都与人工一致，41 项三次都与人工相反，只有 29 项三次意见不同。** 那 41 项中，33 项是 C 被一致误给通过，7 项是 C 被一致漏掉，1 项是 E 被一致漏掉。只算这 41 项的净影响，就把总分推高约 6.22 点。对全部 361 项逐项取多数票再按原树加权，根分仍是 **23.72%**，相对人工 **18.57%** 仍高约 **5.15 点**。

这说明为什么提高重复次数不是自动校准。三次一致可能来自共同看对了证据，也可能是同样的材料选择、判定习惯或同一处标注争议。**对这一份**，最值得复看的反而包括那些没有分歧、却与人工不一致且权重大的一组；如果只抽查评委相互争议的 29 项，会漏掉主要的有方向偏差。没有对其他提交做同样的逐叶对齐，不能拿 6.01 或 5.15 点去统一扣减参赛模型的成绩，也不能由此自行宣布人评在每一项上无误。

<a id="cards"></a>
## 十二、可以带走的判断｜Reading cards

[结论与影响声明](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=9)把评测放在更大的问题里：研究工程若能自动化，可能加快发现，也可能让能力增长快过独立评估。本文确实提供了观察工具，但从「照着给定的方法搭出实验」到「自行发现值得解决的问题并验证新方案」，仍缺少直接测量。作者也将它定位为更广泛评测中的一部分。

**来源卡：为什么值得读。** Starace 等把「独立重建一篇已发表的机器学习论文」从一个几乎只能判成败的任务，拆成能看见中间进度的证据树。把开发、独立重跑、分项判断物理分开，能让候选者声称做完、提交实际可跑、重跑得到相同结论之间的差异显现出来。适合评价已给定目标的研究工程，不足以单独评价自主选题、科学创新，或终局结论真伪。[图 1–2](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=2)、[附录 A](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=13)。

**证据卡：什么结果最稳。** 按作者的分类成绩，代码分明显高过执行分和结果分。按读者对[逐篇三次表](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf#page=22)的配对复算，o1 换迭代设置 20 篇均提高，Claude 则 14 篇下降。两点放在一起，支持「框架改变可见进度，而且效果依模型而异」。没有独立操纵实际时长、停止权限和提示措辞，不能据此选出单一成因；不要用不一致的主榜误差条做精密显著性检验。

**方法卡：对一个研究项目该同时留什么。** 若把这套思路用于一般论文精读或研究工具验收，我会同时保留两个读数。其一是加权进度，用来找哪里值得补；其二是按每条核心结论列出的**完整证据链**：题设和参照组一致，实际执行有独立记录，结果在事先规定的范围内支持原断言。缺环就明确写缺哪一环。前者允许替代性得分，后者不允许用再多容易的代码项替代缺失的主比较。这是由本次核算得到的建议，不是 PaperBench 已经发布的另一个指标。

**审查卡：若只能补一份数据。** 我会优先要一组分层抽取的真实候选提交，连同可配对的逐叶自动判分、独立人工复核、每条路径权重及运行编号。让两名评阅者在不知道模型身份时复核，既看高权重和有争议的叶，也抽样检查高一致性的叶。预先报告有效覆盖、每篇根分偏差、关键比较通过率以及排名是否翻转。这样才能判断五份校准提交上的指标，是否足够支撑对实际候选者做选择。若用途只是引用论文，应先保留[主榜复算](#audit)和[人机曲线](#human)中的两个未决口径，不把它们扩写成对整个评测无效的结论。

<a id="sources"></a>
## 十三、版本、定位与复核范围

- **发布与正式发表。** [OpenAI 短文](https://openai.com/index/paperbench/)发布于 2025-04-02；[站内论文 PDF](https://cdn.openai.com/papers/22265bac-3191-44e5-b057-7aaacd8e90cd/paperbench.pdf)和 [arXiv v1](https://arxiv.org/pdf/2504.01848v1)、[v2](https://arxiv.org/pdf/2504.01848v2)、[v3](https://arxiv.org/pdf/2504.01848v3)均为 30 页，三版日期依次为 4 月 2、4、7 日。预印本间提取文本的主要可见差别是版本日期和通信信息；这不等于逐字节同稿。[正式版](https://proceedings.mlr.press/v267/starace25a.html)收录于 ICML 2025，PMLR 267:56843–56873，[PDF](https://raw.githubusercontent.com/mlresearch/v267/main/assets/starace25a/starace25a.pdf)内页 1–31，首页列 13 位个人作者，8 位标注同等贡献。正文依据正式版，附录 A–I 与末尾图 7–14 一并阅读。
- **避免引错页。** 预印本题目表、节点表是表 2、7，正式版是表 8、9；人机图两边都叫图 3，但由 p.8 移到 p.7。表 10–18 的逐次、均值及误差数值栏在所核五份 PDF 一致，图 3 的八条曲线终点也一致。换读另一份已公开 PDF 没有消除主榜与分表、正文与图端点的差异。
- **静态核对。** 以[最早发布提交](https://github.com/openai/frontier-evals/blob/352ed048d510a2525aea658489b3839b4efc412b/project/paperbench/paperbench/metrics.py)核初版聚合，以[2025-04-08 快照](https://github.com/openai/frontier-evals/tree/e39d57d52ababb8610a23e3da28e3451e1c1e40f/project/paperbench/)核 20 套正式细则、5 份人评树、评委脚本、7 份指标 CSV 及公开制图材料。最早提交的题单已有 stochastic-interpolants，所查路径当时未见对应细则文件，所以覆盖权重统一取能对齐表 9 的后一快照。[更晚的仓库版本](https://github.com/openai/frontier-evals/blob/b78dab1da774a6456b1ed9c48c9ff194ee3ff36d/project/paperbench/README.md)只用来校对榜单标注。不同提交不能视为当年每次实验所用的私有运行清单。
- **读者复核边界。** 数量、路径分量、表格重算、矢量坐标、指标逆算及剪枝组的裁决对齐都来自公开静态材料；主榜逐次原始日志、判分底稿和人机汇总的精确映射未获核验。未执行仓库程序、智能体任务或实验复现。二十篇原题只统计公开计分结构，选图像建模等一般机器学习任务追查评分依据，不将二十篇计作独立精读。
- **关键文件指纹（SHA-256）。** 正式版 PDF：`4115ec4e330474765c65438b7b17357eef840c37b859ce0e44cd2c0e14912a76`。作者轻量版相关图：`5f4d3491d301664009ad9de314ff006b7009656882ad6c4ac470e77883ba3867`。剪枝实验原包：`038d9655f070526b691d6e43fd338426670eb3a6e598cfc4fc6c875f3e4f4c1d`。
