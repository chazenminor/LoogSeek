# Raising the bar on SWE-bench Verified with Claude 3.5 Sonnet —— 用 Claude 3.5 Sonnet 刷新 SWE-bench Verified 纪录

> ID: MK-20261123-LR-028 · 版本：v2.0 · 创建：2026-11-23 · 更新：2026-12-14
>
> Anthropic Engineering · Erik Schluntz · 2025-01-06 · [工程原文](https://www.anthropic.com/research/swe-bench-sonnet) · [2024 年 10 月模型卡增补，第 3 页](https://assets.claude.com/c7822cdc35ad788ec87e14b3a9d45010f1f86c38.pdf#page=3) · [首发提交快照](https://github.com/SWE-bench/experiments/tree/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20241022_tools_claude-3-5-sonnet-updated)
>
> 工程报告与基准精读 · PaperMods 0.5.6 · Understand / Audit / Cards。核对工程帖全文、模型卡 §2.2 表 2 与脚注、基准原始标注、历史计分代码和公开提交。以下复算使用题号、测试清单和结果集合；仅对文中分类器案例核读补丁的实现细节。未运行模型、代理、补丁或测试。

**49% 可以精确还原成 245/500。更值得追踪的是另外 255 题，和文章开头被超过的那个“45%”。** 在首发快照里，9 题没有预测记录，5 题的补丁为空，3 题归入无日志，另有 238 题虽有非空补丁，却没有进入解决名单。若把分母换成非空补丁数，同一个系统就能“越过”原文特别强调的 50% 关口。那回答的已经是另一个问题。

旧纪录也不止一种读法。同期模型卡写 **45.2%**，能在 Gru 的 226 题中对上；工程帖写 **45%**，链接却指向 Solver，最吻合的同期记录是 227 题、**45.4%**。按后者逐题配对，新系统净多解决 18 题，实际却是它独有 58 题、对方独有 40 题。换系统要不要付出这 40 题的代价，单看排行榜看不出来。

## 1. 先确定纪录属于哪一天、哪套系统

这篇文章是对已有结果的工程回顾。沿着作者自己的链接往回走，可以分清成绩首次公布、榜单收录和文章发表的先后。

| 时间与原件 | 原件实际留下什么 | 可以据此回答的问题 |
|---|---|---|
| 2024-10-22，[模型发布页](https://www.anthropic.com/news/3-5-models-and-computer-use#claude-35-sonnet-industry-leading-software-engineering-skills)、[模型卡表 2](https://assets.claude.com/c7822cdc35ad788ec87e14b3a9d45010f1f86c38.pdf#page=3) | 发布页给原版到升级版 33.4% → 49.0%；模型卡称 49.0% 为 pass@1，脚注 2 把前纪录 45.2% 定在 10 月 22 日 | 当时作者怎样定义、报告和比较结果 |
| 2024-10-22，[榜单实验仓库提交 `82e38c0`](https://github.com/SWE-bench/experiments/commit/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee) | 同日收录新版 Sonnet 与 3.5 Haiku；Sonnet 的文件夹名含 `tools` 和 `updated`，可以直接查提交说明、预测和解决名单 | 245 题是哪 245 题，哪些没有产生补丁 |
| 2024-10-30，[收录 OpenHands CodeAct 2.1 的提交](https://github.com/SWE-bench/experiments/commit/f353999852cdb97b36bb58766d04043206a62f4c) | [说明第 34、66 行](https://github.com/SWE-bench/experiments/blob/f353999852cdb97b36bb58766d04043206a62f4c/evaluation/verified/20241029_OpenHands-CodeAct-2.1-sonnet-20241022/README.md#L34-L66)写明使用同一版本标识 `claude-3-5-sonnet-20241022`，解决 265 题，即 53.0% | 另一套系统在工程帖发布日期之前已留下超过 50% 的公开结果 |
| 2025-01-06，[工程帖 Results](https://www.anthropic.com/research/swe-bench-sonnet#results) | 以整百分数列出新版 49、前纪录 45、原版 33、Claude 3 Opus 22，解释提示、工具与运行过程 | 怎样理解 10 月那次成绩；未见 1 月另跑一轮的说明 |

所以标题里的“刷新纪录”有合适的历史位置。原文关于尚未越过一半的描述，不能用来断言 1 月 6 日仍无人过半。反过来，仓库收录日也不是证明某一刻网页榜单排序的截图。下文用可定版的原始文件比较，不倒推作者具体写稿日期。

### 评的是一条解决问题的路径，不是模型补全一段代码

一个任务从指定版本的 Python 项目和当时的议题文字开始。系统可以读现有代码、编辑、观察本地反馈，再决定往哪里查。最后交出的是相对基线的补丁。历史上解决该问题的开发者提交过实现和测试，评测用后者检验候选补丁，并不要求两份实现逐字相同。[基准的输入与评价说明](https://openai.com/index/introducing-swe-bench-verified/)

有两套容易混淆的程序，分别负责答题和判题：

- **代理脚手架（agent scaffold）** 决定模型收到的提示、可见的工具和返回信息，解析模型输出、更新环境、组织下一轮。换一套脚手架，同一模型能看到的证据、犯错后纠正的机会都会变。
- **评测程序（evaluation harness）** 在提交之后准备评测环境，应用补丁和评分测试，读取日志，决定该题是否解决。环境装错、补丁没有应用成功，与模型把需求理解错，是不同的故障。

作者说代理代码以 SWE-agent 为基础，不等于直接使用榜上那个名叫 SWE-agent 的系统。原文表注说自家模型使用同一套代理脚手架，却没有证据表明外部的 Solver 是放进同一脚手架后重新跑的模型。

## 2. 这 500 题是怎么选出来的？先复算筛选，再谈“真实工程”

[基准发布说明，Our Approach 与 Dataset construction](https://openai.com/index/introducing-swe-bench-verified/)发布于 2024-08-13，页面标注 2025-02-24 更新。研究团队请 93 名有 Python 经验的开发者筛查原测试集随机抽出的 1,699 题，每题三份独立标注。这里的“真实”是问题源自 12 个 Python 开源仓库的历史工作，不是从日常工程需求中按发生频率随机抽样。

原始[标注规程第 2–4 页](https://cdn.openai.com/introducing-swe-bench-verified/swe-b-annotation-instructions.pdf#page=2)先让人站在没有额外答疑的开发者一侧判断题意，再看历史实现和测试，问其他合理解法会不会被判错。两项各按 0 至 3 级记，任一项达到 2 即为严重；另有其他重大问题标记。每项取三份标注中的最高严重度，不是多数表决。难度另行估计，前提是有经验的工程师已花几小时熟悉项目，估算的是理解、找到办法与写出实现所需的时间，不是模型运行时间。

### 2.1 从 5,097 行标注到 539 道候选题

我按 [OpenAI 发布的标注压缩包](https://cdn.openai.com/introducing-swe-bench-verified/swe-bench-annotation-results.zip)中两张 CSV 的 `instance_id` 重算，只用分级、时间档和筛选字段。两张表分别是 `samples_with_3_annotations_public.csv` 与 `ensembled_annotations_public.csv`。原始表 5,097 行，聚合表 1,699 行，每个题号刚好三行。原始的题意、测试、其他重大问题三列分别有 4、5、29 个缺失值；按有值的评分取最高级，空白本身不算一次严重标记，三列均与发布的聚合结果吻合。

| 在三份标注中，明确给出任一种严重标记的份数 | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| 题数 | 539 | 396 | 374 | 390 |

因此排除 `396 + 374 + 390 = 1,160` 题，占 **68.28%**；余下 539 题。仅一人提出严重疑问的 396 题占所有排除项的 34.14%。这不是说他们都误判了，而是说明“只要一人报告严重问题就排除”在这里有实际分量。按“至少两人各自指出任一种严重问题”的假想规则，会多留 396 题；没有重新组卷和重新评分，不能从这一点推断模型成绩会怎样变。

按问题类型统计，题意不清 650 题，测试可能误拒合理方案 1,039 题，其他严重问题 135 题。前两类重叠 539 题，另有 10 题仅有其他问题，所以并集是 `650 + 1,039 − 539 + 10 = 1,160`。这里的重叠数与合格数恰好都是 539，指的却是互不相交的两批题。还有一处微小口径差：1,039/1,699 约为 61.154%，通常保留一位小数是 61.2%，发布页写 61.1%。保留两处读数，不据此改变题目名单或断定原因。

### 2.2 为什么说难题优先保留，最后却只剩 45 道？

把聚合标注与[首版题号](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified/tree/39bc39abbbbb0b5e26ffa4a74500f685873e54b4/data)连接，500 题全部来自那 539 个候选。作者尽量保留工时较长的题，再从短题中补足。问题在于，在抽最后 500 题**之前**，长题已经大量被筛掉了。

| 人工估时 | 最初 1,699 题 | 通过质量筛选 | 进入 Verified | 新 Sonnet 解决 | Solver 09-24 解决 |
|---|---:|---:|---:|---:|---:|
| 少于 15 分钟 | 417 | 213 | 194 | 128 | 128 |
| 15 分钟至 1 小时 | 906 | 281 | 261 | 110 | 96 |
| 1 至 4 小时 | 329 | 42 | 42 | 6 | 3 |
| 超过 4 小时 | 47 | 3 | 3 | 1 | 0 |
| 合计 | 1,699 | 539 | 500 | 245 | 227 |

后两档原有 376 题，只剩 45 题合格，合格率约 **12.0%**；最后 45 题全部入选，也只占试卷 9%。未入选的 39 题分别来自前两档的 19 和 20 题。原网页正文称最短档有 196 题；按首版题号与发布的聚合标注得 194 题，[后来直接带难度列的数据版](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified/tree/c104f840cc67f8b6eec6f759ebc8b2693d585d4a/data)也得到 194，且 500 个难度标签逐题与聚合表相符。本表采用可连接的文件，不把 196 与另一版的其余分档拼在一起。

这影响成绩的解释。最短档 128/194，约 66.0%；两个最长档合计 7/45，约 15.6%。前两档贡献了 238/245 个成功。这里没有证据说人工估时本身导致失败，更不能据最后一行仅三题就推断模型在最长任务上反而更强。与 Solver 的净差 18 题中，14 题来自第二档，最短档总数相同也未必解中同一批题。

## 3. 两个工具为何不等于“几乎没做工程”

[原文 Tool Using Agent](https://www.anthropic.com/research/swe-bench-sonnet#tool-using-agent)把设计原则叫作精简脚手架。省下的是预先规定的阶段切换。开发者仍要把项目状态、反馈形式和动作出错时的行为定义清楚。沿着作者展示的三段规格读，有三个关键选择。

**提示给出建议路线，不替模型选下一步。** 模板放入项目位置和问题描述，要求尽量少改非测试文件，建议先熟悉项目、建立复现、修改、重查和考虑边界。占位符叫 `pr_description`，看实例装进去的是议题的描述、复现和报错，不能从名字推断它得到了历史标准补丁。模板还提醒不要动评分所涉测试；模型可以另写本地检查，这与提前看到隐藏测试是两回事。

**命令工具给的是观察渠道。** Bash 工具的参数结构很短，说明却约定了状态能否延续、环境资源和输出量限制。对一个普通修复，这决定上一轮建好的检查还在不在、看见的是完整结果还是节选。能运行自己的小例子，给了模型一种不必猜测现象的办法；小例子碰巧选错数据，反馈也可能把它引向另一个问题。

**编辑工具把一些错误变成可见的失败。** 工具把查看、创建、插入、替换和撤销集中在一个接口内。绝对路径减少换目录后指错文件的歧义；替换要求旧文本精确且唯一匹配，不满足时返回错误。假设两个类都有同一句赋值，单凭这句话不能定位应改哪一处。拒绝含糊的改动能促使模型再核对邻近代码。但即使只匹配一处，选错类或理解错语义仍然可能。作者还说团队比较过多种编辑方式，字符串替换最可靠，未给每种方式的试验次数、失败率或固定模型后的解题率差。

交互一直进行到模型决定结束，或触及 200k 上下文限制。这里的多轮是**同一道题内观察与修改的往返**。200k 不是每题保证得到的输出量，也不是一整次运行反复计入历史上下文后的 API 计费总量。文章展示的日志把模型文字、动作、返回值分栏，不表示程序强制三者循环一次就算一个独立候选。

## 4. 把文中 12 步案例接到真正提交的第 341 行

[Examples of agent behavior](https://www.anthropic.com/research/swe-bench-sonnet#examples-of-agent-behavior)最有价值的地方，是能从页面节选一直追到一次真实判分。题目来自 scikit-learn [议题 #10284](https://github.com/scikit-learn/scikit-learn/issues/10284)，历史修复是 [PR #10297](https://github.com/scikit-learn/scikit-learn/pull/10297)。Verified 使用后者作实例编号：`scikit-learn__scikit-learn-10297`。先把这两个号分开，才能在预测和结果文件里找到同一道题。

### 4.1 最先发生的错误，和改完以后会遇到的问题

用户希望交叉验证后把不同正则化参数对应的结果保留下来。原文给出的示例在构造 `RidgeClassifierCV` 时就不接受 `store_cv_values`，因此最早的错误发生在拟合之前。对照任务指定的基线 `b90661d`：

- [父类的处理逻辑](https://github.com/scikit-learn/scikit-learn/blob/b90661d6a46aa3619d3eec94d5281f5888add501/sklearn/linear_model/ridge.py#L1087-L1132)已保存这个开关，在默认 `cv=None` 路径上能保留交叉验证值；指定另一种交叉验证配置同时要求存值则不兼容。
- [子类构造函数](https://github.com/scikit-learn/scikit-learn/blob/b90661d6a46aa3619d3eec94d5281f5888add501/sklearn/linear_model/ridge.py#L1335-L1340)既没有接收这个参数，也没有向父类传递。只接收后丢掉它，可以消除最初的参数错误，却不会兑现保存结果的要求。

页面节选中的改动把开关默认设为假并向父类传递。问题看似解决了，但原文最初的小脚本把一组正态分布的连续数拿来做分类标签。为什么这个细节重要？[同一版本的分类器](https://github.com/scikit-learn/scikit-learn/blob/b90661d6a46aa3619d3eec94d5281f5888add501/sklearn/linear_model/ridge.py#L1360-L1368)会先处理标签，[标签编码器](https://github.com/scikit-learn/scikit-learn/blob/b90661d6a46aa3619d3eec94d5281f5888add501/sklearn/preprocessing/label.py#L285-L294)依赖类别提取；[目标类型判定](https://github.com/scikit-learn/scikit-learn/blob/b90661d6a46aa3619d3eec94d5281f5888add501/sklearn/utils/multiclass.py#L278-L287)会把带非整数值的一维浮点数组识别为连续目标，而[类别提取支持的类型](https://github.com/scikit-learn/scikit-learn/blob/b90661d6a46aa3619d3eec94d5281f5888add501/sklearn/utils/multiclass.py#L36-L40)不包括它，[未命中时会报错](https://github.com/scikit-learn/scikit-learn/blob/b90661d6a46aa3619d3eec94d5281f5888add501/sklearn/utils/multiclass.py#L94-L99)。所以，仅仅修复构造函数，不足以保证照抄最初的小脚本就能完成拟合。这是静态代码推断，不是一次实测的第二个报错。

### 4.2 页面没展示的改动，提交文件里有

在[首发 `all_preds.jsonl`](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20241022_tools_claude-3-5-sonnet-updated/all_preds.jsonl)按题号查到物理第 **341** 行。这个文件较大，可从[原始文本](https://raw.githubusercontent.com/SWE-bench/experiments/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20241022_tools_claude-3-5-sonnet-updated/all_preds.jsonl)按上面的实例编号定位。最终补丁除了改子类，还留下了一个本地复现文件。与博客早先展示的版本相比，它已经**把连续目标换成了 0/1 二元分类标签**，并打印结果数组的形状和部分数值。正式源码依旧是增加参数并向上转交，没有在生产代码里改变分类任务的定义。

这条差异让我们知道最终实际交了什么。它不能证明模型在哪一步察觉标签问题，也不能证明打印出来的数值经过独立验算。博客写了 12 步和最终通过，展示的只是节选；作者另说，检查尝试记录时感觉新版更常自纠、较少反复犯同样的错。未见尝试的抽样规则、自纠定义和逐代计数，不能把这个成功案例当作发生率的对照。

### 4.3 真正给分的是哪一个观察？

看[历史测试差异](https://github.com/scikit-learn/scikit-learn/pull/10297/files)中的 `test_ridge_classifier_cv_store_cv_values`，再与首版数据的测试字段核对。该题列出 **1 个 FAIL_TO_PASS 测试名、28 个 PASS_TO_PASS 测试名**。前一个测试内部又有两个形状断言：

| 输入 | 参照测试要求的 `cv_values_` 形状 | 排除的错误 |
|---|---|---|
| 5 个样本，单个分类目标，3 个正则化参数 | `(5, 1, 3)` | 只接受参数、没有存值，或把单目标维度挤掉 |
| 同样 5 个样本，3 个目标，3 个正则化参数 | `(5, 3, 3)` | 在多目标输入上仍只保留一个目标 |

**一个测试名不等于一个断言；两个断言也不等于两个得分点。** 还有一个小而实在的盲区：第二例目标数和参数数恰好都是 3，只看这个形状，交换这两条轴也看不出来。第一例能区分一般性的轴交换，但若只有多目标分支的轴序出错，第二例本身不够。它也没有按元素核对每个位置的值。要专门检验这一点，可以另设目标数与参数数不同的多目标例子，用独立的预期数值逐项比对。这是读者的检查设计，不是说提交确有这种错误。

[公开解决名单](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20241022_tools_claude-3-5-sonnet-updated/results/results.json)确实包括此题。作者所说的“成功”在这个意义上可以复核。它与通过开发者自己编写的小脚本、完整复刻历史 PR 中的文档修改、对所有合法输入都正确，是四种强度不同的结论。

## 5. 一道题如何变成一分，245 又如何变成 49%

[Verified 方法说明](https://openai.com/index/introducing-swe-bench-verified/)区分两类测试。FAIL_TO_PASS（F2P）是在未修复版本上失败、参考修复后通过的测试；PASS_TO_PASS（P2P）是在前后都通过的回归检查。前者追问目标行为有没有修好，后者追问原有行为有没有被破坏。要给整题一分，官方要求两组都满足，不是取两组通过比例的平均值。

这还要加上实现条件。在[2024 年 8 月的计分代码](https://github.com/SWE-bench/SWE-bench/blob/5b2d7ad95826be9756b7c408abcbbc75ada77ce5/swebench/harness/grading.py#L168-L207)里，先据每组被记为成功与失败的条目计算比例；组内计数为零时该比例按 1 处理，只有两组比例均为 1 才记完整解决。具体状态还要看[状态映射](https://github.com/SWE-bench/SWE-bench/blob/5b2d7ad95826be9756b7c408abcbbc75ada77ce5/swebench/harness/grading.py#L23-L31)和[归组函数](https://github.com/SWE-bench/SWE-bench/blob/5b2d7ad95826be9756b7c408abcbbc75ada77ce5/swebench/harness/grading.py#L105-L121)。这是同期可查的程序语义，不是 Anthropic 已公布了精确运行镜像和评分器哈希的意思。

从首版 500 行数据解析测试清单，可得 1,516 个 F2P 条目、60,143 个 P2P 条目，按题累加，不在全库跨题去重。F2P 每题最少 1 个、最多 438 个，有 345 题只有 1 个；11 题的 P2P 清单为空，新版 Sonnet 在其中解出 4 题。空回归清单没有提供“原有功能未受损”的积极证据，也不因此取消这道题的计分资格。清单长度不是测试实际运行数，不能据此算所有断言的通过率。单个 F2P 条目的 345 题里，新版解决 187 题（54.2%）；其余 155 题解决 58 题（37.4%）。更多检查可能意味着需求更复杂，不能据此认定删减测试就能提高真实修复能力。

### 5.1 对齐预测、状态与总题表

以下把首版题号和 10 月 22 日提交中的[预测文件](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20241022_tools_claude-3-5-sonnet-updated/all_preds.jsonl)、[状态文件](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20241022_tools_claude-3-5-sonnet-updated/results/results.json)、[提交汇总](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20241022_tools_claude-3-5-sonnet-updated/README.md#L5-L23)按题号连接。预测文件有 491 行、491 个不同题号，没有集合外题号。把空值或去空白后为空的补丁算作空补丁。

| 互斥状态 | 题数 | 核对办法 |
|---|---:|---|
| 无对应预测行 | 9 | 500 个题号减去 491 个出现过的题号 |
| 有行但补丁为空 | 5 | 这 5 题与前 9 题的并集，恰等于 `no_generation` 的 14 题 |
| 补丁非空，标记为无日志 | 3 | `no_logs` 与前两类、解决名单均无交集 |
| 补丁非空，既未标为无日志，也未列为解决 | 238 | 从 486 个非空补丁中扣掉 3 和 245，不把这一类统称为推理失败 |
| 列为解决 | 245 | `resolved` 中的 245 个不同 ID 均对应非空补丁 |

五行合计 500。正式分数是 **245/500 = 49.0%**；只看产生了非空补丁的题是 245/486 ≈ **50.41%**；进一步排除被标无日志的题是 245/483 ≈ **50.72%**。后两个数只描述条件子集。筛掉没有答案的题会奖励选择性作答；而且，剩下 483 题的环境也未必都正常。不能拿来替换排行榜成绩。

### 5.2 一份最终补丁，与一次内部尝试是否相同？

这件事有三份时间不同的证据，应该并排保存。

1. [2024 年 10 月模型卡 §2.2](https://assets.claude.com/c7822cdc35ad788ec87e14b3a9d45010f1f86c38.pdf#page=3)明确把 49.0% 称作 pass@1。[同日的榜单规则第 66 行](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/README.md#L66)要求每题只尝试、评测一次，特别指出不能先跑一遍，再只重做未解决的题。初版[提交元数据](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20241022_tools_claude-3-5-sonnet-updated/metadata.yaml)没有内部尝试次数这一栏。
2. [2025-05-13 的标注提交](https://github.com/SWE-bench/experiments/commit/8447fb6f048ffefbad11af21ce09494e3bfd4d35)在[这条记录](https://github.com/SWE-bench/experiments/blob/8447fb6f048ffefbad11af21ce09494e3bfd4d35/evaluation/verified/20241022_tools_claude-3-5-sonnet-updated/metadata.yaml)上加了 `attempts: 2+`。[当时的核对表第 31–39 行](https://github.com/SWE-bench/experiments/blob/8447fb6f048ffefbad11af21ce09494e3bfd4d35/checklist.md#L31-L39)把每题递交一份预测与系统内部如何产生它分开：若内部产生多个候选，再由独立模块在看不到官方判分的条件下选一个，归为 Best@k；这和把多个候选都拿去判分、任一个答对就给分的 pass@k 不同。
3. 预测文件能证明每个出现的 ID 只有一行，不能证明这行之前没有其他候选。文章讲了单条轨迹里的多轮编辑，没有交代一套可核实的候选池、选择器和每题重试次数。

稳妥写法是：**模型卡报告 pass@1，按每题最终提交计分；后加的尝试标签与对“只试一遍”的直读存在张力。** 无法仅凭这些材料还原每题预算。既不把 `2+` 当作恰好采样两次的证明，也不把 12 步理解成 12 次独立抽样。没有证据据此认定官方测试被用于择优。元数据中的 `verified: false` 或后来用于标示[提交复核](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/README.md#L169-L175)的 `checked`，也不是指这套题不属于 Verified。

### 5.3 实验环境本身也是变量

[首发 README 末尾](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20241022_tools_claude-3-5-sonnet-updated/README.md#L39-L40)明写一项后处理：准备环境造成的变更可能混入提交差异，尤其在 Sphinx 任务里，应用补丁时会出错；团队从补丁中移除了对 `tox.ini` 的变更。这一点在“短提示加两个工具”的概括中不明显，却影响怎样重建评分管线。没有处理前后的成对分数，不能量出它贡献了几分，也不能默认别家完全相同。

原文[Challenges](https://www.anthropic.com/research/swe-bench-sonnet#challenges)还列出四类限制。它们作用在不同的环节：

| 原文观察 | 需要什么额外记录才能量化 |
|---|---|
| 示范题用了 12 步，另有成功题耗费数百轮、超过 10 万 token，也有直到上下文用尽的情况 | 按全部任务列出输入、输出、工具反馈、计费、耗时和终止原因。成功案例的长尾不提供全体的均值、中位数或每解决一题的成本 |
| 有环境配置问题、安装补丁重复应用的情形 | 同一补丁在修复前后的评分结果以及人工归因。3 条无日志不等于恰好 3 题环境故障 |
| 模型自认已经完成，隐藏测试却没通过 | 独立审查需求、补丁与失败断言，区分局部修补尚未满足需求和合理替代实现遭误拒 |
| 此脚手架没有把保存或引用的图像作为可见视觉输入交给模型，绘图相关问题尤其困难 | 固定任务与预算，只改变视觉输入通道。Matplotlib 分数较低本身不能把损失归因于视觉能力 |

## 6. 三种比较：换模型、换系统、换一条看似相同的基线

### 6.1 原版 Sonnet 的 33 分，不能去榜上随便找一行

[博客结果表](https://www.anthropic.com/research/swe-bench-sonnet#results)和[模型卡表 2](https://assets.claude.com/c7822cdc35ad788ec87e14b3a9d45010f1f86c38.pdf#page=3)的精度不同。模型卡从左至右是新版 Sonnet 49.0%、3.5 Haiku 40.6%、原版 Sonnet 33.4%、Claude 3 Opus 22.2%、Claude 3 Haiku 7.2%。它们不是博客中同样五个栏目；博客插入了外部前纪录，并省去两款 Haiku。新版与原版之间应按细表写 **+15.6 个百分点**，不是从 49 和 33 推得精确的 16.0。

若原版成绩也是同一 500 题、每题一个二值结果，那么 33.4% 对应 167 题，净增 78。设两代都解决的题数为 `x`，只知道两边总数时，只能写出：

- 新版独有 `245 − x`，原版独有 `167 − x`，且 `0 ≤ x ≤ 167`。
- 最乐观的完全包含情形是新增 78、失去 0。另一极端是新增 245、失去 167。两者净差相同。

在[同期归档](https://github.com/SWE-bench/experiments/tree/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/)里，容易误用的一行是 [SWE-agent + Claude 3.5 Sonnet](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20240620_sweagent_claude3.5sonnet/results/results.json)：它的解决集合有 **168** 个 ID，即 33.6%，不是 167。脚手架和精确分数都对不上，不能拿这一行和新版配对后声称找到了模型卡的退步题。模型卡没有在表 2 旁给出那 167 个 ID；本文未定位到可可靠对应的同设置原版清单。

### 6.2 前纪录为什么有两条候选？

[模型卡第 3 页脚注 2](https://assets.claude.com/c7822cdc35ad788ec87e14b3a9d45010f1f86c38.pdf#page=3)给了日期和 45.2%，没有在脚注点名系统。10 月 22 日快照里，[Gru 的结果表](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20240824_gru/README.md#L7-L10)确为 226/500。工程帖 Results 正文的“前纪录”链接指向 Solver；同一快照里 [Solver 的 09-24 提交](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20240924_solver/README.md#L17-L21)为 227/500，另一条 [09-20 提交](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20240920_solver/results/results.json)只有 218/500。取最接近工程帖整数与链接的 09-24 提交，差 **3.6 个百分点**；按脚注数字与 Gru 比，差 **3.8 个百分点**。

两个结果都能四舍五入为博客的 45%。两个系统也都在当日提交快照里，却不是同一条记录。没有当时网页的精确排序或作者的进一步说明，不能只凭整数和链接把脚注的 45.2% 改成 45.4%，也不能声称博客已经唯一指定了 Gru。下面保留两种比较，并加入两条身份更清楚的对照。

### 6.3 用题号连接，能算出哪些交换？

固定 A 为 10 月新版 Tools + Sonnet。把每条结果的 `resolved` 去重，检查均在同一 500 题内。表中“未解”指未进入该提交的解决名单，包含没有交出可评分答案的题。每行四格都加回 500，不依赖各家如何描述其他失败类别。

| 对照 B（链接为原始解决清单） | B 解决 | 都解出 | 仅 A | 仅 B | 都未解 | A 净多解 |
|---|---:|---:|---:|---:|---:|---:|
| [Gru 08-24](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20240824_gru/results/results.json) | 226 | 179 | 66 | 47 | 208 | +19 |
| [Solver 09-24](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20240924_solver/results/results.json) | 227 | 187 | 58 | 40 | 215 | +18 |
| [Tools + Claude 3.5 Haiku](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20241022_tools_claude-3-5-haiku/results/results.json) | 203 | 169 | 76 | 34 | 221 | +42 |
| [OpenHands CodeAct 2.1 + 同版 Sonnet](https://github.com/SWE-bench/experiments/blob/f353999852cdb97b36bb58766d04043206a62f4c/evaluation/verified/20241029_OpenHands-CodeAct-2.1-sonnet-20241022/results/results.json) | 265 | 205 | 40 | 60 | 195 | −20 |

这四行回答的问题不同。与 Solver 的差距代表两套完整系统的更替；两者共有 187 个成功，另外 98 题的成败相反。在最短时间档，两者均解决 128 题，其中 113 题重合，各有 15 题只有一边解决。即使分档后看见一个平局，也不能推断两个系统可以互换。

Haiku 行在同一批归档、同名 Tools 框架中更接近模型对照。尽管低 8.4 个百分点，仍有 34 题是它独有的。OpenHands 行则固定了公开模型标识，系统得分反而高 4 个百分点，依然有 40 题只被原系统解决。现有证据能说明**只凭模型版本号不能确定系统分数**，不能说换一个编辑工具就能多解决 20 题。模型背后的实际采样设置、上下文管理、成本、重试与运行环境都没有在这个比较中逐项固定。

### 6.4 为什么还不能宣布“领先已获统计确认”

固定这份试卷和两份提交，差 18 题是精确的描述，无须靠置信区间才能成立。如果要把它外推为稳定的系统优势，配对关系就不可省略。举一个明确带假设的读者计算：对 Solver 那一行，假定所有不一致题之间相互独立，零假设下每道题哪一方独赢的概率都为一半。双侧精确 McNemar 检验等价于对 98 道不一致题算 `2 × Pr[Binomial(98, 0.5) ≤ 40]`，约为 **0.0854**；以 Gru 为对照则是 `2 × Pr[Binomial(113, 0.5) ≤ 47]`，约为 **0.0900**。

这不是作者的检验，也不是两套系统等效的证明。题目聚集于少量项目，可能共享模块、环境和失败原因；筛选不是对未来工作任务的简单随机抽样。一次公开提交也没有给出同题多次独立运行的波动。即使上述独立性假设成立，检验对象仍是系统之间的差异，不会自动变成模型权重或某条提示的因果效果。

## 7. 只改一道汇总规则，名次为什么会互换？

[首发报告按仓库给了分母和成功数](https://github.com/SWE-bench/experiments/blob/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/20241022_tools_claude-3-5-sonnet-updated/README.md#L9-L23)。我按题号中的项目名分组重算，并将 Gru 和 Solver 映射到同一批题。下列均为题数，不是各仓库的百分比。

| 项目 | 入选 | Tools + Sonnet | Gru | Solver 09-24 |
|---|---:|---:|---:|---:|
| astropy | 22 | 11 | 7 | 7 |
| django | 231 | 119 | 111 | 113 |
| matplotlib | 34 | 12 | 13 | 13 |
| seaborn | 2 | 0 | 0 | 1 |
| flask | 1 | 1 | 1 | 1 |
| requests | 8 | 4 | 5 | 5 |
| xarray | 22 | 12 | 11 | 10 |
| pylint | 10 | 3 | 2 | 4 |
| pytest | 19 | 11 | 9 | 10 |
| scikit-learn | 32 | 24 | 23 | 23 |
| sphinx | 44 | 13 | 18 | 10 |
| sympy | 75 | 35 | 26 | 30 |
| **总计** | **500** | **245** | **226** | **227** |

正式指标是每题等权。Django 一项就占 231/500 = **46.2%**。若改问“先等概率选一个项目，再在其中等概率选一题”，计算会变成先求每行成功率，再对 12 个项目取等权平均。结果是 Sonnet **48.37%**、Gru **45.45%**、Solver **50.35%**。原本落后 Sonnet 3.6 个百分点的 Solver 在这种假想任务分布下反超约 1.98 个百分点。

最值得检查的不是谁翻盘，而是**仅有两题的 seaborn**。Solver 多解其中一题，按正式权重贡献 0.2 个百分点；按项目等权贡献 `(1/2)/12 ≈ 4.17` 个百分点。作为敏感性检查，去掉这一行，剩余 11 个项目仍按项目等权，Sonnet 为 52.77%，Solver 为 50.38%，次序又换回来。去掉它不是推荐的新评分法。这说明宏平均会放大小样本的影响，并不天然更公平。实际使用者需要先决定自己的工作更像什么分布。

另一个容易漏掉的差异是：与 Gru 比，Sonnet 在 Sphinx 上少 5 题；与 Solver 比，Sonnet 又多 3 题。只写一句“相对前纪录提升”就会掩盖这个方向变化。前文提到的环境后处理使这里值得复查，但表里没有同一系统处理前后的结果，不能据此把项目差距归给它。

## 8. 留给复核者的版本卡与判断边界

**题表。** [2024-08-13 首次数据上传](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified/tree/39bc39abbbbb0b5e26ffa4a74500f685873e54b4/data)、[2024-12-02 版](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified/tree/a9e0332776d0c1d4fe6175cacf8cfcd4a988e540/data)和[2025-02-18 版](https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified/tree/c104f840cc67f8b6eec6f759ebc8b2693d585d4a/data)的 500 个题号完全相同。按 ID 比较基线提交、题目正文、测试补丁、创建时间和 F2P 字段，三版均一致。首版和 12 月版没有直接的难度列，本文由标注表连接，再用 2 月版复核。P2P 并非始终相同：首版与 12 月版一致，到 2 月版，`pylint-dev__pylint-7080` 的清单从 121 条减为 120 条，合计从 60,143 变成 60,142。该题在这次 Sonnet 归档里属于 `no_generation`。不能把后来的清单当成首发现场，也没有证据把这项变化算作一次得分修正。

**结果。** 配对表中的新 Sonnet、3.5 Haiku、Gru、Solver 均取自[同一份 10 月 22 日快照](https://github.com/SWE-bench/experiments/tree/82e38c046382cce0b4fb8a2a35c1d66990aeb5ee/evaluation/verified/)，不是从今天的榜单摘四个相似名称。OpenHands 取[10 月 30 日收录版](https://github.com/SWE-bench/experiments/commit/f353999852cdb97b36bb58766d04043206a62f4c)。若自行复核，先核对文件，再按题号连接，不按文件行序配对：

| 核对对象 | SHA-256 前 16 位 | 在本文中的用途 |
|---|---|---|
| 初版题表 Parquet | `e43d382299697127` | 全部分母及测试条目 |
| 原始标注 ZIP | `b9297c31f6c2ef71` | 三份标注、聚合规则及工时 |
| 新 Sonnet 的 `all_preds.jsonl` | `3822b89ed78c9291` | 491 行及分类器案例 |
| 新 Sonnet 的 `results/results.json` | `eb2b4bb8052434b3` | 245 题与两类缺失 |
| Gru、Solver 09-24 的同名结果文件 | `95842d1dc6f28915`、`8e85ffce6de89661` | 两种前纪录的配对比较 |

**后来复核了什么。** [OpenAI 2026-02-23 的后续审查](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)按另一个模型 o3 在 64 次运行中未能稳定解决的问题选择了 138 题，每题至少由六位工程师独立审阅，报告其中 59.4% 有实质性的测试或题意问题。该结果支持原文对隐藏测试局限的担心。它不是从 500 题中均匀抽样，更不是这次 Sonnet 的 255 个未解项；不能据此给 49% 加回某个“本来就该算对”的比例。

**最有信息量的下一项对照。** 如果要查明提升来自模型还是脚手架，应该在同一批普通维护任务上，把新旧模型分别装进两套固定脚手架。固定问题文本、起始版本、环境、判分器、候选数和预算，保留每次首个提交、最后提交和终止原因。按同一题配对报告净变化与双方独有项，按仓库看差异，并分开统计编辑被拒、运行环境失败、自测通过但正式测试失败以及整题解决。若新模型只在某一种编辑接口下特别占优，测到的是二者的配合；若只减少了接口报错而解决率不动，就不能把前者写成解决能力提高。

这篇文章真正可复用的经验，是把一项笼统的“编程能力”拆成可以分别检查的环节。分类器案例里，接口接收参数、给分类器提供合法标签、存下正确形状的结果，是三件不同的事。整张试卷上，产出补丁、补丁能被评测、评测通过、换一批任务仍占优，同样需要四份不同的证据。
