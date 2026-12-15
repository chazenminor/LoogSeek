# FineWeb｜网页去重，为什么删得更彻底反而没考好？

[LLM 原理地图](../README.md) · [本轮总览](README.md) · [对读：DCLM 怎样比较选材](../round-02/01-objectives-data.md) · [先修：分词器怎样改变 token 预算](../round-04/d01-sentencepiece.md)

一本力学教材连续十年挂在同一所大学的网站上，一张过期的促销页只活了三天。爬虫可能抄回十份教材、一份广告。把相似文本一律压到一份，确实消除了重复，却也让广告在文档数中的占比从十一分之一变成了二分之一。假如十份拷贝恰好都是广告，结论就会反过来。

**去重同时做了两件事：消除冗余，重写不同内容被抽中的概率。** FineWeb 最有意思的实验，是把本来要丢掉的旧网页捡回来，单独训练一个模型。它比用留下来的网页训练的模型考得好。后半篇的 FineWeb-Edu 又反过来，主动丢掉九成左右的文本，在一部分任务上取得更好的结果。两件事怎样同时成立？

精读对象：Penedo 等，[The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale，NeurIPS 2024 正式版](https://proceedings.neurips.cc/paper_files/paper/2024/hash/370df50ccfdf8bde18f8f9c2d9151bda-Abstract-Datasets_and_Benchmarks_Track.html)。下文页码、图表以[正式 PDF](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf) 为准。另查[作者博客](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1)、固定版本的数据卡、处理代码和模型配置。标为博客末点的数字由作者公开的绘图数组复算，论文读图值另标。未重跑预训练。

## 1｜先把仓库里有多少，和训练时读多少分开

Common Crawl 的一次快照是一次抓取结果，不是互联网的一次彻底换新。同一页面可能下次仍在，镜像也可能在同一轮就出现上万份。FineWeb 处理英文网页，研究的是预训练语料，模型的作业一直是根据前文预测下一个 token。作者只测预训练后的模型，没有经过指令微调和偏好对齐。

看[正文 §3.1–3.7](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=3) 时，先画一条有分叉的线。下列数值是作者按 GPT-2 分词器估计的**候选池**，B 表示十亿，T 表示万亿。

```text
96 个快照，WARC 原始页面 → 抽正文、基础过滤 → 约 36T
                                           ├─ 跨快照全局去重 → 约 4T（对照）
                                           └─ 各快照独立去重 → 约 20T
                                               └─ 追加筛选 → FineWeb 约 15T
                                                   └─ 教育分 ≥ 3 → FineWeb-Edu 约 1.3T
```

这是论文逐步选择方案的顺序，不是发布脚本的逐行执行顺序。36T 已经过过滤，4T 与 20T 是两条平行路线；1.3T 来自 15T，不能加起来当作 16.3T 互不重复的数据。

**从每个池子抽多少，才决定一次比较花多少训练预算。** 正式版的消融模型为 1.71B 参数，Llama 架构、24 层、序列长 2,048。按[附录 D](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=21)，每步输入位置数为 64 路数据并行 × 每路 4 条序列 × 4 次梯度累积 × 2,048 = 2,097,152。短实验约 28B，长实验约 350B。作者图表数据的两个末点 28.311552B、350.224384B 正好对应 13,500、167,000 步。后者相当于名义 15T 池的 2.33%，却相当于 1.3T 池的 26.92%。这是预算占比，不是实测的独立信息覆盖率。

[§3.7 与图 9–10](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=8) 说从各库随机取 350B，没有特意上采样某个快照。它没有说平均给每个年份或快照分配相同的 token。图 10 中还有只有 172B 的 C4 和 70B 的 CC-100：训练 350B 显然不能保证每个语料位置只用一次。固定训练步数没有固定独特内容的数量，更没有把整理成本抹平。

还有一组专门考察数据配比的线索。[作者博客的逐快照实验](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/blob/1b55b511817f80d5ceaa822a58070ed3685831c5/src/index.html#L664-L678) 给每次抓取各训两次，每次另抽约 27B，取每次最后三个检查点的均值。192 个模型对应 96 个快照，图上的一个点来自两条训练轨迹，不是六次独立实验。不同年份的表现有差异，但作者没有查明网页来源变化或基准重叠能否解释它。这能提示我们按时间分层做对照，不能证明“全用最新网页”最优。

评估也有限定。作者挑选了小模型已能超过随机水平、训练过程信号较稳定的任务，长测试集截到 1,000 样本；[固定评估脚本](https://huggingface.co/datasets/HuggingFaceFW/fineweb/blob/a181cbce2235822aadc22d8d5851e15525dde59e/lighteval_tasks.py#L14) 中 MMLU 比较候选答案全文，而非只猜 A/B/C/D，ARC 配置包含 Easy 和 Challenge。下面引用聚合 ARC 时不把它改名为 ARC-Challenge。[核对表第 3(c) 项](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=17) 明确 28B 小实验报告两次运行均值、没有误差条。不要把相邻曲线不到零点几个百分点的距离读成已证明稳定的差异，也不能默认每一个 350B 结果都有同样的重复数。

## 2｜先抽正文，再谈“重复”究竟指什么

[图 1–2，第 4 页](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=4) 的横轴是已经训练的十亿 token，纵轴是任务聚合准确率。WET 是已有的纯文本抽取结果，WARC 保留原始 HTML。作者用 Trafilatura 从 WARC 重抽正文。菜单、页脚等文字如果被保留下来，模型就要拿有限的训练位置去预测导航项；它们也会让两篇正文不同的文章显得相似。第一个影响可由训练曲线间接检查，第二个是解释，不是图 1 单独验证的机制。

图 1 只要求 fastText 最可能的语言为英语，没有去重，重抽的曲线更高。图 2 再加入网址屏蔽、英语评分至少 0.65、MassiveText 的质量和重复规则。图 2 的改善属于这组规则，无法拆给其中一条。[博客的同名实验](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/blob/1b55b511817f80d5ceaa822a58070ed3685831c5/src/index.html#L211) 则在 2019-18 快照做了基础过滤和 MinHash，才对比两种抽取。方向相同，不能拿博客的精确末点给论文图 1 补小数。

### 75% 相似，是概率而不是刀口

把每篇文章拆成连续五个英文词的片段，取片段集合。设两篇的交集大小除以并集大小为 $s$。理想 MinHash 下，一个最小哈希值相同的概率为 $s$。FineWeb 用 112 个哈希，分成 14 组，每组 8 个；任意一组全中就连边。按[附录 E.1、图 13](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=22) 的独立近似：

$$
P(\text{两篇直接连边}\mid s)=1-(1-s^8)^{14}.
$$

代入 0.70、0.75、0.85，分别是 56.45%、77.16%、98.84%。所以相似度 0.70 也可能被合并；0.75 也会漏。接下来按连通分量聚类，甲与乙、乙与丙连边，甲丙即使不直接匹配也可能只剩一个代表。这里比较的是**词串重叠**，不是两个作者是否讲了同一原理，更不是事实是否正确。

## 3｜最有说服力的一步：把被删的网页送回考场

[图 3–5，第 5–6 页](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=5) 是三次不同的追问。横轴仍是训练量，纵轴仍是聚合准确率，但图 4 缩回了短预算。

1. **图 3：全局去重够不够？** 作者从实验当时最新的 2023-50 向旧快照推进。旧页面若已被较新的版本代表，就很难再留下。这样把 36T 压到约 4T，训练约 350B 后，全局去重与只做基础过滤的两条线仍靠得很近，离 RefinedWeb 还有差距。多删掉的字数没有换来相称的分数。
2. **图 4：留下来的旧网页更好吗？** 取 2013-48。全局处理后约留 31B、剔除 460B。作者没有直接拿这 460B 重复文本参赛，而是在剔除侧另做快照内去重，得到约 171B。两边各抽约 28B 训练。按[作者图表原始数组](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/blob/1b55b511817f80d5ceaa822a58070ed3685831c5/assets/data/plots/removed_data_dedup/agg_score.json)，在横轴 28.311552B，原剔除侧为 42.361%，保留侧为 40.500%，差 **+1.861 个百分点**。按 460 ÷ (460 + 31) 复算，剔除约 93.7%，也解释了[博客](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/blob/1b55b511817f80d5ceaa822a58070ed3685831c5/src/index.html#L303) 的 94% 与论文笼统描述的九成。
3. **图 5：只在每次抓取内部去重呢？** 匹配参数不变，改掉比较范围。20T 候选池的训练曲线升到 RefinedWeb 附近。[同一个博客图表文件](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/blob/1b55b511817f80d5ceaa822a58070ed3685831c5/assets/data/plots/ind_dedup_better/agg_score.json) 的 350.224384B 末点：基础过滤 46.965%，全局 46.926%，逐快照 48.659%。值得解释的是逐快照比全局高约 1.733 个百分点，不是前两项极小的次序。[附录 E.3、图 15](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=24) 再叠加全局网址、单行或连续三行去重，也未超过逐快照版本。

复算时要认准系列 ID。[另一张对照图](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/blob/1b55b511817f80d5ceaa822a58070ed3685831c5/assets/data/plots/dedup_attempts/agg_score.json) 里同样标成全局 MinHash 的系列是 `big-run-sampled_cross_minhash_dump`，末点为 47.046%，上段所用的是 `big-run-fineweb-cross-dedup-fixed`。两个数换用会改变全局对基础过滤的正负号，但都远低于逐快照方案。

作者检查样本后发现，旧快照的幸存者里有较多广告、关键词堆砌和格式糟糕的页面。这个实验反驳了“越罕见越有用”，却没有证明重复本身能帮助学习。那 171B 网页的一些近似版本本来就留在了较新的快照中。全局去重不一定让一条知识消失，更可能是**让它相对只抓到一次的内容失去了权重**。

### 为什么去重要把实验做长？

设一类内容在第 $t$ 次抓取中有 $m_t$ 份等长拷贝，忽略误匹配。按文本量采样时，这类内容的未归一化权重有三种：

| 原始网页 | 每个快照内只留一份 | 跨快照总共只留一份 |
|---|---|---|
| $\sum_t m_t$ | $\sum_t \mathbf{1}[m_t>0]$ | $\mathbf{1}[\sum_t m_t>0]$ |

逐快照法能把同一轮的十万份镜像压到一份，又保留内容跨期出现的次数。这是推导出的权重解释，不是“出现得久就优质”的定律。一张长年不变的垃圾页面也能得益。作者关于先消除超大重复簇最重要的解释仍是假设。

[图 14 和附录 E.2](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=23) 刻意构造极端情况：100 次抓取完全相同，每次 200B，合计 20T。**这是模拟，不是对 96 个快照的实测。** 再做一步读者推算：假设等长文档独立入样，入样概率为 $q$。给定已经抽到某一份，另 99 份至少再抽到一份的概率是 $1-(1-q)^{99}$。抽 28B 时 $q=28/20000$，该概率约 13.0%；抽 350B 时升到 82.6%。它是针对已抽中一份的条件概率，不是图中“重复几次”的柱高。训练样本太小，可能看不出两种去重策略造成的重复暴露差异。

## 4｜怎样把一次失败变成下一条过滤规则？

旧快照中两组网页的差异给了作者一把临时的尺子。不是请人给每个网页打分，而是比较 2013-48 **独立去重版和全局去重版**的统计分布。这两组不是图 4 的原剔除侧与保留侧两个互斥集合。研究者从 50 多个统计量中选出 16 个“指标与阈值”组合，在另一个快照 2019-18 做约 28B 的训练实验。

以标点为例，比较[图 6–7](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=6) 和[图 8](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=7) 时要换三次读法：

- 图 6 看 **HellaSwag**。C4 的一条规则逐行删去结尾没有规定标点的行，单用就删掉约 30% 的 token。保留其余 C4 规则、舍弃这条，删约 7%，效果却更好。相应[博客末点](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/blob/1b55b511817f80d5ceaa822a58070ed3685831c5/assets/data/plots/c4_filters_hellaswag/hellaswag_acc_norm.json) 为 47.10% 对 45.45%；全部规则一起用可到 48.95%。若只追这一科，作者本可选全套，代价是语料损失更大。
- 图 8 看**文档频率**。大多数行都不以标点结尾的网页，在全局去重版中更集中。于是把逐行删除改成整篇判断：一篇正常教程可以保留小标题、列表、算式，只有全文的标点结尾行比例过低才被丢弃。换了处理单位，也换了错误的形状：纯表格手册可能整篇被错删。
- 图 7 看**任务聚合分**。作者把标点比例、重复行字符占比、短行比例三条规则组合起来，删约 22%，不能把三个单项删除率直接相加。[博客短实验](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/blob/1b55b511817f80d5ceaa822a58070ed3685831c5/assets/data/plots/custom_filters/agg_score.json) 末点从 42.495% 到 43.017%，差 0.522 个百分点；[全库长实验](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/blob/1b55b511817f80d5ceaa822a58070ed3685831c5/assets/data/plots/all_filtering_steps/agg_score.json) 在已有 C4 子集规则的基础上从 48.970% 到 48.996%，末点仅差 0.026 个百分点。两次的语料范围、预算都变了，不能据此断定训练越久，这三条规则就必然越没用。

**复现时有一处十倍差异。** [正文 §3.6](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=7) 的重复行字符占比写作达到 0.1 就删；[表 2，第 25 页](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=25) 的对应阈值却是 0.01。[数据卡链接的过滤器](https://github.com/huggingface/datatrove/blob/05194d3960741e7d5c0bd0d6dd69d44514622549/src/datatrove/pipeline/filters/fineweb_quality_filter.py#L12-L50) 默认达到 0.01 即删，短行按长度不超过 30 个字符计数，短行占比达到 0.67 即删，标点结尾行比例不超过 0.12 也删。另有换行数与词数之比的检查。假设重复行占字符的 5%，其余条件通过，按正文会留下，按这版代码会删除。这不是四舍五入能解释的差异。

[发布示例](https://github.com/huggingface/datatrove/blob/05194d3960741e7d5c0bd0d6dd69d44514622549/examples/fineweb.py#L38-L72) 和[固定数据卡](https://huggingface.co/datasets/HuggingFaceFW/fineweb/blob/a181cbce2235822aadc22d8d5851e15525dde59e/README.md#L768-L773) 也把 C4 与自定过滤放在 MinHash 之前，与 §3.7 讲述消融的次序不同。两篇近重复文章只有一篇通过质量检查，先去重若抽中差的那篇，再过滤可能一篇不剩；先过滤则可保住好的一篇。复现这版示例应按代码执行，不能据此倒推全部历史训练运行的配置。

## 5｜FineWeb-Edu：老师没有写教材，老师在挑教材

[§4，第 8 页](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=8) 和[附录 F.1 的原始提示](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=26) 把“教育性”写成了一道具体的判断题：对中小学层次的学习者，这段网页是否提供有条理的知识、讲明概念、支持循序渐进的讲解？从能提供零碎信息到适于结构化教学，用 0–5 分的累加量表。晦涩的大学专业论文不一定比讲清楚分数加法的入门教程得分高。**分数表示对某种教材风格与受众的匹配，不能当成事实核验或前沿研究价值。**

1. Llama-3-70B-Instruct 给 2024-10 快照随机抽出的 46 万个网页样本打分。合成的是标注，留下来的预训练正文仍来自网页。
2. 冻结 Snowflake-arctic-embed-m 的嵌入和编码层，只训练线性回归头。用 41 万条训练、5 万条验证，20 轮，学习率 0.0003，按验证 F1 选检查点。输出取整到 0–5 后，保留至少 3 分的网页。F1 为 82% 是和老师的标签比较，不是和人类教师、事实真伪或学生成绩比较。用同一快照的留出样本做验证也没有检验跨年代校准。
3. 给 15T 做筛选耗费约 6,000 H100 GPU 小时。按[图 17](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=28)，28B 实验中阈值 3 的聚合曲线末端高于 2 和 4，早期却不一直领先。更严不自动更好。另发的[至少 2 分版约 5.4T](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/blob/fc9850dff5e2d0f8f776efe41b24a1c49556cfc5/README.md#L420) 已经包含更高分那一档，不能再把 1.3T 加进去。

换一种看法：若按 token 均匀抽取，沿用论文取整量级，350B 纯 FineWeb 样本期望含 $350\times1.3/15\approx30.3$ B 的教育子集内容；纯 Edu 则是 350B。两组训练总量一样，**分给这类内容的预算相差约 11.5 倍**，其他写法则失去位置。这是从名义池大小推出的示例，不是日志里的实际抽中量。

假如想让教育类内容占 50%，能否简单把两个库各取一半？不能。母库里本来就有教育子集，直接对半混会得到约 $0.5+0.5\times1.3/15=54.3\%$，还可能重复抽到同一篇。要控制这项变量，先在同一版本上按相同规则把母库分成教育子集与其补集，再按 token 预算抽样，另记每篇重复次数。论文并没有给出一般用途的最优配方。

## 6｜平均提高近两分，究竟是谁在提高？

先按论文自己的口径读。[图 10–11 与正文 §4](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=9) 报告 MMLU 约 33% → 37%，即提高 4 个百分点，相对提高约 12%；ARC 约 46% → 57%，即提高 11 个百分点，相对提高约 24%。[图 16](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=27) 的 HellaSwag 却往下走。图 11 还换了一个问题：达到约 33.6% 的 MMLU 分数需要多少训练 token？图注给 Edu 约 38B、**Matrix** 约 300B。按这两个坐标相除是 7.9 倍；若拿 Matrix 整场 350B 作分子才是 9.2 倍。这个比值不对应 FineWeb 母库，更不能解释成总成本或全部能力加速十倍。

### 独立复算：把最受益的两科拿开

取[作者博客固定快照的八个分项文件](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/tree/1b55b511817f80d5ceaa822a58070ed3685831c5/assets/data/plots/edu_ablations)，每个文件按系列名取 FineWeb、FineWeb-Edu 的最后一对 $x,y$，确认横轴均为 350.224384B，再将纵轴乘 100。原数组为归一化选择题指标，这里不按题数加权。按**任务等权**复算，与[同目录聚合数组](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/blob/1b55b511817f80d5ceaa822a58070ed3685831c5/assets/data/plots/edu_ablations/agg_score.json) 的末点一致。

| 博客实验，末点 | FineWeb（%） | Edu（%） | Edu 减母库（百分点） |
|---|---:|---:|---:|
| ARC | 46.000 | 57.350 | +11.350 |
| MMLU | 32.969 | 37.445 | +4.476 |
| OpenBookQA | 39.600 | 41.800 | +2.200 |
| HellaSwag | 62.700 | 59.700 | −3.000 |
| CommonSenseQA | 36.800 | 36.200 | −0.600 |
| PIQA | 76.100 | 76.900 | +0.800 |
| SIQA | 41.400 | 40.400 | −1.000 |
| WinoGrande | 56.400 | 57.800 | +1.400 |
| **八项等权** | **48.996** | **50.949** | **+1.953** |
| 另六项等权，不计 ARC、MMLU | 52.167 | 52.133 | −0.033 |

最后一行先用未舍入的数算差。手算更直观：另六项的差合起来是 $2.2-3.0-0.6+0.8-1.0+1.4=-0.2$，再除以六。**这批实验的净增益集中在两项，其余六项有涨有跌，平均接近持平。** 这是看过结果后的敏感性检查，不是预先设定的新基准，更不能靠 −0.033 宣称退化。若应用重视常识叙事续写，就不能让 ARC 代替 HellaSwag 投票。

注意版本边界：正式版图 16 左上角 Edu 的聚合柱略高于 52%，不是上述 50.949%。图内还有一个可检查的细节：按八个分图给 Edu 取宽松的读图上界，依次为 MMLU 38、ARC 58、CommonSenseQA 38、HellaSwag 60、OpenBookQA 42、PIQA 78、SIQA 42、WinoGrande 58，平均也只有 51.75。**不能把正式图的聚合柱直接解释成这八根柱子的简单平均。** 图注不足以判明差异的来源。这里保留两套结果，不替作者猜测权重或修图。

### 变好的是推理，还是匹配了考试的文字分布？

[图 18](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=29) 从两库各抽五万条，以句向量、降维、聚类和模型命名估计主题占比。相对母库，Edu 的教育教学主题约高 3.2 个百分点，商业金融法律约低 3.2 个百分点。这是抽样文档的主题占比差，不是全库 token 的精确配比。题材先变了，写作方式、解释密度、题目熟悉度也可能一起变。只看 MMLU 不能识别哪一项是原因。

[图 12](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=10) 改看六个训练检查点在不同文本域的困惑度，越低表示模型对这批文字的后续 token 越不意外。[附录 F.4，第 30 页](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=30) 里，同为 M2D2 Wikipedia，数学与逻辑从 12.703 降到 9.903，文化与艺术却从 10.367 升到 14.518。即使“更适合百科”也要问是哪一类百科。此处作者有意没有去除可能与训练集重叠的文本，衡量的是域拟合，不是盲测迁移，更不是代码能否运行、专业问题能否答对。

偏差也不会因“教育”二字消失。[§5 与附录 G](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=32) 用词频和关联词检查性别、宗教、年龄等维度。写作场景变化会改变关联词，不等于群体偏差已消除。发布前对邮箱和公网 IP 做替换，同样不能推成全库无隐私、版权或有害内容风险。

## 7｜复核同名版本：不要用今天的数据卡解释当年的曲线

**快照数。** [FineWeb v1.0.0](https://huggingface.co/datasets/HuggingFaceFW/fineweb/blob/042ac03070484d97ab32e6899e1c2b571b2e9c38/README.md#L693) 有 95 个快照；[v1.1.0 变更记录](https://huggingface.co/datasets/HuggingFaceFW/fineweb/blob/a181cbce2235822aadc22d8d5851e15525dde59e/README.md#L471) 记载重做了 11 个存在去重问题的快照，并新增 2024-18。版本数相符不代表训练输入逐字节相同。尤其是 §3.4 称全局测试从 2023-50 开始，不能拿最终发布截止日期反推每个早期实验都用到了 2024 年的网页。

这里可以做一次不碰网页原文的核验。[v1.1.0 的逐快照表](https://huggingface.co/datasets/HuggingFaceFW/fineweb/blob/a181cbce2235822aadc22d8d5851e15525dde59e/README.md#L544-L643) 有 97 行数据，2021-43 在第 560、561 行重复列出，均为 221.0B。逐行求和是 16,056.3B，按快照名去重后是 15,835.3B，与表尾 15,835.2B 仅差 0.1B，逐行四舍五入已足以解释。**重复的是说明表的一行**，不能据此断言模型把这个快照训练了两遍。[Edu 初版](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/blob/fc9850dff5e2d0f8f776efe41b24a1c49556cfc5/README.md) 的配置中是 95 个单独快照；[其后续变更记录](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/blob/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/README.md#L521-L523) 将 2024-18 列为后来新增。不要假设母库和子库同名版本的清单天然对齐。

**模型大小。** [预印本 v1](https://arxiv.org/pdf/2406.17557v1#page=3) 和[作者模型卡](https://huggingface.co/HuggingFaceFW/ablation-model-fineweb-edu/blob/b8e7695ad9319f1d4224731f176240d746b32411/README.md#L15) 写 1.82B，[v2](https://arxiv.org/pdf/2406.17557v2#page=3) 和正式版写 1.71B。查[母库模型配置](https://huggingface.co/HuggingFaceFW/ablation-model-fineweb-v1/blob/d1ed481587419e5abd04ea87881aea4e7e36f207/config.json) 与 [Edu 模型配置](https://huggingface.co/HuggingFaceFW/ablation-model-fineweb-edu/blob/b8e7695ad9319f1d4224731f176240d746b32411/config.json)，两者都共享输入输出词嵌入。取隐藏宽度 $d=2048$、前馈宽度 $h=8192$、存储词表行数 $V=50272$。每层有四个注意力矩阵、三个门控前馈矩阵、两组归一化权重，层外再算最终归一化与一张词表：

$$
24(4d^2+3dh+2d)+d+Vd=1{,}713{,}670{,}144.
$$

这支持正式版的 1.71B。若多算一张未共享的词表，会多出 102,957,056 个参数，合计约 1.82B；这是可解释差额的一种计数方式，不是对早版作者如何计算的认定。配置里的 50,272 行也不应悄悄改成附录 D 所印的 50,257。

**教师标注与预算。** [博客](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1/blob/1b55b511817f80d5ceaa822a58070ed3685831c5/src/index.html#L620-L642) 写约 50 万个样本、45 万训练、4.5 万验证，另有 2024-10 单快照的 8B 小实验；[正式版 §4](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=8) 是 46 万、41 万、5 万，[附录 F.2](https://proceedings.neurips.cc/paper_files/paper/2024/file/370df50ccfdf8bde18f8f9c2d9151bda-Paper-Datasets_and_Benchmarks_Track.pdf#page=26) 说阈值实验用 28B。报道论文时用正式版，复核博客时保持博客的列名和数字，不把两者拼成同一次训练。

## 8｜下一步怎么推翻这篇精读的解释？

**实验一：把“留几个副本”和“抽多少次”分开。** 在同一份有使用许可的语料里按跨快照近重复簇分组。甲组每簇只抽一个代表，等概率抽簇；乙组还是同一个代表，但按出现过的快照数加权；丙组保持乙组的簇抽样概率，每次改为随机取一个跨期版本。匹配长度分布、训练 token、模型与多组随机种子，按簇隔离测试集。若乙追上丙且胜过甲，支持重加权解释；若乙接近甲、只有丙更好，就应转向研究版本间的互补信息。还要单独报告逐字记忆，因为考试更强不代表记忆风险更小。

**实验二：把“讲得好”和“恰好考到了”分开。** 在同一主题、年份、来源和长度分层内，比较高教育分与低教育分文本。固定主题权重，再与纯 Edu、未筛选母库对照。测试除原有任务外，加上换题材但保留解法的新题，以及不依赖学校语体的实际写作任务。先确定各任务权重、排查训练与测试重叠，再训练。如果主题配平后优势消失，题材匹配就是强解释；如果优势仍能跨题材保持，才更值得追问讲解结构是否帮助抽象迁移。

回到开头的教材和促销页。下一次看到一项数据清洗成果，先问：**省下来的训练位置，最后给了谁？** 这比知道它总共删了多少字，更接近模型实际学到的东西。
