# ACT：追问能否改变最后的答案？

> ID: MK-20261213-LR-473 | Version: v2.0 | Created: 2026-12-13
>
> Google 历史索引 #106 · 2025-06-03 · Google Research
> [首发技术博文](https://research.google/blog/learning-to-clarify-multi-turn-conversations-with-action-based-contrastive-self-training/) · [ICLR 2025 论文入口](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4ffd05ca3cf3985f4572af015b4cfc1e-Abstract-Conference.html) · [正式版论文及附录（36 页）](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf)

**这篇文章最值得学的，是把「会问」和「问完能做对」拆开训练和测量，而不是把追问当作普遍更优的回答。** 在 PACIFIC、同一 Zephyr 7B-β 和 50 段调优对话的对照中，ACT 的动作 Macro F1 从 69.0 到 82.2，但所有轨迹的最终 DROP F1 只从 61.3 到 61.9；57.2 对 43.5 是模型各自发起过澄清的子集。另一个常被读混的数字，AmbigSQL 的 31.2% → 77.0%，是给 Gemini Ultra 加上**包含标准用户重述的澄清历史**，不是 ACT 自己问出来的提升。[正式版 Table 1](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=6)；[Appendix C.2、Table A14](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=24)。

## 1. 科学问题：什么时候去取得缺失信息，而不是猜一个答案？

用户说“比较今年和去年的表现”，如果财务表中营收增加、利润下降，两种解释会导向相反结论。问“你要比较营收还是利润？”才定位到能改变答案的变量；问“你确定要比较吗？”虽然也是提问，却未缩小范围。如果历史里已说“按利润比较”，再问同一句则只是增加摩擦。进一步，如果用户说“两个都要”，并列回答是合适的，不能一概判作过度解释。这是一个自拟例子。论文 Fig. 1 用应收款表演示“猜一个、列一组、追问”的三种行为，Fig. A5 则说明模拟用户补充口径后如何给最终数值打分；两图不是测试集整体统计。[Fig. 1](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=2)；[Fig. A5](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=18)。

由此分出四步：**识别现有上下文不够** → **问到能决定任务结果的缺失条件** → **对方实际给出信息** → **正确使用新信息完成内容任务**。问题可以很专业却不解决已知歧义，补充也可能暴露一个新的歧义；反过来，猜对同样不证明模型察觉了歧义。ACT 直接测试的是输出中显现的行动和模拟结果，不是在内部读出一个已校准的不确定性变量。以下把“需要澄清”理解为语料标注下的合理策略，不是每个用户只接受一个动作的事实。

## 2. 方法精读：把澄清行为和结果放进偏好对

**先固定同一个输入再比较行动。** 输入 p 包括任务材料与该轮之前的对话历史；r 是语料里这一轮助手的回复，a 是该回复体现的动作，g 是沿原对话走到结束时的目标答案。直接答的理想轨迹可能一步结束（g = r）；需要澄清时，r 可以是问题，g 才是最后的内容答案。实验行动空间只有“澄清 / 尝试直接回答”，不等于真实助手仅有两种选择。初始偏好对以原始 r 为赢，要求 Gemini Ultra 在同样输入下生成相反动作的回复为输。于是偏好差别刻意落在“该问还是该答”，而不仅是句式；但把 r 固定为赢，仍假设语料中的动作适当。动作伪标注只是在没有动作标签时用分类器替代人工标签，并不会凭空提供参考回复或最终目标。[§3.1–3.2、Alg. 1](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=4)；[Appendix F](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=30)。

**再用当前模型实际会生成的回答更新一侧。** 对每个批次中的输入，采样当前策略的回复。论文的训练算法按 Fig. 3 和 Alg. 2 分三路处理：

| 当前策略采样结果 | 新偏好对如何组成 | 这条监督能区分什么 |
| --- | --- | --- |
| 动作不符合参考（该问却答 / 该答却问） | 当前的这条回复替换负样本，保留原有正样本 | 错动作的当前版本可能比外部模型造出的反例更贴近自身错误 |
| 动作符合，但按任务规则判断最终未达目标 | 将该模拟轨迹放到负侧，保留原有正侧 | 选对“问”不够，问题或后续作答仍会失败 |
| 动作符合，最终达到了任务规则设定的目标 | 将该模拟轨迹放到正侧，保留原有负侧 | 同一意图可以用和原句不同的话问明白并正确作答 |

任务规则因语料不同而异，例如文字重合、向量相似或执行结果。若首轮是直接回答，轨迹可立即结束；若是澄清，模拟的用户回答进入历史，再由当前模型生成下一条助手回复。训练路径可以先按参考动作截断，**评测路径**则让待测模型自行开始：哪怕先猜一个答案，再用目标给终点打分，不是评测时先拿参考动作阻止它作答。[Fig. 3、§3.2.2](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=4)；[Alg. 2](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=6)；[§4.2 和 Appendix D](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=26)。

**训练目标变的不是 DPO 的形式，而是拿什么来比。** DPO 把正、负序列相对于固定参考策略的对数概率变化相减，鼓励正侧相对负侧更受当前策略偏好。这里比较对象可以是单回复或含后续的轨迹，不是单独给“是否问”做分类交叉熵。因为每次只由当前策略提供一侧，另一侧仍由已有数据锚定，作者称之为准在线；不是在真人线上流量里实时学，也不是两侧都从当前策略自由采样。[式 1–2](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=5)；[Appendix A.1](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=19)。

**三个容易混淆的外部角色。** 定稿中初始负样本生成器用 Gemini Ultra，动作分类器用 Gemini Ultra 1.0 及 10 个上下文示例判断一条现成的助手回复是在问还是在答（不等同于判断用户请求客观上有几种解释），模拟用户也用 Gemini Ultra 1.0（意图提炼和用户回答各用 3 个手写示例）。PACIFIC、Abg-CoQA 先从已有对话提炼用户意图；AmbigSQL 给模拟器的是目标 SQL，再让它用自然语言回复。它被设计成知道用户本来想要什么；不能把模拟器看到的目标说成待测助手直接拿到了答案，也不能把一个乐于重述意图的模拟器当成人类愿意补充的概率。误识别、过度补全、解释偏差和基准措辞相合，都可能改变训练信号与评测结果。[Appendix F–H](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=30)；[AmbigSQL 模拟器细节](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=32)。

## 3. 评测口径：训练对话、起始轮和终点轨迹是三种单位

| 指标 | 在比什么 | 不能读成什么 |
| --- | --- | --- |
| Action Macro F1 | 从第一条输出识别“澄清 / 回答”，对照参考动作；每类各算 F1 后等权平均 | 不是正确答案率；也不是预测“有歧义”的置信度。动作正确不保证问题问到点上 |
| Turn-level DROP F1 或向量相似度 | 即时回复与原始语料中对应的回复比对；参考可能本来就是问题 | 不能代表问到最终答案，换一种同样合适的问法也可能因表述而失分 |
| Trajectory-level F1、相似度或 Execution Match | 从同一个起始实例运行到最终回答，与 g 比较；既含直接答也含后问后答 | DROP F1 和向量相似度是平均分，不是百分比答对；SQL 执行匹配不保证两个查询对任何可能的数据都等价 |
| Post-Clarification | 仅在**该模型自己问过**的轨迹上重新计算终点指标 | 不等于同一批预先确定的歧义题；模型一变，进入这个分母的例数与难度都可能变 |

这些定义取自[§4.2、Appendix D](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=26)。DROP F1 有归一化和数值、跨片段匹配规则，不是语义判断器；定稿将 PACIFIC 的即时评分类比原始评测，而在轨迹评分中换的是参考对象，不是简单把同一个正确率再算一次。Abg-CoQA 使用 SentenceBERT 表征的相似度（附录 K 列 MiniLM-L6-v2），表示接近不保真值、实体和时间限定。对同一模型，若 p 是问过的轨迹份额，且一项终点评分用相同权重，整组均值才是 p×追问子集均值 + (1−p)×其余均值；没有 p 和共同题目上的逐项输出，不能用两模型后澄清分数相减求“追问的因果收益”。[Appendix D、K](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=35)；[PACIFIC 官方静态评测源码](https://github.com/dengyang17/PACIFIC/blob/66a52ad4fd9eb7ad71e82a5c0bfb1de226366827/UniPCQA/pacific_eval.py)。

**独立清点原始文件，是检验分母的下限，不是重建 ACT 跑分日志。**

| 语料 | 可定位的母体与口径 | 独立核对与保留 |
| --- | --- | --- |
| PACIFIC：财务表格与文字 | 原数据论文 Table 2：Train / Dev / Test 的轮次分别 15,087 / 1,982 / 1,939；标为需澄清 1,872 / 320 / 270。ACT Table 1 用“公开评测集”，但未单列各模型逐轮结果。50 / 100 / 250 是抽取的训练对话数 | 在数据作者固定提交中数嵌套 `questions`：Train 2,201 段、Dev 277 段、Test 278 段；轮次与 Table 2 三组完全吻合。论文 Dev 写 278 段，文件实数 277，差一段但无法由轮数定位。Dev 320/1,982 = 16.15%，测试公开文件 1,939 条均无答案与澄清标签，270 来自论文，非从文件重建。公开带金标准的验证集是可核验的候选母体，作者后续示例也使用它；不能据此把各项 ACT 历史有效样本数或 PC 子集数报成 1,982 |
| Abg-CoQA：给定段落与历史的阅读理解 | 原作者全库 3,968 个段落、8,615 个问题、994 条标歧义。ACT 删掉测试提示中现成的澄清回合；对同一个歧义起始问题的不同参考意图分别滚动，不能只赌一个解释 | 固定版本测试文件 `data` 有 1,055 个唯一 ID，932 明确、123 歧义；歧义条目的 `clarification_turn.answers` 共 260 个分支（8×1 + 99×2 + 10×3 + 6×4）。若每个明确目标一次、每个记录分支一次，原始候选是 932+260=1,192 个目标，不是 1,192 条独立提问。分支级歧义份额 21.81%，和输入级 11.66% 也不同。正式版没有给出 Table 2 的逐项日志来确认过滤或权重的细节；附录明确即时文本相似度按唯一输入计，终点按各目标计 |
| AmbigSQL：从 Spider 构造的歧义与明确成对数据 | 正式版 A10：Train 有 7,000 明确 + 7,000 歧义；Dev 和 Test 各有 1,034 + 1,034，报各 145 个 schema。歧义可位于想知道什么、指哪些对象或如何呈现；对同一目标 SQL 去掉约束，再构造澄清问答 | 2,068 是论文测试请求母体，成对共享目标及 schema，不能当成完全独立的 2,068 项；A14 另限歧义版本，见第 5 节。此处未取得 AmbigSQL 当时测试逐条记录或模型输出，不把表中报告数量说成实数盘点 |

可复查文件：[PACIFIC 论文 Table 2](https://aclanthology.org/2022.emnlp-main.469.pdf#page=4)、[作者数据目录固定提交](https://github.com/dengyang17/PACIFIC/tree/66a52ad4fd9eb7ad71e82a5c0bfb1de226366827/data/pacific)、[数据站的无测试答案说明](https://nextplusplus.github.io/PACIFIC/)、[Abg-CoQA 原论文 Table 1](https://www.akbc.ws/2021/assets/pdfs/SlDZ1o8FsJU.pdf#page=5)、[固定测试 JSON](https://github.com/MeiqiGuo/AKBC2021-Abg-CoQA/blob/3fce317899212847c22e8a6d74dcb0f1b3cb4b56/abg-coqa/coqa_abg_test.json)、[ACT Table A10](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=22)。

## 4. PACIFIC：同底座对照、图线真正画的列与消融的边界

### 4.1 同样 50 段调优，最强变化是动作判别，不是全体终点

下表为正式版 Table 1 的完整数值，四列都按 0–100 的分值展示。行内“50 / 100 / 250”为调优对话；前两行的 10 是推理时放入的例子，不能当成同样的训练量。Zephyr 底座是经指令和偏好训练的 Mistral 7B 衍生模型；其 SFT、IRPO、ACT 是理解方法型增量的主要对照，而 Gemini 1.5 Pro 的适配器 SFT 或 Claude 3.5 Sonnet 的提示路线是额外参照，并未匹配底座、权重调优方式或推理预算。[正式版 §4、Table 1](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=6)；[模型表与附录 J/K](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=35)。

| 底座与方法 | 对话数 | 动作 Macro F1 | 单轮 F1 | 轨迹 F1 | 追问后 F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gemini Pro · 标准 ICL | 10 | 81.4 | 59.7 | 58.7 | 49.7 |
| Claude Sonnet · 标准 ICL | 10 | 71.9 | 43.7 | 42.0 | 28.5 |
| Gemini Pro · SFT | 50 | 71.2 | 51.8 | 45.7 | 9.9 |
| Gemini Pro · SFT | 100 | 75.2 | 64.3 | 54.6 | 8.5 |
| Gemini Pro · SFT | 250 | 88.0 | 67.4 | 59.3 | 10.2 |
| Zephyr · SFT | 50 | 69.0 | 57.8 | 61.3 | 43.5 |
| Zephyr · IRPO | 50 | 67.7 | 59.1 | 56.7 | 34.4 |
| Zephyr · ACT | 50 | 82.2 | 62.8 | 61.9 | 57.2 |
| Zephyr · SFT | 100 | 82.3 | 58.6 | 60.3 | 49.9 |
| Zephyr · IRPO | 100 | 84.5 | 60.4 | 55.2 | 38.2 |
| Zephyr · ACT | 100 | 86.0 | 65.0 | 62.0 | 57.4 |
| Zephyr · SFT | 250 | 86.9 | 65.1 | 63.3 | 56.7 |
| Zephyr · IRPO | 250 | 85.4 | 64.9 | 58.4 | 40.3 |
| Zephyr · ACT | 250 | 89.6 | 68.1 | 65.7 | 62.0 |

- **匹配 Zephyr、同训练对话数：** ACT 对 SFT 在 50 / 100 / 250 的动作差分别为 +13.2 / +3.7 / +2.7 分，轨迹差 +0.6 / +1.7 / +2.4 分，追问后分差 +13.7 / +7.5 / +5.3。动作“相对增 19.1%”来自 13.2 ÷ 69.0，不是 19.1 个百分点。50 段的全体终点仅 +0.6 分，和动作的跃升不成比例；未见该对照逐项配对或多次重训区间，不该把 +0.6 单独定性成稳健。对同规模 IRPO，全体终点则 +5.2 / +6.8 / +7.3 分，是不同对照。追加的离线蒸馏对照 DPO-Dist 在 [Table A7](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=20) 也没有追上 ACT 的同规模轨迹分数；这并不等于所有 DPO 数据构造的上限。
- **35.7% 是跨模型、看全轨迹的比较，而且正文和表格差 0.1。** [博文结果段](https://research.google/blog/learning-to-clarify-multi-turn-conversations-with-action-based-contrastive-self-training/)及正式版 §5.1 用 Gemini Pro SFT 45.6 → Zephyr ACT 61.9，显示值复算 +16.3 分、相对 +35.75%。Table 1 和 A7 均是 45.7 → 61.9，复算 +16.2 分、相对 +35.45%。[2025-07 arXiv v2](https://arxiv.org/pdf/2406.00222v2#page=8) 仍同样表文各有一值；没有未舍入原始结果，保留两种口径，不能替作者判断是笔误或重跑，也不能把这个差当同底座的增幅。
- **更大的 ICL 模型不会同时在每个指标上输。** PACIFIC Table A7 中，Gemini Pro 标准提示的动作、轨迹为 81.4、58.7；改成思维链提示变为 86.3、17.1；Gemini Flash 主动混合提示的同两项为 76.8、62.0（相对 50 段 ACT 的 82.2、61.9，一个低、一个略高）。这些是特定输出形式、分类与模拟链共同测出的现象，不足以断言思维链本身伤害澄清；也解释了为什么说“部分匹配或超越提示基线”更准确。

### 4.2 “5× data efficiency”图画的不是全体轨迹

读取首发博文的[原始结果图 PNG](https://storage.googleapis.com/gweb-research2023-media/images/L2C4-Results.width-1250.png)，并与 [ICLR Fig. 2](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=2) 对照。横轴 50、100、250 是调优对话数，纵轴只写“Clarification Reasoning (DROP F1)”。用 994×714 PNG 的 0.65、0.55、0.45 刻度（y≈42、300、558）线性读图，红线约 **57.2 / 57.4 / 62.0**，蓝线约 **43.5 / 49.9 / 56.7**，水平线约 **49.7**。七个位置对上 Table 1 的 **Post-Clarify 列**，不是 Traj. 列（如 ACT 50 的 61.9、SFT 250 的 63.3），也不是博客正文跨模型的 45.6 → 61.9。虚线比较 ACT 的 50 段和 SFT 的 250 段：条件性 F1 57.2 与 56.7 接近。因此“5×”是不同训练观察点的人工对话数量比，且后澄清子集未匹配；不是全体轨迹同分、统计等效或成本降为五分之一。作者实际还为 ACT 生成反例、模拟交互、做偏好调优；附录 J.1 报最长 PACIFIC 250 段展开成 1,923 条训练实例，8×80 GB A100 上 12 个 epoch 约 16 小时，是一次最长运行所报量，不给可直接换算的同效果 SFT 成本。[Appendix J](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=34)。

同图“24%”的注记没有写分母。用图上同样 50 段两点，57.2−43.5=13.7 分；以基线 43.5 为分母是 **31.49%**，用结果 57.2 作分母才近 **23.95%**。这是一种相容的反算，不是已证实的制图口径；不可把“24%”直接当成以 SFT 为分母的相对提升。图上并列的“19%”是另一列动作 F1，其以原值 69.0 为分母的计算可以复核。

### 4.3 消融：对在线采样和轨迹模拟的证据，要逐列看

下表按论文 Table 5 和博客[消融原图](https://storage.googleapis.com/gweb-research2023-media/images/L2C5-Table.width-1250.png)读，8 行×4 列值一致；基准是上表 Zephyr 50 段 SFT。随机动作行把偏好两侧的动作随机指定，不是用一个“随机猜测”的助手运行测试。[正式版 Table 5](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=10)。

| 50 段设置 | 动作 Macro F1 | 单轮 F1 | 轨迹 F1 | 追问后 F1 |
| --- | ---: | ---: | ---: | ---: |
| 随机安排偏好动作 | 63.2 | 55.3 | 58.7 | 32.8 |
| 固定初始偏好对，离线 DPO | 74.8 | 61.5 | 59.1 | 40.5 |
| 当前策略采样，不做轨迹模拟 | 81.4 | 60.8 | 60.2 | 50.1 |
| 完整 ACT | 82.2 | 62.8 | 61.9 | 57.2 |
| Gemma 2B SFT → ACT | 57.7 → 62.7 | 38.0 → 42.6 | 40.5 → 44.0 | 17.0 → 24.8 |
| Mistral 7B SFT → ACT | 57.7 → 75.7 | 53.8 → 58.1 | 51.4 → 57.6 | 27.7 → 31.9 |

固定偏好对相对标准 SFT 已能把动作分推高 5.8，但全体终点反低 **2.2**（61.3→59.1）。按“固定对 → 当前采样但无模拟 → 完整”比较，动作分增量依次 +6.6、+0.8，单轮分 −0.7、+2.0，全轨迹 +1.1、+1.7，追问后 +9.6、+7.1。保留采样时去掉模拟，对条件性终点的变化比对动作更大，符合“用轨迹结果给动作补监督”的设计；不是全指标逐级单调。追问子集会跟着策略改，且未见规模/算力完全匹配的所有因子交叉，不能把某一差值完全归给单一部件。论文提出“外部造出的负样本和本模型输出分布不同”是可能解释，不是单独测出的中介机制。

在两个额外底座上，ACT 相对各自 SFT 的终点 F1 分别 +3.5、+6.2；这比只在一个底座上见效更有说服力。“无需先有人工偏好对齐才可能改善”有小范围证据，“效果与任何模型无关”则不成立。Zephyr 与 Mistral 的完整 ACT 相差动作 6.5、终点 4.3 分，外加追问后 25.3；但二者初始化训练历程和输出能力并非只差一个可随机操控的因素，不能估计“预对齐本身”造成多少。

**伪标签不是在真实上线对话中做过实验。** Table 4 仅在 PACIFIC 原标注语料上，把助手回复动作改由零样本 Gemini 1.5 Pro 提供，报告与原标签一致 98.5%，没有逐类分歧表。50 段时，人工动作标签、伪标签、SFT 的终点分为 61.9、61.1、61.3，伪标签动作分 80.1 仍高于 SFT 69.0，但终点 **低 0.2**；100 / 250 段的伪标签终点 61.5 / 64.9，才都高于 SFT 60.3 / 63.3。此实验替换的是动作标注，不是去掉已有的对话、参考回复与信息目标；98.5% 也不是识别真实用户相互冲突解释的正确率。[Table 4 和 §5.4](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=9)。

## 5. 两份迁移实验真正回答了哪两个问题？

### 5.1 Abg-CoQA：“问不问”负例可能噪声大，结果相似度却改善

在 [Table 2](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=7) 的 Zephyr 同规模对照里：

| 调优对话数 | 动作 Macro F1：SFT → ACT | 单轮向量相似：SFT → ACT | 终点向量相似：SFT → ACT |
| ---: | ---: | ---: | ---: |
| 50 | 44.6 → 52.3 | 53.3 → 66.2 | 64.2 → 68.8 |
| 100 | 52.6 → 51.1 | 63.1 → 69.5 | 69.4 → 71.4 |
| 250 | 53.5 → 53.3 | 64.0 → 72.5 | 66.2 → 75.1 |

50 段两头都升；100/250 段动作 F1 分别降 1.5、0.2，而终点相似度升 2.0、8.9。这并不说明动作标签没用，只说明行为匹配率不能代替结果。原始 Abg-CoQA 的 0.26 是两人判断歧义的 Cohen κ；PACIFIC 的 0.62 是两位核验员对众包对话核验时的一致性。二者可提示标签难点，不宜当同一项标注实验的两个严格可比估计。[Abg-CoQA §6.1](https://www.akbc.ws/2021/assets/pdfs/SlDZ1o8FsJU.pdf#page=8)；[PACIFIC §3.1](https://aclanthology.org/2022.emnlp-main.469.pdf#page=4)。

同表 Claude Sonnet 标准 ICL 的动作 66.0 高于全部 Zephyr ACT 行，但终点 54.3 更低；Gemini Pro 标准 ICL 的终点 72.2 则高于 ACT 50、100，低于 ACT 250。附录 A6 同对话计数的 many-shot Gemini Pro 终点为 68.9 / 72.0 / 71.1，ACT 为 68.8 / 71.4 / 75.1，只有 250 的终点明确数值更高，且 ACT 三组动作分均未超过同计数 Gemini。Table A8 表注称三个规模的各指标都胜过 SFT、称最佳提示底座为 Gemini Ultra，均与实际表行不吻合（两行 ACT 动作低；提示表中最佳终点行是 Gemini Pro 72.2、未列 Ultra）。按数值行保留，不追认表注为新增实验。[Table A6](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=18)；[Table A8](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=21)。

### 5.2 AmbigSQL A14：信息已经拿到了，和会不会去拿，是不同反事实

作者固定模型、数据库任务及目标查询。条件 A 只给屏蔽了条件的歧义请求，让模型直接产生 SQL；条件 B 用相同的歧义起始请求，再给标准澄清问题、以及用户把意图说清楚的回复，作为对话历史。用原文指定的执行匹配器按查询结果打分。这个对照的优点是目标和问题版本可对应，**变量却是整段澄清历史的可用性，尤其是新增的信息**，不是“让不让模型自己开口问”。A14 对照没有单列“只出现问题、不补充任何意图”，也没有“同样信息用一条完整请求直接给出”。因此不能区分对话格式、冗余提示或答案关键条件各自带来的效应，更不能替代对策略问得准不准的测量。[Appendix C.2、Table A14](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=24)。

| 被提示的模型 | 只给歧义请求，执行匹配 | 加标准澄清历史，执行匹配 | 按显示值的绝对差 |
| --- | ---: | ---: | ---: |
| Gemini Pro | 28.5% | 68.7% | +40.2 个百分点 |
| Gemini Ultra | 31.2% | 77.0% | +45.8 个百分点 |

**分母复算（条件性，不是原始计分）：** 假定两条件均覆盖 Table A10 的 1,034 条歧义测试请求，每题同权、执行匹配二值、按一位小数舍入，则四个百分数各有唯一相容的整数：Pro **295、710**，Ultra **323、796**。例如 Ultra 的相容净增是 473 个匹配，约 45.7447 个百分点，和“展示值相减 45.8”因两次舍入而略有差别。就算两条件完全配对，没有逐题交叉表也只知道净增；Ultra 可能有 473 至 711 项由错转对，同时有 0 至 238 项反向翻转，两区间相互联动。不能把净增当成唯一的“被澄清救回”的样本数，不能算准确的配对置信区间，也不能假设 145 个 schema 内题目独立。此段是用 [A10 母体](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=22) 和 A14 显示值约束而来，非取得作者的预测标签。

### 5.3 AmbigSQL Table 3：模型自己启动，再看执行结果

Table 3 则由待测模型自己生成第一个动作，在参考意图驱动的模拟器回答后评估终点。比较同 Zephyr、同为 50 段的 SFT / IRPO / ACT：动作 Macro F1 是 **77.4 / 91.0 / 80.7**，全轨迹执行匹配 **21.9 / 27.8 / 43.6**，追问后匹配 **13.9 / 30.8 / 38.1**。ACT 全轨迹比 SFT 高 21.7 个百分点，但动作指标不及 IRPO。100 和 250 段 ACT 的全轨迹 48.0、52.3，比同期 SFT 43.3、51.0 高 4.7、1.3 个百分点；250 的 52.3 仍低于 14,000 条全量 SFT 的 63.1，也低于 10 示例标准 ICL 的 Gemini Pro 63.5 / Claude Sonnet 66.5，不能说小模型用 ACT 获得相同的 SQL 能力。附录 A9 的 50 段 DPO-Dist（Sonnet/Haiku）后澄清匹配为 41.2，高于 ACT 的 38.1，虽然全轨迹 40.9 低于 43.6。可说 ACT 在报告的同规模训练方法里三组全轨迹得分最高，不能把“所有指标、所有方法”都算进去。[Table 3](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=8)；[Table A9](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=21)。

**检查动作指标能否来自同一张表。** 若 Accuracy 和二类等权 Macro F1 都基于同一份混淆矩阵，设两类各自正确数为 u、v，错误总数 e，N = u+v+e。则 Macro F1 = 1 − eN / [(2u+e)(2v+e)] ≤ 1 − e/N = Accuracy（因为两括号的乘积不超过 N²）。但 Table 3 的 ACT 100 行 99.2% / 99.3%、IRPO 250 行 97.0% / 97.1% 呈反向，等精度的普通舍入不会逆序。Appendix D 又说在均衡的 AmbigSQL 上动作仅报 Accuracy，A9 确实省略 Macro F1。没有运行记录，不能判定是聚合/样本不同还是展示误差；两处未用来推断某个方法的细小动作优势，未擅自改正表值。

## 6. 失败样本、版本和可复核界线

- **失败照样值得读。** 论文 Table A28 的成功例中，直接选错了负债年份；ACT 问的是年份，模拟用户回“2018”，才得到正确金额。Table A29 中，问到了年份却仍选表格数值，参考来自正文不同精度的表达；按评测，两模型都错。这不能没看原资料就断言两个数在业务上必然等价，但足以说明“获得一个关键信息”并不自动解决来源与精度选择。Table A30 中题目本来直接可答，两边都未做好比较；澄清也不是修复基本表格读取的万能办法。这几例证明失误类型存在，不提供各类错误占比。[Appendix I，Table A28–A30](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=33)。
- **论文、2025 年 6 月博文、后续代码不是一份可重放运行。** [2024-05 arXiv v1](https://arxiv.org/pdf/2406.00222v1#page=6) 已列 Zephyr ACT 50 的 82.2/62.8/61.9/57.2 和对应的 A14 前身（当时编号 A10）；本文以 ICLR 正式版编号为准，[2025-07 arXiv v2](https://arxiv.org/abs/2406.00222) 晚于博文，并非另一项独立实验。参考实现初次公开于 [2025-06-23 的 Google 提交](https://github.com/google-research/google-research/commit/11be0e89134b021f0ab3cd5ef346aecff3915c51)，不是 6 月 3 日的实验日志。其 [README](https://github.com/google-research/google-research/blob/11be0e89134b021f0ab3cd5ef346aecff3915c51/learning_to_clarify/README.md#L45) 演示的是 PACIFIC 抽 20 条、训练 2 个 epoch 的流程，关键外部角色指定 Gemini 2.0 Flash，不是会议附录中的 Ultra 1.0。它可核对输入整理及若干定义，不能用来补回模型版本、随机种子和所有样本。
- **对照参考代码，看到两个具体差别。** 论文 Alg. 2 概念上有一个继续到回答的循环；首个公开提交的 [simulator.py 86–144](https://github.com/google-research/google-research/blob/11be0e89134b021f0ab3cd5ef346aecff3915c51/learning_to_clarify/act/src/act/simulation/simulator.py#L86-L144) 对合条件的问只生成一次用户回应和一次助手答案。该示例的 [act_trainer.py 191–210](https://github.com/google-research/google-research/blob/11be0e89134b021f0ab3cd5ef346aecff3915c51/learning_to_clarify/act/src/act/trainer/act_trainer.py#L191-L210) 与 [评分门槛](https://github.com/google-research/google-research/blob/11be0e89134b021f0ab3cd5ef346aecff3915c51/learning_to_clarify/act/src/act/metrics/pacific_metrics.py#L274-L291) 用终点 F1 门槛（默认 0.9）分配已采样序列的正反，动作在模拟器侧约束是否滚动，并没有在 trainer 的这段代码中硬复写论文“动作错立刻判负”的三路图。评估示例对即时回复另生成一次，再进行轨迹生成，并按轨迹首轮动作汇总 PC 分（[base_metrics.py 80–154](https://github.com/google-research/google-research/blob/11be0e89134b021f0ab3cd5ef346aecff3915c51/learning_to_clarify/act/src/act/metrics/base_metrics.py#L80-L154)）。这些是公开示例的事实，不能倒推出表格实验的真实轮次上限、门槛或是否共享采样。
- **公开证据还缺什么。** 正式版重点表未见逐会话或逐 schema 输出、每模型问过的条数、超轮/未终止/分类失误的覆盖率、试验重复间的区间，也没有真人对每条追问的额外负担和最终质量评估。Appendix J 有训练上限与选点依据（Zephyr 等 SFT 最多 8 epoch，RL 最多 12，以验证偏好对的 reward margin 为选点信号），但超参段将“AmbigSQL”连写两次且分别给 β=0.01、0.5；不能擅自将其中一个当作 Abg-CoQA 的确认值。论文设定是定域、小样本、目标已知的模拟信息任务，不足以量化线上的用户拒答率、等待成本或跨域效果。[Appendix A、J](https://proceedings.iclr.cc/paper_files/paper/2025/file/4ffd05ca3cf3985f4572af015b4cfc1e-Paper-Conference.pdf#page=35)。

## 7. 下一步怎样证明「追问本身」值得那一轮？

**我会先做一个四臂配对实验，专门拆开新增信息与追问策略。** 选两口径都可能的财务问答或报告查询，同一题固定材料、最终目标和打分器，事先分组为“明确 / 缺少可问到的条件 / 即使追问也无法获得关键条件”。同底座、同预算、随机化顺序，比较：

1. 歧义原问且要求直接给答案，得到没有信息时的表现；
2. 只加专家澄清问题或等长但不透露目标的历史，观察提示/对话形式效应；
3. 给与专家澄清相同的用户信息，分别以补充回合和完整单问呈现，检查新增信息的上界以及呈现形式差别；
4. 由模型选择提问，交由不共享训练模板的模拟用户或真人回答。必须预先写明可作“不知道”、拒绝回答或答非所问，并限制额外轮数。另可用固定的 SFT 与 ACT 起点，在同一组案例、同一模拟器下对跑。

事前定义 “问得合适” 为**能区分任务的候选解释**，而非符合某种语气；如果已经明确，不必要的一问要扣成本。逐题记录初始动作、追问是否命中缺失变量、用户真正给出的信息、最终正确或失败、额外轮次/耗时和放弃率。终点优先对齐全体试验请求，PC 结果另附 **n/N**，分歧按原题或 schema 聚类汇报配对区间，并分别报告明确题上多问的比例、歧义题漏问率。需要的是一个可比较的取舍：先问在等信息条件下，交互问法是否有额外收益；再问在同样呈现方式下，拿到信息有多重要。这个实验是精读后的研究建议，不是论文测量。

**可以引用的结论：** ACT 在几个小样本信息任务中，把动作对比和模拟终点反馈合起来做 DPO；PACIFIC 的同模型匹配对照显示动作分强于 SFT，而最终分的变化远小于后澄清子集，AmbigSQL 的同目标补充实验则表明缺的信息确实可能有决定性作用。**不要引成：** 每次追问都会提升 45.8%，换成 ACT 就省五倍计算，或在真实用户中已证明更少摩擦。

**核对记录。** 完整阅读 Google 博文、ICLR 36 页定稿（正文与 Appendix A–K，含计算、提示角色、合成数据、局限、反例），原图与 PDF 关键表按视觉和文字双向核对；补查两份作者预印本的对应指标、PACIFIC / Abg-CoQA 原始论文及公开版本数据、Google 固定提交的 PACIFIC 转换/评估/模拟与训练函数。ICLR proceedings PDF SHA-256：`9e19708c19c3b375a7ab22e9ee75e748c348994ffea82b73debf43345805265a`。本稿所称复算是图表读数、公开文件结构计数与算术一致性检查，不是运行模型或重现榜单。
