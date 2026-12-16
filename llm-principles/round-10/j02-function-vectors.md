# J02｜拿走十个例子，还能让模型做同一道题吗？ · Function Vectors in Large Language Models

[本轮导读](README.md) · [原理地图](../README.md)

Eric Todd、Millicent L. Li、Arnab Sen Sharma、Aaron Mueller、Byron C. Wallace、David Bau，[*Function Vectors in Large Language Models*](https://openreview.net/forum?id=AwyxtyMwaG)，ICLR 2024。以下页码、图表与公式按 [52 页会议稿](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf)。另核对[作者代码与任务数据](https://github.com/ericwtodd/function_vectors/tree/fb9eac7b6dc707ea1475a717379916007fe448d5)，独立复算分词、样本切分和表中统计，没有重跑模型。

给模型一行 `Q: fast`，下一行 `A:`。填 *slow*、*faster*、*rapide* 都说得通。缺的并不是关于 *fast* 的知识，而是**这一次要对它做什么**。通常我们会补上几对例子，比如 *hot → cold*、*open → closed*。Todd 等人反过来问：能不能把模型处理这些例子时形成的某个内部信号提取出来，拿走所有例子，只把信号交给下一次计算？

最值得连着读的是两处。[表 2](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=5)里，给 GPT-J 加一个向量，六项任务的零样例首 token 命中率从 **5.5% 升到 57.5%**，但只在十样例本来就能答对的题上算。[表 23](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=51)里，加的是同一个首都向量，模型对伦敦和马德里的相对偏好却随所问国家而变。第一处说明信号能搬走；第二处让我们追问，搬走的是一袋可能的答案，还是一种能让模型根据输入改变答案的操作？

## 1. 从一个冒号开始：任务、问题和答案分别在哪里？

下面是自拟的缩短版。正式实验通常有十对示例。三列末尾的查询完全相同，预测前都没有把 *slow* 喂进去。

```text
配对正确              只打乱标签             零样例
Q: hot                Q: hot
A: cold               A: closed

Q: open               Q: open
A: closed             A: cold

Q: fast               Q: fast               Q: fast
A:                    A:                    A:
```

考察最后一个冒号对应的位置。因果注意力允许这个位置读取前文；在最后一层之后，它将预测答案的第一个 token。它既有机会得到“这次求反义词”，也有机会得到“这次问的是 fast”。只在这一题上看到某段激活与 *slow* 关联，无法区分这两件事。

[图 2、§2.1](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=2)给出最简尝试：换很多组示例和查询，取同一层末位置的整个隐藏状态均值，再加到新问题的同层。GPT-J 在第 12 层这样做，反义词零样例准确率为 **24.3%**。直觉是许多不同查询的个性成分会相互抵消，而共享的任务成分留下。可提示标点、语言、答案词性和“现在该回答了”也都是共享成分。平均能保留共性，不能保证只剩任务。

作者于是把取样范围从整个残差流缩到单个注意力头，并把判断标准从“看起来像任务”改为“**换掉它，正确答案的概率能否回来？**”

## 2. 先替换一个头，再把一组头加到别处

### 2.1 注意力权重、头的输出、残差写入是三种不同的量

沿用[§2.2](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=3)及[附录 B，式 9–14](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=18)，以下采用行向量，省略批次和末位置下标。第 $\ell$ 层第 $j$ 个头在末位置对各位置 $s$ 分配权重 $\alpha_s$，先读取向量值，再写回残差流：

$$
z_{\ell j}=\sum_s\alpha_s V_s\in\mathbb R^{d_v},\qquad
a_{\ell j}=z_{\ell j}W^O_{\ell j}\in\mathbb R^d.
$$

$W^O_{\ell j}$ 是多头输出投影中对应这个头的一块。把各头拼接后一起投影，等于把各头分别投影再相加（公共偏置另计）。于是可以把一层在末位置的输出记为

$$
h_\ell=h_{\ell-1}+m_\ell+\sum_j a_{\ell j},
$$

其中 $m_\ell$ 是这一层的 MLP 写入。这个记账式不要求不同模型的注意力和 MLP 都并行，也不表示各项统计独立。**可以跨层相加的是写回同一残差坐标的 $a$**，不是长短随提示变动的注意力权重，也不是来自不同头的局部坐标 $z$。在 [GPT-J 对应实现](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/utils/extract_utils.py#L454-L478)里，作者把其他头的位置清零，只把某一头的均值放回对应槽位，送过该层的输出投影；线性投影与取均值在这里可交换。

### 2.2 单头筛选：修复受损提示，看概率差

对任务 $t$，先用 100 个配对正确的十样例提示求每个头的平均写入 $\bar a_{\ell j}^t$。然后在标签打乱的提示 $\tilde p$ 上只替换这个头，保持问题不变。设 $y$ 为正确答案的首 token，$f(p)[y]$ 是模型给它的概率。[式 3–4](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=3)用的是

$$
\mathrm{CIE}_{\ell j}(\tilde p,t)=
f(\tilde p\mid a_{\ell j}\leftarrow\bar a_{\ell j}^t)[y]
-f(\tilde p)[y].
$$

若正确答案由 0.08 升至 0.23，CIE 就是 0.15，即概率增加 15 个百分点。如果另一个候选仍有 0.31，**这个头的修复分为正，但这一题的 top-1 得分还是零**。选头时用的量不是准确率，也不是 logit 差。

[附录 C、图 6](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=19)中，每个任务用 25 个打乱提示，先在任务内平均，再对任务等权平均得 AIE。GPT-J 用的是十样例表现超过多数标签基线的 18 项非抽取式任务。按 AIE 对全模型的头排序，从 $28\times16=448$ 个里取前 10 个，约 2.23%。图 6 横轴是纳入的头数，纵轴是零样例准确率；不少任务到约十个头后收益变缓，英法翻译等仍有继续上升的区间。10 是经验折中，不能据此说恰好有 10 个“任务神经元”。[正文脚注 1](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=4)对 Llama 2 的 7B、13B、70B 分别取 20、50、100 个，对 GPT-NeoX 取 50 个。

打乱对照也不是信息归零。[公开构造函数](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/utils/prompt_utils.py#L289-L334)只重新排列输出，输入词、答案集合、标点与标签分布仍在。一串法语单词即使对应错位，依然暴露了目标语言。再假设十个标签互异且均匀随机排列，每个位置仍有 $1/10$ 的概率不变，平均保留一对原配；按错排数计算，至少一对留在原位的概率为 $1-1{,}334{,}961/10!\approx63.2\%$。这是排列模型的计算，非论文样本实测。真正被削弱的是原配对规律，而非所有任务线索。

### 2.3 搬运：把多个来源层压成一次加法

选定同一模型共享的头集合 $\mathcal A$ 后，对每种任务分别构造[式 5](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=4)的函数向量（function vector，FV）：

$$
v_t=\sum_{(\ell,j)\in\mathcal A}\bar a_{\ell j}^t,\qquad
h_r(x)\leftarrow h_r(x)+v_t .
$$

AIE **只排队，不加权**。没有减去打乱条件下的均值，也没有把所有头依次原位替换。比如[固定头表](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/utils/extract_utils.py#L365-L391)里有第 24 层第 6 头，但收集其写入后，可以把它和其余九个头的写入一并加到新查询的第 9 层。这是借另一批前向计算得到的干预，不是说新查询在第 9 层已经自然算出了第 24 层的结果。

用二维玩具算一次。假设两个头的平均写入分别是 $(2,0)$ 和 $(-1,1)$，某层原状态为 $(0,1)$，其中第一个头的原写入为 $(0.5,0)$。若在这个位置**替换第一个头**，保持其余项不动，得到 $(1.5,1)$；若**加上整个 FV**，得到 $(0,1)+(1,1)=(1,2)$。两种实验的起点、操作和解释都不同。可对照代码里的[替换头与加入向量](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/utils/intervention_utils.py#L16-L122)。

这一区分决定了因果措辞：一个头能在受损提示下救回部分概率，多个头的平均输出能在新提示下触发部分行为，均不足以证明干净提示下缺了它们就做不成。假设网络有两条冗余路径，任意一条都足够激活同一行为，同时破坏两条后修复第一条会很有效；只破坏第一条却可能毫无损失。**能救回来，不等于原来只能靠它。**

## 3. 57.5% 的分母：先让十样例答对，再问能否搬走

[表 2 与 §3.1](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=5)的六项是反义词、首字母大写后返回整词、国家到首都、英译法、现在时到过去时、单数到复数。对每个模型，先用配对正确的十样例筛选测试问题，保留正确答案首 token 排第一的题；再对这些题更换上下文。表中是跨任务概括的准确率，报告 5 个随机种子的均值与标准差。零样例指**新查询旁边没有示例**，构造向量的阶段仍用过该任务的大量示例。

| 模型与干预层 | 打乱标签，无干预 → 加 FV | 零样例，无干预 → 加 FV |
| --- | ---: | ---: |
| GPT-J，9 | 39.1±1.2% → 90.8±0.9% | 5.5±0.8% → 57.5±1.7% |
| GPT-NeoX，15 | 32.5±1.3% → 90.7±0.6% | 6.7±0.1% → 57.1±1.5% |
| Llama 2 70B，26 | 52.3±2.2% → 96.5±0.5% | 8.2±0.7% → 83.8±0.7% |

**第一道复算：打乱标签是否特别适合 FV？** GPT-J 干预后的两列相差 33.3 个百分点，很容易以为 FV 对保留示例的场景强得多。但无干预时已差 33.6 点。减去各自基线，增益是 **51.7 和 52.0 点**，只差 0.3 点。不能据此证明两种效果相等，更不能用两列标准差直接算配对显著性；它说明用最终高度替代增益会讲出不同故事。

真正明显的分叉在另一组对照。GPT-J 加**整层均值**时两列为 79.5±3.1%、9.5±1.8%；FV 在其上分别再高 11.3 和 48.0 点。保留格式、词群和部分配对时，整层均值还能起很大作用；拿走示例后，挑头、投影和汇总这一整套办法的优势才特别明显。这里改变了方向、来源层和向量尺度，不能把 48 点全归给“挑对了头”。前面的 24.3% 也是单任务第 12 层，不是这张表的六任务第 9 层。

若记十样例答对事件为 $C$、加向量后答对事件为 $F$，主表比较的是类似 $P(F\mid C)$ 的量，而总体还需要

$$
P(F)=P(F\mid C)P(C)+P(F\mid\neg C)P(\neg C).
$$

模型不同，$C$ 对应的题也可能不同。因此不能将 83.8 减 57.5 视为在同一份试卷上扩模的纯收益。[图 7](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=21)确实做了重要的反检查：GPT-J 取消测试题筛选后，不少任务的紫线仍紧跟筛选后的蓝线，但英法翻译等出现差距。这减弱了“整个现象都是筛题造成”的解释，并没有补齐所有模型、所有任务的共同分母。

### 首 token 正确，离答完整有多远？

[附录 C，p.20](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=20)写明多 token 目标只看第一个；[取答案 ID](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/utils/eval_utils.py#L79-L93)和[取目标排名](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/utils/eval_utils.py#L27-L41)也能对上。比如作者公开数据里的贝宁与毛里求斯分别对应 *Porto-Novo*、*Port Louis*。按 GPT-J 分词，带前导空格的两个答案分别为 `[4347, 78, 12, 45, 18768]` 和 `[4347, 5593]`。模型即使把两座首都答反，两个首 token 也都得分。

**独立复核，非模型结果。** 读取[固定版本六项原始 JSON](https://github.com/ericwtodd/function_vectors/tree/fb9eac7b6dc707ea1475a717379916007fe448d5/dataset_files/abstractive)，按 [GPT-J 分词器](https://huggingface.co/EleutherAI/gpt-j-6b/blob/47e169305d2e8376be1d31e765533382721b2cc1/tokenizer.json)的字节级 BPE 词表及合并次序重建分词。按[默认模板](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/utils/prompt_utils.py#L289-L334)拼出 `Q: {问题}\nA:`，再接一个空格和原始答案；逐行核对前缀 ID 未变，截下新增 ID，并交叉检查带空格答案能否在词表中作为单项找到。最后按首 ID 对同一任务的**不同完整答案字符串**分组，数哪些数据行所属的组至少有两种答案。以下在划分与正确性筛选之前计算，按行计，不是不同词数；后两列可重叠。

| 公开任务 | 行数 | 答案需多个 token 的行 | 与另一种答案共享首 token 的行 |
| --- | ---: | ---: | ---: |
| 反义词 | 2,398 | 246 | 201 |
| 首字母大写，返回整词 | 813 | 376 | 203 |
| 国家到首都 | 197 | 147 | 49 |
| 英译法 | 4,698 | 4,355 | 3,864 |
| 现在时到过去时 | 293 | 5 | 0 |
| 单数到复数 | 205 | 96 | 26 |

英译法的两项比例是 **92.70% 和 82.25%**；过去时任务中，公开答案之间没有首 token 冲突。两项都叫 top-1，辨认完整答案的难度却不同。82.25% 绝不是误判率：表中不知道模型实际续写了什么，而且完整答案即使在词表内首 token 唯一，后续也仍可出错。要测差距，必须在同一组题上同时记首 token、完整生成及可接受同义译法。

还有两处版本边界。[附录 E，p.22](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=22)报去掉同源词后英法有 4,705 对，接着又描述了消歧，不能直接把这个阶段的数当作当前文件行数。反义词的[初筛脚本](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/dataset_files/generate/create_antonym_synonym_datasets.py#L39-L70)检查两边都能单 token 表示；当前 2,398 行输入确实全是单 token，输出却有 246 行例外，如第 20 行 *fertile → infertile* 的目标分成 `[1167, 861, 576]`。论文另提及多答案再处理；没有逐行改写记录，不能断定差异出在哪一步，也不能拿今天的 JSON 倒推当年的五个种子。

## 4. “泛化”需要先说清楚什么被留在门外

**换查询。** 作者的[评估入口](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/evaluate_function_vector.py#L24-L80)将默认种子 42 和比例 0.3 传入[两次切分](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/utils/prompt_utils.py#L371-L404)。第一次留出约 30%，第二次把这部分再留出约 30% 做验证，其余才是测试。用 NumPy 2.3.5 按两次独立初始化的 `RandomState(42).permutation`、留出数向上取整重建索引，公开反义词表得到训练 1,678、验证 216、测试 504。测试输入与训练输入交集为空，但 **134/504（26.6%）** 的测试词对能在训练池找到反向配对。例：按 JSON 原文件从 1 起计，测试第 927 行 *sunset → sunrise*，训练第 1,127 行正好相反。这只是“有机会抽到”，并非某个提示真的见过反向例，更不是预训练泄漏率。若问题是能否迁移到全新关系，应按无向词对或词族成组切分。

**换任务。** 对照[图 6](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=19)、[图 12](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=29)、[图 13](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=30)，GPT-J 的主表六项本就在 18 项选头任务中。表 2 另列 34 项，GPT-J 加 FV 后打乱标签 80.4±0.6%、零样例 46.1±3.7%；按图中名单，其中还有 12 项与选头任务重合，另 22 项主要是从列表或语句中抽取答案等。后者能检验**同一批头的位置**能否跨任务沿用，但仍需为目标任务收集自己的平均写入。不是把反义词向量直接拿去做命名实体识别。也不是给模型一种从未在预训练中出现的规则，看它能否发明算法。

**换模板。** [§3.1、表 3](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=6)和[表 8](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=20)把在默认格式上取出的 FV 用在另外 20 种格式上。GPT-J 六任务打乱标签从 32.3±12.8% 到 76.2±13.8%，零样例从 6.2±4.3% 到 40.0±16.7%。换格式后仍可触发，但零样例均值不及原模板的 57.5%，而且波动很大。跨格式可用不等于格式无关。

**换成自然句子，连读数也换了。** 反义词实验每一步预测都继续加向量，然后在新生成的 5 个 token 里找目标词。最有辨别力的一行偏偏要求给出**同义词**：反义词命中从 2.4±1.7% 到 52.7±11.0%。对“能否把生成带向反义词”是正证据，对“是否遵照句意”则完全可能是反证。[正文](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=6)称用简单正则匹配；[公开评分脚本](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/natural_text_eval.py#L49-L74)在解码片段的 `repr` 中查子串。若目标是 `old`，`gold` 也可能命中，这是计分规则的构造反例，不是已观测频率。切勿与一次注入、一次首 token 排名的主表拼成一条准确率曲线。

### 想复现论文，两个默认选项要先辨明

1. **共享的头表还是按题材重选？** [示例脚本](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/eval_scripts/eval_fv.sh#L2-L9)未传 `--universal_set`。在[评估分支](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/evaluate_function_vector.py#L133-L151)里，不传该开关且无缓存时会在当前任务上估计间接效应并选头；传入才用[预存的跨任务排名](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/utils/extract_utils.py#L365-L391)。两种做法回答的泛化问题不同。当前示例命令不是会议稿每个表格的运行记录。
2. **成功的整条提示还是成功过的查询？** §2.2 按成功提示定义集合；[无缓存的验证分支](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/evaluate_function_vector.py#L106-L112)先保存一次十样例答对的查询索引，[取均值函数](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/utils/extract_utils.py#L75-L105)再从这些索引抽查询、另从训练池抽十个示例。筛中该查询不保证新配的十个例子下仍答对。要严格复现定义，应连示例 ID、顺序、验证结果和缓存来源一起保存。

## 5. 哪个头在搬信息，哪一层在使用信息？

[图 3a](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=4)横轴是来源层，纵轴是头编号，色深表示打乱提示上单头修复的平均概率差。高分头多在前中段。[图 3b](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=4)改画这些头从末位置向提示中各 token 分配的注意力权重，示例答案位置较突出。这合乎“读取示例标签”的解释，却没有显示读出的值具体是什么。两张图既不是同一单位，也不代表已追到从输入到输出的整条通路。

一个诱人的猜测是这些头全是**归纳头**：看见重复前缀时，转去找前一次出现的前缀后面接了什么。[附录 H、图 25](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=44)把真实任务上的修复效果与重复随机序列上的前缀匹配分开测试。在 GPT-J 的十个高 AIE 头中，作者点出三个也有较高前缀匹配分数：层–头 8–1、12–10、24–6，分别 0.49、0.56、0.31。其余有高修复、低匹配的头，反向也有。这里的“三个”不是两份前十排行榜精确求交，更不能说归纳头解释了 30% 的 ICL。

再看[图 4](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=6)。横轴已换成**把整支 FV 加回去的目标层**，纵轴为准确率；每个面板的虚线是不加 FV 的零样例基线。GPT-J 的首都任务在前中段持续较高、后面陡降，过去时只在局部抬头；[图 12](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=29)中同义词、情感、人物到运动项目、首字母改小写等从一开始就改善有限。[图 13](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=30)有些抽取任务的层间变化更平缓。因此“第几层最能接收这个信号”和“信号取自哪一层”不必一致。

[附录 M、图 30](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=50)甚至把各组平均写入分散加回各自的来源层。零样例下不少任务接近集中加法的峰值，英译法更差、过去时更好。这削弱了“必须在唯一一层一次写完”的解释。注意红线代表一套固定的多层加法，不是逐层替换后的独立观测。

作者在[附录 A，p.17](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=17)用后段失效支持下游非线性计算。这个推测合理，但单看层扫描还缺一步。**线性反例**：设下游有一个纯线性变换 $M=\mathrm{diag}(3,1)$，读第一坐标，注入 $v=(1,0)$。放在 $M$ 前，读数增加 3；放在 $M$ 后，只增加 1。若原来还差 2 才能让目标超过竞争者，准确率就能从对变错。层间变化本身不能排除线性增益不同。要往前再走一步，应该固定干预层，只改变查询，问同一向量的作用是否也改变。

## 6. 比“它解码出哪些词”更锋利的检验

### 6.1 用表 23 把“固定抬高几个答案”写成可被推翻的假设

[表 5](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=7)把 $v_t$ 脱离具体提示，直接交给末端解码器 $D$。首都向量的高分词包括莫斯科、曼谷、巴黎、伦敦、马德里，过去时向量能读出过去式，英法向量却不容易直接读懂。这只说明 $D(v_t)$ 长什么样。真实干预是在 $h_r(x)$ 上加向量，再经过剩余层和解码器。两者的输入不同。

不妨让一个很强的替代解释上场：对每个词 $w$，加 FV 只相当于在最终 logit 上加一个与查询 $x$ 无关的常数 $b_w$。即使这个解释为真，单个词的 $\Delta\log p$ 也能随查询变化，因为 softmax 的归一化项变了。不能只挑一个词看升了多少。取同一查询中的两个词 $u,w$ 相减，归一化项才会消失：

$$
\Delta_x(w)=\log p_{\rm FV}(w\mid x)-\log p_0(w\mid x),\qquad
\Delta_x(u)-\Delta_x(w)=b_u-b_w.
$$

等号右端必须对所有查询相同。[附录 N，式 17、表 23](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=51)红色行恰好列出了相同一批词。用带前导空格的伦敦、马德里两个 token 复算：

| 所问国家 | 伦敦的 $\Delta\log p$ | 马德里的 $\Delta\log p$ | 两者之差 |
| --- | ---: | ---: | ---: |
| 南非 | +1.3 | +0.2 | **1.1** |
| 叙利亚 | +2.2 | +2.1 | **0.1** |

两项相对对数优势的改变量差了 **1.0**。即便四个数各有 0.05 的舍入误差，合计也只容许 0.2。在表中同一个首都 FV、同一干预设置的前提下，这两个样例已经反驳了“末端给词表加同一组固定偏置”这个精确模型。它们不估计这种差异在大样本中有多常见，也不告诉我们究竟是注意力、MLP 还是归一化造成的输入依赖。

这比把最大涨幅直接当答案更有用。表 23 另一例里，英译法目标 *loup* 的开头在问 *wolf* 时 $\Delta\log p$ 达 +6.3，模型仍没有答对。原始概率很低的候选即使涨幅大，也可能排不到第一。

### 6.2 只给“读得出的词”，能不能造回有用的向量？

[式 6、表 6](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=7)做了反向实验。先解码得到 $Q=D(v_t)$，再从随机向量出发，最小化目标分布与 $D(\hat v)$ 的交叉熵，最后把 $\hat v$ 真正插回 GPT-J 第 9 层评测。一次只保留原分布前 100 项，一次用全输出空间。[作者实现](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/vocab_reconstruction.py#L57-L110)用末层归一化和输出头做解码，Adam 更新的是待求向量，评测前把它调回原 FV 的范数。下面是同一表内的零样例准确率与解码分布差异。

| 任务 | 原 FV | 前 100 项重建 | 全部重建 | KL₁₀₀ / KL全 |
| --- | ---: | ---: | ---: | ---: |
| 反义词 | 48.2±2.0% | 4.8±2.0% | 39.6±2.6% | 0.0033 / 0.0137 |
| 国家到首都 | 83.2±2.7% | 58.1±18.5% | 29.0±15.1% | 0.0002 / 0.0019 |
| 英译法 | 44.7±1.2% | 4.8±1.7% | 42.0±5.6% | 0.0 / 0.0056 |
| 现在时到过去时 | 19.7±5.9% | 4.4±1.4% | 6.8±2.6% | 0.0052 / 0.0139 |

英译法的前 100 项 KL 打印为 0，任务表现却只剩 4.8%。这个“0”究竟约束了什么？[优化阶段](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/vocab_reconstruction.py#L11-L26)把其余目标项清零，但仍对全词表 logits 计算交叉熵；[报告 KL 时](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/vocab_reconstruction.py#L115-L127)则取原向量的前 100 个索引，将原分布与重建分布**各自在这些索引内重新归一化**。两者在这 100 个词内的相对分配相近，不代表分给这批词的总质量相同，也不表示重建向量自己的前 100 名单相同。

把 100 缩成 2，就能看清。设原分布 $(0.6,0.3,0.1)$，重建分布 $(0.2,0.1,0.7)$，取原来的前两项，重归一化后都是 $(2/3,1/3)$，限制域 KL 精确为零；但总质量从 0.9 变 0.3，第一名还换成了第三个词。这是对**报告指标**的反例，不是声称那个分布也是训练损失的最优解。

全量重建有时几乎恢复，有时反而更差，首都任务的不确定性也很大。因此可说“靠这些解码词重建，通常不能恢复全部行为”，不能推出“任何知道完整解码分布的方法都不可能恢复”。全量 KL 仍非零，近似拟合和干预后的误差放大尚未分开。另一个读表陷阱是表 6 原 FV 六行的等权平均为 $(48.2+70.5+83.2+44.7+19.7+47.0)/6=52.22\%$，不是表 2 的 57.5%。[重建脚本](https://github.com/ericwtodd/function_vectors/blob/fb9eac7b6dc707ea1475a717379916007fe448d5/src/vocab_reconstruction.py#L57-L110)另抽种子、另筛题；没有两表逐题配对记录，不能把差值简单解释成同一批题上的方法损失。

### 6.3 为什么“加一个向量”竟能做循环映射？

[附录 A](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=16)和[附录 L、图 29](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=49)讨论相反概念以及星期、月份的前后关系。假设两个不同的词向量 $a,b$ 恰好互为反义，且同一个平移 $v$ 要精确实现 $a+v=b$ 和 $b+v=a$，两式相加得到 $2v=0$，矛盾。一般的有限闭环同理。

但 FV 实验只要求模型最后**选出**对应答案，并不要求内部向量平移后精确等于另一个词的词嵌入。固定的是“切到求下一个”的提示信号，变化的是星期天或星期二已经带入的状态。闭环反例排除了严格的词向量平移解释，不排斥用一个固定信号触发依赖输入的计算；也不能从少数跨边界样例推出模型学会了对任意集合做模运算。

## 7. 两种操作能拼起来吗？要选对比较对象

[图 5、式 7–8](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=8)设想把一项任务拆成“选哪个位置”和“对选中的词做什么”。给一串国家，比如“意大利、德国、法国”，已有三项任务：复制首项得意大利，取首项首都得罗马，复制末项得法国。没有直接从“取末项首都”的示例提向量，能否也得到巴黎？

$$
v^*_{\text{末项首都}}=
v_{\text{末项复制}}+
v_{\text{首项首都}}-
v_{\text{首项复制}}.
$$

减法在这里有具体含义。若 $v_{i,g}=s_i+t_g$，其中 $s$ 是位置、$t$ 是变换，那么后两项相减恰好抽出把“复制”改成“求首都”的差，把它移到末项就行。若还存在交互项 $e_{i,g}$，误差会是

$$
v^*_{L,g}-v_{L,g}
=e_{L,c}+e_{F,g}-e_{F,c}-e_{L,g},
$$

$F,L$ 表示首、末，$c$ 表示复制。只有这个交叉差小，或下游对差值不敏感，拼法才容易成功。任务成功也不要求两个向量完全相同。这是解释该设计的简化假设，不是作者已拟合出的表示分解。

[表 7](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=8)与[表 20–21](https://proceedings.iclr.cc/paper_files/paper/2024/file/4ae163cb8788970e53b4fd9578141139-Paper-Conference.pdf#page=47)有意不用前面“十样例答对”的筛选。三列依次是看十个复合任务示例、从复合任务直接提向量再零样例使用、由三个相关任务拼向量再零样例使用。GPT-J 上取末项首都的三项是 32±2%、15±3%、**60±2%**；同一模型取末项再译法语，却是 45±4%、16±2%、**6±2%**。换到 Llama 2 13B，末项首都也反过来成了 86±2%、73±2%、**37±4%**。

为避免只记住巴黎的成功，按三张表各八行已印均值等权重算，四舍五入至 0.1 个百分点。胜、平、负按表面数值，不是统计检验，平局也可能来自印刷精度。

| 模型 | 十样例 | 直接 FV | 组合 FV | 组合对直接：胜/平/负 | 组合对十样例：胜/平/负 |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT-J | 60.3% | 31.1% | 42.9% | 7/0/1 | 3/0/5 |
| Llama 2 13B | 78.1% | 49.0% | 45.3% | 4/1/3 | 2/0/6 |
| Llama 2 70B | 80.4% | 62.0% | 64.8% | 6/2/0 | 2/0/6 |

所以“GPT-J 八项里七项胜出”与“平均仍落后十样例约 17.4 点”同时成立。前一句的对手是直接提取的向量。还有一个容易漏掉的条件：这里用了三个来源任务的监督信息，向量范数和估计噪声也会变。组合能胜过一次直接提取，未必是因为网络严格把“选位置”和“做变换”分存在两条正交方向上。

## 8. 回到一张价目表：怎样让解释经得住下一次实验？

把这篇论文接回 LoogSeek 的价目表例子。假设每行有两列价格，甲行是 17、23，乙行是 23、17。让模型对某行读左列或右列。两种任务的答案集合相同，若两行等频，连答案频率也一样。把“输出数字”的倾向调高不能保证答对；要从甲行的 17 切到 23，同时从乙行的 23 切到 17，必须让干预效果依赖当前行。

下面是读者建议的验证，**不是原文实验**。先固定同一张表作为输入，抽取阶段和最终测试用不同表格、行名和数字，测试时保留表格但拿掉示范。这样 FV 不必凭空记住一份没给它的价目表。

1. **测方向是否特异。** 左列、右列、错误任务、同范数随机向量在同层互换，固定表和问题，对比 17 相对 23 的对数优势变化。交换两行数字后，优势方向应跟着新单元格变；若总是偏向 17，更像答案偏置。
2. **测头是否可迁移。** 选头、选层、定头数时把整个查表任务族排除。目标任务只许用独立示例估计均值。比较冻结共享头、目标任务重选头、保持层分布的随机头，并匹配最终范数。若只有重选才行，迁移的是提取方法，不是固定那批头。
3. **测自然计算是否依赖它。** 在干净、正常答题时把候选头写入换成配对的另一列条件，逐头和成组都做，比较等量非候选头；再加回原方向尝试救援。若换了头只让格式崩坏而没有左右翻转，不能把损失归给“读哪列”的信息。若救援有效而正常时成组替换仍无明显影响，要保留平行路径解释。
4. **让读数跟任务对齐。** 同时要价格和证据行，分开记首 token、整价、整行和二者联合准确率；在全题与十样例原本答对的子集分别报数。只有这样才能区分“开始像个金额”和“读对了指定单元格”。

这也是它与[稀疏特征回路](../round-08/h03-sparse-feature-circuits.md)互补的地方：找到一个能搬动行为的方向，提供了因果实验的入口；追踪原本是谁写、谁读、删掉哪些连接后还剩多少行为，才接近解释日常计算。**这篇文章最扎实的贡献是把“模型知道现在该做什么”变成了一个可以取出、改放、对照和反驳的实验对象。** 它还没有把完成任务所需的知识和算法，都装进那一个向量。
