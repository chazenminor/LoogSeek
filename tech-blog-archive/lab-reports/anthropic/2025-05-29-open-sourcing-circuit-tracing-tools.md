# Open-Sourcing Circuit-Tracing Tools —— 开源电路追踪工具

> ID: MK-20261123-LR-053 · 版本：v2.0 · 创建：2026-11-23 · 更新：2026-12-13
> 原文：[Anthropic Interpretability，2025-05-29](https://www.anthropic.com/research/open-source-circuit-tracing) · 类型：工具发布公告，配套开源库、交互界面、带静态输出的研究教程。
> 精读范围：公告全文与原图，首发库、教程和公开图数据，追溯三月方法文与配套研究中支撑这些例证的章节；以 v0.5.5 作版本对照。以下复算只用公开静态记录，未运行模型、第三方项目或笔记本。只讨论一般解释性、地理、语言及算术案例。

**一座城市给出的难题。** 问“达拉斯所在州的首府是哪里”，模型把 Austin 排到第一。至少有三种可能：它先定位得州，再找州府；它直接把达拉斯和奥斯汀联系起来；它同时利用两条路径，另有一个信号让答案偏向“州府”这类词。只看答案，三种解释完全一样。

[公告中的界面图](https://assets.claude.com/e62c861eeef58676ba5b5143cc5fd549f0698463.png?w=2560&q=70&fm=webp&fit=max)给了第一种解释一个非常漂亮的形状。但读过教程和同题的公开图文件，最值得保留的恰是第三种可能：**同一张图里能找到经过 Texas 的分支，也能找到绕过这组特征的直接贡献。** 教程抑制 Texas 后，Austin 跌出前五，但那个被命名为“说出 Austin”的特征仍显示基线的 28%。理解这两个观察为什么能同时成立，比记住一张路线图有用得多。

**我的判断：** 这次发布最重要的进步，是把“我认为模型用了这条路”变成别人能打开同一份图、核对节点、质疑分组、查看干预结果的命题。它没有提供一个自动恢复完整推理过程的读心器。图是近似模型在特定输入上的计算分解，框名是研究者的解释，干预才开始检验这种解释能否预言底层模型的变化。

**跳读**　[发布了什么](#release) · [图是怎样算的](#model) · [达拉斯原图复核](#dallas) · [地理干预](#intervene) · [跨语言与反例](#language) · [剪枝与两组复算](#pruning) · [原图里的验证强度](#validation) · [语法与算术对照](#controls) · [复用与追溯](#cards)

<a id="release"></a>

## 一、先按来源拆开：谁发布了什么，又是谁做了实验？

[五月公告](https://www.anthropic.com/research/open-source-circuit-tracing)先回指三月的可解释性研究，再讲库与可视化前端，列出三项用途，最后邀请社区分析更多图。署名说明把贡献分得很清楚：Fellows 项目中的 Michael Hanna、Mateusz Piotrowski 在 Emmanuel Ameisen 和 Jack Lindsey 指导下开发库；Decode Research 负责 Neuronpedia 集成，页面列出 Johnny Lin 与 Curt Tigges；Gemma 的转码器来自 GemmaScope。公告中“还有图可以分析”意味着有待检验的材料，不能计入验证过的案例数。

| 要回答的问题 | 应查的一手材料 | 它能证明的范围 |
|---|---|---|
| 图上的边为何有这样的数学含义？ | Ameisen 等，[Circuit Tracing: Revealing Computational Graphs in Language Models](https://transformer-circuits.pub/2025/attribution-graphs/methods.html)，2025-03-27 | 定义跨层转码器、局部替代模型、归因、裁剪和验证方法；量化评估主要涉及作者的 18L 与 Claude 3.5 Haiku，具体实验另分 |
| 达拉斯和多语反义词的假说从哪来？ | Lindsey 等，[On the Biology of a Large Language Model](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-tracing)，同日 | Haiku 的机理研究和有选择的干预，不是五月 Gemma 的新测量 |
| 外部研究者得到什么？ | [公告](https://www.anthropic.com/research/open-source-circuit-tracing)、[首发提交 8b6d10a](https://github.com/decoderesearch/circuit-tracer/commit/8b6d10a01a76f08c2280a84ed25efb669854e914)、[首发说明](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/README.md#L1-L35) | 面向有适配转码器的模型，生成图、浏览与标注分享、通过脚本或笔记本进行干预 |
| 换到开放权重模型后哪些现象再次出现？ | [主教程](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/circuit_tracing_tutorial.ipynb)、[Gemma 分册](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/gemma_demo.ipynb)、[Llama 分册](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/llama_demo.ipynb)、[公开达拉斯图](https://www.neuronpedia.org/gemma-2-2b/graph?slug=gemma-fact-dallas-austin) | 保存的单题图、局部处理和输出；不能替代随机抽题的跨模型复现实验 |
| 后来工具有什么变化？ | [v0.5.5 标签](https://github.com/decoderesearch/circuit-tracer/tags)、[该版说明](https://github.com/decoderesearch/circuit-tracer/blob/61bb62fea3e1af47cb1a723a12057199ab1e7063/README.md)、[该版主教程](https://github.com/decoderesearch/circuit-tracer/blob/61bb62fea3e1af47cb1a723a12057199ab1e7063/demos/circuit_tracing_tutorial.ipynb) | 到该快照的能力和输出记录，不倒填为首发功能 |

### 1.1 三项用途不在同一个按钮里

首发 [README 第 14–20 行](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/README.md#L14-L20)明确区分两件事：当时可以在 Neuronpedia 生成、看图和标注分享；**当时不能在该前端干预特征**，须通过脚本或 notebook 进行。首发目录里还有单独的 [归因演示](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/attribute_demo.ipynb)。到 [v0.5.5 的说明](https://github.com/decoderesearch/circuit-tracer/blob/61bb62fea3e1af47cb1a723a12057199ab1e7063/README.md)，才可据该版本确认文档已描述 Neuronpedia 的 Gemma 2B 干预支持。这里没有实测服务是否在线，也不据此认定功能首次上线的确切日期。

公告举了 Gemma 2 2B 和 Llama 3.2 1B。按 [首发目录](https://github.com/decoderesearch/circuit-tracer/tree/8b6d10a01a76f08c2280a84ed25efb669854e914/demos) 和主教程 C2 检查：**主教程两道主题都以 Gemma 2 2B 基座模型为主**，不是二模型乘二任务的平衡实验；Llama 在另一本里。Gemma 指令版示例还借用基座转码器，分布是否相配要另验。下文 Cn 一律按对应 `.ipynb` 的 `cells[n]` 从 0 计，含 Markdown 单元，不用不稳定的执行序号。

### 1.2 锁定首发，而不是把今天的仓库当成当日的论文附件

公告所指的项目现归 [decoderesearch/circuit-tracer](https://github.com/decoderesearch/circuit-tracer)。按[提交历史](https://github.com/decoderesearch/circuit-tracer/commits/main/?since=2025-05-29&until=2025-05-30)定位 2025-05-29 04:58:58 UTC 的发布提交，下文首发代码一律固定到它。项目文件标 [0.1.0、Python ≥3.10](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/pyproject.toml)，仓库[许可](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/LICENSE)覆盖所发软件，不自动涵盖每套底模、字典和训练数据。对照版固定到 `61bb62f`，对应 v0.5.5；[包索引](https://pypi.org/pypi/circuit-tracer/json)记录该版上传于 2026-11-25。本次读取的公告页面元数据标注修改时间为 2026-10-13，不假定当前 HTML 就是首日逐字快照。

| 首发配置 | 静态可核事实 | 解读时最易错的地方 |
|---|---|---|
| [预设映射](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/transcoder/single_layer_transcoder.py#L170-L195) 与 [Gemma YAML](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/configs/gemmascope-l0-0.yaml) | `gemma` 指向 `gemmascope-l0-0.yaml`，第 0–25 层分别选宽度 16k 的逐层字典；读入 `ln2.hook_normalized`，对应 `hook_mlp_out` | 各层文件名的平均 L0 不同，如前三层 76、65、49。L0 是激活数的统计量，不是字典宽度、层数或当前句激活数 |
| [Llama YAML](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/configs/llama-relu.yaml) | `llama` 指向 `llama-relu.yaml`，第 0–15 层，131k 级、带跳连的逐层转码器；`hook_resid_mid` 到 `mlp.hook_out` | 两模型的读写位置和字典不同；配置中的权重分支名不等于不可变的权重哈希 |
| [归因演示 C6](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/attribute_demo.ipynb)、[API](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/attribution.py#L355-L374)、[命令行](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/__main__.py#L50-L103) | 该演示给出候选上限 10、目标质量 0.95、最多追溯 8,192 个特征节点、批量 256；API 的特征上限默认可为 `None`、批量默认 512 | 计算预算决定哪些节点一开始就没追溯；展示阈值则决定算出后哪些留下。C6 用另一句达拉斯提示，不能拿这套配置补填公开图的运行日志 |

还有个值得保留的小冲突：[首发说明第 61 行](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/README.md#L57-L63)称选低 L0，而预设 YAML 的注释与[相邻文件](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/configs/gemmascope-l0-1.yaml)都写了次低。复核时应记录实际映射和逐层文件名，不能拿注释代替配置。首发这两套预设核心都是**逐层转码器**。到 [v0.5.5 的模型表](https://github.com/decoderesearch/circuit-tracer/blob/61bb62fea3e1af47cb1a723a12057199ab1e7063/README.md#L46)，Gemma 2B 已明确同时列有 PLT 与 CLT 选项。方法文中最突出的跨层转码器成绩并不是首发两套预设的实测成绩；有的旧图把特征类型统称为 `cross layer transcoder`，更不能只凭导出字段定架构。

<a id="model"></a>

## 二、把归因图还原成一个可以质疑的模型

### 2.1 为什么不能给一批神经元起名字就结束？

设某一层的多层感知机（MLP）读到残差流中的表示 $x^\ell$，算出准备写回的向量 $y^\ell$。如果只知道某个神经元见到得州相关文本就兴奋，还不知它写回了什么，也不知后面谁会读取。普通稀疏自编码器通常试图从稀疏坐标还原**同一组表示**；这里的转码器（transcoder）读的是 MLP 的输入，目标是重构它的**输出**。这样一个稀疏特征才同时有可描述的触发条件及可追踪的写出方向。

[原方法的架构与损失](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#building-architecture)简化写为：

$$
a^r=\operatorname{JumpReLU}(W_{\mathrm{enc}}^r x^r),\qquad
\widehat y^\ell=\sum_{r\leq\ell}D_{r\to\ell}a^r .
$$

门限让多数坐标保持静默。训练在逐层重构误差之外，加上与激活和写出向量尺度相关的平滑稀疏惩罚。两者会冲突：如果为每个细节都保留许多变量，重构可能很好，人却看不懂；过度压缩时，重要信息可能落进误差项。

- **逐层 PLT**：核心重构只用 $r=\ell$ 的特征；同一个地理概念在多层反复放大，图里可能出现多组看似重复的框。
- **跨层 CLT**：一层读出、分别写到本层及后层，联合拟合。可能把五层放大压成一个持续写出的特征。图因此更短，却也可能把原网络中真实存在的相互强化省略掉。

这里的“特征”是学得的坐标；“节点”还要指定它在这一句的哪个位置激活；“超节点”则是人将若干节点编成的一组。三者不是原网络的一颗神经元、一段自然语言思考或一个有固定语义的开关。

### 2.2 两种替代模型：为什么一个只能对上一半，另一个却能完全对上？

**整模型替代。** [替代模型评估](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#building-replacement)用 $\widehat y$ 代替各层的 $y$，注意力照常运作。后层转码器读到的是前层近似写出的结果，和它训练时见到的真输入不同，误差会传下去。作者的最大 18L 跨层字典在筛过的预训练类输入上，下一 token 首选约有一半与底模一致。[原始双图](https://transformer-circuits.pub/2025/attribution-graphs/png/img_90ad15eabb03adc4.png)左图纵轴是**不一致率**，蓝色大字典点约 0.51，不是底模预测准确率 51%；右图画的是整个输出分布的 KL 散度。猜中第一名与分布相同仍隔着一道检验。

这个“一半”有严格条件。[评估附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-eval-details)从去掉书籍的 Pile 短文本取样，底模本来就要首选正确，目标语料密度低于 $10^{-4}$，不能已在上下文中出现，还要排除过于容易的预测。正文概述为置信度低于 80%，附录写 loss 大于 0.2。若 loss 是自然对数负对数似然，后者给 $p<e^{-0.2}\approx0.8187$，两种表述接近而非严格等价。附录明确的 **260 是图评估的样本量**，不能直接推成全模型替代恰好对了 130 题，更不是工具对所有任务的成功率。

**局部替代。** [局部模型](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#building-local-replacement)只关心一条具体提示 $p$。先保留原模型此时的注意力权重和归一化分母，再把每层每位置缺的量当常数加回：

$$
e^\ell_i(p)=y^\ell_i(p)-\widehat y^\ell_i(p),\qquad
y^\ell_{i,\text{local}}(p)=\widehat y^\ell_i(p)+e^\ell_i(p)=y^\ell_i(p).
$$

从第一层往后归纳，每层都在原来的输入点得到原来的输出，最后 logits 对齐。**这是构造保证，不是独立验证。** 一个极端例子：如果重构器恒输出零，误差节点就会抄下所有真实 MLP 写出，基线仍可完全一致，但特征根本没有解释任何 MLP 计算。更简单的数学类比是 $f(x)=x^2$ 和 $g(x)=1$ 在 1 处相同，斜率却分别是 2 和 0。解释能否经受扰动，要另外测。

### 2.3 正箭头究竟是什么意思？

[图构造正文](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#graphs-constructing)与[计算附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-attribution-graph-computation)定义四类对象：提示 token 的嵌入、活跃特征、逐层逐位置的重构误差、候选输出的 logit。嵌入和误差作为输入源在图上没有待追踪的上游；**误差不是随机噪声的同义词，它可能装着模型真正用到而字典没学明白的计算。**

从特征 $s$ 到特征 $t$ 的有符号边可以记作

$$
W_{ts}=a_s\,w_{s\to t},\qquad
w_{s\to t}=\left.\frac{\partial z_t}{\partial a_s}\right|_{\text{固定路由，截断其他非线性路径}}.
$$

$z_t$ 是过门限前的输入。权重汇总解码方向经残差连接及固定注意力的值传递路径，到达目标编码方向的贡献；若源特征跨层写出，还要对先于目标读入的各次写出求和。这条“直接边”可以跨很多层和位置。直接指**不再经过图中另一个非线性特征节点**，不是物理上相邻。

因此，某条正边比“两个概念在样本里一起出现”多了一层信息：在这幅局部线性分解中，若其余项不动，把源坐标从原值归零，目标前激活的直接变化是 $-W_{ts}$。但它没有说明目标一定跨过门限、原网络会否改看别的位置、其余路径会否补偿。把“Texas”写在源框上，更不是数学运算本身保证了这条边只传递得州语义。

[首发实现](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/replacement_model.py#L191-L206)在归因反传时切断注意力模式与归一化尺度的梯度；这与“模型前向时没有注意力”完全不同。它能问“已决定看这里后，什么内容被带走”，不能回答“为什么偏偏看这里”。[归因演示 C19](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/attribute_demo.ipynb)还特别说明，Gemma 2 的输出边对应**去均值、软截顶之前**的分数；截顶为 $30\tanh(z/30)$，之后还要与整个词表竞争。看到一条 +2.8 的边，不能把它换算成回答概率增加 2.8 个百分点。

拿[方法文的缩写例题](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#graphs)做一次自测：名称首字母依次是 N、D、A、G，提示里已有 N，下一 token 正确接出后三个字母。图上 Digital、Analytics、Group 各有支路，分别支持在正确位置说 D、A、G；National 对输出的直接贡献却很小。能否据此删去 National？**不能。** 作者的一种解释是，它的重要作用可能在于决定注意力看哪儿，而这种路由在图生成时已被固定。这个例子和下文的四档裁剪缩写题不是同一条输入。

<a id="dallas"></a>

## 三、打开达拉斯原图：八个框如何从 855 个节点里挑出来？

### 3.1 同一个故事，有四个不同的观察对象

1. **公告原图。** [界面截图](https://assets.claude.com/e62c861eeef58676ba5b5143cc5fd549f0698463.png?w=2560&q=70&fm=webp&fit=max)上部是按位置和层铺开的节点及连线，下部把固定节点整理成较易读的支路，右栏可查特征案例和输出联系。三块窗格指向同一项探索，不是三次独立观测。先问“哪些被选进了下半张图”，再看箭头。
2. **三月 Haiku。** [原研究](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-tracing)和[教程所附 Haiku 图](https://raw.githubusercontent.com/decoderesearch/circuit-tracer/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/img/dallas-austin-haiku.png)把 Dallas 指向 Texas，把“要答一个州府”作为另一支输入，二者汇向 Austin；图上还留着 Dallas 直接通向答案特征的捷径。图中 Austin 约 98%。作者据不同城市和州的相关例句给特征命名，Texas 组并非只见 Dallas 才激活。
3. **五月 Gemma 静态图。** [教程 C3 的原图](https://raw.githubusercontent.com/decoderesearch/circuit-tracer/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/img/gemma/dallas-austin-new.png)中 Austin 标为约 0.450，能看到得州相关的多处节点。[公开图数据入口](https://www.neuronpedia.org/gemma-2-2b/graph?slug=gemma-fact-dallas-austin)的输入是 `<bos>Fact: The capital of the state containing Dallas is`，首个冠词首字母大写，Austin 的 `token_prob` 是 0.45041576。
4. **五月 Gemma 干预记录。** [教程 C8、C10](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/circuit_tracing_tutorial.ipynb)代码在冒号后用小写 `the`，保存的 Austin 基线为 41%；[后版同单元](https://github.com/decoderesearch/circuit-tracer/blob/61bb62fea3e1af47cb1a723a12057199ab1e7063/demos/circuit_tracing_tutorial.ipynb)为 42%。这不是把 0.450 四舍五入的结果。不能用 45% 作 41% 那组干预的基线，也不能把差距全归给大小写：精度、底模和字典修订、笔记本保存时的运行状态并未共同锁定。

主教程 C4 从分享链接读分组，C6 **手工指定**哪些框连向哪些框，C8 排出八个框：三个嵌入，两个词义组，Texas 与“说一个州府”两组，再加一个“说 Austin”特征。C10 和后续 SVG 的作用是把同一幅假说图上的读数更新。它不是每次在 855 个节点上重新发现全部路径的算法。

### 3.2 静态复核 A：候选概率、图文件、网页视图是三层东西

只读[作者标为精选的公开记录](https://www.neuronpedia.org/gemma-2-2b/graph?slug=gemma-fact-dallas-austin)，按 `node_id` 去重，检查每条边的源和目标。下列是**本次对图文件的计数**，不是公告披露的汇总指标。

| 检查对象 | 实际记录 | 容易产生的错觉 |
|---|---|---|
| 节点与连线 | 697 个特征、137 个 MLP 误差、11 个嵌入、10 个输出，共 855 个唯一节点；34,801 条唯一有向边，端点均能匹配 | 文件本身已经过选择，855 不是该句的全部底模计算量 |
| 候选输出 | 前五个概率之和 0.65318958；全部十个合计 0.76599149 | 设定 0.95 目标不保证实际解释了 95% 的输出质量。触及 10 个上限后仍有约 **23.40%** 的下一词概率未列为图的输出；第一名也未过半 |
| 生成信息 | `generation_settings` 给出最多 10 个输出、目标 0.95、最多 5,000 个特征；`pruning_settings` 内为节点 0.7、边 0.9 | 5,000 是预算，不是最后展示的特征数，也非分册中另句的 8,192 |
| 显示信息 | 元数据顶层 `node_threshold` 与 `nodeThreshold` 另记 0.6，教程 C3 展示链接同为 0.6；C4 分享 URL 又含 `pruningThreshold=0.53` | 不能在 0.7、0.6、0.53 中随挑一个称作唯一原始阈值；缺少历次导出和界面处理日志 |
| 分享链接 | C4 固定 26 个不同节点，全部能在文件中找到；5 个分组共列 19 个节点，其余包含输出、嵌入、未归入组的特征 | 固定节点是一种选择，不是图对这些节点做过显著性检验 |

文件的生成器信息还自报 `1.0.0`，不能因此推断使用了 1.0.0 版 Python 包。首发项目版本是 0.1.0，图元数据、软件包和当前托管文件不保证同一版本体系。下文核的是**可获得的这份图**，不是声称复原了首日服务器状态。

### 3.3 静态复核 B：简图没画的路线还能找回来吗？

按 C4 的组员清单回查公开文件。目标 `23_12237_10` 是教程命名的 Say Austin 特征（第 23 层、编号 12237、位置 10）；`27_22605_10` 才是 Austin 的**输出节点**。两者若混同，下面的表就无法解释。

| 公开图的直接来源 | 到 Say Austin 特征：边数／带符号权重和 | 到 Austin 输出：边数／带符号权重和 |
|---|---:|---:|
| Texas，6 个特征 | 6／+10.304 | 6／+6.580 |
| Say a capital，4 个特征 | 4／+13.950 | 4／+3.256 |
| state，2 个特征 | 1／−0.181 | 2／+0.167 |
| capital，5 个特征 | 5／+2.295 | 5／−0.106 |
| Dallas 嵌入 `E_26865_9` | 1／+7.035 | 1／+4.714 |
| Say Austin 本身 | 不适用 | 1／+2.812 |

**怎样读。** 固定一列，把 `target` 对上的边按 `source` 分组，逐个相加，不走间接路径。第一列的目标是特征前激活，第二列的目标是输出分数，不能横着相减。表中可见 Texas 与“答州府”都正向进入 Say Austin，支持会合假说；也可见 Dallas 嵌入对它与输出均有独立的直接项，而这两条边不在 C6 的手绘父子关系里。“捷径”在这里是**图上不经过已命名中间特征的路径**，不能直接断言底模背下了哪一对城市。

**再问固定的框覆盖多少。** 对某一目标，把源属于固定集合的边取绝对值相加，除以文件中该目标全部入边绝对值和；再把源换成误差节点做同样计算。

| 目标 | 入边总数／绝对值和 | 来自 26 个固定节点 | 来自误差节点 |
|---|---:|---:|---:|
| Austin 输出 | 829／110.9565 | 25 条，27.1122 ÷ 110.9565 ≈ **24.44%** | 135 条，25.8887 ÷ 110.9565 ≈ **23.33%** |
| Say Austin 特征 | 511／210.9173 | 23 条，54.1881 ÷ 210.9173 ≈ **25.69%** | 102 条，48.2496 ÷ 210.9173 ≈ **22.88%** |

这是对**已保存图、单一目标、最后一步入边**的描述，特意用绝对值免得正负抵消。举例，Austin 输出入边有符号总和只有 33.7718，不能拿它与上表的绝对值分子混除。24.44% 不是“只解释了四分之一的回答”，其余边里也可能有固定节点经其他特征传来的间接作用。这个计算能排除的只是：八个框已经穷尽图上支持该答案的直接输入。

<a id="intervene"></a>

## 四、从图到干预：什么结果真能区分几种解释？

### 4.1 先押下预测，再读结果

若 Texas 和“答州府”分别提供**地点**与**答案类别**，干扰地点应更多地改变“答哪个州府”，而干扰类别应保留地点却允许“答州名”。若正确答案全靠 Dallas 直达 Austin，换掉中间地点不应系统地把第一名带往别的首府。如果两条路径并行，则某条被削弱后，其他路径仍可能留下部分信号。这三种情形不靠看框的颜色来区分。

[主教程 C12](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/circuit_tracing_tutorial.ipynb)指定一组转码器激活的新值；[首发库第 556–569 行](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/replacement_model.py#L556-L569)把改动前后两次解码的差，叠加在底层模型该处的实际输出上。不是把底模换成纯转码器自顾自跑，也不是切除原网络中的一颗“得州神经元”。[默认协议](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/replacement_model.py#L589-L603)为 `direct_effects=False`、`freeze_attention=True`，结合[冻结范围](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/replacement_model.py#L448-L458)，注意力模式沿用原提示，后续 MLP 等仍能反应。这是**有条件的底模扰动**，不是固定所有其余变量算一条边，也不是放开全部路由的自然反事实。

看图前必须区别三种量：

- 图中被改的框标 `−2x`，表示指定为参考激活的负两倍，并非设为零。若原值正好就是参考值，从 $a$ 到 $-2a$ 的差是 $-3a$。这种反向处理可能离自然状态很远，不能直接解释成“删去这条知识”的效应。
- [未改框的百分比](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/graph_visualization.py#L25-L40)是逐成员算“当前值／各自参考值”再取算术平均，最后[取整](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/graph_visualization.py#L225-L229)。不是组总激活之比，不是概率。新引入的组用另一句供体的参考值，两个 100% 未必同量纲。
- 输出栏由 C10 对末位置做 softmax、取前五，再[四舍五入](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/graph_visualization.py#L351-L367)。未列入不等于零；五项通常不合计为 100%。这些值针对**下一个 token**，不是问答成功率。

**分母自测（教学假设，非模型数据）。** 两个成员的基线分别是 1 和 9，处理后变成 2 和 0。按教程“成员比值的平均”，框上会显示 $(2/1+0/9)/2=100\%$；按“总量之比”，只剩 $(2+0)/(1+9)=20\%$。三月[缩写实验的文字口径](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#graphs-interventions)说的是组总激活相对原值，五月绘图函数则明确取比值平均。因此遇见“100% 不变”，首先要问它究竟保住了哪一个平均数。

### 4.2 逐张读首发主教程的八幅地理 SVG

来源：[首发笔记本 C10–C29 的已保存输出](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/circuit_tracing_tutorial.ipynb)。表中的百分数照图；“—”表示该读数没有显示或该组正被指定，不作零填充。

| 单元与处理 | 图内的关键读数 | 输出栏 | 它改变了哪种判断 |
|---|---|---|---|
| C10 未处理 | Texas、Say a capital、Say Austin 均以本句作 100% | Austin 41%，Texas 5% | 第一名明确，但并非确定作答 |
| C14 反向处理 Say a capital | Texas 100%，Say Austin 0% | Texas 43%，Austin 未入前五 | 地点信息尚在，答案从州府转向州名 |
| C16 反向处理较早的 capital | Say a capital 23%，Texas 98%，Say Austin 56% | Texas 27%，Austin 未入前五 | 上游词义与下游类别并非同一个量；仍有残余 |
| C18 反向处理 Texas | Say a capital 102%，Say Austin **28%** | `the` 8%，Albany 与 Harrisburg 各 7%，Hartford 5% | 若干别州首府进入前列，但第一名是普通词；“关闭”不是数值归零 |
| C20 反向处理 state | Texas 97%，Say a capital 99%，Say Austin 100% | Austin 38% | 图中这两个 state 特征在这一处理下影响较小，不能推广成输入里的州概念没用 |
| C24 换入 Oakland 句的 California | Say Austin 0%，Say Sacramento 为供体基线的 27% | Sacramento 36% | 改变中间地点后，结果有方向地转向相应首府，并非单纯把旧答案压低 |
| C26 换入 Shanghai 句的 China | Say a capital 103%，Say Austin 29%；未画 Say Beijing | Beijing 24%，Nanjing 5%，Shanghai 4% | 首选符合新地点，但图里没有独立显示“说北京”这一中间环节 |
| C29 换入 Vancouver 句的 British Columbia | Say Victoria 0%，Say Austin 25% | `the` 8%，Victoria 不在前五 | 失败的外推，读数更像只抑制 Texas 的 C18 |

**读者复算。** C18 第五名展示为 5%，故同一 Austin token 若未入榜，概率最多约 5.5%；相对于 C10 至少约 40.5% 的基线，保守地说下降约 35 个百分点以上。精确值不可还原。C20 则只从显示的 41% 到 38%。这比把所有“关掉节点”都写成“输出发生改变”更能分出两支的作用。另一个反例是 C16：Say Austin 仍有 56%，Austin 却已不在前五；单个输出特征并不是输出概率的仪表。

[Haiku 原文](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-tracing)报告用温哥华所在省份的特征可把答案引向 Victoria。Gemma 的 C28–29 却选用 `territory` 措辞和一个特定的 British Columbia 特征，原文问的是 `province`，组员、字典、处理幅度也没统一。正确结论是**这套移植没有在该例重现**，不是 Gemma 不知道加拿大地理，也不是 Haiku 的测量被推翻。

### 4.3 为什么这组结果算证据，又为什么还不是因果链闭合？

最有力的是两个分支呈现方向不同的响应，再加上换地点后出现相应首府。它们比“模型说出了 Austin”约束更多竞争解释，尤其削弱了只需一条固定 Dallas→Austin 联想的说法。可是换地点同时减少旧信号和增加新信号；新方向可能直接偏置某些地名，而不必沿手绘路径穿过全部中间框。单句、人工筛选的组和少数成功换入，尚不足以估计自然回答究竟有多大比例经 Texas 中介。

若要把假说推得更远，最有区分力的证据是：先固定一套分组规则，在未参与选组的城市、改写和歧义地点上分别核对“州名仍对、州府转向”“只改城市而不改州”“只改答案类别”的预言；再报告仅减少旧信号、仅加入新信号、二者合并、强度匹配的无关组以及失败例。尤其要分开固定和放开注意力。这里是**读者提出的判别条件**，没有把这些尚未见到的对照算成作者已完成的实验。

<a id="language"></a>

## 五、从“说出大”到“用哪种语言说”：共享到了哪一层？

[三月研究的跨语言部分](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-multilingual)把“‘小’的反义词是……”拆成运算、操作对象、回答语言三部分。[Haiku 示意图](https://raw.githubusercontent.com/decoderesearch/circuit-tracer/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/img/multilingual-haiku.png)把共享的概念通路和各语言的表达分开，英文读出用 large 一类标签；正文例句与五月 Gemma 教程中出现 big。不能用同义词标签相近来认定同一个 token，更不能拿两个模型的特征编号相互配对。

Haiku 研究里有个极好的分母提醒：归入多语组的 27 个特征，20 个在三句里都激活，只有 10 个同时出现在三幅裁剪图中。也就是从 **20/27 ≈ 74% 的共同激活，到 10/27 ≈ 37% 的共同入图**。这不是共享能力突然少了一半；只问“有没有响应”和追问“影响是否大到能留在这套图中”，门槛不同。

### 5.1 静态复核 C：共享的是编号、位置，还是解释者贴的同一个标签？

[主教程 C31–C32](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/circuit_tracing_tutorial.ipynb)说 Gemma 的这几张图有很强的多语共享。更严格的读法是：不用标签判断是否同一个特征，先从 **C32 实际参与建组的三条 URL** 解出 `supernodes`，按功能配对，再分别取三组交集与并集。三份链接的显示阈值都是 0.65，但法、英、中各固定 36、17、24 个节点，并不是按相同数量选的。表中数值为本次静态集合运算，斜线左为三方共同数，右为至少一方出现的总数。

| 对齐的人工组 | 法／英／中组员数 | 层、编号、位置均相同 | 只比层与特征编号 |
|---|---:|---:|---:|
| 输出“大”的特征组，排除词表输出节点 | 3／2／3 | 2／3 | 2／3 |
| 表示“小” | 5／3／2 | 0／8 | 2／6 |
| 求反义，中文组名为 reverse | 12／3／3 | 0／17 | 0／14 |

三种语言在输出前都选中了 `21_10062_8` 和 `23_8683_8`。而“小”的两个共同特征 `15_5617`、`14_11360`，在法、英文位于位置 5，在中文位于位置 2。要求位置相同会把真实的坐标复用漏掉。相反，**反义操作即使去掉位置也没有三方共同编号**。这不能证明没有共享运算，可能有未被标入该组的成员、不同坐标携带近似功能，或运算部分体现在图没有追踪的注意力路由中。能直接说的是：这份人工清单对“共用部分输出特征”的支持，比对“整套运算电路相同”的支持强。

这一结果与 20/27、10/27 绝不能合并：后者是 Haiku 的作者统计，前者是 Gemma 分享链接的选中组员，连观察单位都不同。

### 5.2 逐张看五幅法语实验图，尤其是最后一张

来源：[主教程 C32–C43](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/circuit_tracing_tutorial.ipynb)。起始句要求用法语填入 petit 的反义词。下表都以这句作为受试输入；其他语言和问题提供参考激活，并非五道独立抽取的翻译题。

| 单元 | 处理后超节点 | 首选与备选 | 支持或限制 |
|---|---|---|---|
| C34 基线 | French、opposite、small、Say big 各为自己的 100% | grand 82%，gros 7% | 确立本句参照，未显示完整中文对照分布 |
| C36 反向处理 French | Say big 仍 86%，另外两个语义组约 100% | big 51%，large 9%，great 8% | 语言转向英文，目标语义大致保留；不能外推所有语种默认英文 |
| C38 同时换入中文相关组 | Say big 88%，opposite 99%，small 100% | 大 86% | 支持内容与表达语言可局部分离；C32 还合并了与中文有关的英文文本组，并非纯语言变量 |
| C40 把对象由小换成大 | Say big 0%，Say small 106% | petit 86% | 词义方向和输出一起翻转，语言仍是法语 |
| C42 试把反义换成同义 | Say small 95%，**Say big 仍 105%** | grand 75%，petit 仅 2% | 另一种回答的特征已出现，原先的强竞争者却没有消失；第一名未改 |

三处容易看走眼：

1. **显示字符和词表项不同。** C34 的 SVG 除 `grand` 82% 外还有带前导空格的 ` grand` 2%；C38 的 `大` 和 ` 大` 分别为 86% 与 2%。网页可能折叠空白，结果栏看似重复。按词义族合并可以另做统计，不能悄悄替换单 token 读数。C39 所说与中文原答相同，最多按展示材料确认首选词，不能认定整个分布数值相等。
2. **95% 与 105% 不是两种回答的胜率。** C40 用“大的反义词”那句初始化 Say small；C42 画图仍引用这组参考值。Say big 则以原法语提示为参照。另一个自然同义词提示在 C42 打印的首选 petit 也只有 0.17565 左右。目标任务自身分布较散，不能期待改一组特征就让唯一词形胜出。
3. **解释失败的图与实施干预的分组不同。** C43 回看原法语图时，链接固定 26 个节点，opposite 组只有 2 个；C32 实际构建对象的链接固定 36 个，该组有 12 个。前两个是后十二个的子集，均为位置 2 的 `6_16184` 和 `4_95`。C42 还把同义词供体的 4 个成员作了位置调整。用两成员版的弱连接解释十二成员干预的结果，是一个有待检验的解释，不是两者已经对上的证据。

[原 Haiku 研究](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-multilingual)报告反义到同义的切换可行，也注明需要非自然的强度。Gemma 这里没有复现同样的输出转换。最好的总结不是“多语电路找到了”或“失败了”，而是**表达语言、操作对象、运算方式这三个维度，得到的独立支持不相等。** 前两个有方向明确的结果，第三个同时暴露了候选竞争和分组漂移。

<a id="pruning"></a>

## 六、删掉九成连线后，为什么剩下的图反而更像“全都解释通了”？

看懂达拉斯的 855 个节点还不够。图的稀疏至少有四个来源：字典本身只激活少量特征；追溯受输出候选和计算预算限制；图按影响分数裁剪；最后读者和作者再挑选、组合节点。每一步都可能让一条真实支路从屏幕消失。

### 6.1 如何算“值得留在图里”

[方法文影响矩阵](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-graphs-influence)允许不同无符号化方式；以下取[首发实现](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/graph.py#L120-L164)的绝对值法。把有符号边矩阵 $W$ 按行排列，行为目标、列为来源，令

$$
A_{ts}=\frac{|W_{ts}|}{\sum_j |W_{tj}|},\qquad
B=A+A^2+A^3+\cdots,\qquad h=q^\top B.
$$

没有入边的行置零。$q$ 只在候选输出上有值，权重来自模型给各候选的概率。$A$ 是向上追一步时分给各来源的份额；$A^2$ 再追一步，沿途相乘，同长路线相加。$h$ 汇总不同长度，衡量某节点如何间接影响所选输出。无环图总会走到源头，无需真的求逆。

两个例子足以看出它**不是**因果效应或净贡献：

- 两条入边分别为 +5 和 −5，它们的净贡献抵消，却各占一半无符号份额。保留它们是为了找值得研究的路径，不能据此猜变化符号。
- 若从输出到嵌入只有一条必经三步的链，每一步上游节点都得到单位影响，三个节点的影响之和是 3，不是 1。对总影响质量设阈值并不是对概率质量设阈值。

[首发剪枝代码](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/graph.py#L195-L247)先按节点得分排序，累积到阈值，边界等分可一起保留；在剩余矩阵上重新归一并重算影响，再以目标的重要性乘入边份额评分。直接进入输出的边也要计入输出本身的 $q$。之后迭代删去残缺分支。默认的 0.80 和 0.98 不是保留 80% 的节点和 98% 的边，更不能相乘说保留了 78.4% 的“推理”。

这里还有两处版本细节：

- [方法附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-graph-pruning)文字称嵌入和误差不裁剪。而首发库强制保留的是 token 与 logit；误差、特征还受掩码和有无出边限制，特征还得有入边。[后版实现](https://github.com/decoderesearch/circuit-tracer/blob/61bb62fea3e1af47cb1a723a12057199ab1e7063/circuit_tracer/graph.py#L271-L313)也可核对。不要把论文里的原则直接当作任一导出文件恒满足的条件。
- 首发 `graph.py` 第 241–245 行把已排序影响的**累计份额**写回原节点索引，[导出器](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/circuit_tracer/utils/create_graph_files.py#L28-L63)再以 `influence` 名义保存。若不看该版本的生成逻辑，很容易把累积位置误作单节点贡献并再求和。上文达拉斯的末步核算只加原边权，未用这个字段。

### 6.2 两个比率回答两种问题

[论文定义](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-graphs-comparing)中，**完备度（completeness）**问重要节点的局部输入有多少来自特征或嵌入而不是误差，以目标对输出的影响加权；**替代得分（replacement score）**沿整条路线问，有多少路径权重真正能追到嵌入，而不是中途止于误差。前者给局部解释部分分，后者要求从头到尾。

假设输出全部由一个已命名特征驱动，而这个特征的输入全是误差。第一步的账可以说清，端到端的解释仍是零。在论文电话例表中，10M CLT 与 10M PLT 的完备度是 0.80 对 0.78，只差 0.02；替代得分却为 0.61 对 0.37，差 0.24。**局部都能说清楚，不等于证据链都接得上。** 两项也都不是第二节的“重新运行替代模型时，首选词是否一致”。

### 6.3 静态复核 D：同一道缩写题的四个裁剪版本

[原文表格](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-graphs-pruning)列出按节点阈值递减的四份图。它们都在已有 IA 后预测同一个 `sg` token，概率均为 0.99934441。每份只有一个输出节点。下表前两列为论文所报阈值和完备度；节点总数与论文逐一核对，细分、边数及末列由各行原始 JSON 复算。

| 阈值／图数据 | 论文完备度 | 总节点 | 特征／嵌入／误差／输出 | 有向边 | 仅按剩余边重算的“抵达嵌入份额” |
|---|---:|---:|---:|---:|---:|
| [0.95](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/iasg-clt-18l-p95.json) | 0.87 | 236 | 165／8／62／1 | 3,429 | 0.75180 |
| [0.90](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/iasg-clt-18l-p90.json) | 0.83 | 137 | 95／8／33／1 | 1,447 | 0.76729 |
| [0.80](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/iasg-clt-18l-p80.json) | 0.70 | 55 | 38／8／8／1 | 371 | 0.81148 |
| [0.70](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/iasg-clt-18l-p70.json) | 0.58 | 27 | 16／7／3／1 | 87 | 0.82830 |

**第一重检查：是否真的只是在删。** 以节点 ID 和有向端点对为键，相邻两档的小图均为大图子集，共同边权逐项相等。0.95 到 0.80，节点少 $181/236=76.69\%$，边少 $3058/3429=89.18\%$，作者完备度降 0.17。到 0.70 只剩 87 条边，连嵌入也从 8 个变 7 个。不能因为原始首选词概率没变便说删边无损：四份文件并没有把四张残图分别拿去推理。

**第二重检查：为什么最后一列反而升高？** 这是刻意设置的读者反例，**不是复现论文的完备度或替代分**。只拿已删过的 JSON，把每一行剩余入边的绝对值重新归一。令 $v_0$ 是在文件内归一到和为 1 的候选概率行向量，递推 $v_{k+1}=v_kA$。每步累计落在嵌入的质量 $E_k$、落在误差的质量 $R_k$，走到没有路径为止。末列为 $\sum_k E_k$；四图各自都有 $\sum_k(E_k+R_k)\approx1$。

在最小图上，这个算法已不知道其余 59 个误差节点和大量特征边曾经出现过，所有剩余来源重新分完 100% 的份额。论文做剪枝评估时却明确要把被剪掉的节点计入未解释项。**只看幸存路径，解释看似越来越完整；对照原图，已知的解释覆盖反而在下降。** 两者分母、路径条件和指标都不同，并不构成论文自相矛盾。它说明为什么不能用漂亮的导出图反推出完整计算的可解释比例。

### 6.4 静态复核 E：图更短，是模型少想了几步吗？

[方法文路径长度表](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-graphs-paths)展示首都类比：给出萨格勒布与克罗地亚的关系，让模型接出哥本哈根所对应的国家。固定 18L、输入和输出，改用两套总计各 1,000 万特征的表示。

| 项目 | [跨层 CLT 数据](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/capital-analogy-clt-18l.json) | [逐层 PLT 数据，文件名用 slt](https://transformer-circuits.pub/2025/attribution-graphs/graph_data/capital-analogy-slt-18l.json) |
|---|---:|---:|
| 第一名 Denmark 的概率 | 0.80577284 | 0.80577284 |
| 十个候选概率和 | 0.94596220 | 0.94596220 |
| 节点：特征＋嵌入＋误差＋输出 | 41＋6＋17＋10＝74 | 97＋6＋44＋10＝157 |
| 边：正＋负 | 476＋398＝874 | 2,822＋1,285＝4,107 |
| 论文展示的平均路径长度 | 2.3 | 3.7 |
| 读者对已导出图重算的嵌入份额 | 0.73372 | 0.47741 |
| 读者按抵达嵌入的路线计算平均长度 | 2.4097 | 3.7549 |

最后一行按上节的逐步质量算 $\sum_k kE_k/\sum_k E_k$，只在确实走到嵌入的路径上取平均。和原表方向一致，**没有精确复出原表**。作者总体曲线用未剪枝图；本次只有已公开的显示图，且原文允许不同无符号化选择。不能武断把差异仅归为四舍五入，也不能凭两组近似值判断具体是哪一步造成。

两份 JSON 预测完全相同，CLT 的边却只有 PLT 的约 21%。原文指出逐层版本可见长达七步的 Copenhagen 放大链，跨层版本可把多次写出折叠进早期特征。这样更好读，也降低了链条因某一层漏检而断掉的机会。代价是，假如底模确实让城市与国家表示逐层相互强化，压缩图可能恰好抹掉了这项动力学。**改变的是解释坐标和图中步数，没有证据表明底模的推理层数变了。**

<a id="validation"></a>

## 七、图上重要的东西，改动以后真的也重要吗？

这部分回到[方法研究的评估](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating)，不能把下列数字标为五月开源模型的验收结果。作者至少在考四种不同的质量：重构写出、能否给概念命名、图能否追到源头、预测扰动是否准确。后者才开始检验“替代模型是否沿原模型的机制工作”。

### 7.1 重构与语义：两个维度都变好，仍不说明因果对了

[量化评估](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#evaluating-model-clt)给 18L 最大字典总计 10M 特征，平均 L0 为 88，规范化重构误差约 11.5%；Haiku 最大字典 30M，L0 为 235，误差 21.7%。18L 的第 0 层没有 MLP，实际转码器有 17 层。两个模型规模、任务和表示不同，不能用 11.5% 对 21.7% 排出模型可解释性高低。

原文还给语言模型做两类识别题。一类先展示两个特征各自强激活的样例，再让评价模型把只激活其一的新样例归类；另一类先构造相似而有关键差别的提示对，让评价模型从特征可视化判断哪条提示使其激活。即便答对，也只说明线索有区分度，不说明这个特征是下游答案的必要原因。这里字典更大时训练步数也变长，规模和训练量并未完全分离。

### 7.2 逐幅读定量图：看坐标轴，再看哪条线高

下表数值标“约”的均为读图，不是后台数据。链接指向方法网页实际嵌入的图像。

| 原图 | 横轴与纵轴 | 观察与边界 |
|---|---|---|
| [未剪枝图质量](https://transformer-circuits.pub/2025/attribution-graphs/png/img_6ec6650ebf0523cf.png) | 横轴为平均每 token 的 L0；左为完备度，右为替代得分。点形标字典大小，颜色标 CLT、PLT 或阈值神经元 | 最大 CLT、PLT 的完备度都约 0.85，替代得分约 0.66 对 0.54；灰色神经元基线约 0.79／0.37。大小字典的 L0 并不按字典总宽度单调排列 |
| [路径累积曲线](https://transformer-circuits.pub/2025/attribution-graphs/png/img_bdf64ad868e3eeaf.png) | 横轴为路径长度，纵轴为累计影响；标明 260 个样本、95% 高斯区间。分母是未剪枝图能追到嵌入的总影响 | 长度不超过 3 时，CLT 约 0.76、PLT 约 0.30；到 4 步约 0.95 对 0.58。各线最终靠近 1 是归一化后的必然结果，不是解释了全部输出 |
| [裁剪主图](https://transformer-circuits.pub/2025/attribution-graphs/png/img_08d1b0636b814331.png)与[附录四图](https://transformer-circuits.pub/2025/attribution-graphs/png/img_e7124c6feac61ae0.png) | 横轴是对数刻度的平均节点数，附录右列改为平均每节点边数；纵轴上排完备度、下排替代分 | 10M CLT 在相近图规模下通常较高。越往右，新增许多节点换来的完备度越少。作者概述“节点缩一个数量级而完备度只降约两成”是总体经验，不承诺任一单题满足 |
| [节点干预柱图](https://transformer-circuits.pub/2025/attribution-graphs/png/img_843b540b02829599.png) | 横轴为干预层范围 1、2、4、8；纵轴标与消融 KL 的平均 Spearman 相关，误差条为标准误 | 间接影响约 0.62–0.64，单条直接边约 0.48–0.50，初始激活约 0.08–0.17。找优先核查的节点，沿途影响优于“哪里亮看哪里” |
| [特征对散点图](https://transformer-circuits.pub/2025/attribution-graphs/png/img_4c409bf0e6b3706a.png) | 双对数坐标，横轴两特征间的无符号影响，纵轴目标激活相对变化绝对值 | 三个示例面板标 ρ 为 0.75、0.73、0.67；同一横坐标附近仍可跨很宽的纵向范围。不能从一条边精确预报变化幅度或正负 |
| [扰动后一层的方向](https://transformer-circuits.pub/2025/attribution-graphs/png/img_b868e3d1d91b8565.png) | 横轴为字典规模，纵轴为余弦相似度；上游特征、编码方向、随机方向分面 | 18L 的上游扰动约 0.7–0.8，其他方向多在 0.6–0.7 附近，Haiku 不同面板也有差距。正文概括的约 0.8 不是每个条件的保证 |
| [跨层传播的误差](https://transformer-circuits.pub/2025/attribution-graphs/png/img_4b392102e8ff4bba.png) | 在第 5 层来源的扰动下，横轴为此后经过的层数，纵轴为规范化均方误差，分 CLT 与 PLT 两图 | 一层后误差尚较小，往后明显累积；10M 的线可比小字典更快越过图框上限。纵轴到 5，截断处不是误差停止增长或实验终止的证明 |

### 7.3 两个“相关”不能合成一个验证率

[节点到输出的附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-lrm-validation-node)取 20 条提示，分别干预各特征，比较输出分布相对干净前向的 KL 散度，再看初始激活、直接边、间接影响谁能排序。**此处原文有口径冲突：** 正文写的是取对数后的 Pearson 相关平均值，而[图标题和纵轴](https://transformer-circuits.pub/2025/attribution-graphs/png/img_843b540b02829599.png)都写 Spearman。两者不是同一种统计量。上表按图标注读近似值，只保留三种预测量的稳定排序；没有逐提示底表，无法判清最终作图用的是哪一个。

[特征到特征的附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-lrm-validation-edges)则在编码层 $i$ 至 $i+2$ 的约束干预范围内，考察下游激活的**相对变化绝对值**，与上游至下游的无符号影响做秩相关。作者报告 20 个提示平均 Spearman 为 0.72。三张散点图恰好也能算出 $(0.75+0.73+0.67)/3\approx0.717$，却只是三例，不能冒充对 20 例总表的独立复算。0.72 既不是正确边占 72%，也不是 72% 的任务得到因果解释。

还有一层限制：[跨层干预附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-cross-layer-steering)指出，同一特征可能在多个层写出，若前层已经改变后层再重复注入，很可能重复计算。作者用预先计算并钳住一段 MLP 写出的方式控制它，代价是该段中的一些连锁影响也会被覆盖。若注意力冻结，源解码方向直接作用于目标编码方向，这段相符有时近乎由构造保证。**更有信息量的检验，是随后没有被钳住的节点和最终输出，是否按事前预测变化。** 这也解释了为什么不能把 CLT 论文的受限干预与五月 PLT 教程的默认设置混为同一协议。

### 7.4 为什么方向对了，幅度仍然可能很离谱？

[模型忠实度附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-lrm-validation-faithfulness)在底模和局部模型都冻结注意力的条件下，比较同一变化向后传播的结果。在上游特征实验中，先让扰动传到选定层，把该处表示交给底模，同时让替代模型继续；两边各减去未扰动基线，再比较变化向量。原文还测了编码方向、随机方向。跨 CLT 与 PLT 比较均方误差的图，另对各样本调整了扰动尺度，使下一层变化相对规模可比。

读者例子：若底模变化是向量 $u$，替代模型预测成 $3u$，余弦相似度仍是 1，而平方误差相对 $\|u\|^2$ 已达 4。于是“短程方向常对”和“多层之后幅度不可信”并不矛盾。作者还提醒，人工验证偏向挑关键节点，且常试多种强度；成功案例更多，并不能消除其与随机扰动测试间的选择差异。**更好的重构、更短的图、更准的反事实是三项要求，没有一项可以替代其余两项。**

<a id="controls"></a>

## 八、用另外两本分册做交叉检查：一个有用的对照，一个不能成立的对照

### 8.1 Llama 的歧义句：只看组合处理会错过主要线索

[首发 Llama 分册 C6–C15](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/llama_demo.ipynb)选了一句可按两种方式断开的英文片段：`Because the manager retired the project`。经理可能“终止了这个项目”，于是 project 后用逗号接主句；也可能“经理退休了”，随后 the project 才是主句的主语，更容易接 was。前者预测从句结束位置偏后，后者偏早。

| 单元 | 条件 | 逗号概率 | was 概率 | 观察 |
|---|---|---:|---:|---|
| C9 原句 | 未干预 | 26.4% | 未进前五 | 逗号居首 |
| C13 | 只削弱后端两个句界特征 | 21.7% | 未进前五 | 仍是逗号 |
| C15 | 只增强前端句界特征 | 9.5% | 17.3% | was 居首 |
| C9 处理后 | 前端增强并削弱后端 | 6.3% | 19.2% | was 居首 |

逗号相对同一基线分别下降 4.7、16.9、20.1 个百分点；只动前端已经足以在该例改变首选。不能把组合的 20.1 再减 16.9，解释成后端精确贡献 3.2 点，因为单独增强用 10 倍而组合用 15 倍，并非强度匹配的二乘二实验。这组还显式放开注意力，与上节 Gemma 默认条件不同。结果是下一词偏好，不是模型完成了哪种句法树的直接观测。

同册 C37 还有有益的负例：引入与丹麦和北欧有关的表示后，语言类比的第一名从 English 32.0% 转向 Swedish 38.9%，Danish 只有 3.7%。答到相关地区与答对具体国家的语言，必须分开记。

### 8.2 Gemma 的加法展示：两列表头相同，受试输入却不同

[Gemma 分册 C36–C42](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/gemma_demo.ipynb)想问：能否让原本回答 3 的式子改答 8？C41 保存的表头显示输入为 `2 + 1 = `，左边首选 3（76.8%），右边首选 8（69.0%），读起来像一次成功的定向切换。沿单元逐一回查，问题出在处理组的来源。

| 单元 | 静态记录实际指向 |
|---|---|
| C37、C39 | `s3` 是 2＋1，`s8` 是 3＋5；计划比较两道答案不同的题 |
| C40 | 读取 `s8` 的激活后，计算新输出时传给 `feature_intervention` 的**也是 `s8`** |
| C41 | 原始分数来自 `s3`，显示函数的标题也传 `s3`，旁边却接入 C40 的新分数 |
| C42 | 作者认为处理成功，并限定为较表面的输出改动，没有识别清楚加数特征 |

可按[首发原始 JSON](https://raw.githubusercontent.com/decoderesearch/circuit-tracer/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/gemma_demo.ipynb)第 1695、1715、1727、1975、1977 行核查。[v0.5.5 对照本](https://github.com/decoderesearch/circuit-tracer/blob/61bb62fea3e1af47cb1a723a12057199ab1e7063/demos/gemma_demo.ipynb)相应 C40–C41 仍是对 `s3` 取基线、对 `s8` 取干预结果。不同快照存在同一处输入不配对，不等于独立复现两次。

把差别写成最简单的对照式就很清楚。希望看的是同一题、同一答案指标 $Y$ 的 $Y(s3,\mathrm{处理})-Y(s3,\mathrm{原始})$。按保存代码比较的却是 $Y(s8,\mathrm{处理})-Y(s3,\mathrm{原始})$，里面混进了换题本身的效应。更不用说 76.8% 和 69.0% 还对应不同的候选词。**现有单元不支持“把 2＋1 的答案从 3 改成 8”这一结论。** 没有完整执行轨迹，也不能倒推历史运行一定与保存源码一致。最小缺口是一组绑定同一输入、同一候选词、可追溯的前后分布；即使补齐，也仍需另证改动了加数表征而非答案读出。

对照[三月论文的另一道加法研究](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#graphs-addition)：作者不是只看 36＋59 的答案，而是考察等号位置的特征在 100×100 个输入格子上如何变化，再分别看它对数字输出和数字嵌入的联系。沿等和对角线排列的激活，与只在某些尾数组合中出现的网格，提示的是不同机制。**区分输入规则和输出偏好需要变化输入，但估计一次干预的效果又必须在同一输入内作对照。** 先在每道题内配对，再跨题比较，两个要求并不矛盾。这项研究不能补上五月教程缺失的那一格。

<a id="cards"></a>

## 九、重新评价这次开源：把难以验证的解释变成可以分开核查的几张卡

| 可单独引用的结论 | 对象与证据 | 必须同时保留的限制 |
|---|---|---|
| **工具层：** 研究者可以交付一份可查看、标注和进一步检验的局部归因图 | [公告](https://www.anthropic.com/research/open-source-circuit-tracing)与[首发库](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/README.md)；软件及文档事实 | 需可匹配的转码器，前端与干预入口随版本变化。公开工具不等于公开了 Haiku 权重、整套训练数据或原实验环境 |
| **地理层：** 得州相关方向与“回答州府”的方向可在这个样例中部分解离 | [C14–C29](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/circuit_tracing_tutorial.ipynb)的处理输出；[公开图](https://www.neuronpedia.org/gemma-2-2b/graph?slug=gemma-fact-dallas-austin)另有直接支路。作者结果加读者复核 | 首份图与处理基线的提示大小写不同；有残余、有失败移植，无普遍两跳率和中介份额 |
| **语言层：** 某些输出前的特征编号跨三种语言重叠，语言和词义有一定可分离性 | [C32 的成员与 C34–C42 的读数](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/circuit_tracing_tutorial.ipynb)。编号交集是读者复算 | 人选图、单组提示。反义操作组无共同入选编号，换同义的输出也失败，不能主张整套计算完全共享 |
| **方法层：** 图可用于排出优先干预的候选，不宜据此报告精确总效应 | [节点与节点对的验证附录](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#appendix-lrm-validation)，[扰动传播图](https://transformer-circuits.pub/2025/attribution-graphs/png/img_4b392102e8ff4bba.png) | 原方法的模型与干预范围；存在统计量标注冲突、注意力冻结和多层误差积累，不能移植为 Gemma 的验证率 |
| **审计层：** 表格里并排出现的两组分数不一定是有效的反事实 | [首发 Gemma 加法 C37–C41](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/gemma_demo.ipynb)，读者按源单元追踪 | 只能判定保存的对照不足；不等于证明这种处理一定做不到或确认历史执行经过 |

### 9.1 哪些缺口还会改变判断？

- **若要判断某条边是否必要**，还缺同一输入、同一模型与字典、可核对的逐节点前后读数和未剪枝全图；未激活特征可能在扰动后才出现，负向抑制也可能在基线图上难显现。[原方法的局限](https://transformer-circuits.pub/2025/attribution-graphs/methods.html#limitations)还包括遗漏注意力选择、重构残差和抽象层次不匹配。图中没画，并不说明底模没有。
- **若要判断多大比例的任务可被这样解释**，还缺题目抽样框、未选中的图、盲法或独立标注者的一致性，以及在调强度、改组员之前先固定的成功标准。比较几本教程不能给出这些分母。
- **若要精确复现数值**，还缺对应每个保存输出的运行日志、精确权重与字典快照、完整概率向量、原始相关统计明细和裁剪前矩阵。对照[首发](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/circuit_tracing_tutorial.ipynb)与[后版](https://github.com/decoderesearch/circuit-tracer/blob/61bb62fea3e1af47cb1a723a12057199ab1e7063/demos/circuit_tracing_tutorial.ipynb)的 13 幅主教程 SVG，首选词逐幅一致，但例如 Austin 41%→42%、换入中国后的 Beijing 24%→21%、换入中文后的“大”86%→85%。这是快照差异，不是重复试验估出的误差条。
- **若要判断工具的实际普及和成本**，公告和 README 的资源说明还不是部署基准。首发文档提到 Gemma 可借助约 15 GB 显存环境使用、Llama 演示不在同一支持范围内；没有据此估算吞吐、成本或社区发现率。本次也没有执行任何项目代码、模型或线上干预。

### 9.2 资料指纹与回查方法

用于识别这里读到的静态记录，不替代科学上的独立重复。笔记本哈希按原始文件字节计算，图数据哈希按公开页面所指的 JSON 文件计算，不是按截图或本篇文字计算。

| 记录 | SHA-256 |
|---|---|
| [首发主教程](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/circuit_tracing_tutorial.ipynb)，46 格，C3 与 C31 插图另见上文 | `8760441e361c7387b68ea91f9505a989b3ff21bd560ebc1d7b1bdeac553c8b30` |
| [首发 Gemma 分册](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/gemma_demo.ipynb) | `9f57d30c4731b0c4492353ebfac356f52ec3da5bd2aa85d7f293b71fd214c723` |
| [首发 Llama 分册](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/llama_demo.ipynb) | `003dca543270fd8ea800b64ad0b6d7778c898ceebad910be43bb15fd52721988` |
| [v0.5.5 主教程](https://github.com/decoderesearch/circuit-tracer/blob/61bb62fea3e1af47cb1a723a12057199ab1e7063/demos/circuit_tracing_tutorial.ipynb) | `0fea1433a5ae52a5fcac115d0a0180ab46fa3f1d4b36de45149d021597264f75` |
| [作者公开图](https://www.neuronpedia.org/gemma-2-2b/graph?slug=gemma-fact-dallas-austin)，`gemma-fact-dallas-austin`，2,750,651 字节 | `0a6ddc39ec89417144ee86250a799b1c7ea8885861a72efa28b67127c65de2b0` |

重查时先对[链接解码规则](https://github.com/decoderesearch/circuit-tracer/blob/8b6d10a01a76f08c2280a84ed25efb669854e914/demos/utils.py#L320-L389)和模型：图节点 ID 的次序是“层、特征编号、位置”，笔记本里构造对象时常按“层、位置、特征编号”传递。再核提示的大小写、空格、起始符、目标 token 和供体；最后才看组名、箭头和百分数。若页面渲染折叠输出，查看对应提交中 notebook 的原始 JSON 即可，主教程的表读自 `image/svg+xml`，两本分册的概率表读自 `text/html`。六份方法文图数据链接已放在各自复算表中。

**回到开头。** 达拉斯这道题最重要的收获不是确定模型“脑中先默念了 Texas”。现在我们能把三个问题分开问：当初那张图漏掉了哪些直接路径？改动地点信号后，答案类别是否还在？换入别处的信号，哪些首府能跟着变，哪些不行？这次开源的科学价值，就体现在别人可以逐项检查这三件事，而且不必照单全收画图者给出的故事。
