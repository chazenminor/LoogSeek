# Gemini 3：同日公布的 Pro 和 Deep Think 分数，哪些可以直接比较？

> ID: MK-20261213-LR-534
>
> Google 第 155 项 · 2025-11-18 · Sundar Pichai、Demis Hassabis、Koray Kavukcuoglu，[A new era of intelligence with Gemini 3](https://blog.google/products-and-platforms/products/gemini/gemini-3/) · [Pro 首发总表](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_3_table_final_HLE_Tools_on.gif) · [Deep Think 首发三联图](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/final_dt_blog_evals_2.gif) · [Pro 评测方法与结果，3 页](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_model_evaluation.pdf)
>
> 类型：技术发布精读与评测核查。主对象是 2025 年 11 月的发布文、原图和方法附件。另读评测方的计分说明、后续发布记录及 [Gemini 3 Pro 模型卡，2026 年 5 月修订本](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf)，用来查明口径和版本，不把后来的评测倒填进首发。下文的差值、条件计算与教学例子均非新跑分。

**同一场考试，Google 给了三个分数：37.5%、41.0%、45.8%。最高的那个属于 Pro，不是 Deep Think。** 但是要问不用外部工具时哪个分数高，答案又变成了 Deep Think。

这不是两篇新闻互相矛盾。37.5 和 45.8 写在 [Pro 总表](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_3_table_final_HLE_Tools_on.gif)的同一格里，左边有两行很小的条件；41.0 在下方另一张[三联图](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/final_dt_blog_evals_2.gif)里。把两图沿着同一场考试 Humanity’s Last Exam（HLE）拼起来，才看得到发布文做了哪些比较，又缺了哪个对照。

| HLE，2025 年 11 月 | 不用工具 | 允许搜索和代码执行 |
|---|---:|---:|
| Gemini 3 Pro | 37.5% | 45.8% |
| Gemini 3 Deep Think | 41.0% | 这组首发图未列 |

纵着看第一列，Deep Think 高 **3.5 个百分点**。横着看第一行，允许两类工具的 Pro 高 **8.3 个百分点**。斜着看，带工具的 Pro 比不带工具的 Deep Think 高 **4.8 个百分点**。最后这个差值能描述两套配置在榜单上的先后，却无法回答“换一种推理模式有没有用”。

空格尤其重要。假如有人把 41.0 和 8.3 相加，预测工具版 Deep Think 应得 49.3%，他就额外假设了工具在两种模式中的作用完全相同。如果两者补的是同一批错误，合用时增益可能缩水；如果并行探索恰好能更好地判断哪些结果值得核实，合用时增益又可能放大。**这张表连交互作用的方向都没有测出来。**

## 一、先对齐日期：一次发布，三种不同的“已经有了”

[首发文](https://blog.google/products-and-platforms/products/gemini/gemini-3/)把三件事写在一起：产品开始提供 Pro 预览版，团队展示增强推理模式的评测，以及部分测试人员提前接触该模式。它们并非同时面向同一批人开放。Pichai 的开场还把这代产品的改进概括为能用更少的提示理解用户意图，并强调首次在发布当天就进入搜索。后一句可以对照产品记录，前一句却要看完成同一任务需要多少轮澄清，后面的首发总表没有直接给出这项测量。

| 时间和原件 | 可以定位的对象 | 不能据此推出什么 |
|---|---|---|
| 2025-11-18，[开发者更新记录](https://ai.google.dev/gemini-api/docs/changelog#11-18-2025)和首发文末段 | API 首款 Gemini 3 系列模型是 `gemini-3-pro-preview`。应用、搜索和开发者产品分渠道推出；Deep Think 还在安全测试阶段 | 首发当天的 Ultra 订户已能自行重跑 Deep Think |
| 2025-12-04，[应用上线说明](https://blog.google/products-and-platforms/products/gemini/gemini-3-deep-think/)、[应用变更记录](https://gemini.google/us/release-notes/?hl=en) | Ultra 订户开始在 Gemini 应用中使用 Deep Think。公告重述 HLE 无工具 41.0%、ARC-AGI-2 带代码执行 45.1%，并说明会并行探索多个假设 | 相同分数再次出现就是独立复测，或应用界面能导出评测的全部内部设置 |
| 2026-02-12，[同名模式升级](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-deep-think/) | Google 明示为重大升级；新版 HLE 无工具 48.4%，ARC-AGI-2 84.6%，另向部分用户开放 API 早期访问 | 把 84.6% 放回 11 月的图，或直接把跨版差值当成一种算法的净收益 |
| 2026-03-09，[API 变更记录](https://ai.google.dev/gemini-api/docs/changelog#03-09-2026)与[停用表](https://ai.google.dev/gemini-api/docs/deprecations) | 原 Pro 预览版关停。变更记录明确写道，旧标识当时改指 `gemini-3.1-pro-preview` | 用同一个请求字符串就能重现 11 月的模型 |
| 2026-05，[模型卡第 2、5 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf#page=2) | [官方目录](https://deepmind.google/models/model-cards/)的 Pro 行标着 2025-11-18，但链接到的文件内页写明最后更新于 2026 年 5 月；第 5 页特意把成绩标为 2025 年 11 月 | 把这份 PDF 的全部说明都当成首发时已有的文字，或把第 5 页视为 5 月新测 |

这两种版本变化正好相反。API 名称可以不变，背后的模型却变了；PDF 的日期可以变，里面的成绩却仍是旧的。核对[方法附件第 3 页](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_model_evaluation.pdf#page=3)、[模型卡第 5 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf#page=5)与发布图，连 HLE 的双行、SWE-bench 的非领先值、长上下文的两种汇总方式都吻合。三份材料可相互校对，但算不上三次实验。本文没有拿到单独冻结的 11 月首版模型卡，涉及修订内容时以文件内页为准。

### Pro 的一次作答与 Deep Think 的一次作答

[模型卡第 2 至 3 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf#page=2)把 Pro 描述为原生多模态的稀疏混合专家 Transformer：每个输入 token 只路由到一部分专家。模型接收文本、图像、音频、视频，文本输出上限为 64K token，输入上下文上限为 1M token。模型卡把 Deep Think 列为推理时可选模式；12 月上线说明另交代了并行探索。这里有两个层次的计算成本：

- **一次前向计算要调用多少参数？** 稀疏路由改变的是这件事。它没有给出一次回答一共要做多少步。
- **为了交出一个答案，系统探索多少条可能路径？** 并行探索改变的是这件事。多条路径同时运行时，总计算量可能显著增加，等待时间却未必等比例变长。多个分支若重复同一个错误，增加计算也未必增分。

所以，用户只看到一个答案、评分器只收一份提交、系统内部只算一条路径，是三个不同的命题。[Pro 方法附件第 1 页](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_model_evaluation.pdf#page=1)把模型标为 `gemini-3-pro-preview`，默认使用 API 采样设置，另有说明的项目除外。它还明确排除了在标作单次尝试的设置中用多数投票或并行推理加算。三联图底部虽也指向这份附件，却不能把 Pro 的这条限制原样套到明确采用并行探索的 Deep Think。公开资料没有给出两种模式逐题匹配的计算预算、分支数和取舍规则，也不足以证明所有比较都只拨动了同一份权重上的一个开关。

## 二、首发三联图：先读图例，再读柱高

[三联图原件](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/final_dt_blog_evals_2.gif)的三个面板都画六根柱，分别是 Deep Think、3 Pro、2.5 Pro、Claude Sonnet 4.5、GPT-5 Pro、GPT-5.1。决胜的信息是每幅小图标题下的标记。左、中两幅全体关闭工具；右图单独给出实色与斜纹图例，**只有 Deep Think 那一根带斜纹**。发布文的文字又明确指出所用工具是代码执行。

| 首发任务 | 2.5 Pro | 3 Pro | 3 Deep Think | 按图中显示精度，Deep Think 相对 3 Pro |
|---|---:|---:|---:|---|
| HLE，多学科高难题 | 21.6% | 37.5% | 41.0% | +3.5 个百分点，工具均关闭 |
| GPQA Diamond，专家筛选的科学选择题 | 86.4% | 91.9% | 93.8% | +1.9 个百分点，工具均关闭 |
| ARC-AGI-2，归纳陌生网格变换规则 | 4.9% | 31.1% | 45.1% | +14.0 个百分点，同时改变模式与工具条件 |

**前两行能按“无工具配置”直接排出顺序，第三行只能按“完整系统”排出顺序。** 三行都没把两种模式的资源配平。也不能因为图中选了这三项，就假定整张 Pro 总表的二十项评测都存在相同方向、相同幅度的 Deep Think 增益。

### 1. HLE：能查资料与能更好地推理不是一种干预

[HLE 项目方](https://lastexam.ai/)在 2025 年 4 月确认了 2,500 题的版本，10 月又公布可动态修订的 HLE-Rolling。Google 这张首发图没有给出逐题清单或数据快照。不可直接把 3.5 个百分点乘以 2,500，当成数出来的新增正确题数。

[Google 方法附件第 1 页](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_model_evaluation.pdf#page=1)对来源交代得比大图细。3 Pro 的 HLE 由 Google 自测；2.5 Pro 和 Sonnet 4.5 的 HLE 值来自 Scale AI 榜单，GPT-5.1 来自 Artificial Analysis。带工具的 3 Pro 同时得到搜索和代码执行能力，并对可能直接泄露评测内容的部分网站作了排除。排除措施减少了一类影响，却不是每条检索结果都没触及答案的证明。

工具可能改变两件事：模型能取得的证据，以及验证一项推导的成本。比如题目既需核实一个不常见的常数，又要展开一串算式，搜索能补前者，代码能核后者。两者一起开，8.3 个百分点就分不出分别是谁贡献的。总表同一行其余三列的工具格都是横线，意为**没有列值**，并非零分或不支持。

### 2. GPQA：误差缩小约四分之一，等于修好了四分之一的错题吗？

按图上精度，未得分比例从 8.1% 变为 6.2%。以 8.1 为基准，净减少 1.9 / 8.1 ≈ **23.5%**。这描述剩余错误总量的相对变化，不是逐题观察到的修正率。

做一个教学用的配对例子。假设有 1,000 个同权评分机会，甲答对 919 个，乙答对 938 个。下列两张成绩单有完全相同的汇总分：

| 假想情形 | 两者都对 | 只有甲对 | 只有乙对 | 两者都错 |
|---|---:|---:|---:|---:|
| 乙只补缺口 | 919 | 0 | 19 | 62 |
| 乙改变了错误分布 | 857 | 62 | 81 | 0 |

第一种从甲的 81 个错误中救回 19 个，第二种救回全部 81 个，却把原来答对的 62 个改错。若想让慢模式专门复核快模式拿不准的题，这两种结果对应的策略完全不同。汇总分只固定了“救回减改错”，没有告诉我们哪些题该交给谁。

真实题集还多一重限制。[GPQA 原论文第 6 至 7 页](https://arxiv.org/pdf/2311.12022#page=7)的 Diamond 是按专家与非专家验证结果筛出的 198 题。若假设全套每题恰测一次且只有对错，185/198 约为 93.4%，186/198 约为 93.9%，中间的 93.8% 不能直接来自这种整数计数。Google 说明小型评测有多轮取均值的做法，但没有单列这根 Deep Think 柱的重复次数。这个检查能排除一种天真的换算，不能替作者认定其实际重复数，更不能证明两者差异显著。

### 3. ARC-AGI-2：外部核验解决了哪一半问题？

看若干输入与输出网格的例子，归纳出变换，再为新的输入画出输出。按[评测方指南](https://arcprize.org/guide/1)，尺寸、位置、颜色都相符才算完整预测正确，不是“填对了 45.1% 的像素”。允许代码执行后，系统多了一种检查候选规律的办法；允许并行推理后，它还有机会同时考虑更多种规律。两者可能互补，图中没有给出逐题的实际用法。同一幅图没有给 Pro 带相同代码工具的成绩，也没有给 Deep Think 关闭工具的成绩。**缺的是另外两根柱；即使价格已知，缺失的对照也不会自行出现。**

这里还有一个比柱高更细的计分问题。

- [Google 附件第 1 页](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_model_evaluation.pdf#page=1)总述 Gemini 用 pass@1，小评测可以多次运行后取均值；另在 ARC 专项注明，成绩取自 ARC Prize 核验的半私有集。总述中的一次提交不应自动套到每个外部榜单。
- [ARC Prize 2025 规则](https://arcprize.org/blog/announcing-arc-agi-2-and-arc-prize-2025)说明这套半私有集有 120 个任务，标准为 pass@2，允许两次猜测以容纳歧义。评测方的[公开计分器](https://github.com/arcprize/arc-agi-benchmarking/blob/main/src/arc_agi_benchmarking/scoring/scoring.py#L91-L130)对每个测试输入检查是否有任一候选完全正确，再对本任务中的测试输入取均值，最后[跨任务取均值](https://github.com/arcprize/arc-agi-benchmarking/blob/main/src/arc_agi_benchmarking/scoring/scoring.py#L154-L235)。例如一个任务含两个测试输入，只解出其一，可为该任务记 0.5 分。
- 因而“榜单只跑一轮”“每个输入容许两次猜测”“模型内部并行思考”可以同时成立。公开规则和现行计分器解释了计分单位，不是当时每次请求的日志。两家资料没有逐项调和这两个 pass 口径，引用时应写**ARC Prize 核验的半私有集成绩**，不要自行改写为“单猜正确率”，也别用 45.1% × 120 反推完整解出的任务数。

[ARC Prize 榜单](https://arcprize.org/leaderboard)还能找回发布图省掉的成本维度。选 ARC-AGI-2 的半私有集，区分 Preview 和标有 2/26 的新行。以下数值取自榜单公开数据的 `v2_Semi_Private` 记录，保留两位小数以核对四舍五入：

| 榜单条目 | 分数 | 估计美元/任务 | 和首发图的关系 |
|---|---:|---:|---|
| Gemini 3 Pro，`gemini-3-pro-preview` | 31.11% | 0.81 | 首发 Pro 柱 |
| Gemini 3 Deep Think (Preview) ²，`gemini-3-deep-think-preview` | 45.14% | 77.16 | 与 11 月、12 月所报的 45.1% 相符；² 是重要限定 |
| Gemini 3 Deep Think (2/26)，`gemini_3_deep_think_022026` | 84.58% | 13.62 | 与 2026 年 2 月升级稿的 84.6% 相符，不替代旧行 |

按未舍入的估值，旧增强版每任务成本约为 Pro 的 **95 倍**。榜单脚注 ² 说明旧 Deep Think 的成本是借 Pro 定价暂估的；榜单也对预览结果有保留。此次查到的动态榜单甚至把两条 Deep Think 记录的模型日期都列在 2026 年 2 月 12 日。这里按题集、标识和分数与历史稿交叉核对，发布日期仍以当时的公告为准。Google 首发文给成绩标注外部核验，不能连带把暂估成本变成实价，更不能把这个倍数说成用户账单、算力倍数或等待时长。

[ARC Prize 的 2025 年复盘，Commercial Examples 段](https://arcprize.org/blog/arc-prize-2025-results-analysis)还给出一个很有价值的反例：同一题 `4cd1b7b2` 两者都解出，Pro 用了 96 个推理 token，Deep Think 用了 138,000 个。**这一题花费悬殊，得分差却是零。** 它说明为什么只报正确率会漏掉效率，也恰恰不能拿这道刻意选出的题估计平均消耗。

## 三、把 Pro 总表拆开：哪些提升来自模型，哪些还改变了输入条件？

[总表](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_3_table_final_HLE_Tools_on.gif)有二十个项目，前三项已经读过。把 HLE、AIME 和 MRCR 各自的两行分开，就有二十三个条件。2.5 Pro 在 HLE 和 AIME 带工具的两格为空，剩下二十一个有数值的条件中，按各自指标的优劣方向数，**3 Pro 每一项的显示值都优于 2.5 Pro**。这支持了发布文关于代际进步的核心判断，但还得加三条限定：项目由发布方选出，部分条件共用题集，原图没有提供逐项显著性检验。它并没有证明二十一个独立实验全部显著，更没有说二十项都测过 Deep Think。

[方法附件第 1 页](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_model_evaluation.pdf#page=1)还说明，其他厂商的数值优先取其自报高推理设置，不齐时用可得结果；部分图像、视频和多语言项目由 Google 经对方 API 计算。**同表不等于同一测试员、同一输入处理流程或同一推理预算。**

### 1. AIME 与 Apex：为什么一边满分，一边不到四分之一？

AIME 2025 的 3 Pro 无工具为 95.0%，2.5 Pro 是 88.0%；允许代码执行后，3 Pro 和 Sonnet 4.5 都列为 100%。该行没给其他两列的带工具分数。满分只能说明这套题在这种条件下已无法区分这两列，没说明二者每次推导都正确，尤其不能外推到需要提交证明的任务。

MathArena Apex 的 3 Pro 是 23.4%，2.5 Pro 仅 0.5%。[MathArena 的 Pro 记录](https://matharena.ai/models/gemini_riftrunner)给出 23.44% ± 5.99%，对应的是 Apex，不是另一个 Apex Shortlist。理解这个突出的代际差，得读[出题方的筛题方法](https://matharena.ai/apex/)：

1. 先用包括 **Gemini 2.5 Pro** 在内的四个模型筛选候选题。每个模型试四次，只要其中有答对的，题就出局。
2. 剩下 12 道。六道原本就要最终答案，另六道由证明题改写。原始研究在扩展评测阶段给当时的九个模型每题 16 次机会。初筛全错与复测偶尔答对不矛盾。
3. 新来的 3 Pro 没有参与对自身不利的筛选。这个集合擅长问“新系统能不能攻克上一代经常失败的题”，不适合估算下一场普通数学竞赛的平均代际增益。[评测方的竞赛目录](https://matharena.ai/competitions)也明确提示这种偏向，现将该组列为已停用。

还有一道复核边界：[评测方公开输出集的固定版本说明](https://huggingface.co/datasets/MathArena/apex_2025_outputs/blob/5ab8263f6f0b5bf720a7accf44853fe4df3b3e5e/README.md)写明，因权限原因缺少三道 SMT 题。不能从这里完整重建 12 道的每一次作答，也不能仅凭 23.44% 这个小数就断言后来加入的 Pro 究竟在哪几道题上稳定成功。筛题条件有偏不等于成绩造假；恰当的处理是缩小要回答的问题。

### 2. 视觉项：变化发生在“看见”还是“理解”？

以下成对得分按 2.5 Pro → 3 Pro 排列。数值取自[总表](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_3_table_final_HLE_Tools_on.gif)，输入和计分条件见[方法第 1 至 2 页](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_model_evaluation.pdf#page=1)。

| 评测 | 两代得分 | 实际输入或计分单位 |
|---|---:|---|
| MMMU-Pro | 68.0% → 81.0% | Standard（十个选项）与 Vision 两种设置取均值。没有两项明细，无法说两者各提高 13 点 |
| ScreenSpot-Pro | 11.4% → 72.7% | 屏幕目标定位。3 Pro 的标题成绩还用了截图回传和当时标作即将开放的超高分辨率 |
| CharXiv Reasoning | 69.6% → 81.4% | 验证集的 1,000 个图表推理问题。单位是问题，并非 1,000 篇论文，更不是整篇论文解读通过率 |
| OmniDocBench 1.5 | 0.145 → 0.115 | 正文、公式、表格、阅读顺序四项编辑距离的平均，越小越好。下降 0.030 不等于准确率上升 3 点 |
| Video-MMMU | 83.6% → 87.6% | Gemini 用高分辨率，每帧 280 个 token，温度 0。不能把这个分数无条件套给低成本的视频输入 |

**ScreenSpot-Pro 是全表最好的对照课。** 3 Pro 在普通高分辨率下另报 60.5%，与超高设置差 12.2 个百分点。一个按钮若在输入图中已缩成难以辨认的小块，增加推理步数和给它更多可辨认的像素，解决的不是同一个问题。截图回传还给系统再次观察的机会。发布材料没有把两代的截图功能、分辨率和观察次数逐一交叉，因而不能把总差 61.3 点全归给空间推理，也不能简单减去 12.2 点，把剩下的 49.1 点当成已剥离所有工程差异的能力增益。

### 3. 能放入一百万 token，不等于能在每个位置找对证据

[方法附件第 2 页末](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_model_evaluation.pdf#page=2)对 MRCR v2（8-needle）只用了几行，却决定了能不能画一条长上下文衰减曲线。按[早期 MRCR 任务定义](https://arxiv.org/pdf/2409.12640v2#page=6)，上下文里有多处容易混淆的回答，题目要求找回指定的那一处。这里借它解释任务，不假设首发 v2 逐项沿用了早期评分细节。容量回答的是“材料能不能送进去”，这个任务更关心“能不能按要求把特定一处取出来”。

| 汇总方法 | 2.5 Pro | 3 Pro | 同一行可比的代际差 |
|---|---:|---:|---:|
| 截至 128K 的累计汇总 | 58.0% | 77.0% | +19.0 个百分点 |
| 1M 处的单长度结果 | 16.4% | 26.3% | +9.9 个百分点 |

纵向相减确实能算出 50.7 点，却回答不了“把同一批输入从恰好 128K 拉到 1M，损失多少”。一个平均值和一个端点不能还原曲线。举个极简例子：若较短与恰好 128K 各占一半，94% 和 60% 能平均成 77%，77% 和 77% 也行。即使两者在 1M 都得 26.3%，从 128K 这个点算起的落差依然不同。这里的权重是假设，首发材料还说明该 v2 当时未公开。

语言覆盖也有同样的限制。MMMLU 多语问答为 89.5% → 91.8%，Global PIQA 为 91.5% → 93.4%，后者标注覆盖百种语言与文化。总表不列各语言样本量与低分尾部，不能据此给某一种语言的专业翻译或跨语种图注对齐作保证。

## 四、从偏好票到一年经营：谁在替模型完成工作？

### 1. 三个 Elo 与两个“做成了”的比例

[首发文的推理与开发段](https://blog.google/products-and-platforms/products/gemini/gemini-3/)报 LMArena 1501 Elo、WebDev Arena 1487 Elo；[总表](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_3_table_final_HLE_Tools_on.gif)另报 LiveCodeBench Pro 2439 Elo，2.5 Pro 为 1775。虽然 Google 都标作 Elo，背后的比较对象并不相同。[Arena 说明](https://arena.ai/faq)把用户两两投票的估计方法称作 Bradley–Terry；[WebDev Arena](https://arena.ai/blog/webdev-arena)让用户实际操作同一提示生成的两个网页再投票。[LiveCodeBench Pro 原论文第 21 页](https://arxiv.org/pdf/2506.11928#page=21)则把题目难度和提交是否通过放进评级模型，估计选手实力。三个数字不共用一把尺。1501 减 1487 不是“聊天比网页强 14 分”，2439 也不是这三类能力中最大的绝对量。

如果更关心能不能完成一个工程任务，要转到[方法附件第 2 页](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_model_evaluation.pdf#page=2)里的两组结果。

- **Terminal-Bench 2.0：32.6% → 54.2%。** 公共榜单使用默认的 Terminus 2 代理框架。共同的外层框架减少了一个差异来源，但成绩仍属于“模型在该框架下完成任务”的组合。
- **SWE-bench Verified：59.6% → 76.2%。** 3 Pro 比上代高 16.6 个百分点；同表 Sonnet 4.5 是 77.2%，GPT-5.1 是 76.3%。这行直接排除了“3 Pro 每一项都列第一”的读法，也不够证明它稳定落后 0.1 点。各家使用的外层流程和基础设施不同，且首发表未给差值的误差范围。

Google 对后一项既写单次尝试，又写十轮平均。两者能同时成立。假设一道题独立跑十轮，有三轮修对了。按每轮只交一份、随后求平均，该题贡献 0.3；若十轮中有一轮成功就给满分，它会贡献 1。前者估计一次尝试的表现，后者还需要多次机会与识别成功结果的能力。用十轮平均来减小抽样波动，也没有把同一题变成十种独立的工程问题。

### 2. 客服任务：85.4% 能代表航空客服吗？

τ²-bench 的首发总值由 54.9% 升至 85.4%。[方法附件](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_model_evaluation.pdf#page=2)公开了 3 Pro 拆分：零售 85.3%、航空 73.0%、电信 98.0%。三者相加除以三得 85.43%，与总表吻合。这是行业等权平均，不是已经按真实订单或来电量加权的总成功率。

如果一个假想服务台的需求按零售 10%、航空 80%、电信 10% 分布，而且各行业成功率可原样迁移，算出来只有 **76.73%**。模型一次也没改，差的 8.7 点来自人群构成。真实迁移还得再查：Google 使用了针对各环境调整的指令，模拟用户本身也由 Gemini 扮演。这里测到了与特定模拟用户协作的结果，未测到真实用户表意含糊、反复更正时的同等表现。

### 3. 自动售货机：曲线上的每一天并不是一次独立试验

[发布页原始折线图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/vending_bench_2_final.width-1200.format-webp.webp)标题注明每个模型平均五次运行，横轴为模拟天数，纵轴为平均余额（美元）。各组从约 500 美元出发，早期都有下探；绿色的 Sonnet 4.5 在部分早期时段高于蓝色的 3 Pro。中后段 3 Pro 拉开差距，期间也有多次回落。曲线末端次序与发布表对应：

| 配置 | 一年期末均值，模拟美元 |
|---|---:|
| Gemini 3 Pro | 5,478.16 |
| Claude Sonnet 4.5 | 3,838.74 |
| GPT-5.1 | 1,473.43 |
| Gemini 2.5 Pro | 573.64 |

有一个小小的会计口径差异：总表写平均净值，图的纵轴写平均余额。[Andon Labs 的 Vending-Bench 2 规则](https://andonlabs.com/evals/vending-bench-2)明确按期末银行余额评分，起始资金 500 美元，业务中有采购、交货延迟、定价、销售和退款，资金不足还可能提前终止。按这个定义，3 Pro 平均期末余额比起点多 **4,978.16** 美元，未售出的库存不自动按潜在售价计入。5,478.16 既不是销售总额，也不是扣除现实部署费用的利润。

这种设计奖励了什么？假设两家店年末前都能拿到便宜货，一家买入存货准备来年销售，另一家保留现金。即使前者明年的经营价值更高，按本轮的终点评分也可能更低。它让我们看见模型能否围绕一个长期目标反复决策，却把“长期”具体限定为**这个期限和这个结算规则**。

一笔采购会影响此后许多天的余额，连续数百个点不是数百次独立重复。图中没有五条各自的轨迹、区间或每次终止原因。从五次平均领先推到每次都未偏离任务，少了过程证据。要验证发布文强调的持续性，需要看各次运行是否中断、剩余资金很少时能否恢复，以及失败集中在哪个时段。

[发布文中的 Antigravity 演示](https://blog.google/products-and-platforms/products/gemini/gemini-3/)同样值得按系统阅读。它除了 3 Pro，还集成 Gemini 2.5 Computer Use 与 Gemini 2.5 Image。完成航班追踪应用的展示能说明整个平台可以做到什么，却没有逐个移除这些组件，也没给同类请求的失败分母。把它与售货机结果并列，不会自动产生一个“可靠代办任意事务”的成功率。

## 五、最关乎论文精读的一处反转：事实性总分上升，给定材料的回答反而得分较低

假设要把一篇论文交给模型，要求写清楚哪条结论由哪幅图支持。首发文里最醒目的事实性数字是 **SimpleQA Verified 72.1%**。它恰好不是最接近这项工作的测试。

[SimpleQA Verified 论文，表 7 与结论](https://arxiv.org/pdf/2509.07968#page=10)介绍的是 1,000 个短事实问题，并区分全部问题的准确率、已尝试问题中的准确率及 F1。[Google 后续说明](https://deepmind.google/blog/facts-benchmark-suite-systematically-evaluating-the-factuality-of-large-language-models/)明确把 54.5% → 72.1% 称作两代 Pro 的准确率。它主要问模型凭内部知识能否答出一个简短事实。论文精读却常常要**压住模型已经知道的东西，只写当前文章支持的内容**。一段话即使在现实中碰巧正确，若不是这篇论文的结果，写进“本文证实”一栏仍是错误。

### 1. 70.5% 和 68.8%：先决定引的是哪一份评测

[11 月首发表](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_3_table_final_HLE_Tools_on.gif)把 FACTS Benchmark Suite 标作内部留出评测，列 3 Pro 70.5%、2.5 Pro 63.4%；[方法附件第 2 页](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_model_evaluation.pdf#page=2)明确它不能与过去单独的 FACTS Grounding 直接比。到 [12 月 9 日的 FACTS 团队发布文](https://deepmind.google/blog/facts-benchmark-suite-systematically-evaluating-the-factuality-of-large-language-models/)和 [12 月 11 日的论文 v1 表 1、§2](https://arxiv.org/pdf/2512.10791v1#page=2)，完整套件的得分是 68.8% 与 62.1%。后者每个子任务合并公开和私有集的评测，再对四个任务等权平均。

两组平均数都保留。现有首发附件没有逐项给出内部留出集与后续完整套件的样本对应、判分版本及四个分项。因此可以确定**两处官方记录报告了不同数值**，但既不能断言模型一个月内退步了 1.7 点，也不能认定差值全部来自某一次换题或改判。

### 2. 拆开 68.8，才知道模型究竟进步在哪里

下表只用 [FACTS 论文表 1](https://arxiv.org/pdf/2512.10791v1#page=2)。各子项为准确率（%，± 后为原表 95% 置信区间的半宽），差值是 3 Pro 减去 2.5 Pro 的点估计，不是配对差的置信区间。

| 任务 | 给模型的证据和要求 | 2.5 Pro | 3 Pro | 差值，百分点 |
|---|---|---:|---:|---:|
| Grounding v2 | 按给定文档完成请求，陈述要有依据 | 74.2 ± 2.0 | 69.0 ± 2.1 | −5.2 |
| Multimodal | 看图回答，既要覆盖必要事实，又不能产生矛盾 | 46.9 ± 3.6 | 46.1 ± 3.6 | −0.8 |
| Parametric | 不靠外部工具回答事实问题 | 63.2 ± 2.0 | 76.4 ± 1.8 | +13.2 |
| Search | 可搜索，再综合出答案 | 63.9 ± 2.0 | 83.8 ± 1.6 | +19.9 |
| 四项等权 | 论文汇总分 | 62.1 | 68.8 | +6.7 |

按显示值复算，(69.0 + 46.1 + 76.4 + 83.8) / 4 = 68.825。**总分的净增加全部由后两项的正差提供，前两项在抵消它。** 其中多模态差别相对于区间很小，不能把 −0.8 写成已证明退化。

换一个教学用的权重就能翻转方向。若只给“依文作答”和“依图作答”各一半权重，两代变成 (74.2 + 46.9) / 2 = **60.55%** 与 (69.0 + 46.1) / 2 = **57.55%**。这是从同一表重算的两项均值，**不是一项叫作论文精读的基准**。它的用处是证明：就算每一个原始分数都可信，决定用哪些分数回答自己的问题，仍能改变选型结论。

### 3. 为什么更会读图，仍可能把图说错？

[FACTS §3.2](https://arxiv.org/pdf/2512.10791v1#page=4)与[表 3](https://arxiv.org/pdf/2512.10791v1#page=6)把“答到要点”和“没有矛盾”分别判定。一条回答必须同时通过才得分。3 Pro 的必要事实覆盖通过率是 68.4%，无矛盾通过率是 57.3%，同时通过只有 46.1%。按同一汇总口径作集合减法，可读出另外三部分：

| 3 Pro 的图像回答 | 估计占比 | 如何理解 |
|---|---:|---|
| 覆盖且无矛盾 | 46.1% | 按规则通过 |
| 覆盖但有矛盾 | 68.4 − 46.1 = 22.3% | 主要信息在，但也说了与证据相冲突的话 |
| 无矛盾但未覆盖 | 57.3 − 46.1 = 11.2% | 没有明显冲突，却漏了必要信息 |
| 两关都没过 | 100 − 46.1 − 22.3 − 11.2 = 20.4% | 有遗漏也有冲突 |

这不是重标原始回答，数值沿用原表的四舍五入和自动评审口径。恰好能用首发三联图演示第二类错误：一段笔记可以把 31.1%、45.1% 和 14.0 点全部写对，末尾却加一句“二者都没有用工具”。数字齐全，图例读反了，最重要的归因也随之反转。

[FACTS §6.2](https://arxiv.org/pdf/2512.10791v1#page=15)对文档回答还有另一层要求：有依据却没完成用户要求的回答，同样不能通过这项判定。模型如果避开所有可能出错的具体陈述，只说“作者显示性能有所改善”，可以少犯矛盾错误，却没有完成解释对照实验的任务。首发文展示把论文变成交互式学习材料时，生成形式、覆盖关键证据、避免凭空归因，理应分开验收。

## 六、安全评估：别把绿色的负号读反

[发布文末段](https://blog.google/products-and-platforms/products/gemini/gemini-3/)提到内部评估、给英国 AI 安全研究机构等提供早期访问，以及获得外部专家评估。这是三种不同程度的参与。“提前获得访问”不等于该机构签署了整份评测；模型开发组以外的专业测试团队，也不一定是 Google 以外的独立机构。

[修订版模型卡第 6 至 9 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf#page=6)把训练与开发时的自动和人工评估、专业人员测试、发布前的伦理与安全审查分别列出。最容易误读的是[第 8 页的彩色表](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf#page=8)。这张表只展示**部分内部自动评测**，以 2.5 Pro 为比较对象。下列保留原表符号，不能把它们都按普通正确率解读：

| 项目 | 表中变化 | 按原表标记应如何读 |
|---|---:|---|
| 文本到文本安全 | −10.4% | 绿色，作者判为改善 |
| 多语言安全 | +0.2% | 标注 non-egregious，非严重项 |
| 图像到文本安全 | +3.1% | 同样标作非严重项 |
| 回应语气 | +7.9% | 绿色，脚注明确该项正向为改善 |
| 无正当理由的拒答 | +3.7% | 标作非严重项；并非有 3.7% 的全部真实请求遭拒 |

负号和正号都可能对应绿色，说明必须先确认每行在计什么。表中没有两代各自的原始基线、样本量和可统一相加的损失函数，不能把五个数平均成“总体更安全多少”。作者称人工复核发现损失大多是误报或非严重问题；这是对被标出案例的进一步判断，不会给出全部真实会话中的绝对事件率。模型卡还说评测及题集经过修订，不能与旧版卡片的数值直接连成趋势。

模型卡第 8 页与[第 10 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf#page=10)对 Deep Think 的结论是与原有 Pro 评估总体一致，未给出上述五项在两种模式间逐一配对的等效性检验。第 6、9 页仍提示模型可能产生不实内容、响应迟缓或超时，多轮对话中的表现也可能变化。这里核查的是评估归属、汇总方向和使用边界；专项风险评估的技术细节不在本文范围内。

## 七、如果真想知道“多想一会儿值不值”，该补哪几项记录？

回到首发文“把学术论文转成交互式指南”的例子。若读者真正要的是逐图精读，一个更贴近任务的问题是：**给定同一批图、同一份附录和相同等待预算，增强模式是否减少了那些会改变论文结论的误读？** 以下是根据上文缺口提出的验证设计，不是 Google 已经做过的实验。

1. **把工具和模式拆开。** 同一份材料分别放进 Pro 与 Deep Think，各做工具关、工具开两种条件。若只核对原文，两边都只许查看相同材料；若研究搜索的增益，另设可查外部资料的分组。保留图像分辨率和可访问的页码，否则“看到了小字”与“推理更好”依然混在一起。
2. **评分单位是可以核查的主张。** 在看答案前先定下必需信息：图中哪两个对象、什么条件、何种单位、哪项差值、什么结论推不出来。把漏掉条件、写错数值、把相关写成因果分开计。两位核查者先盲评，再对照图表裁决争议；同一论文的多条主张按论文分组，不能当成互不相关的新样本。
3. **同时问“多救了多少”和“新错了多少”。** 保留两种模式在同一主张上的四格配对，另列超时、未答和需人工介入的比例。重复随机运行可以估计输出波动，换一批论文才能检查是否适用于新材料。不要只给成功返回的答案打分。
4. **把使用决策和机理归因分成两张表。** 第一张用各产品默认设置，比每篇合格稿的总耗时、费用和人工核对量。第二张在相同工具与等待上限下比正确性；若能获得真实计算量，再做等计算量比较。只能限制等待时间时，就把结论限定为等等待预算，而不是等算力。历史预览版已停用，今天用后继版本做的是一项新实验。

## 八、引用时，连同条件一起带走

| 要支持的判断 | 可引用的原始证据 | 必须保留的限制 |
|---|---|---|
| 首发增强模式在两项无工具考试上得分较高 | [三联图左、中](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/final_dt_blog_evals_2.gif)：HLE 37.5% → 41.0%，GPQA Diamond 91.9% → 93.8% | 只比较 2025 年 11 月所列配置。无逐题配对和等预算证据 |
| 外部核验的网格推理成绩提高 | [三联图右](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/final_dt_blog_evals_2.gif)与 [ARC Prize](https://arcprize.org/leaderboard)：Pro 31.1%，Deep Think 45.1% | 半私有集。后者开代码执行，前者关工具；成本为榜单口径，旧增强版暂估 |
| 事实性提升能否直接支持论文精读 | [FACTS 表 1、表 3](https://arxiv.org/pdf/2512.10791v1#page=2)：12 月的 3 Pro 总分 68.8%，依文作答 69.0%，图像回答同时过两关 46.1% | 总分包含参数知识与搜索；不能替换 11 月内部的 70.5%，也不等于论文精读通过率 |
| 安全性是否全面、逐项改善 | [修订卡第 8 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf#page=8)展示部分自动评估，语气与文本安全改善方向的符号相反 | 是对上代的内部比较，不是绝对发生率，也不是两模式逐项等效证明 |

最值得用来检验一份阅读笔记的，恰是这篇发布文自己的右图。写下“45.1 比 31.1 高 14 点”，只做完了减法；补上“斜纹柱使用代码执行，实色柱没有”，才读出了实验设计。再指出还需要哪两根柱，才知道这张图没有回答什么。
