# I01｜Reflexion：如果房间可以重置，智能体究竟学会了什么？

[本轮导读](README.md) · [原理地图](../README.md) · [精读书单](../reading-list.md) · [上一轮：τ-bench](../round-08/h02-tau-bench.md)

**Noah Shinn 等，*Reflexion: Language Agents with Verbal Reinforcement Learning*，NeurIPS 2023。** [正式论文，含附录 A–D][paper] · [作者公开仓库，固定版本][repo]

把马克杯拿到台灯下检查。智能体走到一号桌前，已经同时看见了杯子和台灯。它拿起杯子，又跑去二号桌，在没有台灯的地方反复尝试开灯。失败后，系统把它送回起点。第二次，智能体直奔一号桌，拿杯，开灯，成功。

这个例子来自论文附录 B 的图 5。它给出一个很好的判断题：**如果把房间重置这一步拿走，智能体还会从二号桌带着杯子走回一号桌吗？** 原实验没有回答。它展示了把上次失败变成下一次有用线索的可能性。至于已经改变的现场，智能体能否认清现状、修复错误、避免重复操作，需要另一种实验。

## 1　一次任务里有两只钟

先看 [图 2 与算法 1](https://proceedings.neurips.cc/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf#page=4)。ReAct 在一次尝试之内，让行动随观察变化。Reflexion 在外面又加了一圈：如果这次尝试失败，下一次重启时，提示里多出一段针对同一道题的经验。两圈的时间单位不同。

| 尺度 | 更新什么 | 杯子任务中的具体内容 |
|---|---|---|
| 步 $j$，在本次尝试内 | 执行者 Actor 读到动作及回执，更新历史 $h_j$ | 已经拿到杯子；走到二号桌；开灯没反应 |
| 尝试 $t$，整段轨迹结束 | 评估者 Evaluator 判成功或提示停止；反思模块从轨迹提取下一次的计划 | 一号桌有台灯，下次应先去那里 |
| 新尝试 $t+1$ | 环境重置、局部历史清空；按题保存的文字记忆 $m_{t+1}$ 进入下一轮提示 | 记得灯在哪里，但手里又没有杯子了 |

这里的三个角色可以由不同提示、规则或执行环境承担，不能直接数成三个独立训练的模型。把论文符号稍作拆分，令 $W$ 为不变的模型权重，$x$ 为任务，$\tau_t$ 为该次的动作与观察序列。一次失败后的更新可写成：

$$
a_{t,j}\sim\pi_W(\cdot\mid x,h_{t,j},m_t),\qquad r_t=E(\tau_t)
$$

$$
m_{t+1}=\operatorname{tail}_{\Omega}\!\left(m_t\mathbin\Vert [R(\tau_t,r_t,m_t)]\right).
$$

$E$ 提供评价，$R$ 生成文字，$\Vert$ 表示顺序拼接，$\Omega$ 限制下一轮实际读到的经验条数。ALFWorld 把最近三条喂回执行者；编程实验按正文只看最近一次经验。记忆可以一直写入日志，但不必全部读回。[生成计划的代码][gen]要求把失败改写成下一次可执行的行动，[提示拼装][hist]则将经验和新任务放在一起。

论文把它比作“语义梯度”。类比有用的地方是更新带方向：不只是“错了”，还指出下次先去哪。类比失效的地方是，$R$ 没有对目标求导，也没拿到因果标签。旧轨迹里有一条真观察“一号桌有灯”，也有一个未经检验的解释“上次错在找东西的顺序”。**可信事实和猜测可以一起进入记忆。** 一段有用的记忆未必给出了正确的归因。

回看图 5，第二次仍然是先拿杯，再开灯。最明显的变化在于直接去对了桌子、也没有拿杯后离开。若只给它“一号桌上杯与灯同在”的状态摘要，会不会同样成功？没有这个对照，不能把成功全部归给自我诊断。反过来，换一个桌位随机化的房间，旧位置可能误导，先核实灯在哪里的策略才可能迁移。

> **读伪代码的陷阱。** 图 2 右侧把继续条件写作“未通过 **或** 仍有试次”。照字面，成功但有余量就会继续，持续失败又可能越过上限。正文讲的是成功即止，公开的 [外循环][main] 有上限，[任务循环][alf] 跳过已成功项。下文按实际统计口径解读，不把图示当作逐行可运行规范。

## 2　ALFWorld：把 130/134 拆成首试、重试与停止点

### 图 3 的纵轴在累计什么？

§4.1 在六类共 134 个文本家庭环境中，用带两个示例的 ReAct 生成动作。基线失败后同样能重启；区别在于 Reflexion 还会把反思带入下次尝试。论文比较了启发式和语言模型两种失败判断。环境能确认任务完成，什么时候停止一段无效尝试，则需要额外判断。这是两个信号：反复做同一件事可能值得中止，却不能告诉你最初在哪一步错了。

[图 3 左图](https://proceedings.neurips.cc/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf#page=6)的横轴从 0 开始，纵轴是**至此至少解过一次的环境比例**。启发式反思曲线最后约 0.97，模型判别曲线约 0.94，基线较早停在约 0.75。右图把未解环境按失败类型划分；“陷入循环”等行为标签并不能直接测出模型内部是否真的产生错误信念。

令 $S_t$ 表示截至试次 $t$ 曾成功的环境集合，$N=134$。累计覆盖率 $C_t$ 和本次在剩余题上的新解率 $q_t$ 满足：

$$
C_t=\frac{|S_t|}{N},\qquad
q_t=\frac{|S_t\setminus S_{t-1}|}{N-|S_{t-1}|},\qquad
C_t=C_{t-1}+(1-C_{t-1})q_t .
$$

只在仍有未解题时定义 $q_t$。上式仅来自集合计数，不要求每次尝试独立。曲线不能下降，因为已解题不再交给执行者。即使每题每次只是独立碰运气、成功概率恒为 0.2，七次至少成功一次的概率也会到 $1-0.8^7\approx79.0\%$。这个手算只是说明为何要有重试基线，不能用来拟合真实的异质题目。

### 读者复算：先把两条曲线停在同一列

从固定仓库的 [base_run_logs][base] 与 [reflexion_run_logs][ref] 读取全部 7 和 15 个 JSON 快照。每份都覆盖 `env_0` 到 `env_133` 各一次；按 `name` 对齐，逐轮用 `is_success` 取集合，检查没有已成功后转回失败的编号。两份第 0 次快照内容完全相同，84 个成功、50 个失败。下面的列名按日志目录命名；两列不是对整个模型的独立复现。

| 试次编号 $t$ | 基线累计已解 | 反思累计已解 | 反思在本次新解 / 上次未解 |
|---:|---:|---:|---:|
| 0 | 84 | 84 | 84/134 |
| 1 | 94 | 103 | 19/50 |
| 2 | 97 | 111 | 8/31 |
| 3 | 98 | 113 | 2/23 |
| 4 | 100 | 117 | 4/21 |
| 5 | 101 | 118 | 1/17 |
| 6 | 101 | 123 | 5/16 |
| 7–9 | 无快照 | 126、128、129 | 3/11、2/8、1/6 |
| 10–11 | 无快照 | 130、130 | 1/5、0/4 |
| 12–14 | 无快照 | 131、133、134 | 1/4、2/3、1/1 |

**同一个首试失败集合，最多再试六次。** 截至 $t=6$，两组对这 50 个编号的配对结果是：

|  | 反思已解 | 反思未解 |
|---|---:|---:|
| 基线已解 | 16 | 1 |
| 基线未解 | 23 | 10 |

所以基线后续解出 $17/50=34\%$，反思解出 $39/50=78\%$。相差 44 个百分点，分母只包括首试失败的 50 个。换回全部环境，差距是 $(123-101)/134=16.42$ 个百分点。还有一个反向例子 `env_118`：基线早在 $t=1$ 即成功，反思组直到 $t=11$ 仍未通过。汇总曲线向上，不保证逐题占优。

**把末端读成一个数会怎样？** 正文报告启发式组解出 $130/134=97.01\%$，并概括为提升约 22 个百分点。日志中 $t=10,11$ 都达到 130；与基线最后可见的 101 比，$(130-101)/134=21.64$ 个百分点，数值相符，但不是同一试次上限。图 3 左图蓝线横轴到 10，正文另提 12 次；日志还延续到 14。既不能拿额外快照的 134/134 改写论文，也不能把基线缺失的后几列补成 101。

**同上限也不等于同费用。** 依照已解即跳过的逻辑，截至 $t=6$，要实际尝试的任务数可重建为 $134+\sum_{j=0}^{5}(134-|S_j|)$：基线 364，反思 292。反思流程少跑了 72 个任务回合，却还要调用模型生成计划，读入更多词元，单回合行动数也不同。这里算的是任务回合，不是请求数、总词元或墙钟时间。

**证据边界。** 日志的 `name` 是顺序编号，不是游戏文件指纹；配对以编号对应相同实例为前提。基线第 0 份同样有 50 条非空 `memory` 记录，不能据此认定执行者读过它们：[调用处][alf] 由 `use_memory` 决定传入记忆还是空列表。反过来，JSON 也不足以证明每次调用的实际开关。§4.1 的启发式写的是相同动作与回执重复超过三个周期，或动作数超过 30；固定版[循环][loop]用 `cur_step < 49`，[历史模块][repeat]比较相邻动作就能触发中止。[早期版本][early]的循环上限则写作 `cur_step < 50`。因而可以重算公开记录，不能凭公开代码与曲线接近，就断言复原了论文当时的每个参数。

## 3　HotpotQA：把旧轨迹原样还给模型，不就够了吗？

在家庭环境里，反思组比基线多了一段经验。但增益可能来自额外的信息，也可能来自把经历压缩成一条行动建议。§4.2 把这个问题拆得更细：选取 100 道多跳问答题，比较只给问题、提供标准支持材料再逐步作答（CoT GT）、允许通过维基百科检索（ReAct）三种输入。每次作答后，环境提供答案是否精确匹配的判定。模型看不到标准答案本身，却能知道旧答案不被接受，这在开放式问答中未必可得。

图 4a、4b 先说明材料可用性为什么重要。公开的[只给问题的 CoT 反思记录][hotno]，累计答对数从 32 到 40；[允许搜索的反思记录][hotreact]从 32 到 53；[给标准材料的反思记录][hotgt]从 61 到 75。三份记录分别有 5、7、8 个试次摘要，既改变信息条件又改变试次数，且检索组采用另一套动作提示。不能把 53 与 40 相减当成搜索模块的净贡献，也不能把 75 当成任意问答系统的一次命中率。

**更有分辨力的是图 4c。** 两组都拿到标准材料，都把上一次轨迹交还给执行者。差别在于一组还生成并附上一次针对性反思。对照作者的[策略分支][hotagent]和两份公开文本，逐个读出每轮正确区中的题干：

| 条件 | 第 1 次 | 第 2 次 | 第 3 次 | 第 4 次 | 第 5 次 |
|---|---:|---:|---:|---:|---:|
| [前次轨迹][epm] | 62 | 66 | 66 | 66 | 66 |
| [前次轨迹 + 反思][epmr] | 63 | 70 | 72 | 74 | 74 |

**配对复算。** 第一个文件名写着 8 次，实际只有 5 个 `BEGIN TRIAL`。两份各轮均可抽出相同的 100 条唯一题干及对应标准答案。第 1 次共同答错 37 题；到第 5 次，这 37 题中 3 题双方都改对，8 题仅带反思组改对，0 题仅轨迹组改对，26 题都未改对。终点的 $74-66=8$ 个百分点与正文相符。若看各组相对自己起点的增长，则是 $(74-63)-(66-62)=7$ 个百分点。两者不矛盾：反思组首轮多对的那一道，另一组其后也答对了。

这次运行中，把轨迹再加工成反馈有助于纠错；它没有排除多一次模型调用、更多提示词元或重采样的影响。尤其不能从这张消融表推出“第一人称”是有效成分，因为没有只换叙述人称的对照。

还有两种更隐蔽的错。附录 D.1 图 7 中，反思文字建议去查 Gorden Kaye，第一次实际已经查过他；第二次成功改查的是 Sam Kelly。附录 D.4.1 中，第二次回答写两位歌手都参加过七个乐队，却仍判其中一人更多，最后的姓名通过了判分。读前一个例子要问**行动采纳了哪条建议**，读后一个例子要问**证据是否支持答案**。一个正确的末尾字符串，无法替这两项检查作证。

## 4　编程：决定何时停下来，和决定如何修改一样重要

[§4.3、表 1–3](https://proceedings.neurips.cc/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf#page=7)给执行者增加了自制的单元测试。论文先筛掉语法不通的测试，再抽取最多六条；语法通过并不能证明期望答案正确。生成的实现若没通过内部检查，模型可以根据失败信息解释并改写，再用测试筛选。看[公开控制流][progc]，还要区分内部检查与最终评测：内部通过或迭代用尽，才把候选交给正式测试。按这里的 pass@1 口径，一道题最终交一个候选，不等于只调用模型一次或只生成一版程序。

### 同一机制为什么在两套 Python 题上方向相反？

表 1 中，HumanEval Python 的 GPT-4 对照与 Reflexion 为 80.1% → 91.0%，MBPP Python 为 80.1% → 77.1%。这不是简单的语言差异：MBPP 换成 Rust 以后，方向又变为 70.9% → 75.4%，但原题子集和翻译会共同影响比较。作者还新建了 LeetcodeHardGym；表 1 的 Python 行从 7.5% 升至 15.0%，按 40 题各交一次折算，仅是 3 题与 6 题之差。

进一步看表 2 下方的文字，作者给出的 HumanEval Python 1.4% 与 MBPP Python 16.3% 对应的是

$$
P(\text{正式评测失败}\mid \text{内部测试通过}).
$$

分母是内部放行的候选，衡量“说可以交卷时有多少信错了”。常见的假阳性率则以实际错误的候选为分母，问其中多少被放行。两者不能混用。错放会提前交错卷；错拒会把正确候选送回修改，有机会不改，也有可能改坏。MBPP 较多错放与效果变差相容，但这里没有固定生成结果后随机更换测试质量的实验，不能断定差异全由测试造成。

**版本核对。** [作者的 Python 基线日志][pyb]和[反思日志][pyr]按 `task_id` 都有 164 题，题面和正式测试相同。按 `is_solved` 得到 $141/164=85.98\%$ 与 $150/164=91.46\%$，与表 1 不能逐数对上，尤其基线相差约 5.88 个百分点。反思日志中 20 题存了 9 条反思，134 题一条也没有。它们能说明计算量在题间并不均匀，不能据此用日志替换论文对照，也不能把两份独立最终解直接串成先后修改的轨迹。

### 消融：同是 60%，解对的并不是同样的题

表 3 用 50 道困难的 HumanEval Rust 题，分别拿掉测试和反思。以下按作者四份 JSONL 的 `name` 对齐，均为同一批 50 个不同题名；复核相同题的 `prompt` 与 `test` 一致，读取最终 `is_solved`。表中“仅本组”“仅基线”是配对结果，分母均为 50，不是作者报告的新指标。

| 条件（链接到对应日志） | 表 3 | 日志答对 | 仅本组对 | 仅基线对 |
|---|---:|---:|---:|---:|
| [单次生成][rsb] | 60% | 30 | — | — |
| [有反思，无内部测试][rsnoT] | 52% | 26 | 4 | 8 |
| [有测试，无反思步骤][rsnoR] | 60% | 30 | 7 | 7 |
| [测试与反思都有][rsall] | 68% | 34 | 10 | 6 |

完整方案净多 4 题，背后是 **10 题只有完整方案做对，6 题只有基线做对**。去掉文字反思的组总分和基线一样，却有 14 题的对错互换。只看均值，很容易把“得失相抵”读成“没有发生任何改变”。

还可以问：反思的收益是否依赖测试？有测试时，加反思的差值为 $68-60=8$ 个百分点；无测试时为 $52-60=-8$ 个百分点。两差之差为 16 个百分点，提示互补的可能。但无测试的反思组全部 50 题都有四条反思；完整组有 25 题零条，另 19 题四条。去掉测试也去掉了提前退出的依据，连修改次数都变了。四个格子不足以识别“同样计算、同样停止时机下”的纯交互作用。要再往前走，需保留同一份起始程序的多个分支，固定迭代额度、记录每版真值，再比较首次正确后被改坏的比例。

## 5　什么时候这份经验反而帮不上忙？

附录 B.1 [图 6](https://proceedings.neurips.cc/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf#page=14) 的 WebShop 是重要反例。100 项模拟购物请求中，两组起点读图均约 33%；到第四次，ReAct 约 34%，带反思约 35%，作者因后续改善有限停止尝试。房间观察常会列出可检查的位置，经验能把已看过和还没看过的地方分开。商品检索却可能需要另想搜索词，重复改写一条糟糕查询未必带来新候选。这是作者的解释，实验没有单独操纵搜索空间大小或歧义，不能将其推成所有探索任务的定律。附录 A 表 4 还给出另一条边界：StarChat-beta 在 HumanEval Python 上八次试验的平均准确率，两组报出的值都是 0.26。表 5 中，在相同的 HotpotQA 评价框架下，ReAct 加反思相对各自基线的增幅，text-davinci-003 为 25 个百分点，GPT-4 为 12 个百分点。不能从几种不同模型、不同任务的结果，识别出一个统一的“模型越强，反思增益越大”的规律。

把三类任务放在一起，反思环路可以分三处诊断：

- **有没有可靠的失败信号？** 问答环境能比对答案，自制测试可能错放，实际工具还可能只报告超时。
- **失败记录里有没有足够的状态信息？** 一号桌上有灯是可查的观察；“先找灯”则是计划。两者应能分开保留、单独检验。
- **允许从什么状态继续？** 重置后继续带走的是文字。若写入已经生效，再照原计划重来一次，就可能产生第二笔写入。

## 6　把“重来”和“恢复”判成两道题

**未执行的对照设计。** 延续书单的 100 行价目表：从第 7、42、83 行取三件商品，单价分别为 12、16、25 元，各一件，合计 53 元。任务是把明细写进模拟报表，每件恰好一行。第二行写入返回超时。服务端可能已写入，也可能根本没有写入，两者给智能体的第一条回执相同。

如果三行本应合计 53 元，盲目补写一次会在已生效的分支得到 69 元；直接跳过会在未生效的分支只剩 37 元。把两个分支等概率混合、不提供任何新观察且只准二选一时，若重写的概率为 $p$，正确率就是 $0.5p+0.5(1-p)=0.5$。再流畅的反思也不能从同一条回执辨出隐藏状态。若可以可靠读回报表，则先按行号确认第 42 行是否存在，就有机会消除这份不确定性。这个上限仅针对上述玩具条件；若按同一个行号重复写入也只留下同一条记录（幂等写入），结论便不适用。

实际比较可分两步，每次只改一项：

1. **研究文字的作用。** 从同一份失败快照出发，统一保留现场并开放读回。固定模型、总调用和词元上限，分别提供不含任务信息的等长占位、前一次轨迹、仅含已核实状态的摘要、状态摘要加诊断。用同样长度的中性文字填补缺失段。比较是否先查状态、是否恰好三行、是否在预算内完成，另记实际调用与词元消耗。
2. **研究环境能否重置。** 固定反馈和记忆内容，只切换清空报表重新执行或保留部分写入继续。分“超时且已写入”“超时且未写入”分别报告；记录首次恢复所需步数、过程中是否曾重复写入、最终是否只有三条目标明细。即使最后多余的一行被删除，也不能把它记成全程无重复操作。

**读后自测：** 看到一条越来越高的成绩曲线，先找出哪几题已经不再参加考试；看到一个漂亮的纠错案例，再问环境替它撤销了哪几步。Reflexion 的关键贡献是让失败留下能影响后续行动的文字。要把这个结论延伸到真实工作流，下一项证据应来自保留错误现场、能检查操作历史的实验。

---

**核查范围。** 阅读正式正文、图 1–7、表 1–5 与附录中的示例和限制；核对作者仓库固定版本的控制流、ALFWorld 状态快照、HotpotQA 文本记录、HumanEval Python 与 Rust 的最终判分。读者复算只读取公开数据，不执行原程序或重新调用模型；示例、配对计数和控制实验设计不算独立重复研究。图示、正文与公开日志不能一一对应之处分别保留。

[paper]: https://proceedings.neurips.cc/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf
[repo]: https://github.com/noahshinn/reflexion/tree/218cf0ef1df84b05ce379dd4a8e47f17766733a0
[gen]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/alfworld_runs/generate_reflections.py#L12-L47
[hist]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/alfworld_runs/env_history.py#L43-L52
[main]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/alfworld_runs/main.py#L85-L114
[alf]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/alfworld_runs/alfworld_trial.py#L105-L132
[base]: https://github.com/noahshinn/reflexion/tree/218cf0ef1df84b05ce379dd4a8e47f17766733a0/alfworld_runs/root/base_run_logs
[ref]: https://github.com/noahshinn/reflexion/tree/218cf0ef1df84b05ce379dd4a8e47f17766733a0/alfworld_runs/root/reflexion_run_logs
[loop]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/alfworld_runs/alfworld_trial.py#L46-L72
[repeat]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/alfworld_runs/env_history.py#L11-L24
[early]: https://github.com/noahshinn/reflexion/blob/4e42b24dab6b40c05cd82d10e357128834ca93ad/alfworld_runs/alfworld_trial.py#L54-L84
[hotagent]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/hotpotqa_runs/agents.py#L108-L120
[hotno]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/hotpotqa_runs/root/CoT/no_context/reflexion/100_questions_5_trials.txt
[hotgt]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/hotpotqa_runs/root/CoT/context/reflexion/100_questions_8_trials.txt
[hotreact]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/hotpotqa_runs/root/ReAct/reflexion/100_questions_7_trials.txt
[epm]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/hotpotqa_runs/root/CoT/context/last_trial/100_questions_8_trials.txt
[epmr]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/hotpotqa_runs/root/CoT/context/last_trial_and_reflexion/100_questions_5_trials.txt
[progc]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/programming_runs/reflexion.py#L33-L98
[pyb]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/programming_runs/root/simple_human_eval_py_logging/humaneval-py..gz_simple_1_gpt-4_pass_at_k_1_py.jsonl
[pyr]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/programming_runs/root/reflexion_humaneval_py_pass_at_1/reflexion_humaneval_py_pass_at_1.jsonl
[rsb]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/programming_runs/root/simple_humaneval_rs_hard50/humaneval-rs._simple_1_gpt-4_pass_at_k_1_rs.jsonl
[rsall]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/programming_runs/root/reflexion_humaneval_rs_hard50/humaneval-rs._reflexion_5_gpt-4_pass_at_k_1_rs.jsonl
[rsnoT]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/programming_runs/root/immediate_reflexion_humaneval_rs_hardest50/humaneval-rs-hardest50._immediate-reflexion_5_gpt-4_pass_at_k_1_rs.jsonl
[rsnoR]: https://github.com/noahshinn/reflexion/blob/218cf0ef1df84b05ce379dd4a8e47f17766733a0/programming_runs/root/immediate_refinement_humaneval_rs_hardest50/humaneval-rs-hardest50._immediate-refinement_5_gpt-4_pass_at_k_1_rs.jsonl
