# K03｜AndroidWorld：点中了编辑框，为什么还是没改对笔记？

[本轮导读](README.md) · [原理地图](../README.md) · [精读书单](../reading-list.md)

**AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents**

Christopher Rawles 等，Google DeepMind / Google，ICLR 2025。 [正式论文与附录](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf) · [arXiv v5](https://arxiv.org/abs/2405.14573v5) · [作者代码快照](https://github.com/google-research/android_world/tree/19656bb86e1a2234af0460fdd0e33df52a6594ed)

先看 [图 7，p.25](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=25)。用户要求在旧笔记**最前面**加一段文字，空一行，保留原文，再改文件名。左图里，绿色框准确地框住了编辑区。右图里，新增文字也确实进了编辑区，智能体还点了保存。错误发生在两个画面之间：它点中了一整块文本区域，光标落在末尾，结果把前缀写成了后缀。

如果我们只给“点中了目标元素”打分，这一步可能满分。如果只问“指定文字是否出现在笔记里”，保存后也可能满分。用户却要一份**顺序正确、文件名正确、原文未损坏**的笔记。一个控件的边框，无法表达这三个条件。

**这篇论文最值得学的地方，是把“任务做成了”变成一个可以检查、改变和反驳的判断。** 先把一条自然语言指令变成可核查的环境变化，再改变任务参数，观察同一个智能体在哪些实例上失效。读完还要再往前问一步：如果验收程序和用户真正关心的条件有差距，分数究竟奖励了什么？

> **证据口径**：页码、图表和论文结果均据 ICLR 正式版。实现核对固定在作者仓库 [19656bb，2025-04-30 UTC](https://github.com/google-research/android_world/commit/19656bb86e1a2234af0460fdd0e33df52a6594ed)，未把它当成论文运行时已证实的精确版本。下文区分原文报告、读图反算、代码静态核对和自拟对照。未运行手机、模拟器或在线应用，也未取得表 3 的逐次原始轨迹。

## 1｜先拆掉“116 道题”的错觉

离线演示回答“人在这张屏幕上下一步点了哪里”。它很难判定另一条路径是否同样可行，更看不到智能体点错后会不会恢复。在线环境能让动作真正改变下一屏，却遇到新问题：应用通常不会主动告诉评测者，刚才用户交代的事情完成了没有。请人逐次看回放很贵；只比最后一张截图，可能奖励看似正确的草稿，也可能惩罚做完后返回首页的正确操作。

[表 1 与 §2，pp.3–4](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=3) 把这几个维度分开。比如 AndroidControl 在该表有 833 个应用和 15,283 个模板，但没有交互环境；OSWorld 有桌面环境和设备／云状态验收；WorkArena 已有一类任务对应多个实例。AndroidWorld 的独特组合是**真实 Android 应用、可重建的任务初态、与参数同步变化的验收逻辑**。不是声称此前没人做多实例，也不是应用数越多评测就一定越好。

把 [图 1，p.2](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=2) 中的箭头重新画成两条通道：

~~~text
出题端：模板 t + 参数 z → 指令 g、初始状态 s₀、验收条件 V、步数上限 S
                              ↓                    ↑
行动端：看到 o₀ → 动作 a₀ → 新状态 s₁ → … → 停止或超限 → 交卷
                              ↓
                   下一次观察 o₁ 可能来得太早
~~~

这里的状态包括文件、数据库、设置和界面。智能体主要看到界面的投影，验收程序则能查到它未必看得到的底层记录。两条通道不对称，正是这个基准有用的原因：**模型不必能读数据库，评测者仍可用数据库检查它。**

以记一笔支出为例，四种统计单位不能互换：

| 单位 | 一个具体例子 | 换了什么 |
|---|---|---|
| 模板 template | 在记账应用里新增一笔支出 | 任务家族与判分规则 |
| 实例 instance | 这次金额、类别、备注、呈现格式及已有干扰记录 | 用户要做的具体事情和起始环境 |
| 尝试 episode | 重置后，让同一个智能体再做一次同一张题 | 一次完整执行；参数可以不换 |
| 步 step | 横向滑动类别栏一次，或报告结束 | 一次决策机会；不是一次完整尝试 |

固定一个实例做 20 次，问的是“这张题能不能稳定做对”。每次重新抽参数做 20 次，问的是“从这个出题器抽题，平均做得怎么样”。后者既包含实例难易差，也包含执行本身的不稳定。两者都不等于给一次请求 20 次机会、只要有一次成功就算过。

[§3.3，pp.5–6](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=6) 的主要配置是 Pixel 6 模拟器、Android 13；任务开始时把设备时间设回 2023-10-15 15:34 UTC。日期固定了，“这周”“下周二”才有可重建的参照。开源应用取固定版本，系统应用由系统版本固定；优先选择无需登录、数据留在本机的应用。代价是登录、跨设备同步、远程服务故障与真实账户权限并没有被同等覆盖。[附录 D.1](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=19) 还明确承认纳入了部分下载量低于百万的应用，不能把附录 A 的简写读成无例外的准入线。

**模板能生成很多题，不等于这次测了很多题。** 作者代码把总种子、模板名与实例序号合成实例种子；提供总种子并要求固定参数时复用序号 0。相同种子只约束被它控制的随机生成，不锁住推理服务、线程调度或动画。[出题逻辑](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/suite_utils.py#L133-L172) 与 [初始化时再次设种子](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/task_evals/task_eval.py#L136-L151) 可以交叉看。固定快照的 [任务元数据](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/task_metadata.json) 有 116 条，读者计数其中 96 条带 `parameterized` 标签。没打标签不必然代表没有随机量，但确有 [参数生成直接返回空字典的复合任务](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/task_evals/composite/system.py#L61-L96)。表 1 的“∞”宜读成整套任务可持续生成新实例，不能逐行解释成每个模板都有无限种操作结构。

## 2｜把出题、执行和判分连在一起读

### 新增一笔支出：先保留旧账，再验新账

[图 8 与附录 E.5，p.26](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=26) 最容易被误读成“模型连分类都不会”。其实类别栏只能显示一部分选项。Housing、Social 在首屏可见；Food、Other 需要先横滑。替换一个类别词，任务就多了一次用户没有明说的操作：发现这是可滚动的局部控件，决定往哪里滑，再重新找目标。

再读 [表 5，p.23](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=23)，会遇到一个真正影响复现的问题：新增支出那一行的初始化描述却写成了准备一笔待删除的支出。若照字面先把正确支出塞进数据库，最后只查“是否存在”，不做任何事也有可能过关。这里不能停在简表。

- **出题**：[ExpenseAddSingle](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/task_evals/single/expense.py#L249-L317) 生成 1 条目标、10 条噪声记录，噪声名称排除目标同名；指令还可在 CSV 与文本块之间切换。类别不是唯一会变的变量。
- **初始化**：[SQLite 基类](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/task_evals/common_validators/sqlite_validators.py#L257-L283) 清理目标表，写入噪声，记录执行前的行。此处不是把目标作为旧账预先写进去。
- **验收**：[增行完整性检查](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/task_evals/common_validators/sqlite_validators.py#L149-L192) 要求目标匹配、总行数按预期增加、原有行仍在。支出任务比较名称、金额、类别和备注；名称与备注容许模糊匹配，金额、类别要求相等。

故意试三个反例：只把表单填好没保存，目标行缺失；多保存一次，行数多一条；改坏一笔旧账再补进新账，原行保留检查可能失败。三者都比“有没有看到保存成功提示”更接近用户要求。但检查仍只覆盖指定表与字段，不能证明其他应用、其他表或全部中间步骤都没有副作用。

### 查询本周活动次数：干扰项也得纳入标准答案的定义

查询任务的目标是回答，不是修改状态。按 [附录 D.3，p.21](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=21)，作者用结构化定义描述指令、取值、初始化与验收，并允许从初态做计数、求和或直接取值。假设本周目标种类有 3 条记录，出题器又随机补了一条同周同类的“干扰项”，那正确答案就变成了 4。要么生成时排除它，要么重新计算答案，否则“模型错了”其实是出题器错了。

这也解释了为什么用语言模型批量起草任务仍需人工审查：字段遗漏、虚构字段、参数没真正参与题目，都会让一个语法合格的定义变成一张坏试卷。反过来，即使答对了 3，也不能仅据这个数字证明模型查看过正确记录、没有碰别的数据。

### 回到开头：两种“编辑笔记”不是同一道题

| 证据 | 具体要求 | 固定快照中的评分 |
|---|---|---|
| [图 7 的实例](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=25) 对应 [MarkorAddNoteHeader](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/task_evals/single/markor.py#L734-L806) | 加前缀、空一行、保留正文并改名 | 旧文件名不能再存在；新文件必须存在；新内容对照“前缀 + 两个换行 + 原文 + 末尾换行”严格比较 |
| [图 3／E.4 的 EditNote](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=25) 即 [MarkorEditNote](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/task_evals/single/markor.py#L169-L282) | 同一文件内，随机选加头、加尾或替换 | 生成对应预期文本，处理回车与首尾空白后做模糊比较；不要求改名 |

这里有两处实质差别。其一，附录 F [p.29](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=29) 和元数据对加标题任务的简写没提改名，图 7 的具体请求和固定代码却都有。其二，[严格比较的工具函数](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/utils/file_utils.py#L548-L577) 会先去掉回车符，并非原文件逐字节比较；另一条路径的 [模糊函数](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/utils/fuzzy_match_lib.py#L20-L51) 默认忽略大小写，以序列相似度至少 0.9 为通过条件。图 7 说明光标控制可以出错，**不能把这条失败轨迹直接拿去解释图 3 的 EditNote 成功率**。

拿前几轮的价目表做一个离线反例。第 37 行本应写 `row=37; price=28`，实际写了 `row=37; price=29`。两串各 16 个字符，只有最后一位不同。用同一标准库比较规则复算，相似度为 2 × 15 / (16 + 16) = **0.9375**，超过 0.9；若按金额字段核对，28 ≠ 29。这个例子只测试匹配规则，不是论文里发生的错误，也不表示该模板实际生成过这串价格。它说明：**字符很像，可以和关键事实错误同时成立。**

## 3｜评分器不是旁白：结束、成功、满分是三件事

[表 2 与 §3.4–3.5](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=6) 给了几种不同的判据。指定日程是否存在可以查数据库，图画是否存到指定位置可以查文件，设置定时器但不要启动则可能靠当前界面。由底层状态验收的好处是，界面按钮换了位置，正确结果未必随之失效；局限是评测者先要决定，哪些状态足以代表完成。

把 [执行循环](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/episode_runner.py#L70-L104)、[任务评分及记录](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/suite_utils.py#L243-L289) 和 [M3A 的停止分支](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/agents/m3a.py#L505-L519) 合读，可以发现一个容易被“终态判分”四个字掩盖的门槛。在该快照 Android 主任务的正常路径里：

$$
Y=\mathbf{1}\{\mathrm{done}\}\,V(s_0,s_T,\mathrm{answer};z).
$$

这里的 `done` 是执行结束的标记，不是“检查无误”。M3A 报告任务不可行也会结束；反过来，若最后一次允许的动作刚好把文件保存正确，却没有在预算内结束，执行循环返回未完成，任务检查值即使为 1，记录分仍为 0。MiniWoB 另有环境终止函数，不能把两者的停止方式视为完全相同。

复合任务又引入第二层区别。以 [先开 Wi-Fi 再打开应用](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/task_evals/composite/system.py#L25-L49) 为例，两项检查取平均。只满足其一是 0.5，两项成立才是 1。两项相加本身不编码先后顺序，除非子检查另有路径证据，否则不能从得分反推“先做了哪一步”。[建笔记并分享内容](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/task_evals/composite/markor_sms.py#L60-L68) 也用均值。甚至同一次 0.5，在该快照的控制台用 `> 0.5` 判为失败，写进结果的数值仍是 0.5。

这对读表 3 有直接后果：若假设 116 道题各一次、全都二值、等权且无缺失，那么 35/116 = 30.17%，36/116 = 31.03%，没有整数题数四舍五入到 30.6%。**35.5/116 = 30.60% 是一种兼容解释，不是已恢复的通过清单。** [异常记录](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/suite_utils.py#L544-L558) 还可能把分数记为缺失；[汇总逻辑](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/suite_utils.py#L672-L727) 先按模板求均值，再对模板均值求平均。没有逐次日志，不能指定哪道题得了半分、异常是否发生，或把论文结果宣布为恰好 35 道完整成功。

一个更直观的比较：甲在两个复合任务上各做完一半，乙完整做好一个、另一个全错。均分都是 0.5，能交付给用户的完整结果却可能是 0 件和 1 件。想判断实际可用性，至少还要另报满分率、超限率和越界副作用。

## 4｜M3A 如何把“看到”变成“下一步”

[§4.1、附录 C 与 E.1–2](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=7) 的 M3A 是零样本交互智能体，不是先在 116 个任务上训练出来的新基础模型。它每一步有两次不同的判断。

1. **行动前选操作。** 输入用户目标、可用动作、操作指南、此前各步摘要，以及由 Android 无障碍树提取的界面元素。元素可以包含文字、内容说明、边界及是否可点击、可滚动、选中等状态。文本版不是只读用户指令，它已经获得结构化界面信息。多模态版另看原截图与叠加索引框的截图；[图 5](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=24) 的绿色框和编号来自同一套元素。模型输出所选动作与理由，涉及元素时可按编号定位。
2. **执行后判断变化。** 把刚做的操作、理由和前后两份界面交给模型，让它概括意图、是否奏效、可能失败的原因以及下一步建议。摘要成为下一轮历史。这是同一回合内的自我检查，不是评测器逐步给出标准答案，也不是失败后重新开一局的学习。

动作空间决定了模型能否落实判断。[附录 C.2](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=18) 既有点击、长按、滚动、键入、返回、回首页、启动应用，也有等待、回答和报告结束。选择了正确的文本框，仍要解决框内光标位置；能打开应用，不等于能调用任意业务接口。环境另提供高层接口供扩展，不能据此断言表 3 的智能体可以直接改写判分数据库。

### 异步界面里，什么才算“动作之后”？

点下保存、界面显示变化、无障碍树更新、数据写入完成，未必发生在同一时刻。[附录 C.1](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=17) 将观测拆成 RGB 像素（2400 × 1080 × 3）、原始无障碍树及处理后的元素列表，并允许等待显示稳定。固定代码提供了比“等一下”更精确的解释：

- [稳定检测](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/env/interface.py#L243-L295) 默认阈值为 3，轮询间隔目标 0.5 秒，超时 6 秒。它比较的是连续取得的 **UI 元素列表**；超时也会返回状态。元素相同不等于像素相同，更不是数据库提交回执。
- [运行入口](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/run.py#L205-L222) 对主任务把通用等待参数设为自动；[基类](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/agents/base_agent.py#L101-L116) 在此模式请求稳定检测。文本实现 [T3A](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/agents/t3a.py#L421-L451) 在正常动作后沿用这条路径；多模态 [M3A](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/agents/m3a.py#L519-L542) 在生成反思用的后态时，先等[默认 2 秒](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/agents/m3a.py#L335-L355)，然后直接取状态。不能概括为两个版本每步都等两秒。
- [执行端](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/env/interface.py#L297-L312) 对一般界面动作会再取一次元素列表交给动作实现。若推理期间列表顺序变化，早先选的编号是否仍指同一对象，就需要记录前后映射来验证。这是潜在混杂，不是已查明的论文失误数量。

于是出现一种可检验的失败机制：模型第一次做对了，却在过早取得的画面里没看到变化，摘要写成“未成功”，于是又做一次。另一种相反情况是界面看似正确，模型过早结束，持久状态仍不符合目标。看到最后一帧和一条失败记录时，两种情况的修复方向完全相反。

### 把作者的错误分类变成可区分的诊断

| 原图 | 可直接看见或由图注报告的现象 | 下一步该固定什么、改变什么（读者设计） |
|---|---|---|
| [图 6a](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=24) 感知 | 没认出“全天”框当前未勾选 | 固定截图，显式给出勾选状态，看是否仍选错 |
| 图 6b 状态判断 | 误以为笔记名已经填好，把正文输入名称栏 | 保留界面，只把历史摘要替换为核实过的字段状态 |
| 图 6c 应用知识 | 反复寻找并不存在的全部删除入口 | 固定目标与预算，仅给出该版本支持的操作，检查能否改走逐项路径 |
| [图 7](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=25) 动作定位 | 选对编辑区，光标落在末尾 | 保持文字完全相同，只改变是否显示光标位置，或另外提供定位到开头的动作 |

这些截图给了错误的**可能机制**，不是四类错误在 116 个任务中的占比。尤其图 6b 可能和图 6a 共享上游原因：历史里的一次错误观察，足以制造随后看似独立的推理错误。

## 5｜读表 3：多给一张图，到底有没有用？

[表 3 与 §4.2，p.8](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=8) 的主比较固定任务种子 30、温度 0，步数上限通常约为人类所需步数的两倍。下表是作者报告的成功率（%），不是新跑分。“树”指无障碍树衍生的文本元素，“图＋树”指论文标作 SoM 的配置。SeeAct 的两阶段输入顺序与 M3A 不同。

| 智能体 | 基础模型 | 输入 | AndroidWorld | MobileMiniWoB++ |
|---|---|---|---:|---:|
| 人类 | — | 屏幕 | 80.0 | 100.0 |
| SeeAct 移植版 | GPT-4 Turbo | 图＋树 | 15.5 | 66.1 |
| M3A-Simple | Gemma 2 27B | 树 | 3.4 | 35.5 |
| M3A-Simple | Gemini 1.5 Pro | 树 | 14.7 | 55.2 |
| M3A-Simple | GPT-4 Turbo | 树 | 19.8 | 67.7 |
| M3A | Gemma 2 27B | 树 | 9.5 | 45.6 |
| M3A | Gemini 1.5 Pro | 树 | 19.4 | 57.4 |
| M3A | Gemini 1.5 Pro | 图＋树 | 22.8 | 40.3 |
| M3A | GPT-4 Turbo | 树 | 30.6 | 59.7 |
| M3A | GPT-4 Turbo | 图＋树 | 25.4 | 67.7 |

**先核分母。** 主套件 116 个模板；[§3.6 与附录 C.3](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=19) 说移动端支持 92 个 MiniWoB++ 任务，表 3 实际只测其中 62 个。后者在 WebView 中由 JavaScript 管理出题与验收，智能体没有原网页 DOM；HTML 日期输入框可能变成 Android 日期选择器，选文字要用触摸手势。部分实时、拖动或渲染异常的题被排除。原电脑版、可运行的移动版和实际入表的子集不是同一分母。表 1 的 114 减附录列的 12 也不等于 92，不宜用这几个数自行补出完整筛选流程。

**再做同模型差分。** 新配置减旧配置，单位均为百分点：

| 只按表头对齐的比较 | AndroidWorld | MobileMiniWoB++ |
|---|---:|---:|
| GPT-4 Turbo，完整 M3A，图＋树减树 | −5.2 | +8.0 |
| Gemini 1.5 Pro，完整 M3A，图＋树减树 | +3.4 | −17.1 |
| GPT-4 Turbo，同为树，完整减 Simple | +10.8 | −8.0 |
| GPT-4 Turbo，同为图＋树，M3A 减 SeeAct | +9.9 | +1.6 |

最有信息量的不是最高分，而是**头两行在两个套件上都反向**。作者推测，移动网页的无障碍树更不完整，图像能补信息。GPT-4 Turbo 那一行与这个解释相容；Gemini 那一行提醒我们，信息即使存在，具体模型也未必会有效利用。还缺对每一屏“目标是否出现在树里”的独立标注。固定快照中，[文本版串行化完整元素对象](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/agents/t3a.py#L186-L203)，[图文版选择部分字段](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/agents/m3a.py#L202-L265)；加上前述后态等待差异，不能把配置差直接命名为纯视觉效应。

第三行同样容易看错。移动网页上两个 67.7 看起来打平，却分别是 Simple 的树与完整版本的图＋树。保持树不变，完整版本实际低 8.0 个百分点。Simple 同时拿掉指南和反思，因此主套件的 +10.8 也不能单独记在反思名下。至少需要“指南有／无 × 反思有／无”四格，并报告额外模型调用与耗时。

最后一行比较的是两套系统。按 [§4.1.2 与附录 E.6](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=27)，移植后的 SeeAct 先根据截图和动作史规划，再从文字候选中定位；候选由树产生，不再用原网页排序器，过滤后多数屏幕不足 50 个候选。它还改了移动手势、历史记录方式和停止指令。与 M3A 的差距不能单独归因于“记忆更好”或“网页模型不会用手机”。

**人的基线也有条件。** [附录 D.4](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=22) 中，给图 2 标难度、估计步数并找出 30 多处问题的是 6 名有编程能力的志愿者；实际评测人类表现的是另 2 名软件工程师，每人每题一次。80.0% 不是普通用户总体的能力上限。[§4.3](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=9) 报告 M3A 平均约 3.9 分钟，文本版约 2.5 分钟；没有逐题成功、超限及等待时间联表，不能由此算出视觉推理本身每题多耗了 1.4 分钟。

## 6｜读图 3：同一道题做二十次，为什么不等于换二十道题？

[§5，pp.9–10](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=9) 先对主套件换种子。M3A、GPT-4 Turbo、树输入得到 27.6%、26.3%、33.2%。复算均值 29.03%，极差 6.9 个百分点。表 3 的 30.6% 是特定种子的主结果，不是三次均值。不要把 30.6% 自动并入三次再算“论文平均”，也不要用这里的极差给另一个配置补误差条。

接着作者选了五个模板，比较固定参数重复与重新抽参数。[图 3](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=10) 横轴是五种任务，纵轴是成功率，不是所需步数；点纹与斜纹分别对应固定与变化条件。下表依据柱高、正文的 20 次试验说明和 Wilson 区间反算，**不是作者逐次日志**。正文此处把模型简称为 GPT-4，主表写作 GPT-4 Turbo；没有据此另行指定接口快照。

| 图中简称 | 固定种子 | 不同种子 | 差值（百分点） | 附录 F 步数上限 |
|---|---:|---:|---:|---:|
| AddExpense 新增支出 | 0% ≈ 0/20 | 45% ≈ 9/20 | +45 | 12 |
| DeleteFile 删除文件 | 10% ≈ 2/20 | 30% ≈ 6/20 | +20 | 10 |
| EditNote 编辑笔记 | 0% ≈ 0/20 | 30% ≈ 6/20 | +30 | 12 |
| DeleteEvent 删除指定相对日期的日程 | 10% ≈ 2/20 | 20% ≈ 4/20 | +10 | 12 |
| CountActivities 统计本周指定活动 | 25% ≈ 5/20 | 25% ≈ 5/20 | 0 | 10 |

**为什么有把握按每根柱 20 次读？** 图注给的是二项比例的 95% Wilson 区间。取样本比例 $p$、样本数 $n$、$z=1.96$，按下式验算：

$$
\frac{p+z^2/(2n)\ \pm\ z\sqrt{p(1-p)/n+z^2/(4n^2)}}{1+z^2/n}.
$$

0/20 得 [0, 16.1%]，9/20 得 [25.8%, 65.8%]，6/20 得 [14.5%, 51.9%]，都与图中端点吻合。若把 20 次均分成每组 10 次，既不能得到 45% 的二值成功率，0/10 的上界也会变成约 27.8%。这项交叉核对支持读图口径，不会恢复每次抽到的类别或失败轨迹。图上只给新增支出和编辑笔记标了显著差异（作者阈值 p < 0.05）；不把另外三项说成显著，也不凭两根误差条是否相交替作者指定检验。

**两条容易得出的错误结论：**

- “固定 0/20，所以它完全不会记账。” 固定实例碰巧要求不在首屏的类别，有可能反复触发同一难点；0/20 本身也不是对总体零概率的证明。换种子后出现成功，说明能力有条件，不说明换种子让模型学会了横滑。
- “换种子误差条更长，所以实例差异贡献了这么多方差。” Wilson 区间描述比例估计的不确定性，在同样样本数下，其宽度随比例变化。仅把成功率从 0 移到 0.45，区间就会变宽。固定条件仍有 2/20 或 5/20，提示执行本身也不稳定；模型、环境和观测时序尚未被逐一分离。

可以把这个问题写得更准确。固定一个模板及策略，令 $Z$ 为随机实例，$Y$ 为一次执行的得分。则

$$
\operatorname{Var}(Y)
= \mathbb{E}_Z[\operatorname{Var}(Y\mid Z)]
+ \operatorname{Var}_Z(\mathbb{E}[Y\mid Z]).
$$

第一项是“同一张题重做也会波动”，第二项是“换题后平均难度变了”。只精确测一个实例、对其余很多实例各做一次，仍无法知道其余每张题内部有多不稳定。尤其 CountActivities 的两个 25%，既可能是所有实例都约有四分之一机会成功，也可能是四分之一实例总能做对、其余永远做错。均值一样，改进策略截然不同。

作者还在 Pixel 5／Android 12 得到 28.4%。这是另一组设备与系统组合上的观察，不是只改变 Android 版本的对照。不能据此算出操作系统贡献了多少损失，或断言对所有分辨率和系统版本稳健。

## 7｜把附录 F 的 116 行数一遍：图 3 没考到哪一段？

这是能独立核查图 3 外推范围的一步。按 [附录 F，pp.28–36](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=28) 的每个模板记一次任务类型和 S 列。跨行折断的名称、验证方式与应用名合并回同一行；不按换行符或应用数计数。再用 [E.4 的完整模板名](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=25) 匹配五根柱。**S 是允许的最大步数，不是实际用时、实际步数或最短正确路径。**

| 正式版行类型 | 模板数 | S 的总和 | 中位数 | S > 12 的模板 |
|---|---:|---:|---:|---:|
| TC，要求完成操作 | 91 | 1,903 | 14 | 50 |
| IR，要求回答问题 | 25 | 282 | 10 | 3 |
| 合计 | 116 | 2,185 | 12 | 53 |
| 其中图 3 五项 | 5 | 56 | 12 | 0 |

复算的最短路径：第 28 到 36 页逐页分别有 11、16、12、15、13、12、15、18、4 行，共 116 行；S = 10 有 46 行，S = 12 有 17 行，其余 116 − 46 − 17 = **53 行，约 45.7%**。全表平均上限 2,185 / 116 ≈ 18.84；图 3 五项平均 56 / 5 = 11.2。举三个未被这五项覆盖的实例家族：[有序合并三条笔记上限 78 步](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=30)，[录制指定轨迹 120 步、添加多条食谱 68 步](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=31)。

五项横跨输入、删除、查询等不同操作，确实能揭示实例参数影响表现；但**全都落在步数预算中位数及以下**。没有一项直接告诉我们，长任务中一次错误摘要会累积多久，或者 78 步的任务在换实例后是否更容易超限。这不是把上限等同于难度，而是给“覆盖了不同复杂度”标明一个可检查的边界。

两条交叉核验还能避免后续资料整理失真：

- [表 4](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=20) 的 20 个应用计数相加为 123。跨应用任务可以牵涉多个应用，应用计数不能直接当作互斥模板数；也不能凭差额宣称恰有 7 个跨应用任务。
- 按 F 中写出的验证方式，数据库查询 50 行、文件系统 24 行、字符串匹配 20 行、系统接口 14 行、UI 元素 7 行、文件与数据库混合 1 行。这是**表格标签**，不是代码覆盖率。比如 [p.36](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=36) 将 VLC 播放列表标为字符串匹配，[表 5](https://proceedings.iclr.cc/paper_files/paper/2025/file/01a83bc2f2732a58e6aa731e659e7101-Paper-Conference.pdf#page=23) 和作者的 [查询](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/task_evals/single/vlc.py#L33-L71) 与 [验收](https://github.com/google-research/android_world/blob/19656bb86e1a2234af0460fdd0e33df52a6594ed/android_world/task_evals/single/vlc.py#L144-L150) 却表明先读数据库、取播放顺序再比较。只读标签会漏掉证据来自哪里。

## 8｜怎样做下一次实验，才知道该改模型还是改界面？

下面是读者提出的**离线、合成对照**，不属于论文实验。仍用一张 100 行价目表：把第 37 行的价格从 28 改为 29，其他 99 行不许变化。固定初态与正确终态，先只改变操作后能否及时看到新值。设模型的简单策略为“若仍看到 28，就再按一次加一”。表中按每次按键都已对内部状态生效手算：

| 条件 | 第一次按键后，真实值／模型可见值 | 下一步 | 真实终值 |
|---|---:|---|---:|
| 同步显示 | 29 / 29 | 结束 | 29 |
| 显示晚一拍 | 29 / 28 | 重复加一 | 30 |
| 同样晚一拍，先等一次刷新 | 29 / 28，刷新后 29 / 29 | 结束 | 29 |

三行使用的是相同加法和同一个目标。第二行不需要引入“模型不会算 28 + 1”的解释。如果把操作改为幂等的“设为 29”，重复写一次仍可得到 29；这时终值又看不出多余操作。于是应同时记录**终值、写入次数、未授权行变化、停止信号、耗时**。最后一次看对不等于中途没有重复写入。

要把同一思路变成对 AndroidWorld 的诊断，我会按下列次序设计：

1. **先控题。** 在模拟界面里把类别是否首屏可见与类别名称交叉安排。同一个 Food 既出现在首屏，也出现在屏外；固定金额、备注、指令格式和干扰项。若换位置就翻转、换词不翻转，才更支持局部横滑是瓶颈。
2. **再控观察和动作。** 各组使用同一元素文本、编号、操作集合和后态等待规则，依次加入原图和编号图。另开实验只增加“将光标放到开头”的动作。如果加原图没用、加动作有效，说明此前的瓶颈更接近可操作性；如果只显式显示光标位置就能恢复，则支持状态不可见的解释。
3. **把重复与抽题分开。** 对每个模板按预先指定的难度因素抽 20 个实例，每个实例独立重置并重复 5 次；不同系统配对使用同一套实例，分别报告同实例重做、跨实例均值和最差条件组。再加入长预算模板，不把同一实例的 5 次当作 5 个独立任务。比较系统时以实例为组做配对分析，并单列超时与运行异常。
4. **最后审计评分。** 预制正确结果、内容相似但关键数值错、目标正确但误改旁项、正确却超限、只完成一半等终态。先看自动判据是否与人工验收一致，再解释智能体的增益。若评分器本身不区分两类错误，优先修正评分器。

和 H02 的 τ-bench 连读：同一任务多跑几次，考的是可靠性；在这里还必须追问，每次是否重新抽了任务参数。和桌面或网页智能体比较时，先对齐**任务分布、能看见什么、能执行什么、何时再观察、何时算交卷**，再比较成功率。否则“更强的模型”很可能只是碰到了不同的操作条件。

回看最初那次失败，真正值得保留的判断是：**点中编辑框只证明选中了对象；光标位置决定操作落在哪里，文件内容决定结果是否正确，而换一批实例后仍能稳定完成，才是可委托性的证据。** AndroidWorld 让这几步可以在同一个移动任务里拆开检查；表 3 的一个百分数无法替我们完成这些检查。
