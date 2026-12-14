# On the Biology of a Large Language Model —— 大语言模型的生物学

> ID: MK-20261123-LR-039 · 版本：v3.0 · 创建：2026-11-23 · 更新：2026-12-14
> 来源：Jack Lindsey 等，Anthropic Transformer Circuits，[应用正文](https://transformer-circuits.pub/2025/attribution-graphs/biology.html)，2025-03-27；同日[配套方法](https://transformer-circuits.pub/2025/attribution-graphs/methods.html)与[官方导读](https://www.anthropic.com/research/tracing-thoughts-language-model)。主角是当时的 Claude 3.5 Haiku；18L 另有其人，是方法文的较小研究模型。
> 阅读范围：地理问答、诗歌、跨语言、加法和普通事实回答，以及支持它们的方法与限制。仅对公开静态图和预计算档案复核；其他实验场景不展开，未运行模型。

## 一、“生物学”是实验类比。作者试图从一次预测倒查中间计算

Claude 输出了 Austin，可能是把 Dallas 对应到 Texas、再把 Texas 对应到 Austin；也可能见过类似句子，只记了看见 Dallas 时常接 Austin。二者可以给出完全相同的正确答案。作者的办法是给原模型内的活动找一组较易命名的代理特征，画出它们在一个具体预测中怎样彼此作用，再用原模型中已经报告的验证测试看图所指的现象是否存在。像生物实验一样，这里的重点是区分**可见结构、功能线索、因果对照**，不是说语言模型有细胞；甚至“特征”也会因字典换法而拆分或合并，没有细胞那样稳定的计数单位。[正文 §Introduction](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#introduction)

最值得保留的是一些可以落在输入位置和输出事件上的局部发现：Austin 例的中间州表示与直接捷径共存；候选韵脚在末行开始前已经可见；同一个“求反义词”用不同语言时，有共同的计算成分也有语言特定的输出支路；加法的粗量级与个位信号可以并行重建。但这不是随机抽样得到的机制普查。作者主动展示容易观察、能形成解释的例子，没有告诉我们其余例子中同一种机制用得多频繁。

## 二、一张归因图离原模型有三道距离

**第一道：CLT 重建的是逐层 MLP 的写入。** Cross-layer transcoder（CLT）从某层、某个 token 位置的残差流读入，经过 JumpReLU 得到稀疏系数。一条特征有多根解码向量，可分别写出本层及后续各层的 MLP 输出增量；反过来，一层 MLP 的近似输出可叠加来自前几层的特征贡献。它训练的是 MLP 输出增量的重建，而普通 SAE 通常在同一空间重建输入；注意力也没有被特征替换。对 Haiku 的 3,000 万是所有层的字典容量；在[方法文的定量图](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-model-clt)中，该设置的归一化重构误差为 **21.7%**、平均 $L_0$ 为 **235 个活跃字典项/输入 token**。这两个数都不等于论文某张图保留的节点数。方法文在较小 18L 上另报告 1,000 万 CLT 的 11.5%、88；两个模型的重构数字并非只改词典大小的配对对照。18L 替代模型约 **50%** 的下一 token 一致率还限定在原模型预测正确、置信度低于 80% 的样本，不能移作 Haiku 的正确率或图的可靠率。[架构与公开替代模型](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#building)

**第二道：只在已给定的提示上，局部替代模型才与原前向值精确相等。** 作者固定原模型在此提示上的注意力分配及归一化分母；对每个位置与每层，另把真实 MLP 输出与 CLT 重建之间的差额加回来。由此局部模型可以逐层重合，输出 logits 也相同。误差节点记载的是差额，不是给差额找到了一个可解释的原因。固定的 attention 允许追踪“已沿哪条线搬了什么”（OV），但看不到“为什么选中了那条线”（QK）。换提示、研究模型对变化的反应或追得更远时，精确相等的条件就不在了。[局部替代模型](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#building-local-replacement)

**第三道：图是对局部模型的一次分解，再经过筛选与合并。** 一个节点可以是输入嵌入、某 token 处的活跃 CLT 项、重构误差或者一个候选 token 的 logit。若特征 $s$ 的激活为 $a_s$、固定的线性通路对目标预激活的虚拟权重为 $w_{s\to t}$，边记为 $a_s w_{s\to t}$。它有正负号，单位取决于目标是预激活还是 logit，不是输出概率的百分点。一个激活很大的项可能对目标作用小；一个有强边的项也可能有间接作用、抵消作用或现有图未收录的平行通路。节点被裁剪，相关项又被人工并成 supernode；名字是对给定上下文的短注释。方法文通常取能覆盖候选概率质量 95% 的输出，不超过 10 个；本篇图还手动确保保留若干关注节点，把同一 token 的跨层误差归在一起，并以最长路径深度排图，**纵坐标不再是网络层号**。[构图方法](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#graphs-constructing)；[本篇展示规则](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#appendix-interactive-vis)

因果验证是另外一层证据：若图预测某一支路应改变下游 A 而少影响下游 B，可以看作者已报告的原模型对照是否出现这个差异。对照的方向一致比“图画得清楚”更有说服力，仍不等于逐条边都已验证，也不证明某群特征是唯一途径。方法文在 18L 的 1,000 万条目设置下，方向一致性有时随步数明显下降；例如[公开余弦图](https://transformer-circuits.pub/2025/attribution-graphs/figma/faithfulness-cosine-sim-svg.svg)右上分面固定同一横坐标（第 10 层）比较，下游 1 层一格为 **0.60**，下游 7 层为 **0.26**。这些是两个模型的变化向量的余弦，不是完成任务的准确率。

## 三、Dallas → Texas → Austin：两步路径与捷径都在

[正文第一案例](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-tracing)把表示 “capital” 的条目、表示地名语义的条目和促进输出的条目分别归组。Dallas 与州有关的线索推起 Texas 相关项；问题中的 capital 推起“说出某个首府”的一般支路。二者可直接促进 Austin logit，也可经一组“说 Austin”的条目再到输出。原文还有 Dallas 直接通到“说 Austin”的捷径；看到前一条路不等于模型没有用后一条。

**复核 A：原作者的预计算图能数出几条路？** [Dallas JSON](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/capital-state-dallas.json)中有 **94 个节点、2,205 条定向边**；按节点类型数出 71 个 CLT、11 个嵌入、11 个误差、1 个 logit。保存的六个人工归组的成员数之和为 48，不是整个 71 节点都属于简图里的组。Austin 的 token 概率为 **0.984237**，约 98.4%，因此单个候选就超过了方法所述的 95% 保留阈值。这是原档该提示的一个局部概率，不是答地理题的成功率。

| 按原 JSON 的作者归组连接两端 | 直接边数 | 正 / 负边 |
|---|---:|---:|
| Dallas → Texas-related | 114 | 113 / 1 |
| Texas-related → say Austin | 47 | 44 / 3 |
| Dallas → say Austin | 53 | 46 / 7 |
| capital → say a capital | 51 | 50 / 1 |
| say Austin → Austin logit | 6 | 6 / 0 |

复算用 supernode 成员的显示 ID 对回原节点 ID，再统计端点都落在指定两组的档案边。单个节点的全图可拓扑排完 94 项；分组却可能把不同深度的节点并在一格，不能把组间连线的数量当作网络内独立执行的步骤数，更不能按边数之比认定模型有多少概率“在推理”。Austin 直接入边的有符号权重，60 条 CLT 边合计约 +3.496，10 条误差边合计约 −0.419（仅存档中入 Austin 的边）。这给出一个实物证据：即使这张简图颇好读，未解释的项没有消失。

[原模型的良性对照](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-tracing-inhibition)中，作者发现 Dallas 相关支路变化时 Texas 相关活动随之变弱，“说某个首府”支路却大致保留；以 capital 相关支路为对照则相反。相邻的 Oakland 原始问题，其[存档](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/capital-state-oakland.json)的首答是 Sacramento，约 98.0%，也能画出城市、州与首府的中间结构。这些结果增加了这里确实使用中间表示的可信度；不能用来证明任一组条目在所有问法中都必要，也没有排除靠记忆得到这些实体关系。

## 四、诗句前先有候选韵脚，不等于整行早已写好

[Planning in Poems](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-poems)的反差是：上一行落在 “grab it”，下一行尚未产生词时，图在那个换行处已有与 “rabbit” 和 “habit” 有关的表示。如果只是到了最后一个词才押韵，那么前半行所用的结构不需要受到候选韵脚的影响。作者对句中 “like” 和句末 “rabbit” 分别回溯；两张图都遇到换行处的候选表示。作者报告的原模型对照还显示，较早的这类表示不仅与终词变化有关，句中用于引出终词的措辞也会变。这支持“向某个候选结尾写”的局部解读，不意味着整行已在该位置编码，更不意味着模型先写好句子再吐出 token。

**复核 B：相同位置、不同输出目标，确有重合。** [句末图档](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/rabbit-poem.json)把 4 个 “rabbit” 项和 4 个 “habit” 项归在 token 索引 21；它是第一行末尾的换行，档内另一个换行在索引 9。以 “like” 为目标的[句中图档](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/rabbit-poem-like.json)同在索引 21 标了 2 个 “rabbit” 项。按同一模型扫描下的特征号去重，两项都能在句末图那四项中找到；若错按图上的纵向位次匹配，同一特征的显示深度变化会漏掉关联。此处的重合证明发布的两张**归因图使用了同一组中的项**，不能当作两套独立实验发现了两个全新机制。

还要把两种终词统计分开。给定下一行到 “starving” 为止的前缀时，句末 JSON 的 **rabbit 80.9998%、habit 18.7637%** 是下一 token 的分布，二者合计 99.7634%，不是全部候选。另一张[整行抽样图](https://transformer-circuits.pub/2025/attribution-graphs/figma/poetry-interventions-2-svg.svg)从上一行结束处开始生成第二行，按最终词统计；每条件 **500 次**，基线图写 rabbit **22%**、habit 和 it 各 **34%**。若 22% 是四舍五入到整数百分比，只能倒推出约 **108–112 条**兔子韵脚样本，不能断言恰有 110 条。80.9998% 与 22% 衡量不同条件和不同随机对象，相减不能估计任何干预效应。

作者在另取的 25 首诗中报告，两个候选终词的测试有约 70% 符合目标；没有给每首与每个条件的计数表。也不能把作者在调查中“约半数找到候选韵脚特征”当作诗歌机制的总体发生率：没找到可能是词典没学到、图裁掉了，或者原本就未使用该机制。

## 五、跨语言：同一语义操作下，目标词和“被回溯的词”可以不同

[Multilingual Circuits](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-multilingual)将一个求“小”的反义词问题分别用英文、法文、中文表达。作者的简图把三件事拆开：要做的操作是反义，处理的概念是“小”，最后按当前语言输出。共享支路中的语义方向可以在三种语言间复用；词形、引号和语境语言的线索则走各自的支路。法文详图还暴露了一块缺口：“反义”到“大”的一条关系可能借注意力重新分配来达到，属于图固定住而不能解释的 QK 部分。图中用虚线表示这一类推断时，不能和实线的计算归因边合为同一证据。作者报告的良性对照分别支持操作、处理对象、输出语言并非同一功能的三个别名；部分验证发生在明显超出自然激活尺度的条件，不能把它们当作原模型自然使用这些表示的等效测量。

**复核 C：英语正文与图说的不是同一个“第一名”。** 原文以 big 说明英文语义答案，但[原始概览图](https://transformer-circuits.pub/2025/attribution-graphs/figma/multilingual-overview-hover-1-svg.svg)题注框的英文首答是 large。在[英文图档](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/opposite_of_small.json)里，large 为 **60.16%**，big 为 **38.09%**，差约 **22.1 个百分点**，而 big 的确标为被指定回溯的目标。这不是模型答错：词义都合适；它说明“作者选择解释的 token”和“概率最高的 token”不可互换。[法语图档](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/opposite_of_petit.json)的 grand 为 99.67%，[中文图档](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/opposite_of_small_zh.json)的“大”为 99.16%，各自仍只是单提示概率。

原文脚注在所选多语言节点里区分 **20/27（约 74%）** 在三个提示都活跃，与 **10/27（约 37%）** 在三个提示的裁剪图都保留。这个 27 来自作者选择的多语言组，不是整个 CLT 词典。把三份公开裁剪图按同一模型扫描的运行号和特征号对齐，全部可见 CLT 特征的并集是 **161**、交集是 **11**，属于另一个分母；不能从这个完整可见集合复算作者人工选组的 20 或 10。即使在同一个提示上，过了激活阈值也不确保足够影响某个输出。归因数据还会因所解释的输出、图裁剪及人为保留而变化。把两项混成“74% 的推理线路相同”，恰好消去了作者想说明的稀疏选择。

### 译文重合实验换成了段落分母

作者另外比较原段落、法语译文、中文译文中在**段落任一处**活跃的特征集合。对某段落、某语言对、某层，用集合交集除并集得到 Jaccard/IoU；同一语言对的无关段落给一条匹配的语言配对基线。它不是逐 token 对齐率、翻译准确率或活跃向量相似度。译文由 Claude 生成；公开结果没有提供足以重算的段落数、各层交并计数或抽样误差。

**复核 D：比较 Haiku 和 18L 时，基线自己也在变。** [分面图 SVG](https://transformer-circuits.pub/2025/attribution-graphs/figma/multilingual-intersection-svg.svg)把[同一张 4096×1434 原 PNG](https://transformer-circuits.pub/2025/attribution-graphs/png/img_cd843df7a309e768.png)按不同顺序裁成三个语言对。在原位图横坐标标记 4（八个显示位置中的第五个，成图中约在相对深度 0.57）分别取 x≈2190、3565、817；以原位图 y≈1266 和 158 对应 IoU 的 0 与 0.30，将折线高度换回单位。这里比较的是**同一显示深度**，不等于相同的物理层编号：

| 语言对 | Haiku：译文 / 无关基线 | 18L：译文 / 无关基线 | 各自扣除基线后，Haiku 减 18L |
|---|---:|---:|---:|
| 英－中 | 约 0.232 / 0.067 | 约 0.018 / 0.005 | 约 0.153 |
| 法－中 | 约 0.218 / 0.054 | 约 0.022 / 0.006 | 约 0.147 |
| 英－法 | 约 0.314 / 0.142 | 约 0.034 / 0.011 | 约 0.149 |

这些是像素近似值；扣基线只是读者在这个图上做的差值，不是作者预定义显著性指标。英法的原始重合在此处最高，扣背景后三对的模型差距却都约 0.15。只读这一位置，不能把图上的跨语言增益排出明确顺序；也不能把两个不同模型的差别全归因于规模。原文对特定输出指出英文更常得到共享条目的直接推动，表示层的共享与输出侧的语言偏向可以同时成立；这与“模型在内部用英文逐词思考”相隔甚远。

## 六、36＋59：范围与个位合流，模型的自述是另一个对象

[Addition](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-addition)把 $a,b\in\{0,\ldots,99\}$ 的 **10,000 个有序算式**分别送入，画特征在等号 token 上的活跃图。单一横、纵条带说明某一个操作数对特征有影响；对角图样说明它随和变化；周期点阵可来自操作数余数的组合；成团的模糊斑常见于只辨认约略数值的条目。横或纵具体属于哪一项，应看那张图的轴。覆盖所有有序数对只说明这张输入网格评估完整，没有告诉我们这 10,000 题的模型正确率。交换加数的不同写法也不等于两道独立的算术概念题，忽略顺序仅有 $100\times101/2=5,050$ 对。

**复核 E：静态操作数热图显示的是哪一种规律。** [三类特征原图](https://transformer-circuits.pub/2025/attribution-graphs/figma/operand-plots-biology-svg.svg)链接了三张 200×200 PNG，一格算式对应 2×2 像素。以任一像素的红通道比绿、蓝分别高至少 30、35，且红通道值高于 80，作为本次看暖色格的读图阈值。在[点阵图](https://transformer-circuits.pub/2025/attribution-graphs/png/img_65aedc250ed33c0d.png)中数到 **100 个格**，两数的个位都为 9，正好是该输入网格上的 $10\times10$。在[周期对角图](https://transformer-circuits.pub/2025/attribution-graphs/png/img_75c801d3fb382d81.png)下，同一阈值数到 **868 个格**，全落在和模 10 等于 5 的位置。数学上该余数组有 **1,000** 格，因此不能从 868 说特征真只在 868 题活跃，亦不能宣布它在 1,000 个格上强度一律相同。这个阈值只是把原图暖色和背景网格分开，不是 CLT 的激活阈值。

可用一个条件性推理理解为什么“查表式”点阵有用。[方法文的加法案例](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#graphs-addition)指出，若一个单元只接收两个操作数分开的证据，预激活形如 $h(a,b)=u(a)+v(b)+c$，那么

$$
h(1,4)+h(2,3)=h(1,3)+h(2,4).
$$

左侧两项都过同一阈值，右侧至少一项也过阈值。这样的单元不能在同一步精确实现“和等于 5”，因为右侧例子分别和为 4、6。若前面已产生依赖两个操作数的非线性合取，假设就不再成立。图中呈点阵的“查表”项是这种中间机制的候选，不证明网络有一张人手写入、逐项可定位的进位表。

在 [36＋59 的原图](https://transformer-circuits.pub/2025/attribution-graphs/figma/36-59-svg.svg)及[预计算图档](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/calc-36-plus-59.json)中，输出 95 的概率约 **97.03%**。一支产生靠近 92 的粗略和信息，另一支有个位条件“6 和 9”到“和尾数为 5”，还有更窄范围及输出侧的数值特征。“和约 92”不等于中间算出了错误答案 92；粗范围和个位信号结合可以在多个候选之间拉开差距。若用落入 90–99 的粗范围作教学例子，已知尾数为 5 就只剩 95；原图并没有给出这种硬区间规则。正文一处把尾数 9 写在左操作数上，而题面及原图中尾数 9 来自右边的 59；左边 36 的尾数是 6。前面的“两边都尾数 9”点阵则是展示特征类型的另一幅示例，不能指认为这道题的具体查表项。

模型在对话中给出 95 后，可以正确叙述小学算术的进位法；作者把同类问答的答数位置再回溯，却看到与短算式类似的输入、查表和合流特征。**数学解释正确和解释忠实于内部计算是两回事。** 也不要反过来断言它在任何格式都不会用进位算法：论文没有排除别的并行机制或其他加法情景。

同章还看了 $(4+5)\times3$。该图里 9 的表示既有通到输出 “9” 的正向作用，也参与通到 27 的乘法支路；简图另外标出“9 是中间项”的线索。作者自己指出，抑制输出 9 的这个可标注成分较弱，更强的负向入边在误差节点，所以不能把“模型不乱报中间答案”全归给那个可命名条目。[两步算式图](https://transformer-circuits.pub/2025/attribution-graphs/figma/addition-intermediate-svg.svg)的价值在于指出同一算术组件可在不同表达式中承担中间作用，并且保留了这一反例的解释边界。

## 七、普通事实回答：认得实体不等于知道所问关系

[实体识别案例](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-hallucinations)比较一位熟悉的公开篮球运动员和一个假想姓名。作者在普通的“他参加什么运动”问句中，看到运动类别、实体熟悉度、不能作答等路径同时存在；添加对话格式后与无对话格式的续写情况也有不同。这个对照只能表明在所试上下文里，模型的回答形式会受实体熟悉度及格式相关的内部信号影响，不能把它当作用户提供了事实证据，更不能把“知识已被验证”作为条目名字。原文又拿作者与论文归属不匹配的普通例子说明：模型可能识别出研究者和领域，却无从用这些信息保证论文归属。这里最稳妥的推断是**熟悉度能作为回答与否的启发线索，也会出错**，不是发现了一个可靠的真伪检测器或人类式元认知。

## 八、怎样引用这些图才不超出证据

图里常出现并行合流、直接捷径、同一特征跨多个 token 位置、以及从早到晚跨过若干层的边。长边有时是 CLT 把多层写入合为一个单元的结果；同一个组的成员也可能实际分处多个位置。简图的输入－抽象－输出结构、以及“早期搬运、较多末位置计算”的形状，是作者在成功案例中常见的组织方式，不是每次生成的通用流水线。[常见构型](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#structure)

[原文局限](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#limitations)还包括：长提示（本文工具没有扩到远超过约百 token）或长计算链会积累误差；难以选一个关键输出 token 时，一次回溯不足；稀有概念的特征可能未学到，原本不活跃的抑制关系也难展示；强注意力路由、重构剩余与人工汇并都会留下盲区。作者自述是从底向上发现候选解释，未做预注册或盲化机制发现比较。读者最宜把它用于提出有时间、位置和可观测目标的局部假说，而不是用作模型可靠性审计的现成证明。

| 可复用的证据 | 实际依赖 | 不宜超出的结论 |
|---|---|---|
| Dallas 问句存在可追踪的中间表示 | 原归因图的三组正向主链和捷径，及作者原模型的良性对照 | 不是排除记忆，也不是所有地理问题都采用相同的两步线路。 |
| 候选韵脚在较早的位置已可见 | 两个不同输出目标的原档中，两个候选组成员同在换行处；整行样本与固定前缀概率分开 | 不能算全局规划率，不能从 81% 与 22% 的差得出干预增益。 |
| 三种语言的结果有共同成分，也有语言输出路径 | 目标 token 与最高概率 token 对照；段落特征 Jaccard 与同语言对无关基线 | 不说明模型以英文逐词思考，也不能在没有匹配模型的情况下测到参数规模的因果效应。 |
| 加法中粗范围和模 10 信息可各自贡献 | 带轴的 100×100 热图、36＋59 原图及另一个二步表达式 | 不能把图上的多支路描述当作模型逐步自述，也看不到所有运算路径。 |

### 版本、原始数据指纹与未闭合的证据

2026-12-14 核对两篇作者原站文章、官方导读和对应良性原图。应用正文 HTML 为 246,323 字节，SHA-256 为 0a17caa271974ab39d618b7aa86a650984049bd8c4afd943607dd654314a4c73；配套方法 HTML 为 276,666 字节，SHA-256 为 a70ce88c09533238154875dbb1320fd2d2aebedfd5fc7e782518385b3d597673。以下指纹固定的是读到的图或预计算档案，不能代替模型权重与训练数据的版本。

| 复核对象 | SHA-256 |
|---|---|
| Dallas 图 JSON：组成员、节点、边与 Austin 概率 | b1c765e4e8aa8b097491b43cc3f72ea40216be5babb8aae4231130cdda4a4c74 |
| 诗歌句末 / 句中图 JSON | e4d495301605e1fc51b71fe2dc40081bf9badcdf26de0d5ef0f51da9f9f4abdb；defff73cf64b5a1745a9edcb79c495da40f0c08ab9bd75a531b489a70e10cdc5 |
| 英文反义词图 JSON | f2a9d1ba418166c84d7150e4587e6e0a163d5a6bbb296323b765128efcfbd6bf |
| 段落重合 SVG / 其原 PNG | 85dcdad37824cb4ac936ac972d1c87d8a2ccfc908dc549cfdb392ba615bac0c5；a5b28fbe4341be757d79585c9ad8eda50c9c0bf1563c965862a2fb2c760e1f96 |
| 36＋59 原图 SVG / Haiku 图 JSON | e7be461b5208db95866b609e80f1e1d188e5df3762afe810f1f5dbffba07ec18；77ec7962e5179ac5a1dee8e3c79e792754c541242bd4cb087334566034179fa7 |
| 点阵和模 10 对角热图 PNG | 01b2d7f25b84987e9dd3642c7d6ca719028fa1b6cd53bbf28a0de666860d385a；411ccc87eb810ac671b85cca5790c3adee5094bd34d2a1e4c7f492a6e87598f8 |

可复算的部分是存档中的图节点、已保留的边、各目标 token 的概率、以及原图绘出的坐标和颜色。未得到的是上述样例完整的未裁剪图、原模型与局部模型的逐次对照记录、诗例的逐条抽样和译文实验的段落交并表。这里没有重算训练、激活或模型输出，也没有把未发布的数据从结论反推出来。
