# BABILong｜在长文里找到了关键句，为什么还会答错？

**Yuri Kuratov、Aydar Bulatov 等，BABILong: Testing the Limits of LLMs with Long Context Reasoning-in-a-Haystack** · [NeurIPS 2024，Datasets and Benchmarks Track](https://proceedings.neurips.cc/paper_files/paper/2024/hash/c0d62e70dbc659cc9bd44cbcf1cb652f-Abstract.html) · [正式版全文](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf) · [arXiv v2，2024-11-06](https://arxiv.org/abs/2406.10149v2)

一只足球先后经过哪些地方？[附录 L 的原题](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=30)里，Sandra 到办公室，拿起足球，去花园，最后进浴室。问题问的是**足球进浴室之前在哪里**。答案是花园。最直接说到足球的那句只告诉你谁拿了它。真正给出答案的移动句，连“足球”这个词都没有。

再把问题换成“足球现在在哪里”，答案变成浴室。前一题要求保留的恰恰是后一题可以覆盖掉的旧状态。两个问题读同一篇文章，合理的遗忘策略却不同。

这就是 BABILong 比查找一串独特数字多测的一层：模型能不能在不相关的文字之间，持续更新与任务有关的状态？论文给出了几个很好的诊断工具，同时也留下了一个容易误读的纪录：**五千万 token 上的约 80% 是单支撑题的最佳模型成绩，原方法论文同格的三次平均约为 50%。**

## 1 · 这本“书”里有两种干扰

假设只看人物和物品。可以用两张很小的表解上面的题：一张记“谁拿着什么”，一张记“物品经历过哪些位置”。Sandra 拿起球时，给球绑定持有人；人移动时，只有仍被她携带的物品才同步更新。若她在花园放下球后独自去浴室，球就留在花园。这是读者构造的解题算法，不是对模型内部表示的断言。

[图 1a 与 §2](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=2)做了一件颇克制的事：保持这个小世界的演变规则不变，只把记载事件的句子隔得很远。

1. **保留原始 bAbI 故事。** 模拟器产生人物、物件、地点、动作、问题与答案。输入不仅有最终推断需要的支撑句，还有同一小世界中无关人物的动作、已经过期的地点等。它们和正确线索共享词汇与语法。去掉书页，仍得在这些“很像答案”的句子中作选择。
2. **再插入外部干扰。** 从 PG19 中取出版于 1919 年前的图书文字，留出事实句占用的长度，按原有顺序保留背景片段。作者的[生成器](https://github.com/booydar/babilong/blob/7a6efee29f5cac03c3c410e6799c80fd2ffe3610/babilong/babilong_utils.py#L180-L229)在默认模式下对背景句之间的位置抽样，把抽到的位置排序，再依次放入原故事的所有事实句。可能有多句落在同一空隙；等概率抽句间位置不等于等概率抽 token 坐标。
3. **让模型交答案。** [内部样本](https://github.com/booydar/babilong/blob/7a6efee29f5cac03c3c410e6799c80fd2ffe3610/babilong/babilong_utils.py#L73-L83)保有支撑引用，生成时还有插入位置；[导出脚本](https://github.com/booydar/babilong/blob/7a6efee29f5cac03c3c410e6799c80fd2ffe3610/data/create_tasks.py#L63-L84)只把正文、问题、目标答案写成 input、question、target。答对一个地点不证明找齐了证据，更不证明按某个指定顺序完成推导。

所以，**0K 不表示空输入**，而是没有 PG19 的原故事。拉长到 128K，首先增加的是无关书页，不是把人物、有效事件或推理步数增加同样倍数。文风差异甚至可能给模型一条捷径：识别模板短句，忽略文学段落。作者在[第 4 页](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=4)也承认这种分布差异有助于用少量示例筛出任务句。读完整本小说再理解人物动机，要解决的不是同一个问题。

## 2 · 二十类任务、五项均分、一条纪录

[表 1](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=3)把“故事里出现多少事实”和“解这一问需要几条事实”分成两列。这两列决定了不同类型的难度。最后一列是表中所选模型在无图书干扰时的准确率中位数，不能当成某个模型的成绩。

| 题型 | 原故事事实数 | 支撑数 | 实际要分辨什么 | 0K 中位数 |
|---|---:|---:|---|---:|
| QA1 单支撑 | 2–10 | 1 | 同一个人的几次移动，哪次仍有效？ | 99% |
| QA2 双支撑 | 2–68 | 2 | 先找到物品的持有人，再把人的位置转给物品 | 64% |
| QA3 三支撑 | 4–320 | 3 | 重建携带关系与历史位置，回答指定事件之前的状态 | 38% |
| QA4 二元关系 | 2 | 1 | 两地的方向关系，从哪一端提问？ | 55% |
| QA5 三元关系 | 2–126 | 1 | 给出者、接收者、物品，问题缺哪一个角色？ | 80% |

“三元”不等于“三跳”。一句赠与事件就能填出三个角色。反过来，QA3 比 QA1 更难，也不能全算到多出来两条支撑句上：候选事件更多、问题改问历史、对象还会换手。就算完全没有外部背景，三者也不等难。

**一个可核对的版本分歧。** [项目 README](https://github.com/booydar/babilong/blob/7a6efee29f5cac03c3c410e6799c80fd2ffe3610/README.md)把 QA3 写成 4–32 条，正式表 1 写 4–320。我逐条统计了[公开 0K 的 100 道 QA3](https://huggingface.co/datasets/RMT-team/babilong/blob/ee0d588794c7ac098062ee0d247c733d62e94fe2/data/qa3/0k.json)中 input 字段的英文句点，问题单列不计。这批模板句最少 4 条，最多 148 条，平均 54.1 条，**67 道超过 32 条**。这足以排除“最多 32 条”适用于该样本，却不能用 148 替代全量上限 320。

翻页时要重新看分母：

- **20 类**是 bAbI 提供的任务空间，还包括计数、集合、共指、归纳、演绎、空间和时间推理等。[图 7](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=22)覆盖二十类，但测的是 **0K**，每个模型每题型 1,000 题；没有二十条从 0K 一直测到 50M 的曲线。
- [表 2](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=4)只对 **QA1–5** 等权平均；[图 2](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=5)聚焦 **QA1–3**；[图 1b](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=2)画的是 **QA1 的最佳结果**。把右端最长的点放进二十类任务的介绍里，会让读者误以为已经验证了远更多的能力。
- [附录 A](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=17)描述的标准预生成集每格 100 题，最长 10M；扩展集每格 1,000 题，最长 128K。核对作者的[标准集目录](https://huggingface.co/datasets/RMT-team/babilong/tree/ee0d588794c7ac098062ee0d247c733d62e94fe2/data)和[扩展集目录](https://huggingface.co/datasets/RMT-team/babilong-1k-samples/tree/fc4d1a584dfc498c37578753bee4cdd91b987ae2)：标准集 QA11–20 只有 0K，扩展集的非零长度仅有 QA1–5。目录、论文当时的数据说明、实际某张表使用的题数要分别查，不能把三个数字相乘推算评测量。

## 3 · 把一列热图还原成 1,200 条模型输出

论文里的 GPT-4 是 **gpt-4-0125-preview**。这里先不加检索、不做 BABILong 专项微调。模型会收到任务说明、少量示例、夹有噪声的故事、重申的问题和输出格式要求，因而这也不是零样本裸测。[附录 J](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=23)

**评分不是整句逐字相同。** 按[作者实现](https://github.com/booydar/babilong/blob/7a6efee29f5cac03c3c410e6799c80fd2ffe3610/babilong/metrics.py#L24-L59)，前五类题先对输出做小写化，截取首个英文句点之前的内容并处理示例等标记，按子串搜候选标签，去掉问题里已经出现的标签。剩下的标签集合必须恰好只有标准答案。足球题中答“进浴室前，球在花园”，浴室在问题里，去掉后只剩花园；若又在同一句里补一句“不是办公室”，办公室也会被匹配，反而丢分。这里用中文解释，程序实际匹配英文。

[表 6](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=22)中 QA1–4 各有六个标签，均匀瞎猜是 16.7%，但 QA3 最高频标签占 21.5%。QA5 有七个标签，均匀猜是 14.3%，最高频占 18.9%。二者都不是利用问题类型、候选角色或事件顺序的强基线。不能仅凭高于均匀猜测，就宣布模型学会了推理。

### 复算 A：长文失掉多少，短文原本就不会多少？

我读取了作者[公开预测快照](https://huggingface.co/datasets/RMT-team/babilong_evals/tree/0121bf563ee62de9e75ecb4eb0fe4eaebab2b357/openai/gpt-4-0125-preview)里同一配置（instruction、examples、post_prompt 均为 yes）的 12 个 CSV，按上述规则独立重算，未重新调用模型。十个文件对应下表两端，各 100 行；另两个是 QA1 的 8K 和 16K。各格与[正式表 4](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=20)显示的整数一致。

| 公开输出 | QA1 | QA2 | QA3 | QA4 | QA5 | 五任务均分 |
|---|---:|---:|---:|---:|---:|---:|
| 0K，答对数 / 100 | 99 | 88 | 56 | 98 | 96 | 87.4% |
| 128K，答对数 / 100 | 39 | 25 | 32 | 32 | 51 | 35.8% |
| 下滑，百分点 | 60 | 63 | 24 | 66 | 45 | 51.6 |

复算时先看一行：128K 的五项合计 179，除以 500 即 35.8%，对应表 2 中的 36%。再看一列：QA3 只下滑 24 个百分点，看似比 QA1 更抗噪，其实它在短篇时就错了 44 题。**短文基线低的任务，留给长文继续下跌的空间也小。** 这些是组间差，文件里的行号不是稳定的配对题号，不能说有 24 道特定题从对变错。

### 复算 B：“有效窗口”是一把会随合格线移动的尺子

[QA1 的 8K 输出](https://huggingface.co/datasets/RMT-team/babilong_evals/blob/0121bf563ee62de9e75ecb4eb0fe4eaebab2b357/openai/gpt-4-0125-preview/qa1_8k_instruction_yes_examples_yes_post_prompt_yes.csv)是 93/100，[16K 输出](https://huggingface.co/datasets/RMT-team/babilong_evals/blob/0121bf563ee62de9e75ecb4eb0fe4eaebab2b357/openai/gpt-4-0125-preview/qa1_16k_instruction_yes_examples_yes_post_prompt_yes.csv)是 **84/100**。这份 16K 文件的 16 个错误里，15 个给出另一个合法地点，1 个给出标签集外的街名。多数丢分并非单纯没有按格式交答案，但单看输出也分不出误检、遗忘和时间判断错误。

[§3.1](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=5)先用超过 85% 定义满意，随后概括 GPT-4 在 QA1 上到 16K 仍表现良好。若严格按 85% 切，84% 无论取大于还是大于等于都未过线；通过的最长实测档是 8K，即 8/128 = **6.25%**。若接受 80%，16K 也过线，得到 **12.5%**。仅凭两个离散档位和百题抽样，不能定位一个精确的失效点。论文概括的“10%–20%”更不表示模型只看开头的那一段。

还有三处会改变解释：

- **样本量。** 表 4 总注写到 32K 每格 1,000 题，更长则 100；但公开的 GPT-4 短档 CSV 也只有 100 行。作者在[项目更新记录](https://github.com/booydar/babilong/blob/7a6efee29f5cac03c3c410e6799c80fd2ffe3610/README.md)里把预测文件的发布列在 2025 年 4 月。分数相符不证明后来公开了原实验的所有样本，不能把这里的 84/100 擅自扩成 840/1,000。
- **提示版本。** [附录 J 第 25 页](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=25)的第二道 QA3 示范问进卧室前，答句却写成进厨房前。[公开 128K 配置](https://huggingface.co/datasets/RMT-team/babilong_evals/blob/0121bf563ee62de9e75ecb4eb0fe4eaebab2b357/openai/gpt-4-0125-preview/qa3_128k_instruction_yes_examples_yes_post_prompt_yes.json)和[项目提示词](https://github.com/booydar/babilong/blob/7a6efee29f5cac03c3c410e6799c80fd2ffe3610/babilong/prompts.py)均为卧室。它说明重做时应保存实际提示，不足以把 QA3 低分归咎于论文排版。
- **长度与位置。** [表 5](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=22)中同一 128K 档样本按 GPT-2 计为 127,695 个 token，GPT-4 为 123,367，Llama 2 为 137,222。后两者相差 13,855。[图 10](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=27)还把 QA1 的全部故事事实放到同一个四分之一区间，发现中间位置更难。这不是只移动唯一正确句、其余句保持原位的干预。

## 4 · 句子找到了，事件的先后还在吗？

看[图 3a](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=6)时，先遮住右边三列。左边两列问的是：前五个检索结果中，有没有 QA1 的支撑事实？再看右边，问题换成了：GPT-4 Turbo 读完检索结果，最终答对没有？[附录 G](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=22)给出的组合是 text-embedding-ada-002、FAISS、两种切分方式；该组实验说明为每任务每长度 50 题。

| QA1 长度 | 512-token 块命中，前 5 | 单句命中，前 5 | 块检索后答对，前 5 | 句检索后答对，前 5 | 句检索后答对，前 20 |
|---|---:|---:|---:|---:|---:|
| 4K | 96% | 98% | 70% | 62% | 58% |
| 128K | 14% | 98% | 16% | 56% | 51% |
| 10M | 8% | 28% | 4% | 20% | 30% |

128K 时，句级检索比整块切分多命中 84 个百分点，答案多对 40 个百分点。短句直接表述一次行动，埋进 512 个 token 的散文，向量可能主要反映背景主题。这是解释，不是对嵌入内部的直接测量。句级方案也有损失：若“Mary 在办公室”和“Mary 在走廊”都被取回，只保留相似度排序而丢掉原位置，光靠这两句无法判定谁更新。

**怎样读 98% 与 56%？** 若命中事件 H 与答对事件 C 来自同一批逐题配对的结果，那么命中却错答的比例至少是 P(H) − P(C)，若代入图中两个边际比例，下界约为 42 个百分点。因为所有答对的题最多只能覆盖同样多的命中题，没命中也可能碰巧猜对。图没有给出交叉表；而且 50 题的单次比例应以 2 个百分点递增，图中另有 55%、51% 等值，不能仅凭总注确认每格的配对分母。因此这只是**条件下界**，不把它报成实际错了 21 题，也不把 56/98 当作条件准确率。

多取句子也不一定有用：128K 时取 20 句比 5 句低 5 个百分点，10M 却高 10 个百分点。论文开头约 60% 的概括描述不了整条曲线。到了 QA2，连检索的目标都变了：问牛奶，必须同时找到某人拿牛奶、这个人去走廊；第二句对问题的字面相似度很低。[图 3b](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=6)中 128K 的 Llama 3 + RAG-S 在 QA1 得 64%，在 QA2 仅 6%。这条流水线换成了 ChatQA-1.5-8B 和 Dragon 编码器，不是只把 GPT-4 换了一个生成头。上述结果限制的是这些具体检索流程，不能外推到保留时间戳、分步检索或显式跟踪实体的方案。

## 5 · 五千万 token 的纪录，追到原方法论文才看得全

### 为什么一个小模型有机会赢？

如果把 QA1 写成程序，每看到一次“某人去了某地”就覆盖那个人的当前地点；只要识别准确，中间多读一万页无关文字也不必增加地点表的容量。难点是**该改的时候改，不该改的时候不让状态漂移**。QA3 需要查历史，单纯保留最新地点就不够了。这个简单算法解释了为什么处理的总长度、同时要保留的信息量和任务难度可以完全不同。

[§3.3 与附录 C](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=18)比较了几种有专项训练的系统。RMT 用 GPT-2 作骨干，一段读 512 个 token，把 16 个特殊记忆 token 的状态传给下一段。ARMT 用 10 个记忆 token，并增加联想记忆；[方法论文图 1 与式 1](https://arxiv.org/pdf/2407.04841#page=2)把记忆表示映射成键、值与写入权重，先估计旧关联，再修正存储的值。它提供了更新旧信息的机制，并不保证一个键就对应一个人。

这里是按题型训练，bAbI 每类训练与测试分别为 10,000 和 1,000 个样本。课程学习逐步拉长，最后到 32 × 512 = 16,384 个 token。按五千万这个标称数算，测试长度约为训练上限的 **3,052 倍**，相当于连续处理约 9.77 万段。不是一轮全注意力同时看五千万个位置，也没有证明模型记住了五千万条独立事件。

### 最佳一次与可重复性

BABILong 的图 1 明写展示最佳成绩。沿 §3.3 引用找到 Rodkin 等人的 [ARMT 论文表 1，PDF 第 11 页](https://arxiv.org/pdf/2407.04841#page=11)，才能把星号和误差项一起读出来。表中 ARMT 标为 145M，BABILong 所述 137M 是 GPT-2 骨干。下表只比较**这篇方法论文内部**的 exact match，避免把不同提示或评分版本拼成一条曲线。

| ARMT | 128K | 1M | 10M | 50M |
|---|---:|---:|---:|---:|
| QA1，三次均值 ± 标准差，% | 99.9 ± 0.2 | 98.5 ± 1.0 | 89.4 ± 8.1 | **49.6 ± 40.4** |
| QA3，同口径，% | 86.0 ± 4.8 | 72.1 ± 14.2 | 37.0 ± 10.3 | 未报告 |

**50M 上的 79.9% 带星号，表注说是一个最佳模型。** 它高出三次均值 30.3 个百分点；40.4 是不同运行间的标准差，不是 95% 置信区间。QA2–5 的 50M 列全部空白。BABILong 附录 C 说明递归模型到 1M 用完整测试集，10M 用 100 题；不能据此推定 50M 的逐次题数。这里的强证据是“有模型学会在极长噪声中保留少量状态”，而非“每次训练都能复现，更复杂的任务也一样”。

还要把三个经常混在一起的判断拆开：

- **哪个系统在某项任务得分高？** BABILong 图 3b 中，128K 的 QA3 专项微调 Mamba 为 81%，RMT 为 36%。作者提到当时的 Mamba 实现再往上推理极慢；更长档的空白是缺测，不是零分。
- **高分是否迁移？** [图 9](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=24)另用 1,000 条 QA1、三个 epoch 微调 GPT-3.5 与 Mistral-7B。两者 QA1 均提高，但在没有图书背景的 QA2–5，前者改善，后者退步。这不是跨任务长文泛化的证明。
- **能否据此确定模型内部怎么记？** [图 8](https://proceedings.neurips.cc/paper_files/paper/2024/file/c0d62e70dbc659cc9bd44cbcf1cb652f-Paper-Datasets_and_Benchmarks_Track.pdf#page=23)把同一个两事实 QA1 样本放到 16K 与 128K，记忆状态在事件附近变化，注意力也呈现读写模式。这与选择性更新相容。要主张该状态对作答有因果作用，还需替换或抹除它，并对照扰动无关位置后的结果。

## 6 · 一组可以用纸笔先做的消融

以下是教学设计，**不是作者跑过的实验**。先用四张卡片，问题始终是“球现在在哪里？”：

| 条件 | 从左到右的事件顺序 | 答案 |
|---|---|---|
| A | 安在办公室拿球 → 安到花园 → 安放下球 → 安到浴室 | 花园 |
| B | 安在办公室拿球 → 安到花园 → 安到浴室 → 安放下球 | 浴室 |

两行句子集合完全相同。如果检索器总返回相同的四句，且按同一相关性顺序展示、不附原位置，生成器面对的是完全相同的输入。两道题的正确答案却不同；均衡出题时，任何只得到该输入的确定性读者最多答对一道。**此时即便每题支撑句召回都是 100%，答案最多也只有 50%。** 这证明丢次序足以造成错误，不证明论文里的错题都是这个原因。

接着把成对故事放回同一本书、相同插入点。固定模型、提示和解码参数，依次做四个对照：

| 给读者看什么 | 保持什么不变 | 哪种结果能缩小解释范围？ |
|---|---|---|
| 只给按原顺序排列的必要证据 | 同一条问题、同一套动作规则 | 仍答错，先检查关系更新、任务理解和评分 |
| 加回其余 bAbI 事件，不加书页 | 必要证据与相对次序 | 新增错误提示同类干扰、人物绑定或旧状态覆盖问题 |
| 加回 PG19，分档延长 | 原故事和问题逐题配对 | 此时才出现的下滑，更接近外部噪声与距离带来的代价 |
| 对同一批检索结果，比较相似度排序和原文排序 | 所取句子、数量、生成模型完全相同 | 在已经找齐支撑句的题里，若还原次序能救回答案，才支持排序损失这一解释 |

先记录“支撑是否找齐”，再记录“找齐后是否答对”，最后看 A、B **是否成对都对**。总准确率可以掩盖“每次都选人物最后出现的地点”这样的策略；两道都对要求模型对真正改变答案的动作顺序敏感。再交换两个无关人物的动作，答案则不该改变。

回到开头那只足球。对“现在在哪”，旧位置可以忘；对“之前在哪”，旧位置就是答案。评价长上下文系统时，最有信息量的问题是：**在读者还不知道接下来会问什么时，系统已经丢掉了哪些足以改变答案的区别？**
