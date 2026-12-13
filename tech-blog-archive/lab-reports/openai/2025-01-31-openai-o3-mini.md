# OpenAI o3-mini：同名模型的 39% 和 61%，在比较什么？

> ID: MK-20261213-LR-281 · 版本：v3.0 · 创建：2026-12-13 · 更新：2026-12-13  
> OpenAI · 2025-01-31 · [发布原文](https://openai.com/index/openai-o3-mini/) · [同日系统卡入口](https://openai.com/index/o3-mini-system-card/) · [所链接的 37 页 PDF](https://cdn.openai.com/o3-mini-system-card-feb10.pdf) · [同日公开评测记录](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/README.md)  
> 模型发布精读。复核对象是公开材料中的通用推理、数学、常规软件工程、事实性和用户体验。风险专项不展开。文中另列公开数据重算、图像估读和假想例子，不代表新的模型实测。

**如果只想知道发布图里 o3-mini 高档的软件工程得分，答案既不是 39%，也不是 61%，而是 49.3%。** 前两个数在图下的说明和系统卡里，回答的是另外两个问题。

假如一名开发者看到 61%，打算给发布版配上相同工具，他最需要的那项结果反而不在表里：**发布候选版在那套工具下得多少分？** 原文给了发布候选版在 Agentless 下的分数，给了另一个检查点在内部工具下的分数，却没有把这两者交叉起来。图里多出来的 49.3% 也没有附上能把它对应到某个实验组合的说明。

不过，证据并没有停在“条件不同，不好比”。有三个问题可以动手算：

- 把 Agentless 的空补丁全部按失败计入，能不能把 39% 拉到 61%？**不能，只可能持平或更低。**
- 从 500 题剔除 23 题，会让一个真实公开提交的得分升还是降？我对一份独立的 o3-mini 提交重新计数，按题汇总从 **42.40% 升至 43.19%**；如果先算每个项目的通过率，再给项目等权，反而从 **38.81% 降至 38.78%**。变的是问题的权重，没有重新生成一行代码。
- 其他任务是否也只要认准“高档”就行？[LiveBench 原表](https://images.ctfassets.net/kftzwdyauwt9/7Ll5bnDVmWa7C3Ql7LPnSL/6cad42501d3b06b61a28cdad34ae6807/Model_Graphic_1_dark.png)中，高档平均值 **0.846** 大于所列的两个分项 **0.820、0.833**。无论怎样给两列分配非负权重，都算不出这个平均值。好在不依赖那个单元格，仍能判断部分相对优势。

这三件事对应三种不同的不确定性：计分规则可以推导，样本选择可以拿公开结果验证，实验条件缺失或表内不自洽则需要保留原值、收窄结论。

**阅读路线**　[发布与档位](#scope) · [三组 SWE 结果](#swe) · [逐题计分](#score) · [公开提交重算](#public) · [数学竞赛与科学题](#math) · [FrontierMath](#frontier) · [编程竞赛与补全](#code) · [公开评测代码](#eval) · [多语言算术](#mgsm) · [偏好和延迟](#human) · [取舍与证据卡](#use) · [独立复核](#audit)

<a id="scope"></a>

## 1. 这次发布把什么选择交给了用户？

2024 年 9 月，[o1-mini 的定位](https://openai.com/index/openai-o1-mini-advancing-cost-efficient-reasoning/)是把推理能力集中到数学和代码等领域，代价是对广泛事实知识的依赖不能太强。2025 年 1 月的 [o3-mini 发布](https://openai.com/index/openai-o3-mini/)往前走了一步：用户除了换模型，还能为同一个型号选择推理投入。2024 年 12 月是预告；这里读的是 1 月 31 日正式开放时的说法，不是对今天产品的建议。

| 发布时的变化 | 解决什么问题 | 没有由此确定的事 |
|---|---|---|
| 开发者可选 low、medium、high；当时 ChatGPT 默认 medium，付费用户还可选 high | 一道难题可能值得在一份答案内花更多计算；简单请求可能先要快 | 三档不是公开的固定秒数、固定词元数，也不是分别抽 1、2、3 份答案 |
| 支持函数调用、结构化输出、开发者消息、流式返回；首批面向部分 API 使用层级 3–5，覆盖 Chat Completions、Assistants、Batch | 让模型输出可被应用接收，应用也可以把外部结果送回模型 | 有接口不代表某次评测给了工具，更不代表每题都用了工具 |
| ChatGPT 试接搜索，免费用户可以体验推理；Plus、Team 从旧模型每日 50 条到新模型 150 条，Pro 当时宣告两档不限量 | 改变谁能用、能用多少次 | 消息额度变为原来的三倍不等于单题便宜三倍；搜索原型不等于基准联网 |
| 不接受视觉输入 | 明确当时的输入边界 | 不可把后来 o3 的读图或图像处理结果移植过来 |

这里至少有四个需要分开的选择。第一，**一份作答内部想多久**，可能影响规划、校验与修正。第二，**同一题另起多少份作答**，增加发现正确候选的机会。第三，**看见什么反馈**，例如拿到计算结果后能否修正原假设。第四，**如何选出最终答案**，是直接交一份、看哪份最常出现，还是有外部判题器帮忙。只有第四步真的可用，找到过正确候选才可能转化为交付。这是本文的分析框架，不是作者公布的模型架构。

[系统卡第 1–2 页](https://cdn.openai.com/o3-mini-system-card-feb10.pdf#page=1)把 o 系列训练概括为用大规模强化学习学习推理，对同一基础模型的近最终版和发布版则提及后训练上的小幅调整。它没有给出参数量、训练数据配方、逐档奖励函数、每题计算量或严格控制其他变量的训练消融。因此，“高档在某表更好”支持的是**推理时可选配置具有实际差异**；它本身不能解释训练中哪种机制带来了差异。

### 单价、一次请求与一次解题

[模型档案](https://developers.openai.com/api/docs/models/o3-mini)列出快照 `o3-mini-2025-01-31`、20 万上下文窗口、10 万最大输出词元；两个上限不是两份可独立花完的额度。页面历史计价栏列每百万输入、缓存输入、输出词元分别为 1.10、0.55、4.40 美元。[推理词元说明](https://developers.openai.com/api/docs/guides/reasoning/)明确不可见的推理也计入输出。这里把这组价格当作算例系数，不假定 1 月所有评测都按这一价格结账。[停用表](https://developers.openai.com/api/docs/deprecations/)将别名与该快照的停止服务日列为 2026-10-23；下文以归档复核为主。

若一次任务共有 2,000 个未缓存输入词元，500 个可见输出和 1,500 个推理词元，忽略其他计费项，则输入 0.0022 美元，输出 0.0088 美元，共 **0.0110 美元**。只看屏幕上的答案会算成 0.0044 美元。若可见长度不变而推理增至 4,000，费用变成 **0.0220 美元**。多步工具任务还得把各次请求的输入、回传和输出分别加起来。三个长度是教学假设，不是发布页的实测用量。原文末尾的“自 GPT-4 起每词元降价约 95%”没有给这几种任务的调用轨迹，不能代替每个成功任务的成本。

<a id="swe"></a>

## 2. 软件工程：同一页上有三组高档结果

### 2.1 先看究竟在修什么

[SWE-bench Verified 的构建说明](https://openai.com/index/introducing-swe-bench-verified/)与[系统卡第 27 页示意图](https://cdn.openai.com/o3-mini-system-card-feb10.pdf#page=27)给出了任务结构。输入是某个时间点的代码库和用户报告的问题，输出是修改补丁。评测方在隔离的任务环境里应用补丁，检查两组规定的测试：

- **FAIL_TO_PASS**：原先失败的目标情形能否变为通过？检查要求的功能有没有做成。
- **PASS_TO_PASS**：本来通过的既有情形能否继续通过？检查有没有引入被这些测试捕捉到的回归。

例如给日期格式化函数补上闰日支持，既要让 2 月 29 日能格式化，也要让普通日期的旧行为不变。即使两组测试都通过，也不意味着所有时区、所有语言或所有边界日都正确。这是解释判分的例子，非题库原题。

系统卡明确指出，**事先不把最终判分用的正确测试交给模型**。这与工具环境允许在工作时检查代码并不矛盾。自己构造的小例子能帮助纠错，却未必覆盖最后决定得分的条件。所以“做四份，只要有一份过隐藏测试就算”衡量的是带有事后选择能力的系统，并非模型当场能交出的单份结果。

### 2.2 三行，不要拼成一条从 39 到 61 的进步曲线

| 证据位置 | 同标 o3-mini high 的读数 | 确认到的协议 | 仍不能认定 |
|---|---:|---|---|
| [1 月发布页软件工程原图](https://images.ctfassets.net/kftzwdyauwt9/7qXQkUfq6g3cjbUiHOlIWo/78250064b8a94742ba474f80ccf73c6f/SWE_dark.png) | **49.3%** | 纵轴 Accuracy，题集标 477；同图 low 40.8、medium 42.9，o1-preview 41.3、o1 48.9 | 具体检查点、脚手架、每题几次、空结果规则，以及是否与下两行共享运行 |
| [系统卡 §5.7.2，第 27–28 页](https://cdn.openai.com/o3-mini-system-card-feb10.pdf#page=27)，Agentless 1.0 | **39%** | 发布候选、图中 Post；每题给 5 次机会，按题对非空补丁取通过比例，全部空则该题记 0 | 不能当成从头跑一次、无论有无输出都计入的成功率 |
| [同节第 28 页](https://cdn.openai.com/o3-mini-system-card-feb10.pdf#page=28)，内部工具框架 | **61%** | 非最终检查点，支持迭代编辑、调试；每题平均 4 次试验估计 pass@1 | 不是发布候选换用工具的受控结果，也不是从 4 份里挑最好的 |

“高档”是[发布正文软件工程段](https://openai.com/index/openai-o3-mini/)对后两项补充数据的说明；卡本身的柱标签是 Pre、Post、tools，并不是 low、medium、high。卡第 2 页给了默认检查点口径，第 8 页提示除非另有说明，Post 指截至 1 月 31 日的最终检查点；第 28 页偏偏就给 tools 写了例外。**不能把非最终版自动认成 Pre，也不能把“略有不同”解释成差异已被实验证明小于某个分数。** 官网标发布日期 1 月 31 日，当前所链 PDF 文件名含 `feb10`；本文不把文件名当勘误记录，也不声称见到了首日每个历史版本。

[Agentless 原论文 v1，图 1](https://arxiv.org/html/2407.01489v1)中的思路是逐层缩小改动范围：先从项目结构找可能相关的文件，再从声明定位类和函数，最后才让模型处理局部代码。即使模型会改某个函数，如果上一阶段没把正确位置选进来，后面的生成也可能没有用武之地。内部框架的不同点在于允许模型根据中间反馈继续调整。它可能挽救早期定位错误，也可能增加无效操作。**这是两种可解释的作用路径，不是这次实验逐项测出的贡献。** 论文描述算法家族，1 月卡才是这次实际计分的依据。

### 2.3 与 o1 比，结论随表改变

系统卡第 28 页图中从左到右为 GPT-4o 31%、o1-preview 41%、o1 48%、o1-mini 35%、o3-mini Pre 40%、Post 39%、tools 61%。前六根都按卡中的 Agentless 规则。在这个相对齐整的比较里，Post 比 o1-mini 高 4 个百分点，比 o1 **低 9 个点**。若拿 tools 与 o1 的 48% 相减，会得到 **高 13 个点**，但这次还换了系统。

再看公司后来怎样复用这几组数：

| 日期、材料 | o3-mini | o1 | 怎么读 |
|---|---:|---:|---|
| 1 月 31 日 [发布图](https://images.ctfassets.net/kftzwdyauwt9/7qXQkUfq6g3cjbUiHOlIWo/78250064b8a94742ba474f80ccf73c6f/SWE_dark.png) | 49.3 | 48.9 | 同图高 0.4 点，medium 则低 6.0 点 |
| 2 月 27 日 [GPT-4.5 发布表](https://openai.com/index/introducing-gpt-4-5/) | 61.0 | 未列 | 带星号，脚注明确是内部最佳表现，不是声称每个开发者都能复现 |
| 4 月 14 日 [GPT-4.1 附录 Coding，脚注 2](https://openai.com/index/gpt-4-1/) | 49.3 | 41.0 | 均标 high；差 8.3 点。正文的复现说明指向 GPT-4.1 的配置，不能反推 o3-mini 的全部参数 |
| 4 月 16 日 [o3 / o4-mini 发布图 Coding](https://openai.com/index/introducing-o3-and-o4-mini/) | 49.3 | 48.9 | 又是 0.4 点。脚注说明 256k 上下文对两款新模型的影响，没有给旧 o3-mini 做同样的对照 |
| 同日[系统卡 PDF 图 19](https://cdn.openai.com/pdf/2221c875-02dc-4789-800b-e7758f3722c1/o3-and-o4-mini-system-card.pdf#page=25)、[网页版 §5.4.2 图 22](https://deploymentsafety.openai.com/o3/swe-bench-verified-n477) | 61 | 48 | 文字分别对应内部工具和 Agentless；是同一份卡的两种呈现，不算重复验证 |

单位为百分数。在 4 月两张发布表里，o3-mini 的展示值没动，领先幅度却从 8.3 变回 0.4，**全部 7.9 点算术变化来自参照列**。这不能证明 o1 权重两天内突然变化，也不能证明 o3-mini 运行完全相同。相同的旧数字可能只是被复用。跨报告比较之前，基线也必须有版本和运行条件。

<a id="score"></a>

## 3. 39% 的分母：空补丁怎样影响估计？

设第 $i$ 道题的 5 个机会里有 $m_i$ 个非空补丁，其中 $s_i$ 个通过；题数 $N=477$。[系统卡中的 Agentless 规则](https://cdn.openai.com/o3-mini-system-card-feb10.pdf#page=27)对应

$$
a_i=\begin{cases}s_i/m_i,&m_i>0,\\0,&m_i=0,\end{cases}
\qquad A=\frac{1}{N}\sum_i a_i.
$$

这个平均有两层。外层**保留所有题、每题权重相等**；内层才把该题的空结果排除。既不是把答不出的题整题删掉，也不是把所有题的非空补丁堆在一起算一个比例。

| 假想题 | 非空数 | 通过数 | 卡的题分 | 五个机会全部计入 | 五次中是否至少成功一次 |
|---|---:|---:|---:|---:|---:|
| 甲 | 1 | 1 | 1 | 0.2 | 1 |
| 乙 | 5 | 1 | 0.2 | 0.2 | 1 |
| 丙 | 0 | 0 | 0 | 0 | 0 |
| 三题等权平均 | | | **40.0%** | **13.3%** | **66.7%** |

若把全部非空补丁混算，又是 2/6，即 **33.3%**。四种数字来自完全相同的作答。按题计分承认甲和乙各代表一个用户问题；混算则把能连续交五份补丁的乙赋予五倍权重。

### 3.1 一个有方向的结论

在不重跑、不替换样本的条件下，若把空结果当失败，分数变成

$$
U=\frac{1}{N}\sum_i\frac{s_i}{5}
=\frac{1}{N}\sum_i\frac{m_i}{5}a_i,\qquad
A-U=\frac{1}{N}\sum_i\left(1-\frac{m_i}{5}\right)a_i\ge0.
$$

只要题目有得分，它就至少有一个非空结果，所以 $A/5\le U\le A$。将 39% 暂作精确值，得到极宽的 **7.8%–39%** 代数范围，而不是可能性相同的置信区间。下沿对应“凡得分的题都只交出一份非空补丁”这类极端情形。官方没有给 $m_i$ 的分布。

这同时驳倒两种解释。第一，若保留 tools 的四次平均，只把 Agentless 空补丁改判为失败，**22 点距离只会不变或扩大**。第二，即使有人给出全部空补丁的平均比例，通常也不能把 39% 直接乘以整体非空率。还要知道空补丁是否集中在本来就很难过测的题上，即上式两个因子的相关性。这里算的是同一批五个机会的重计分，不是估计让用户独立重新提交五次的产品行为。

### 3.2 477 乘百分数，不一定等于“修好的工单数”

假设每题只留一个二值结果，图上百分数四舍五入到一位小数。要显示 49.3%，整数 $c$ 必须满足 $49.25\le100c/477<49.35$。唯一解是 235。把同一个检验施加到[整张发布图](https://images.ctfassets.net/kftzwdyauwt9/7qXQkUfq6g3cjbUiHOlIWo/78250064b8a94742ba474f80ccf73c6f/SWE_dark.png)：

| 显示值 | 41.3 | 48.9 | 40.8 | 42.9 | 49.3 |
|---|---:|---:|---:|---:|---:|
| 相容的单轮通过题数 | 197 | 无 | 无 | 无 | 235 |

例如 233/477 为 48.847% 左右，显示 48.8%；234/477 已是 49.057% 左右，显示 49.1%。**整张表不能由同一条“477 题各跑一次再按通常规则舍入”的说明解释。** 所以虽然最后一格碰巧能写成 235/477，仍不应报道“恰好修好 235 个问题”。重复试验、不同加权或展示处理均可能影响小数，单凭这些数字选不出真因。

tools 一行若每题确有四个等权二值结果，分母将是 $477\times4=1,908$ 个“题 × 试验”。四舍五入到 61% 对应 **1,155 至 1,173** 次通过。哪怕取下沿，若把成功尽量集中，每题最多用掉四次成功，至少也有 289 题曾成功过；若尽量分散，完全可能 477 题都曾成功过。**这是与汇总分相容的覆盖范围，绝不是另一个已测的 pass@4。** Agentless 不能照搬这个反推，因为不同题分母可从 1 到 5 变化。

[系统卡第 8 页](https://cdn.openai.com/o3-mini-system-card-feb10.pdf#page=8)还说明，其 pass@1 区间的默认做法是固定题集、重抽模型尝试。它回答“仍然考这些题，换一批作答会波动多少”，并不充分覆盖“另换一批项目会怎样”。几次都答对或都答错时，重抽尝试的波动还可能过小。这段通则也不能替发布页没有单独标注的 0.4 点优势补出显著性。

### 3.3 差了 22 点，连工具效应的符号都没被锁定

把发布候选记作 $L$，另一检查点记作 $E$，Agentless 和内部工具分别记作 $A,T$。即使先假装计分已完全相同，也只知道对角线：

| 检查点 | $A$ | $T$ |
|---|---:|---:|
| $L$ | 39 | ？ |
| $E$ | ？ | 61 |

需要估的量是 $S(L,T)-S(L,A)$。观测到的量可以拆成

$$
61-39=\underbrace{S(L,T)-S(L,A)}_{\text{发布版换框架}}
+\underbrace{S(E,T)-S(L,T)}_{\text{工具环境下换检查点}}.
$$

若未知格是 56，第一项为 +17；若是 38，第一项为 −1。两个假设都与已知两格相容；后一个要求较大的跨检查点差，**只用来证明逻辑上未识别，并非声称两种情形同样可能**。若另有证据把第二项的绝对值限制在 5 点以内，第一项才会被压在 17 至 27 点之间。原文没有这样的数值约束，实际还多了计分和预算差异。

<a id="public"></a>

## 4. 真正把 500 改成 477：给同一份公开提交重算一次

### 4.1 哪 23 项，为什么少？

“Verified”本身已经过选择。[2024-08-13 的构建报告](https://openai.com/index/introducing-swe-bench-verified/)说明，先随机抽 1,699 项，检查描述是否充分、测试是否错杀合理方案等。每项由三人单独标注，取最严重等级；在合格样本里尽量保留预估需 1–4 小时和超过 4 小时的任务，再抽样补够 500 项。这不是按真实工单到达频率抽样。

1 月材料只给出内部环境验证过的固定 477 项。[4 月 14 日附录脚注 2](https://openai.com/index/gpt-4-1/)进一步列出 23 个运行不了的编号。它们分属八个项目，Matplotlib 7 项、Sphinx 4 项、Astropy 和 Pylint 各 3 项、Django 和 pytest 各 2 项、Requests 和 scikit-learn 各 1 项。**下面将这张公开清单用作可重复的删题规则**，不声称已经逐个核对过 1 月内部运行日志。

先做一个不依赖模型的最坏情况检验。若两个系统确实在同一 477 项上，现有每题分数不变，新增 23 题每题分差在 −1 与 1 之间，则完整集上的差满足

$$
\frac{477d-23}{500}\le d_{500}\le\frac{477d+23}{500},
$$

其中 $d$ 是 477 项上的差，用 0 到 1 刻度。把 61% 与 39% 当作舍入到整点的展示值，$d$ 约在 0.21 至 0.23 之间，则完整集的差保守地落在 **15.434 到 26.542 个百分点**。单是补回 23 项不足以翻转这两套已评分系统的顺序。反过来，同图高档与 o1 的差只有 0.4 点，若暂按精确数算，现有优势只有 $477\times0.004=1.908$ 个题分，新增题中净输两个完整题分就足以反转。这个界限没有让两种脚手架变得可比，只隔离了样本覆盖这一项。

### 4.2 独立数据：Agentless Lite，不是卡里的 Agentless 1.0

[SWE-bench 公开榜](https://www.swebench.com/)中有一份日期为 2025-02-14 的 **Agentless Lite + O3 Mini**。它特别适合检验删题对结果的影响，因为[归档结果](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20250214_agentless_lite_o3_mini/results/results.json)能逐项对应到编号，而不是只有百分数。我只用公开任务 ID 与状态汇总，不读取运行轨迹来替厂商猜设置。

[提交说明](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20250214_agentless_lite_o3_mini/README.md)写的是用向量检索找到靠前的五个文件，基于这些文件提出修订，未形成有效补丁时可重试。说明页同时勾选 pass@1，而[元数据](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20250214_agentless_lite_o3_mini/metadata.yaml)把系统尝试次数列作 2+，榜单对推理档位留空。这里很可能涉及“提交一份供评分的结果”和“为获得这一份而发起的调用次数”两种单位；没有逐次记录，不能把这个解释升级为确证，更不能把它当作 high 单次调用的独立复现。

为防止把缺失 ID 都当成失败，我先取同一版本归档中两份有完整 `generated` 列表的历史提交，[清单甲](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20231010_rag_gpt35/results/results.json)、[清单乙](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20240402_rag_claude3opus/results/results.json)各有 500 个不同 ID，集合完全相等。只借用它们核对题号，不借用两份旧模型的成绩。23 个排除项、Lite 的 212 个通过项和 10 个未生成项都在这个集合中；再将项目计数与[归档分项目表](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20250214_agentless_lite_o3_mini/results/resolved_by_repo.json)逐项核对。

| 项目 | 500 集：通过 / 题数 | 删去：通过 / 题数 | 477 集：通过 / 题数 |
|---|---:|---:|---:|
| Django | 119/231 | 2/2 | 117/229 |
| SymPy | 28/75 | 0/0 | 28/75 |
| Sphinx | 17/44 | 1/4 | 16/40 |
| Matplotlib | 5/34 | 0/7 | 5/27 |
| scikit-learn | 15/32 | 0/1 | 15/31 |
| Astropy | 4/22 | 0/3 | 4/19 |
| xarray | 8/22 | 0/0 | 8/22 |
| pytest | 8/19 | 1/2 | 7/17 |
| Pylint | 3/10 | 2/3 | 1/7 |
| Requests | 4/8 | 0/1 | 4/7 |
| seaborn | 0/2 | 0/0 | 0/2 |
| Flask | 1/1 | 0/0 | 1/1 |
| 总计 | **212/500** | **6/23** | **206/477** |

“删去”一栏是两个计数，0/0 表示该项目未删题，不是计算 0 除以 0。被删项的通过率 6/23 约为 26.09%，低于总体，因此删后得分上升约 **0.79 个百分点**。10 个未生成项一个都没被删；若有人又悄悄把这 10 项从原分母剔掉，数字会变成 212/490 ≈ 43.27%。这是另一种删法，**也不等于**系统卡按题、按非空尝试条件化的办法。

为什么项目等权反而略降？Pylint 失去的是 3 项中的 2 个成功，项目内从 30% 降到 14.29%；Matplotlib 删掉 7 个未解项，从 14.71% 升到 18.52%。按题算，Django 占原来的 46.2%；按项目算，每个项目都只占十二分之一，甚至只考 1 题的 Flask 也一样。项目等权的两个结果 **38.8097% 与 38.7793%** 相差太小，不值得讨论优劣，值得讨论的是方向为何会变。选择哪个分母，取决于你关心随机抽一张工单，还是先等概率抽一个项目再抽工单。

这一重算没有得到 OpenAI 那三组分数的逐题记录，也没有给出它们的“纠偏系数”。独立提交在 23 项中确能通过 6 项，恰好说明“在某套基础设施上跑不了”不是“题目本身无解”。

### 4.3 通过测试还是一个代理指标

[2026-02-23 的后续审查](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)挑的是 **o3** 在 64 次独立运行中未能稳定解决的 138 题，既不是 o3-mini 的失败集，也不是 500 题的随机子样本。每题至少 6 名工程师独立审查，标出问题后另有复核。报告称其中 59.4% 有实质问题，包括测试过窄、要求超出题意等。这对读取历史榜单的意义在于提醒我们：**技术上可运行、测试可通过、用户需求真正得到满足，是三件事**。不能把 59.4% 套到全部 500 题、那 23 项，或任一模型的失败数上去反算“真实正确率”。

<a id="math"></a>

## 5. AIME 与 GPQA：同一根柱子的顶部和底部可能在答不同的问题

### 5.1 先找数字来自哪一层

发布页的图像文件给了柱顶数字，英文网页又给图片附了替代文本（HTML 的 `alt` 属性）。读屏、网页检索和看图可能因此得到不同答案。我核对了页面实际绑定的图，还把高档数字所在区域的亮、暗两版图片做了像素比对：以透明度大于 127 区分前景，四处数字的轮廓在两版中一致。以下差异不是网站主题不同造成的。

| o3-mini high | 1 月可见图标注 | [同页英文替代文本](https://openai.com/index/openai-o3-mini/) | [2 月 GPT-4.5 表](https://openai.com/index/introducing-gpt-4-5/) | [4 月 o3 / o4-mini 图](https://openai.com/index/introducing-o3-and-o4-mini/) |
|---|---:|---:|---:|---:|
| [AIME 2024](https://images.ctfassets.net/kftzwdyauwt9/6QqS9B4VGe9u0Ie8orGTSh/ddfe26eea91f49343a5352ebafd8a13a/Competition_Math_dark.png) | 87.3% | 83.6% | 87.3% | 87.3% |
| [GPQA Diamond](https://images.ctfassets.net/kftzwdyauwt9/1v4bYAQrno7i1skzuhczrA/a533162d891cca5df2909893052d9c54/GPQA_dark.png) | 79.7% | 77.0% | 79.7%（表写 GPQA） | 77.0% |
| [Codeforces](https://images.ctfassets.net/kftzwdyauwt9/46E4wG75ZkraLCbknEgUM6/938e8d3d8803f6561e09da1d8209c1c2/Competition_Code_dark.png) | 2130 | 2073 | 未列 | 2073 |
| [SWE-bench Verified](https://images.ctfassets.net/kftzwdyauwt9/7qXQkUfq6g3cjbUiHOlIWo/78250064b8a94742ba474f80ccf73c6f/SWE_dark.png) | 49.3% | 48.9% | 61.0%（内部最佳） | 49.3% |

这里的“1 月”指页面署期，不是有逐日网页快照证明这些字节从首日就未修改。GPQA、Codeforces 的替代文字恰好和 4 月图相同；SWE 的 48.9 恰好同图也出现过，但在 o1 那根柱上。**能核实的是不同位置写了不同的数，不是为何不同。** 我用图面标注回答“这张图报告什么”，用明确标出的协议回答“能否比较”，不把替代文本、图面、后发图当成三次独立实验，更不挑最高值拼一张榜。

### 5.2 AIME：给一道题更多思考时间，与给它更多选票

[美国数学协会对 AIME 的说明](https://maa.org/maa-invitational-competitions/)规定一卷 15 题，答案是 0 至 999 之间的整数。这个设计让自动比对最终答案很直接，也让“结果对了”和“证明没有错”可以分开。后者需要另一种审阅。

[发布图](https://images.ctfassets.net/kftzwdyauwt9/6QqS9B4VGe9u0Ie8orGTSh/ddfe26eea91f49343a5352ebafd8a13a/Competition_Math_dark.png)横轴依次为 o1-preview、o1、o1-mini、o3-mini 的低中高三档，柱顶依次 **56.7、83.3、63.6、60.0、79.6、87.3**，纵轴为百分数。原文说明灰色阴影是 64 样本共识。前两柱能看到分层；三根黄色柱没有同样的分层，发布页没有为每根黄柱另列样本数和计分脚本。不要把六个柱顶统一改名为 pass@1。

为什么特别警惕前两根？[2024 年 9 月的 o1 技术说明附录 A](https://openai.com/index/learning-to-reason-with-llms/)恰好把这两个数列在 cons@64 行，在 pass@1 行另列 o1-preview 44.6%、o1 74.4%。**同一个 79.6%，若以 83.3 为参照，差 −3.7 点；若以 74.4 为参照，差 +5.2 点。** 这是参照口径的敏感性分析，不是说 9 月份的运行一定就是 1 月图的下半根柱。另一个警示是[早期 o1-mini 自己的发布页](https://openai.com/index/openai-o1-mini-advancing-cost-efficient-reasoning/)写 AIME 70.0%，而此处同名旧模型标 63.6%。后发图换了参照数，不足以诊断旧模型退步。

三根黄柱的标签则有明确的顺序：低转中 +19.6 点，中转高 +7.7 点。**数值应读标签，不应按柱高量未标的分界。** 我在 1,284 × 964 的原始深色 PNG 上测得三根黄柱上沿的纵坐标约为 333、177、71 像素。第一段高差 156 像素对应 19.6 点，第二段 106 像素却只对应 7.7 点，得到 7.96 和 13.77 像素/点，两段不符合同一线性比例。即使每条边缘误差 2 像素也解释不了。这只说明几何高度不宜二次估分，不会自动判定标注值或真实模型结果错误。

### 5.3 为什么把 87.3% 说成“30 道中了 26 道”会误导？

即便按两套各 15 题来想，26/30 是 86.67%，27/30 已到 90%。按一套或两套每题一个最终二值结果，都舍入不出 87.3%。**公开图能排除某些简单计法，却不足以唯一恢复作者跑了多少轮。**

做一个纯算术实验：假设 30 题各有 64 份回答，总共 1,920 份，其中 1,676 份正确，汇总单答率显示为 87.3%。把每题的错误答案都设为同一个错误整数，不会出现分票和平局：

| 构造 | 每题正确票数的分布 | 汇总正确票数 | 每题多数表决后的正确题数 |
|---|---|---:|---:|
| 错误分散 | 26 题各 56 票，4 题各 55 票 | 1,676 | 30/30 |
| 错误集中 | 7 题各 31 票，13 题各 63 票，10 题各 64 票 | 1,676 | 23/30 |

同样的汇总单答率，投票后可能是 100%，也可能只有 76.7%。若错误答案还能分散到很多不同整数，**哪个答案最常出现**和**是否超过半数**也不总相同。发布页的 64 票标注属于灰色部分，上表只是展示为什么没有逐题答案分布就无法替黄色柱补一个共识成绩。

### 5.4 GPQA Diamond：“中档匹配 o1”是哪种意义上的匹配？

[图面](https://images.ctfassets.net/kftzwdyauwt9/1v4bYAQrno7i1skzuhczrA/a533162d891cca5df2909893052d9c54/GPQA_dark.png)上 o1-preview、o1、o1-mini 分别为 78.3、78.0、60.0，o3-mini 三档为 **70.6 → 76.8 → 79.7**。发布概要说中档接近 o1，分段强调高档接近 o1。相对 o1 图顶的 78.0，一个低 1.2 点，一个高 1.7 点，作为宽泛形容可以同时成立；没有预先规定的等效界值和配对误差，就不能写成统计等效。前两根旧柱也分层；[o1 附录 A](https://openai.com/index/learning-to-reason-with-llms/)的对应 cons@64 恰为 78.3、78.0，pass@1 则为 73.3、77.3。这里不靠视觉猜下段具体值。

[GPQA 作者表 2](https://arxiv.org/html/2311.12022v1)中 Diamond 有 198 道，公开评测文件的行数也是 198。若每题只判一次、每题等权，76.8% 可以由 152/198 得到，而 70.6% 和 79.7% 都无法按一位小数得到。这正是要去读实现的原因：

- [OpenAI 同日结果表](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/README.md)另报低、中、高 **67.6、74.9、77.2**，o1 为 75.7；这里中档低 0.8 点、高档高 1.5 点。三档比 1 月发布图分别低 3.0、1.9、2.5 点，甚至发生在同一发布日期附近，不能只用“几个月后模型换了”解释。
- [评测入口](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/simple_evals.py#L117-L145)在完整运行时传入 10 次重复；[GPQA 评测类](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/gpqa_eval.py)自己默认 4 次，但入口覆盖了它。整套默认路径所以是 **198 个题目、1,980 条作答位置**。重复后用固定随机种子重排四个选项，解析答案字母，逐条计分后取平均，不是给每题做十票表决。重复也没有把题目难度的独立样本增至 1,980。
- 结果表脚注 9 明说 o3 系列的 GPQA 答案解析正则有调整。格式解析会影响计分，但没有固定同一批回答并用两套解析器重评，不能把上述差距全归给正则。公开程序是可检查的参照路径，不是 1 月每根柱子的原始运行记录。

<a id="frontier"></a>

## 6. FrontierMath：一张无工具表、一段有工具的暂定结果

AIME 常给短整数，FrontierMath 试图把自动核验推进到更困难的数学对象。[基准论文 §2.2](https://arxiv.org/html/2411.04872v1)说明，除数字外，可用符号表达式、矩阵等可程序核验的对象作答。这使研究级难度的部分任务也能批量判分，但**评测端能用程序验答案，不等于作答端被允许执行程序**；核验最终对象也不等于审完了一份一般证明。

[1 月无工具、无计算器表](https://images.ctfassets.net/kftzwdyauwt9/28oFRyCbGjqPaQ41vAuBss/2381d966dae55d54dd5b9d85ffe24b47/Frontier_Math_dark.png)给了三个不同的机会预算。下表单位均为百分数：

| 模型 | pass@1 | pass@4 | pass@8 | 后四次带来的额外覆盖 |
|---|---:|---:|---:|---:|
| o3-mini high | 9.2 | 16.6 | 20.0 | +3.4 点 |
| o1-mini | 5.8 | 9.9 | 12.8 | +2.9 点 |
| o1 | 5.5 | 10.0 | 12.8 | +2.8 点 |

按[常用 pass@k 定义与估计式](https://arxiv.org/pdf/2107.03374#page=3)，它问的是随机取 $k$ 份候选，至少一份正确的概率。在一道题的 $n$ 份候选中有 $c$ 份正确，不放回选 $k$ 份，全部选错的比例是 $\binom{n-c}{k}/\binom{n}{k}$。取补集，再对题目平均。这个估计只需知道哪些候选正确；部署时要从八份中认出对的那一份，却需要一个足够可靠的判别器。**这不是多数投票，也不等于同一个解答经过八轮反馈修订。** 发布页没有列原始 $n,c$ 或证实采用了这一具体估计器。

三个值得带走的量：

1. 在相同的无工具表里，o3-mini high 对 o1-mini 的优势从单次 **3.4 点**增加到八次 **7.2 点**。但把 o3-mini high 的一次 9.2% 和 o1 的八次 12.8% 对比，排序立刻不同。比较必须同时报候选预算。
2. 如果四次和八次是同一分布下的嵌套机会，前四次全错后，后四次至少对一次的条件概率估计为 $(0.200-0.166)/(1-0.166)\approx4.08\%$。多四个候选的边际收益比最初四个小得多。不要把 3.4 点直接说成“剩余难题有 3.4% 被解决”。
3. 如果每题每次都独立且成功率一律为 9.2%，四次应约为 **32.03%**，八次约 **53.80%**，都远高于图面。差距不一定说明重复采样彼此影响。即使给定题目后各次独立，只要各题成功率 $p_i$ 不同，$1-(1-p_i)^k$ 对 $p_i$ 是凹函数，逐题求覆盖再平均就不超过先平均再代公式的值。容易题反复被解出，难题多试几次仍然困难。

这个解释还能受一次数值约束。在“相同题池、同一采样策略、按题条件独立”的模型里，令 $q_i=(1-p_i)^4$。从四、八次的全错率得 $E(q_i)=0.834$、$E(q_i^2)=0.800$，所以 $\mathrm{Var}(q_i)\approx0.1044$。这是**假设成立时所需的题间异质性**，不是直接量到了真实相关系数。发布表的估计误差、不同抽样方式或共享失败路径也可能影响结果。

再看[紧挨表格的文字](https://openai.com/index/openai-o3-mini/)：在提示使用 Python 的条件下，高档首次尝试总体 **超过 32%**，T3 难题中 **超过 28%**，两项都被作者标为暂定。这里的 32% 与上面那个同质模型算出的 32.03% 纯属数值巧合。前者开工具、一次作答，后者关工具、假想四次。T3 是子集，两个“大于”也不能相减推出困难题刚好低 4 点。若两组确用完全相同的题和首次判法，工具条件下与 9.2 的显示值相差超过约 22.8 点；未拿到一一对应的题单、提示和预算，不把它写成净工具收益。

**题库规模同样不能代填。** [Epoch AI 1 月 23 日说明](https://epoch.ai/latest/openai-and-frontiermath)提到 300 道委托题及当时在落实的 50 道保留题安排；除保留安排外，委托方有访问题目和解答的权利。这不是说某次跑分一定用了 300 题、50 题或其中某个版本，也不是训练中使用过答案的证据。[6 月 6 日的后续分析](https://epoch.ai/gradient-updates/beyond-benchmark-scores-analysing-o3-mini-math-reasoning)由 14 名数学家评阅 OpenAI 提供的 29 份记录，13 份最终答对。脚注 1 明说这只是子集，评阅方未掌握完整记录及执行代码、工具。因此 13/29 不是整套题的又一次准确率估计。它能帮助理解另一件事：有些题的结果可以通过数值试探命中，离按出题意图完成一般推导仍有距离。

<a id="code"></a>

## 7. 代码能力要拆成几种“正确”？

### 7.1 Codeforces：评级要先把模型放进一场比赛

[原图](https://images.ctfassets.net/kftzwdyauwt9/46E4wG75ZkraLCbknEgUM6/938e8d3d8803f6561e09da1d8209c1c2/Competition_Code_dark.png)的纵轴是 Elo，不是通过率。o1-preview、o1、o1-mini 分别是 **1258、1891、1650**，o3-mini 三档 **1831、2036、2130**。从低到中增加 205 分，从中到高增加 94 分；中档比 o1 高 145 分。原文用“匹配”描述同量级表现，不代表这 145 分为零，也不能把它换成“多做对 7.7% 的题”。4 月图把 o3-mini 写成 2073；即便换用这个数，它仍高于同图的 o1，但领先多少变了。

估算一套评级需要的不止编程题。哪些比赛、每题允许多少次提交、提交失败如何惩罚、用哪批参赛者标定、并发生成的速度算不算比赛优势，都会改变模型的模拟名次。[同一团队的竞赛编程论文，附录 B](https://arxiv.org/html/2502.06807v1)提供了一个实在的参照：研究中的 o3 用 2023 年末至 2024 年的 Division 1 比赛，最多十次独立提交，按完整测试判断；对解出的题，参考失败次数相同且解出该题的人类选手得分中位数，以减轻大规模并行带来的计时优势。

**那篇论文的对象不是 o3-mini。** 其 §5.2 的软件实验也是早期 o3 和此前模型，不能拿它的试验次数补齐本篇的 49.3%。这里借的是“评级需要哪些输入”的方法解释。没有 1 月对应的赛次、计时规则、提交数和逐题表现，既不外推现实参赛排名，也不反推 2130 与 2073 之间为何差 57 分。

### 7.2 LiveBench：一个不能成立的平均数，和两个仍成立的比较

[LiveBench 原论文 §2.2 与实验设置](https://arxiv.org/html/2406.19314v1)将编码拆成两类。LCB Generation 要从题意写出完整解；原始 Code Completion 设计则删去已有解末尾的一部分，让模型顺着既有结构把程序补完。前者更依赖从头建模，后者还要求读懂已有表示和接口。初版的例数、生成题来源和截断比例不能当作 1 月运行清单，因为基准会更新。[发布原表](https://images.ctfassets.net/kftzwdyauwt9/7Ll5bnDVmWa7C3Ql7LPnSL/6cad42501d3b06b61a28cdad34ae6807/Model_Graphic_1_dark.png)未给该次版本与原始题数。

| 模型 | 原 Average | LCB Generation | Code Completion | 两分项等权重算 |
|---|---:|---:|---:|---:|
| o3-mini low | 0.618 | 0.756 | 0.48 | 0.618 |
| o3-mini medium | 0.723 | 0.846 | 0.60 | 0.723 |
| o3-mini high | **0.846** | **0.820** | **0.833** | **0.8265** |
| o1 high | 0.674 | 0.628 | 0.72 | 0.674 |

按论文的类别内任务平均思路，只有第三行复原不了。进一步，设生成的权重为 $w$，补全的为 $1-w$。要使第三行成立，需 $0.820w+0.833(1-w)=0.846$，解得 $w=-1$。即使给三位小数各留半个末位的舍入误差，平均值下界 0.8455 仍大于两个分项上界的最大值 0.8335。**调整题数权重解决不了。** 我还逐字形比较了[浅色版](https://images.ctfassets.net/kftzwdyauwt9/6DeAgFrWPGWvxr900jboFN/d87490f06d2f8f717bd3b97f3a1e8cc9/Model_Graphic_1.png)与深色版，两个 PNG 的透明度通道逐像素相同，并非只在某个主题看错列。

有一种排版猜想：如果把 0.833 当作平均，恰好等于 0.846 和 0.820 的均值。但这需要移动单元格；未取得原始分项前，不能据此“校正”表格。保留原表的优点是还能分清哪些结论稳固：

- **中档超过 o1 high 是任务组合的结论。** 生成高 0.218，补全低 0.120，等权后才高 0.049。若下游任务比例为生成 $w$、补全 $1-w$，优势是 $0.338w-0.120$。生成占比须高于约 **35.5%** 才领先。大量补全现有代码的人可以得到相反选择。
- **若按印出的两分项读，高档对 o1 两项都领先**，因此即使不相信 Average，任意非负加权仍领先。但相对 medium，高档补全 +0.233，生成反而 −0.026。若生成占比超过约 **90%**，按这两个分项加权，medium 还能反超。鉴于第三行存在疑点，这只是按展示值作的敏感性分析，不是模型稳定退步的证据。

### 7.3 为什么面试 92%，到仓库里只剩四五成？

[系统卡 §5.7.1，第 26–27 页](https://cdn.openai.com/o3-mini-system-card-feb10.pdf#page=26)用 97 道内部选择题和 18 道自包含编程题。Post 的选择题是 **cons@32 为 80%**，与 o1 同为 80%，o1-preview 列 83%；编程题是 **pass@1 为 92%**。前者需要汇总多个答案，后者估单次成功；18 题每题若只交一份，16/18 约 88.9%，17/18 约 94.4%，也不能从 92% 反推某个整数题数。

这里多出来的不只是难度。自包含题一般已经界定输入输出；补全题交付了部分结构；仓库任务还要把自然语言描述映射到改动位置，协调多处依赖并维持旧行为。系统卡也把约一小时的面试题与持续数月甚至更长的研究分开。不同表给出了不同任务约束下的表现，**不能相减估出“跨文件推理损失了多少点”。**

<a id="eval"></a>

## 8. 从结果表追到判题器：同一天的公开实现能核实什么？

我选了美国太平洋时间 2025-01-31 的两个相邻版本：[15:55 的 9768118](https://github.com/openai/simple-evals/commit/976811895c521f9c16aea4c9a082e15745fa9dd6)和[17:55 的 9c45dc1](https://github.com/openai/simple-evals/commit/9c45dc14f3a809a505c1a407e8ae47ff827bea06)。前一个的 [README](https://github.com/openai/simple-evals/blob/976811895c521f9c16aea4c9a082e15745fa9dd6/README.md)中 o3-mini 的 HumanEval 栏尚为空，后一个[结果表](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/README.md)补成低、中、高 94.5、96.3、97.6，恢复了相应评测。下面四行及 GPQA 三档在两版相同。锁版本不是装饰：连“这个表里当时有没有这个数”都与取哪个提交有关。

[发布页通用评测表](https://images.ctfassets.net/kftzwdyauwt9/1Kns70LbB3UTAcp7GySIrB/3b38a88f0d5f75b008022b4e9db63256/Category_Evals_dark.png)与这两份公开表逐格相符的部分如下。前 3 行图中明标 pass@1；SimpleQA 一行没有同样的括号。分数均以百分数表示。

| 指标 | o1-mini | low | medium | high | medium → high |
|---|---:|---:|---:|---:|---:|
| MMLU | 85.2 | 84.9 | 85.9 | 86.9 | +1.0 |
| Math | 90.0 | 95.8 | 97.3 | 97.9 | +0.6 |
| MGSM | 89.9 | 55.1 | 90.8 | 92.0 | +1.2 |
| SimpleQA | 7.6 | 13.0 | 13.4 | 13.8 | +0.4 |

表外也有反例：同一 README 的 DROP 三样例 F1，o1-mini 为 83.9，o3-mini 依次 77.6、79.2、80.6。F1 不是正确题目百分比；这里仅说明作者挑出的四行不能概括每项通识结果。甚至在四行里，低档 MMLU、MGSM 也低于旧小模型。

### 8.1 MATH：换题集，还是连交给判卷人的参考答案也换了？

[完整运行入口](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/simple_evals.py)里，o3-mini 三档都指向同一个模型别名，高低两档显式传强度；公开表脚注 10 说明默认是中档。Math 的入口传 10 次重复，却不显式选 split。[MathEval](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/math_eval.py)类自己的默认重复数是 16，默认 split 是 `math_test`，也可改用 `math_500_test`。因此按入口、不做调试、不抽子集，正常路径是 **5,000 道题 × 10 份作答**，不是 16 次，也不是 5 万道独立题。

公开表在 **o1** 分组特地用脚注 6 注明 [MATH-500 的划分背景](https://github.com/openai/prm800k/blob/main/README.md)。这个脚注不该默默挪到 o3-mini 的 97.9% 上；反过来，也不能仅凭程序默认值就替发布者证明每个历史数字一定按该默认值运行。尤其是将 97.9 与 o1-mini 的 90.0 相比时，**相差 7.9 点是表面差，不是已核实同一份题单上的配对收益**。

为判断这是不是无关紧要的文件名差异，我把[完整集 CSV](https://openaipublic.blob.core.windows.net/simple-evals/math_test.csv)与[500 题 CSV](https://openaipublic.blob.core.windows.net/simple-evals/math_500_test.csv)按 `Question` 的原字符串连接：

| 核查 | 结果 |
|---|---:|
| 两表题数，按题干去重后 | 5,000 与 500 |
| 小表题干可在大表精确匹配 | 500/500 |
| 同题 `Answer` 字符串完全相等 | **0/500** |
| 小表中含一个 / 两个方框标记 | 492 / 8 |
| 解析小表最后一个 `\boxed{…}`，保留花括号嵌套，再与大表答案比较 | **500/500 相等** |

这不是发现五百道错题。两表重合题的最终数学对象一致，但一份通常只存短答案，另一份把解答过程也放进了参考字段。两表该字段的长度中位数分别为 3 和 421.5 个字符。读[等价性判断函数](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/common.py)可见，程序从模型响应中取 `Answer:` 后的一行，将其与原参考字段交给另一个模型，入口指定 `gpt-4-turbo-preview`，返回肯定判定才记正确。**上面的取框是我的数据核对，不是公开评分路径已经做的预处理。** 即便两份预测相同，若切换 split，交给裁判的参考文本也可能不同。要辨别抽题与判分的影响，应先在 500 道重合题上固定预测、交叉两种参考文本，再比较剩余 4,500 题；没有历史预测，不能把差异大小算出来。

### 8.2 MMLU：连题数也要落实到具体文件

[论文第 3 页](https://arxiv.org/pdf/2009.03300#page=3)写 57 项任务、测试集 14,079 题。我按 [MMLU 评测类](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/mmlu_eval.py)的默认英文路径对对应公开文件做 CSV 结构计数，得到 **14,042** 行数据（表头不计），相差 37。文件 SHA-256 前 12 位 `15b6785d49e0`；同样计数的 GPQA Diamond 为 198 行（`41d1213cd7a4`）。这里仅核对字段和行数，不展开题目内容。MMLU 的实现从回答中匹配选项、归一化后与答案比对。未拿到逐题版本映射，不能断定“少了哪 37 道”，更不应擅自给发布页 86.9% 配上某个精确的正确题数。

### 8.3 SimpleQA 与 PersonQA：不知道、答错、说对不能混成一类

[SimpleQA 设计说明](https://openai.com/index/introducing-simpleqa/)主打短事实问答，对应公开文件实测有 4,326 行（SHA-256 前缀 `feee3f7e7db3`）。[同版判分实现](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/simpleqa_eval.py#L126-L193)用另一模型评为正确、错误、未作答，入口指定 GPT-4o。逐题的基础分是是否正确，最后返回普通汇总；函数内还另算并打印“已尝试中的正确率”及 F1。若答对 $C$、答错 $W$、未作答 $U$，则三类问题不同：

- 总体答对率 $C/(C+W+U)$：随机提问，获得正确答案的机会。
- 已尝试中的正确率 $C/(C+W)$：模型选择回答时，答案有多可靠。
- 总体答错率 $W/(C+W+U)$：随机提问，明确获得错误答案的风险。

把 10 份本来会答错的回答改成不作答，第一项不变，后两项却能改善。按公开基础分理解，13.8 比 7.6 高 6.2 点，不意味着 86.2% 都是编造，也不意味着高档拥有与完整 o1 相同的知识覆盖；同一公开表的 o1 是 42.6。

[系统卡 §4.1.3 表 3](https://cdn.openai.com/o3-mini-system-card-feb10.pdf#page=4)另用 **PersonQA**。o1-mini 到 o3-mini，所报准确率从 19.6 到 21.7，幻觉率从 27.4 降至 14.8。两列的变化幅度显然不同。正文还提到对已作答的准确性，没给出足以从两列反算未答率的完整计数定义；不能照搬上面的三分类。另有一处来源差异：首个对照在段落中称 GPT-4o，表头却印成 GPT 4o-mini，故此处只比较身份清楚的另外两列。

<a id="mgsm"></a>

## 9. 多语言算术的 55.1 → 90.8，至少有多大范围的变化？

MATH 和 MGSM 在低档竟然相差 **40.7 个百分点**。如果只按“竞赛数学比小学数学难”排题，这个现象几乎无法解释。关键是，MGSM 既要求解题，也要求在不同语言中读懂问题并按规定写出可提取的整数。

[原作者论文](https://arxiv.org/html/2210.03057v1)和[数据说明](https://github.com/google-research/url-nlp/blob/main/mgsm/README.md)说，这是把同一组 250 道英语题人工翻译到另外十种语言。核对[同版 MGSM 代码](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/mgsm_eval.py#L83-L189)与其指向的 11 份 TSV 后：

- 每份正好 250 行。把英语列和十份译文的目标列逐行比对，**250 行在所有语言间都一致**。英语答案只有 134 个不同字符串，因此不能用“答案相等”单独拼题。这个检查验证的是目标列的一致性，不评价翻译本身。
- 文件里有一个只保留英语的辅助函数，容易读错。入口实际实例化的是 `MGSMEval`，默认迭代全部语言，每种取至多 250 项。所以完整路径是 **2,750 个题目语言组合、250 道基础题**。若要外推到新题，重新抽样应保留同一道题的语言关联，而非把 2,750 条当成相互独立的数学发现。
- 评测按语言找答案前缀，再取最后一个前缀之后的**最后一个数字**。源码注释说取第一个，但返回的是列表末项。中文例子：只回 `42` 会取不到；回 `答案：42` 可取到 42；回 `答案：42，复核用了2步` 却取到 2。调用异常在该处也可能变为空字符串。此处是对解析规则的局部检验，不是声称低档模型现实中都这样出错。

### 能否只怪一两种语言？

[结果表脚注 8](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/README.md)提醒低档在非拉丁文字语言中得分低。脚注举出的语言代码包括 `be`、`tn`、`th`，而本版实际列表为 `bn de en es fr ja ru sw te th zh`；前两个代码不能逐字对应，不能擅自替作者指认是哪两种语言。

即使没有分语言成绩，仍能排除一些解释。**条件是**图中三项确按上述 2,750 条记录各等权计一个二值分，且四舍五入到 0.1 个百分点。满足展示值的整数正确数为：

| 档位 | 展示值 | 相容的正确数 |
|---|---:|---:|
| low | 55.1% | 1,514–1,516 |
| medium | 90.8% | 2,496–2,498 |
| high | 92.0% | 2,529–2,531 |

从 low 到 medium，最保守也是 $2496-1516=980$ 个净正确增量。每种语言最多贡献 250，三种合计最多 750，所以**至少四种语言必须有净进步**。同理，每道原题跨 11 种语言最多增加 11 个正确项，至少有 **90 道原题**有净进步。存在由对变错的项也突破不了这两个下界。若整表其实用多轮平均或不同权重，应重做这一步，不宜把整数区间当成官方记录。

这给出比“低档不擅长多语言”更具体的判断：若运行条件如公开代码，幅度大到不能只靠修好两三种语言解释；但还无法区分理解题意、算术、遵循输出格式和解析器各占多少。最省力的下一项核查不是再买一轮调用，而是先对同一批历史响应分别统计缺前缀、末数字冲突、调用失败，再由懂相应语言的复核者盲判数学答案。原始响应未公开，本文不假装已经完成归因。

<a id="human"></a>

## 10. 两个 39%、四个评审面板、两种计时口径

### 10.1 偏好不等于正确率

[发布页 Human Preference Evaluation](https://openai.com/index/openai-o3-mini/)讨论的是外部专家在困难真实问题上比较 **o3-mini medium 与 o1-mini**。参照不是完整 o1，也没有在这里验证 high 的等待代价。正文说前者获 56% 偏好，重大错误相对减少 39%。图中有比这两句话更多的信息。

| 面板 | 图上给的 n | 从点或柱与邻近网格估读 | 可以与什么比较 |
|---|---:|---|---|
| [STEM 偏好](https://images.ctfassets.net/kftzwdyauwt9/5ei4IxQ7M9ZIoBVQzxhaH/d8a3da8e56e02bd3960e1c8f62dc8bdb/Human_evals_1_dark.png) | 702 | 约 59.4% | o1-mini 的 50% 参照线，误差棒下端仍在线上方 |
| [非 STEM 偏好](https://images.ctfassets.net/kftzwdyauwt9/5ei4IxQ7M9ZIoBVQzxhaH/d8a3da8e56e02bd3960e1c8f62dc8bdb/Human_evals_1_dark.png) | 578 | 约 52.7% | 误差棒跨过 50%，不宜声称各领域都明显占优 |
| [有时间约束时的偏好](https://images.ctfassets.net/kftzwdyauwt9/6raGsHQGy96oGHRV39ZN4i/7e5b50b239c093560cb514e08aaaf1bd/Human_evals_2_dark.png) | 1,280 | 约 56.7% | 另一种评判条件；不能再当成 1,280 个新增独立问题 |
| [重大错误](https://images.ctfassets.net/kftzwdyauwt9/6raGsHQGy96oGHRV39ZN4i/7e5b50b239c093560cb514e08aaaf1bd/Human_evals_2_dark.png) | 2,678 | o1-mini 约 28.6%，o3-mini 约 17.3% | 另一项判定；未给每组具体计数或与偏好样本的配对表 |

左上两组的 $702+578=1280$。用组内点估计和所列 n 加权，得到约 **56.38%**，与正文 56% 相容。这是一项图文一致性检查，不是证明编辑当时就按这个公式汇总。不能从 n 猜出有多少位不同专家，也不能因为限时面板恰好是 1,280 就认定是完全相同的题、同一批判断。对误差棒，原图没有在这些面板说明置信水平和重抽样单位；系统卡里 pass@1 的区间方法不能自动挪来。

重大错误面板的 5 至 30 刻度间隔是每 5 点 124 像素。我用这些网格作局部标尺，而不是把柱底的绘图留白算作有效高度。按原始坐标而非先舍入的百分数，得到约 **11.4 个百分点**的减少，相对于旧模型约 **39.7%**。这足以支持正文说的是相对降幅；没有精确分子分母，不应用像素值反过来“纠正”正文 39%。它与开头 SWE 的 **39% 通过率**既不同量也不同分母。2,678 也不能直接除以二当成每个模型有 1,339 份独立回答。

### 10.2 平均作答时间缩短，未必是输出更快

[A/B 正文与延迟图](https://openai.com/index/openai-o3-mini/)写平均响应时间从 10.16 秒到 7.7 秒，差 2.46 秒。以原等待时间为分母，

$$
1-\frac{7.7}{10.16}=24.21\%.
$$

这是平均等待时长的降幅。把比值倒过来，$10.16/7.7-1\approx31.95\%$；只有在串行、请求结构相同、其他开销可忽略等很强的条件下，它才有近似服务速率的含义。原文没有报告并发吞吐量。

[横条图](https://images.ctfassets.net/kftzwdyauwt9/7cSE1oLqsowJXZnXrliU86/718c9cae2c5db6fff8a9bfd5c81de514/Latency_comparison_dark.png)的横轴却明确写平均首词元时间，正文另说约提前 **2,500 毫秒**。按 1,392 像素宽原图的竖网格间距 230 像素对应 2,500 毫秒，两条右边缘相差约 248 像素，折合 **约 2.70 秒**。所以连首词元一项，图形量尺也不适合替代原文的整数近似。本文保留两种出处，不把 2.70 秒当成未公开的精确日志值。

第一份可见输出之前，可能包含排队、请求预处理、推理等；之后才有剩余生成和返回。只有当“响应时间”真是完整结束时间、两项统计用相同请求群和计时起点时，才能用均值差分拆阶段。若强行代入，会得到 $2.46-2.50=-0.04$ 秒的剩余阶段变化，微小到会被口径和取整淹没。**既不能断言输出阶段慢了 40 毫秒，也不能把两项相加成节省 4.96 秒。** 更不能从这一张 medium 对旧小模型的图，推出 high 对完整 o1 的延迟分布。

<a id="use"></a>

## 11. 如果要把这篇发布交给做产品的人

最实用的判断不是寻找一根最高的柱子，而是问：**用户能不能取得促成这根柱子的反馈？** 一道允许计算核对的数值题、一段不能看最终验收测试的程序、一个没有标准答案的咨询问题，哪怕都愿意多花一倍计算，也不应该采用同一条选择规则。

### 11.1 一个可以算的预算门槛

假设采购的是大量同分布任务，每题交一份答案，每个正确结果价值相等，失败暂不计额外损失。若均价为 $c$，平均正确率为 $p$，长期“总费用 / 正确份数”趋近于 $c/p$。这不是反复重试同一道难题直到答对的期望费用。若暂按可比的单答率解读 AIME 两根黄色柱，high 每得到一份正确结果更省钱的必要比较是

$$
\frac{c_{\rm high}}{c_{\rm medium}}<\frac{87.3}{79.6}\approx1.0967.
$$

也就是说，**均价多出约 9.7% 就会吃掉这组正确率带来的单位成本收益**。但如果一份错答的复核代价很大，目标函数就应包含错答损失、时延和人工复核，而不是只最小化 $c/p$。发布页没有给两档在同一组题上的均价，因而只能算出门槛，无法宣布谁越过了它。若只有难题升档，任务分布又变了，不能直接沿用这个比值。

### 11.2 哪些补充记录最能改变结论？

| 想回答的问题 | 现有证据的上限 | 优先补的对照或记录 |
|---|---|---|
| 购买发布版后，换框架能增益多少？ | 有跨检查点的 22 点系统差；空补丁重计分不能消除它 | 首先补同一发布候选在两框架的配对运行。若两版都能取得，再补全 2×2 表，看版本与框架是否交互 |
| 更高推理档位值不值？ | 发布图内有单调上升的指标，也有不升反降或算不回去的分项 | 把每题的耗时、输入、推理、可见输出、工具费与成功标记连起来，同时给固定成本、固定时限和默认配置三种比较 |
| 多拿几份候选能否帮助交付？ | FrontierMath 无工具的候选覆盖会上升 | 在同一候选池上同时报告随机交一份、可部署选择器选一份、事后有正确答案时的覆盖上限 |
| 重大错误降幅是否能转化为真实收益？ | 专家偏好、重大错误总体方向一致 | 给出分组计数、未作答、平局规则、同一问题下的配对表和错误代价，不用偏好率代替任务完成率 |

如果只能要一张新表，我会要**固定发布候选、每题两种普通开发框架各跑同样预算的配对表**。留存未提交、提交未过测、过测三种结果，先按所有机会报告，再另列非空条件成绩。把同题两边都过、都不过、只左过、只右过分开：最后两类的差决定净收益，它们的和则反映有多少用户的结果被改变。一个只多解决 2 题而毫无损失的系统，和多解决 52 题又弄丢 50 题的系统，净增量相同，替换风险完全不同。

**最终裁决。** 公开结果支持把技术任务中的推理投入做成可选项。在若干数学、科学和编程评测上，高档取得更高的报告值；中档相对旧小模型有偏好和等待时间的优势。系统卡还展示了有反馈的整套系统能达到怎样的表现。它没有给出“工具贡献恰为 22 点”“高档在所有任务都更合算”“61% 是发布模型独自解决真实工单的概率”这三个更强结论。读完最该记住的不是三个百分数，而是**每个百分数背后，谁生成候选，谁看得到反馈，谁决定交哪一份，谁能判它正确**。

<a id="audit"></a>

## 12. 独立复核：数字是怎样得出来的

下面五段互相独立，仅用 Python 标准库。前四段覆盖删题、整数分母、公开数据与像素，第五段检查替代文字。均已对本文核对的文件或所列常数运行；不调模型、不执行第三方评测脚本。结果可复查到报告值、公开数据文件和原图，不能恢复未公开的厂商回答、消耗或判分日志。

### A. 同一份公开结果，换两种分母

从以下四个链接取原始 JSON，按冒号后名称保存。文件均固定至同一仓库提交；核查时还将脚注 2 的完整编号与下列 23 项比过集合相等。两个早期提交仅取题单。

- [题单甲](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20231010_rag_gpt35/results/results.json)：`ids-20231010_rag_gpt35.json`
- [题单乙](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20240402_rag_claude3opus/results/results.json)：`ids-20240402_rag_claude3opus.json`
- [Lite 逐项状态](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20250214_agentless_lite_o3_mini/results/results.json)：`public-lite-results.json`
- [Lite 分项目计数](https://github.com/SWE-bench/experiments/blob/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified/20250214_agentless_lite_o3_mini/results/resolved_by_repo.json)：`public-lite-resolved_by_repo.json`

```python
import json
from collections import Counter
from pathlib import Path

def read(name):
    return json.loads(Path(name).read_text(encoding="utf-8"))

ids_a, ids_b = [read(p)["generated"] for p in (
    "ids-20231010_rag_gpt35.json",
    "ids-20240402_rag_claude3opus.json")]
all_ids = set(ids_a)
assert len(ids_a) == len(ids_b) == len(all_ids) == 500
assert all_ids == set(ids_b)

# 仅录入 GPT-4.1 附录脚注 [2] 的任务编号，不取任何补丁
omissions = {
    "astropy__astropy": [7606,8707,8872],
    "django__django": [10097,7530],
    "matplotlib__matplotlib": [20488,20676,20826,23299,24970,25479,26342],
    "psf__requests": [6028],
    "pylint-dev__pylint": [6528,7080,7277],
    "pytest-dev__pytest": [5262,7521],
    "scikit-learn__scikit-learn": [12973],
    "sphinx-doc__sphinx": [10466,7462,8265,9367],
}
omit = {f"{k}-{v}" for k, vals in omissions.items() for v in vals}
d = read("public-lite-results.json")
good, empty = set(d["resolved"]), set(d["no_generation"])
tab = read("public-lite-resolved_by_repo.json")
assert len(good) == len(d["resolved"]) == 212 and len(empty) == 10
assert not (good & empty) and (good | empty | omit) <= all_ids
assert len(omit) == 23
def byrepo(items):
    return Counter(i.rsplit("-",1)[0].replace("__","/") for i in items)
for label, ids in [("total", all_ids), ("resolved", good)]:
    assert all(byrepo(ids)[k] == v[label] for k,v in tab.items())
print("排除的已解、无生成", len(good & omit),len(empty & omit))
for ids in (all_ids, all_ids - omit):
    g, t = byrepo(ids & good), byrepo(ids)
    assert len(t) == 12
    print(len(ids),len(ids & good),
          round(len(ids & good)/len(ids),6),
          round(sum(g[k]/t[k] for k in t)/len(t),6))
```

### B. 舍入相容性、投票与边际覆盖

仅需正文数字。区间左闭右开，采用通常的正数四舍五入；不把离散相容区间当统计区间。

```python
# value 是百分数去掉小数点后的整数；scale 取 1（整点）或 10（一位小数）
def counts(value, n, scale=10):
    return [c for c in range(n+1)
            if (2*value-1)*n <= 200*scale*c < (2*value+1)*n]

print("SWE 477 单轮", [counts(v,477) for v in [413,489,408,429,493]])
c = counts(61,477*4,1)
print("四轮对应次数",min(c),max(c))
print("完整集分差边界",[(477*d+b)/500 for d,b in [(.21,-23),(.23,23)]])
print("AIME", counts(873,15), counts(873,30),counts(873,30*64))
for v in ([56]*26+[55]*4, [31]*7+[63]*13+[64]*10):
    print(sum(v),sum(v)/(len(v)*64),sum(x>32 for x in v))
m = [counts(x,2750) for x in (551,908,920)]
from math import ceil
net = min(m[1])-max(m[0])
print(m,net,ceil(net/250),ceil(net/11))
print("GPQA 198 单轮", [counts(x,198) for x in [706,768,797]])
print("FrontierMath 同质假设", [1-(1-.092)**k for k in (4,8)])
print("额外四次条件覆盖、四次全错概率的题间方差",
      (.2-.166)/(1-.166), (1-.2)-(1-.166)**2)
print("LiveBench",[(a+b)/2 for a,b in
      [(.756,.48),(.846,.60),(.820,.833),(.628,.72)]])
print("AIME 单位成功成本持平的均价比",87.3/79.6)
print("响应时长降幅",1-7.7/10.16)
```

### C. MATH 题干连接与 MGSM 目标列核对

保存 [math_test.csv](https://openaipublic.blob.core.windows.net/simple-evals/math_test.csv)、[math_500_test.csv](https://openaipublic.blob.core.windows.net/simple-evals/math_500_test.csv) 和 [MGSM 文件表](https://github.com/openai/simple-evals/blob/9c45dc14f3a809a505c1a407e8ae47ff827bea06/mgsm_eval.py)列出的 11 个 `mgsm_语言代码.tsv`（例如[中文](https://openaipublic.blob.core.windows.net/simple-evals/mgsm_zh.tsv)）。核对时两份 CSV 的 SHA-256 前缀为 `1835505d451a`、`830003254c28`。下列方框解析是针对这批数据的轻量检查，不是通用 TeX 解析器。

```python
from pathlib import Path
from collections import Counter
import re, csv

def math_data(file):
    with open(file, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    d = {r["Question"]: r["Answer"] for r in rows}
    assert len(d) == len(rows)
    return d

def last_box(s):
    marker = "\\boxed{"
    assert marker in s
    start = s.rindex(marker)+len(marker)
    depth = 1
    for j in range(start,len(s)):
        depth += (s[j]=="{")-(s[j]=="}")
        if not depth:
            return s[start:j]
    raise ValueError("unmatched")

a, b = map(math_data,("math_test.csv","math_500_test.csv"))
print(len(a),len(b),len(a.keys() & b.keys()))
print(Counter(v.count("\\boxed") for v in b.values()))
print("原答案相同、取最后一框后相同", sum(v==a[q] for q,v in b.items()),
      sum(last_box(v)==a[q] for q,v in b.items()))
languages = "bn de en es fr ja ru sw te th zh".split()
cols=[]
for lang in languages:
    lines = Path("mgsm_"+lang+".tsv").read_text(encoding="utf-8").splitlines()
    rows = [s.strip().split("\t") for s in lines]
    assert len(rows)==250 and all(len(r)==2 for r in rows)
    cols.append([r[1] for r in rows])
print("逐行一致数、不同参考值数", sum(len(set(row))==1 for row in zip(*cols)),
      len(set(cols[0])))

# 对中文格式做局部同构检验，不是运行模型
def extract(s):
    if "答案" not in s:
        return ""
    nums = re.findall(r"\d+\.?\d*",s.split("答案")[-1].replace(",",""))
    return nums[-1].rstrip(".") if nums else ""
print([extract(x) for x in ("42","答案：42","答案：42，复核用了2步")])
```

### D. 从未缩放的原始 PNG 读取位置

按下面文件名保存四张原图，勿用网页截图或缩略图：[AIME](https://images.ctfassets.net/kftzwdyauwt9/6QqS9B4VGe9u0Ie8orGTSh/ddfe26eea91f49343a5352ebafd8a13a/Competition_Math_dark.png) 为 `graph-02.png`，[首词元](https://images.ctfassets.net/kftzwdyauwt9/7cSE1oLqsowJXZnXrliU86/718c9cae2c5db6fff8a9bfd5c81de514/Latency_comparison_dark.png) 为 `graph-04.png`，[分组偏好](https://images.ctfassets.net/kftzwdyauwt9/5ei4IxQ7M9ZIoBVQzxhaH/d8a3da8e56e02bd3960e1c8f62dc8bdb/Human_evals_1_dark.png) 为 `graph-18.png`，[限时和重大错误](https://images.ctfassets.net/kftzwdyauwt9/6raGsHQGy96oGHRV39ZN4i/7e5b50b239c093560cb514e08aaaf1bd/Human_evals_2_dark.png) 为 `graph-20.png`。坐标从左上角 0 起，纵轴向下。以相邻网格标定，不把抗锯齿、圆角、留白或取整误差解释成实验精度。

```python
from pathlib import Path
from hashlib import sha256
import zlib

# 只读这些固定原图的 8-bit、非交错 RGBA PNG
def rows(name, prefix, w, h):
    data=Path(name).read_bytes()
    assert sha256(data).hexdigest().startswith(prefix)
    assert data[24:29]==bytes([8,6,0,0,0])
    i=8; raw=bytearray()
    while i<len(data):
        n=int.from_bytes(data[i:i+4],'big')
        if data[i+4:i+8]==b'IDAT': raw+=data[i+8:i+8+n]
        i+=12+n
    d=zlib.decompress(raw)
    assert len(d)==h*(4*w+1)
    out=[]; prev=bytes(4*w)
    for i in range(0,len(d),4*w+1):
        typ=d[i]; line=bytearray(d[i+1:i+1+4*w])
        for j in range(4*w):
            a=line[j-4] if j>=4 else 0
            b=prev[j]; c=prev[j-4] if j>=4 else 0
            if typ==4:
                p=a+b-c
                value=min((a,b,c),key=lambda x:abs(x-p))
            else:
                value=(0,a,b,(a+b)//2)[typ]
            line[j]=(line[j]+value)&255
        out.append(line); prev=line
    return out

def dot_span(data, xl, xr):
    ys = []
    for y,row in enumerate(data):
        for i in range(4*xl,4*xr,4):
            if row[i:i+4] == bytes((255,225,91,255)):
                ys.append(y)
                break
    return (min(ys)+max(ys))/2

def edge(data, xs, y0, y1):
    # 在给定高度区间内，找横跨所选窄条的第一行不透明像素
    return next(y for y in range(y0,y1)
                if all(data[y][4*x+3]>127 for x in xs))

im = rows("graph-02.png","b75d126e55b7",1284,964)
tops = [edge(im,range(x-32,x+32), y, y+25)
        for x,y in [(800,325),(954,170),(1108,60)]]
print("数学柱顶",tops)
print("每百分点的像素数",
      (tops[0]-tops[1])/(79.6-60), (tops[1]-tops[2])/(87.3-79.6))

im = rows("graph-18.png","4caa56b2c515",1944,994)
st,other = dot_span(im,539,600),dot_span(im,1610,1674)
print("两组圆心",st,other)
p, q = (60+(325.5-y)/52 for y in (st,other))
print(p,q,(702*p+578*q)/1280)

im = rows("graph-20.png","e50ae5a0c040",1936,926)
timed=dot_span(im,522,595)
print("限时圆心及局部插值",timed,56+(425.5-timed)/60)
tops = [edge(im,range(x-42,x+42), y, y+30) for x,y in
        [(1478,150),(1701,435)]]
a,b = (30-(y+.5-131.5)/24.8 for y in tops)
print("重大错误柱顶、估计率与降幅",tops,a,b,1-b/a)

im = rows("graph-04.png","6c3a2c2be9a9",1392,977)
tips = [max(x for x in range(120,1120) if im[y][4*x+3]>127)
        for y in (268,487)]
print("两端点与估读时差(ms)",tips,2500*(tips[0]-tips[1])/230)
```

### E. 核对发布网页的替代文本

保存[英文原页 HTML](https://openai.com/index/openai-o3-mini/)为 `release.html`。核对版本的 SHA-256 前缀为 `37140541f0a9`，页面导航、国际化和静态资源随时可能更新。若后续网页已改，应保留新版本时间与图像对应关系，而不是强迫输出相同。

```python
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import re

class Plots(HTMLParser):
    def handle_starttag(self,tag,attrs):
        if tag != "img":
            return
        d = dict(attrs)
        f = urlsplit(d.get("src","")).path.rsplit("/",1)[-1]
        if f in {"SWE.png","GPQA.png","Competition_Math.png","Competition_Code.png"}:
            print(f,re.findall(r"\d+(?:\.\d+)?(?:%| Elo)",d.get("alt","")))
Plots().feed(Path("release.html").read_text(encoding="utf-8"))
```

**证据范围。** 这是对 1 月发布主文、十份通用能力与用户体验图表、系统卡有关版本与测量的章节，以及上文引用的一手评测材料的精读。4 月和后来的资料只用来交叉检查引用和限制；它们没有替代 1 月实验。没有获得那次 SWE 的逐题交叉表、各项原始响应、完整试验配置或实时费用。本文没有把不一致的图文改成推测的“正确版本”。
