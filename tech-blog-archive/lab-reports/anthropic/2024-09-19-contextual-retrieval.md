# Introducing Contextual Retrieval —— 引入上下文检索

> ID: MK-20261123-LR-014 · 版本：v2.0 · 创建：2026-11-23 · 更新：2026-12-14
> 类型：Anthropic Engineering 技术博客与公开示范，非同行评审论文。发布：2024-09-19。正文致谢明确将研究与写作归于 Daniel Ford，将 Cookbook 实现归于 Samuel Flamini。
> 主源：[官方正文](https://www.anthropic.com/research/contextual-retrieval) · [附录 I 原图](https://assets.claude.com/646a894ec4e6120cade9951a362f685cd2ec89b2.png) · [附录 II，12 页](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf) · [同日发布的 Cookbook 快照](https://github.com/anthropics/claude-cookbooks/blob/64b564a4453709c8a6359428d34f4c48939ebeb9/skills/contextual-embeddings/guide.ipynb)
> 读法：PaperMods 0.5.6 Understand / Audit / Cards。通读正文及附录，目视复查原图；对作者公开示范仅核对数据结构、代码口径和保存的输出，不运行检索、Notebook 或模型。正文旧 /news 路径现跳转到 /research，页面结构化更新时间为 2026-10-18，未给出正文修订明细。

**最有价值的改动发生在入库时。** 在对块做向量编码和关键词索引之前，先用其所属文档补回公司、季度、实验对象或函数职责等定位线索。在 Anthropic 的 Gemini Text 004 汇总图里，单用向量的块检索失败率为 **5.7%**，补上下文为 **3.7%**，再用上下文化 BM25 为 **2.9%**，加重排序为 **1.9%**。四个数字可以从附录的五个图组等权重建。但 **67% 是相对最弱的纯向量基线的失败率降幅**；相对已经做普通 BM25 和重排的对照，按附录均值约降 **44.8%**。检索分数也不能代替答案正确率。[正文 Methodology](https://www.anthropic.com/research/contextual-retrieval#methodology)；[含普通重排对照的六柱图](https://assets.claude.com/93a70cfbb7cca35bb8d86ea0a23bdeeb699e8e58.png)。

## 1. 为什么要把文档级信息还给块？

典型 Retrieval-Augmented Generation（RAG）先把长文切成小块，运行时只把最可能相关的若干块交给生成模型。切块解决了检索与输入预算，却可能拆散两种信号：**内容说了什么**和**内容在说谁、什么时间、什么条件下的事**。正文的虚构财报例子里，裸块只说营收比前一季度增加 3%；补注把 ACME、2023 年第二季度和财报关联起来，另给出上一季度 3.14 亿美元的背景。同样写着“增加 3%”的其他公司块不再那么难区分。例子说明了信息缺失在哪里，不是一条经过指标验证的真实问答；其中补注也不只有标签，确实可能引入原块外的事实，因此不能把补注直接当成证据。[传统 RAG 与 ACME 示例](https://www.anthropic.com/research/contextual-retrieval#the-context-conundrum-in-traditional-rag)。

原文先画的是**普通混合检索**而不是最弱纯向量基线：原始块一支进 embedding / vector database，另一支进以词频、词稀有度和长度校正为基础的 BM25；查询分别搜索，然后按名次融合、去重。向量有助于匹配改写和语义，BM25 可补上料号、函数名或错误编号。图中用 “TF-IDF” 标示词面分支的基础，正文实际把 BM25 当作排序函数，不能据图把它们当同一算法。给每个块补入高频通用术语也会改变词频、文档长度或同词竞争，所以“加了词”不天然等于“词面排序更准”。[Standard RAG 原图](https://assets.claude.com/45603646e979c62349ce27744a940abf30200d57.png)；[正文 RAG primer](https://www.anthropic.com/research/contextual-retrieval#a-primer-on-rag-scaling-to-larger-knowledge-bases)。

**Understand：把两段流程拆开。**

| 时点 | 读取与操作 | 输出及最容易混淆的地方 |
| --- | --- | --- |
| 入库 | 用 Claude 3 Haiku 读取所属整篇文档和当前块，让它仅产出一段定位该块的短说明；通常 50–100 token，正文方法把说明放在原块前。 | Contextual Embedding 编码“说明＋原块”；Contextual BM25 也索引上下文化信息。说明对每个块不同，通常不是把同一份全篇摘要重复复制到每个块。 |
| 查询 | 查询向量和原始查询词分别找候选，再融合；加重排时把初检靠前的 150 个块与查询交给 Cohere，由它评分后留下 20 个。 | 150 是进入重排的候选数 N，20 是输出或给生成器的块数 K。重排能把已有候选前移，也可能后移，不能补回候选池根本没有的块。 |
| 生成 | 把最后的块交给生成模型。正文建议试验同时提供补注，并标出哪部分是说明、哪部分为原块。 | 生成正确性、引文是否真正支撑结论，以及使用原块和补注哪种更好，未在正文结果图中量化。 |

对应：[Haiku 输入和预处理段](https://www.anthropic.com/research/contextual-retrieval#implementing-contextual-retrieval)、[Contextual Retrieval Preprocessing 图](https://assets.claude.com/2496e7c6fedd7ffaa043895c23a4089638b0c21b.png)、[组合流水线图](https://assets.claude.com/8f82c6175a64442ceff4334b54fac2ab3436a1d1.png)、[重排段](https://www.anthropic.com/research/contextual-retrieval#further-boosting-performance-with-reranking)。正文说未测试 Voyage 的 reranker；不要把表中 Voyage 的 **embedding** 当成做过这项比较的 Voyage **reranker**。Cohere 的具体版本没有在正文该段确认，示范 Notebook 的版本另见第 5 节。

原文也提到通用文档摘要、summary-based indexing 和 HyDE。对前两种，作者分别说收益有限、表现偏低，未给与附录同口径的对照值。被引的 Wasson 论文讨论摘要与全文的文档级搜索，不能直接用来代表本次“每块前置同一摘要”的设置；LlamaIndex 的示例先用文档摘要找到文档，再取其内容；HyDE 则在查询时生成假想文档作为向量查询的跳板。它们不是在同一查询时点补同一类信号。[正文技术定位](https://www.anthropic.com/research/contextual-retrieval#introducing-contextual-retrieval)；[Wasson 原文](https://aclanthology.org/W02-0405/)；[LlamaIndex 原方法](https://www.llamaindex.ai/blog/a-new-document-summary-index-for-llm-powered-qa-systems-9a32ece2f9ec)；[HyDE 原作摘要](https://arxiv.org/abs/2212.10496v1)。

## 2. “失败”究竟按什么计数？

正文把指标写作 **1 − Recall@K**，意为前 K 个返回块没覆盖到的相关证据份额。设某题的标准相关块集合为 G、返回前 K 块为 T，通常题内召回率是 |G∩T| / |G|；可先逐题平均，也可把所有标准块合并后再计比例。正文没给出题内有几个 G、题与组各自分母，或缺失标注怎样处理。PDF 示例中的 *Golden Chunk* 支持把块作为样例的相关单位，不能据此认定每题都唯一标块或完全匹配；第 5 节只对 **公开示范** 给出确知的计分代码和分母。[正文 Methodology](https://www.anthropic.com/research/contextual-retrieval#methodology)；[附录 II 示例起点，第 6 页](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf#page=6)。

一个无数据依赖的例子：两道馆藏题分别标了 1 和 3 个正确证据块，前 K 块分别找回 1 和 1。逐题平均是 (1＋1/3)/2＝66.7%，合并块后是 2/4＝50%，两题“至少命中一个”是 100%，要求找到所有标注则是 1/2。四个数字都能从同一次检索得出。失败率因此既不是 Top-K 中无关项的比例（1 − Precision@K），也不是“有多少题一条都没找到”，更不是回答错误率。即使图上显示 1.9%，也不能据此写出命中题数、二项置信区间或漏检了多少份不同文档。

附录横轴上的六个提供方/模型是 **Voyage-2、Voyage Large-2、Cohere Multilingual v3.0、Cohere English v3.0、Gemini 001、Gemini Text 004**。纵向实际是五个图组：Codebases、Codebases-Vague、Fiction、ArXiv Papers、Science Papers。正文叙述按四类知识材料举例；图把含糊代码问题单独列出来。是否与普通代码问题复用同一题意、同一文件或有成组的改写，正文及附录未给出完整配对。图例中的 Cohere *embedding* 也是第一阶段表示模型，和第二阶段 Cohere *reranker* 不能互换。[附录 I](https://www.anthropic.com/research/contextual-retrieval#appendix-i)；[附录 II，第 2 页](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf#page=2)。

## 3. Audit：从五排原柱重建六个均值，换基线看增益

两张正文柱图没有给相同数量的列：[未加重排的四柱图](https://assets.claude.com/7f8d739e491fe6b3ba0e6a9c74e4083d760b88c9.png)是 A、B、D、E；[加重排的六柱图](https://assets.claude.com/93a70cfbb7cca35bb8d86ea0a23bdeeb699e8e58.png)补了 C、F。下行图表均按 **失败率 %、越低越好**，列代号与[附录 I 原图](https://assets.claude.com/646a894ec4e6120cade9951a362f685cd2ec89b2.png)和[附录 II 第 2 页](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf#page=2)图例同序：

- A：普通向量；B：普通向量＋普通 BM25；C：B 再重排。
- D：上下文向量；E：上下文向量＋上下文 BM25；F：E 再重排。

| Gemini Text 004，K＝20 | A | B | C | D | E | F |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Codebases | 9.6 | 8.2 | 5.2 | 6.5 | 5.0 | 2.9 |
| Codebases-Vague | 6.9 | 7.0 | 5.1 | 5.6 | 5.0 | 4.1 |
| Fiction | 7.4 | 6.4 | 5.2 | 3.1 | 2.4 | 1.2 |
| ArXiv Papers | 2.7 | 2.3 | 1.0 | 2.0 | 1.5 | 1.0 |
| Science Papers | 1.9 | 0.9 | 0.9 | 1.4 | 0.6 | 0.4 |
| **五个图组等权重建** | **5.70** | **4.96** | **3.48** | **3.72** | **2.90** | **1.92** |
| 正文六柱图显示 | 5.7 | 5.0 | 3.5 | 3.7 | 2.9 | 1.9 |

例如 A＝(9.6＋6.9＋7.4＋2.7＋1.9)/5＝5.70；F＝(2.9＋4.1＋1.2＋1.0＋0.4)/5＝1.92。六列都能按原图精度对上。不计 Vague，A 和 F 会变为 5.40 和约 1.38，无法重建正文柱图。这支持“**五个显示图组等权**”这套读法；不能据此宣布作者的逐题聚合或题数，因为原始率未公开，图组可能大小接近或存在共享查询。两份附录的同一结果也不是两次独立实验。表中第二位小数是读者对一位小数柱标的算术，精度不等于作者额外公布了两位。

**基线决定可引用的降幅。** 用正文一位小数复算，A→D 为 (5.7−3.7)/5.7＝**35.1%**，A→E 为 **49.1%**，A→F 为 **66.7%**。对应绝对差是 **2.0、2.8、3.8 个百分点**。如果你的系统已经是混合检索，匹配的比较是 B→E，按上面附录均值为 **2.06 个百分点 / 41.5%**；如果混合检索加重排已经在用，C→F 为 **1.56 个百分点 / 44.8%**。给 E 加重排本身是 E→F，**0.98 个百分点 / 33.8%**。不能把这些相对数相加，也不能让 67% 独自代表 contextualizer 或 reranker 的增量。即使固定列，@20 的 A→F 绝对降幅也从 Science Papers 的 **1.5** 到 Codebases 的 **6.7** 个百分点，部署需求应按自己的题类重算。

**哪一个才是“最好的 embedding”？** 用同一规则对附录 I 所有提供方重算，Gemini Text 004 的 A、D、E 均为这六个模型中的最低均值，**F 最低却是 Voyage Large-2 的 1.74%**。原文的汇总图是选定同一 Gemini 配置展示，不是每柱都换成该列全场最小值，也不是三个层次共享一个冠军。更不是今天模型的通用排名。

| 六个模型，K＝20，五图组等权 | A | B | C | D | E | F |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Voyage-2 | 7.74 | 5.68 | 3.46 | 4.74 | 2.98 | 1.88 |
| Voyage Large-2 | 6.76 | 5.04 | 3.50 | 4.90 | 3.04 | 1.74 |
| Cohere Multilingual v3.0 | 11.68 | 6.76 | 3.70 | 5.68 | 3.48 | 1.94 |
| Cohere English v3.0 | 10.96 | 6.72 | 3.74 | 6.30 | 3.34 | 2.06 |
| Gemini 001 | 7.96 | 5.74 | 3.64 | 4.36 | 3.12 | 1.98 |
| Gemini Text 004 | 5.70 | 4.96 | 3.48 | 3.72 | 2.90 | 1.92 |

**哪些成分真被单独拿出来比较？** A→D 对照了只给向量支路补注；A→B 对照了在普通向量上加词面支路；D→E 对照了给上下文向量加上下文词面支路。B→E 和 C→F 则一起改变了两条索引的文本。没有“上下文向量＋普通 BM25”和“普通向量＋上下文 BM25”两列，也没有单独 BM25、单独 Contextual BM25、单路向量后加重排等列。由此可以比较已公布的搭配，不能给每个支路各分一份因果贡献。A→B 与 D→E 分别少 0.74 和 0.82 个百分点，差 0.08 个百分点不足以从已四舍五入的柱标认定“协同”；又缺逐题配对、重跑方差、不同生成补注之间的波动，以及外部验证。结果是有对照的工程测量，控制强度不是完整析因试验。

## 4. 看 @10、@5 和 NDCG：总体趋势容得下局部退步

以下每格都是 **改善 / 图示持平 / 退步**，单位为六模型×五图组＝30 个配对柱组。按图上已显示的一位小数作比较，持平不等于原始值严格相等，也不把相邻柱当独立实验。资料：[附录 II 第 2 页 @20](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf#page=2)、[第 3 页 @10](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf#page=3)、[第 4 页 @5](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf#page=4)。

| 配对，后者失败率更低为改善 | @20 | @10 | @5 |
| --- | ---: | ---: | ---: |
| A→D：向量找块时加上下文 | 30 / 0 / 0 | 29 / 0 / 1 | 30 / 0 / 0 |
| A→B：给普通向量加 BM25 | 25 / 0 / 5 | 29 / 0 / 1 | 24 / 0 / 6 |
| D→E：给上下文向量加上下文 BM25 | 28 / 0 / 2 | 29 / 0 / 1 | 25 / 0 / 5 |
| E→F：给上下文混合检索加重排 | 30 / 0 / 0 | 26 / 1 / 3 | 26 / 1 / 3 |
| C→F：两侧均已混合、已重排，换上下文化文本 | 26 / 4 / 0 | 29 / 0 / 1 | 30 / 0 / 0 |
| A→F：从普通纯向量换整条流水线 | 30 / 0 / 0 | 30 / 0 / 0 | 30 / 0 / 0 |

三个决定解释的原例：

- **@20 的“全面改善”要写清是哪条边。** A→D 确实每组都降，但 D→E 在 Voyage-2 Codebases-Vague 是 **3.9%→4.1%**，在 Cohere Multilingual v3.0 Codebases 是 **5.4%→5.5%**。两侧都有重排的 C→F 在四个 ArXiv 模型上图示持平，例如 Gemini Text 004 **1.0%→1.0%**。
- **小 K 更容易露出交换。** @10 只加上下文时，Voyage Large-2 的 Codebases-Vague **9.2%→9.4%**；对这个模型的上下文混合方案再重排，@10 **6.3%→8.1%**，@20 却 **4.6%→4.2%**。同一图组第二个例子：Gemini Text 004 的 @5 重排 **12.1%→12.7%**、@10 **7.2%→7.2%**、@20 **5.0%→4.1%**。较窄名单的排序问题，不该被宽名单的汇总代替；这些是柱标差异，缺逐题证据判定是否由哪些块交换所致。
- **NDCG 读的是好证据排得多靠前。** [附录 II 第 5 页](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf#page=5)纵轴为 0–100、越高越好。NDCG 通常对更靠后的相关项打折，再用理想排序归一化；此图没写截断 K、相关性等级、增益函数或聚合口径。Gemini Text 004 的 Codebases-Vague：A→D 的 @20 失败率从 **6.9% 减到 5.6%**，NDCG 却从 **56.2 下到 54.2**；D→E 的 @20 **5.6%→5.0%**，NDCG 又**降到 50.9**；F 的 NDCG **62.5**。找齐更多块和把最有用的块排得更前，是两件可分开观测的事。

我还逐列对照三页：五图组 × 六模型 × 六配置的 **180 条**序列均满足图示失败率 @5 ≥ @10 ≥ @20。对同一个排序取不同长度的前缀，这本来就是召回不减的性质；附录与此相容，但没发布逐题候选来验证各 K 共用同一排名。即便都共享前缀，也证明不了作者在 [Conclusion](https://www.anthropic.com/research/contextual-retrieval#conclusion) 所建议的“给生成器 20 块”在答案准确率、证据引用或成本上更优。要验证后者，应固定生成器与提示词，分别测答案、引用和延迟，而不是复用 Recall 图。

## 5. 公开 Cookbook：能核算分母，但不能拿示范去填主实验

### 5.1 公开示范到底测了多少题？

两份一手快照是 [2024-09-19，64b564a，Notebook 原始 JSON](https://raw.githubusercontent.com/anthropics/claude-cookbooks/64b564a4453709c8a6359428d34f4c48939ebeb9/skills/contextual-embeddings/guide.ipynb) 与 [本次核读固定版本 5484c267，Notebook 原始 JSON](https://raw.githubusercontent.com/anthropics/claude-cookbooks/5484c267fba9131143ec5490643ad424faba18b4/capabilities/contextual-embeddings/guide.ipynb)。两版的 [evaluation_set.jsonl](https://github.com/anthropics/claude-cookbooks/blob/5484c267fba9131143ec5490643ad424faba18b4/capabilities/contextual-embeddings/data/evaluation_set.jsonl) 和 [codebase_chunks.json](https://github.com/anthropics/claude-cookbooks/blob/5484c267fba9131143ec5490643ad424faba18b4/capabilities/contextual-embeddings/data/codebase_chunks.json) 分别为相同字节。按公开文件重计：

| 可公开复查的对象 | 静态核算 |
| --- | --- |
| 查询与语料 | 248 条评测记录、246 条唯一查询文字；9 个代码库中共 90 份文件、737 个块。 |
| 每题标注 | 248 条都各标 1 份目标文件，但标 **1、2、3、4、6、7** 个目标块的题分别是 **220、14、5、6、2、1**。有 28 题多块。 |
| 标签能否回指原库 | 共 306 次目标块引用，涉及 212 个不同的 (原文档 UUID，块序号)；306 次均能在查询自带的目标文档和公开预切块库中找到相同的去首尾空白文本。 |
| 匹配按 ID 还是文本 | 代码用目标 ID 取出块，然后比对返回块的原文字符串。737 个块中有 723 段不同的去首尾空白文本；306 次目标块引用中有 9 次的文本在库内对应多个块 ID。这说明**规则可能接受同文异 ID**，不表示已发现 9 次错误召回。 |

复核办法：在 JSONL 上数行和不同的 query 值，用 golden_chunk_uuids 计每题目标数；通过 golden_documents 取出匹配 UUID 和 index 的块，再用 codebase_chunks 的 original_uuid 与 original_index 查原库。两个数据文件的 SHA256 分别为 **7186e2bed15547a2ed178134876b29e4abb206bf0394facbe61d58bf835ee073** 和 **70dbed1cb8a90a107b23742b1537051346860f841ec8b03734c1298fa4a34d46**。只记录了结构、计数和配对结果，没有公开复写语料。

示范把分数叫 **Pass@k**；[网页的 Basic RAG 评分函数](https://platform.claude.com/cookbook/capabilities-contextual-embeddings-guide#:~:text=def%20evaluate_retrieval)、混合与重排计分代码却一致实现了“逐题的命中目标块数 / 该题目标块数，再对 248 条记录平均”。如果某题的目标块完全解析不到，代码跳过计分、仍保留总题数为分母；本次文件核查没有这类缺失。由此，95.26% 不是“95.26% 的题找到了第一条正确块”：236/248≈95.16%，237/248≈95.56%，没有整数成功题数能四舍五入到 95.26%。反向核查一项更精确的历史输出：每题目标数的最小公倍数是 84，所以总平均可以换成 20,832 个等价离散单位；2024 年重排 @10 存档小数 0.9479166666666667 与 **19,747/20,832＝91/96** 相符，对应 235 又 1/12 的题分总和，不是 235 卷整题及格，也不是 19,747 个目标块。没有逐题排名，不能从精确的均值反解哪题进步、哪题掉分。

### 5.2 两版 Notebook 的输出、正文的合成方案，是三件事

正文是六 embedding 模型、多知识图组；Cookbook 演示用 **Voyage-2** 向量，在 2024 代码中指定 **claude-3-haiku-20240307** 生成补注，较新快照的调用配置写 **claude-haiku-5-5**。还存在实现差异：同日 Notebook 是原块在前、补注在后；2026 年 3 月的[提交差异](https://github.com/anthropics/claude-cookbooks/commit/5d2b123fc8f1913f9cee1ee3d9d9c13eca4b8bac)才把嵌入输入改为补注前置，与正文描述一致。新版仍有历史执行输出，不能只看顶部的模型配置就把保存的分数归给 Haiku 5.5，也不能把两版分差归给补注顺序。

示范的 Elasticsearch 部分把原文与补注放在两个文本字段上查询；向量、BM25 各取至多 150 个候选，按块 ID 合并，融合分数为 **0.8/rank(向量)＋0.2/rank(BM25)**，没出现在某一路的项不给该路分。0.8/0.2 是倒数名次的权重，不是 80% 的返回项必须来自向量。正文只公布 rank fusion 的一般步骤，没有披露可以把示范这些配置移植回主实验。更关键的是，**示范的 reranking 绕过这条混合支路**，只从上下文向量结果中拿 10K 个候选（K＝5、10、20 时分别为 50、100、200），把每个候选的原块与补注一起交给 **Cohere rerank-english-v3.0**；正文合成配置 F 是混合候选、N＝150、K＝20。这两份演示的重排不是“先跑 BM25 再叠加”的测量。

| 已发布输出，三列均为示范逐题平均召回 % | @5 | @10 | @20 |
| --- | ---: | ---: | ---: |
| 2024 及新版：纯向量基线日志 | 80.92 | 87.15 | 90.06 |
| 2024：上下文向量日志 | 86.37 | 92.81 | 93.78 |
| 2024：上下文混合日志 | 86.43 | 93.21 | 94.99 |
| 2024：上下文向量＋重排日志 | 91.24 | 94.79 | 96.30 |
| 新版：上下文向量日志 | 88.12 | 92.34 | 94.29 |
| 新版：上下文混合日志 | 88.86 | 92.31 | 95.23 |
| 新版：上下文向量＋重排日志 | 92.15 | 95.26 | 97.45 |

以上只抄表值并核对实际调用，不是新测量。2024 快照零基单元号 10、15、18、21 分别为上述四组输出；新版为 14、23、28、31。新版基线日志标题误写成 Contextual Embeddings，但调用输入是 base_db，且数值与同日的基础检索输出相同。新版收尾汇总仍把混合列写成 **86.43、93.21、94.99**，与 2024 的持久输出相同，却与新版实际保存的混合日志不符；例如 @5 若读汇总似乎从 88.12% 降至 86.43%，若读日志则升至 88.86%。[新版网页混合输出](https://platform.claude.com/cookbook/capabilities-contextual-embeddings-guide#:~:text=Pass%40%35%3A%2088.86%25)；[新版网页收尾汇总](https://platform.claude.com/cookbook/capabilities-contextual-embeddings-guide#:~:text=86.43%25)。同一收尾还把 @10 基线 87.15%→重排 95.26% 说成失败减少 47%；按其括注的 12.85%→4.74% 复算是 **8.11 个百分点 / 63.1%**，以新版上下文向量为基线 7.66%→4.74% 也只是 **38.1%**。47% 缺与这两个明示比较相符的口径，不能当作验证过的结果。

**示范与主图有已知交点，不能当独立重复。** PDF 中 BasicConfigurator 的那条完整问题，在公开示范中精确匹配一条、对应一个标注块；附录那条含糊的 IPv4 问题未精确匹配公开查询文本。示范 Voyage-2 裸向量 @20 的 1−90.06%＝9.94% 与主图同一模型 Codebases 的 9.9% 相容；其旧版和新版的补注、混合及重排输出不与主图各列严格配齐。只凭样例重合、评分单位的接近或一项数值吻合，既不能把 248 当作正文五图组的分母，也不能把其余图组的题都认定为公开。

## 6. 附录示例有助于拆机制，不提供逐题效果

附录五个例子每个都把问题、参考答案、原始目标块、生成补注分开。有些补注只提供索引词，有些复现了答案线索，也有补注把重点放到块里另一段内容。没有示例的基线排名、加补注排名和重排排名，不能用一条顺眼的补注代替性能验证。

| 例子锚点 | 原块和补注能说明什么 |
| --- | --- |
| [Codebases，PDF 6–7 页](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf#page=6) | 问 BasicConfigurator 的默认布局；原代码给出默认值和格式，补注标明 Log4cxx/C++ 日志配置与根记录器用途，但不复写格式字符串。展示检索词与最终证据可以不同。 |
| [Codebases with Vague Questions，7–8 页](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf#page=7) | 泛问如何产生 IPv4 地址向量，示范的正确证据却是仓库里的具体测试辅助函数。一段看起来有用的通用答案可能没覆盖基准指定的局部实现，目标块命中和用户需求满足要分开。 |
| [Fiction，8–9 页](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf#page=8) | 问神秘人物的姓名首字母；原块在便笺签名给出，补注也带这两个字母并关联对应情节。补注能加强这道题的答案信号，不表示输入了评测问题，也不证明其他故事的补注同样守真。 |
| [Papers，10–11 页](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf#page=10) | 问 White 对闭双曲 3-流形单射半径的结论；原块含定理，补注大多谈所在章节的映射环面及其子群。补注能定位章节，也可能突出题目不在问的那段数学。 |
| [ArXiv，11–12 页](https://assets.claude.com/5722e7658c9302d8b97a3238de1bb8e6afdf04b9.pdf#page=11) | 英文 Penn Treebank 的 clustering 实验在表注里分成 4 个噪声水平，每档 20 个模型，总计 80；同一表注的 spectral 条件是每档 5 个。补注只概括解析实验，没有复述这一计数。读原块仍是避免混淆实验条件的必要一步。 |

若要把本方法用到普通知识库，有三个可分开检验的解释：一是短注真的补回实体、时间、条件，二是纯粹让文档体裁或术语更容易匹配，三是建库时把标签侧重在少数答案句，导致对另一类问题的排序恶化。可用自造且授权的文档冻结同一批题、同一切块和模型，比较裸块、结构化标题/日期、整篇同一摘要、逐块补注；再拆开“只加到词面”与“只加到向量”。设两份虚构展馆公告均写“展期延长两周”，只在页标题区分 A 馆 2025 年春和 B 馆 2026 年秋。先看标题标签能否做到同样好，再加入同年同馆但不同展览的例子，检查逐块解释到底增加了什么。部署评估宜报告候选 Recall@150、最终 Recall@K、逐题升降、答案带原文可核引率，以及相同输入 token 预算下的响应时延。这里是从文章缺环推出的设计建议，不是作者已经验证的结论。

## 7. 成本：缓存折扣、入库总价和在线延迟分开记

[正文缓存段](https://www.anthropic.com/research/contextual-retrieval#using-prompt-caching-to-reduce-the-costs-of-contextual-retrieval)给出 **1.02 美元 / 百万原始文档 token**，设每文档 8,000 token、每块 800、每次额外说明指令 50、补注输出 100。成本主要来自反复让 Haiku 读一份文档，缓存把可复用的前缀定价降下来；这不等于“只为整个文档收费一次”。按“无重叠、每文档 10 块、原文先写一次后有 9 次读取、每次另发 850 个未缓存 token”可独立构成下面的账：

| 每百万原始文档 token 对应的用量 | 百万 token | Claude 3 Haiku 表列价格（美元 / 百万 token） |
| --- | ---: | ---: |
| 原文缓存写入，125 篇×8,000 | 1.0000 | 0.30 |
| 同文后 9 次缓存读取 | 9.0000 | 0.03 |
| 当前块＋指令，1,250 次×850 | 1.0625 | 0.25 |
| 生成补注，1,250 次×100 | 0.1250 | 1.25 |

用[当时缓存说明所列的 Haiku 价格表（官方迁移页）](https://claude.com/resources/articles/prompt-caching#:~:text=How%20we%20price%20cached%20prompts)乘加约 **0.99 美元**；若用同页给出的写入为输入价 1.25 倍、读取为输入价 0.10 倍的未四舍五入定价，则约 **0.96 美元**。量级接近，但正文未列账单明细、精确缓存读写数或标记开销，不能精确复现 1.02，也不能据这几美分就判作者错算。该报价的计量基底是原文 token，且只覆盖生成补注的步骤；不含重建索引、在线 embedding、BM25 运维、重排和最终回答。文件变更时要重新补注，应用也不一定每次命中缓存。若本例把每个 100-token 补注也送给生成器，20 块可比只送原块多约 2,000 token。

示范的**实存日志**也能核对，但口径不同。2024 版输入 token 中缓存读取占 **2,825,073 / (500,383＋341,422＋2,825,073)＝77.04%**；较新快照中是 **2,267,069 / (1,223,730＋176,079＋2,267,069)＝61.83%**。这是输入 token 的组成比例，不是“省了 77% / 62% 的全部费用”。正文小知识库段说低于 200k token（约 500 页）可以优先试整库进提示，不是经这组检索实验找到的性能分界，也要给查询与输出留窗口。迁移后的[官方缓存示例](https://claude.com/resources/articles/prompt-caching#:~:text=Chat%20with%20a%20book)显示一项 100k 缓存提示的首 token 时延 11.5 s→2.4 s，约 4.79 倍、成本下降 90%；同表 10k many-shot 情形降幅不同。这不能代替主实验的 RAG 请求延迟，也不能把“最高 90%”当作每次请求的节省。正文重排段只谈附加在线成本与时延；新版 Cookbook 的 100–200 ms、约 0.002 美元/查询是其自己的说明数字，未见正文 N＝150 配置的完整账单或延迟分布。[整库提示段](https://www.anthropic.com/research/contextual-retrieval#a-note-on-simply-using-a-longer-prompt)；[重排成本段](https://www.anthropic.com/research/contextual-retrieval#cost-and-latency-considerations)。

## 8. Cards：以后怎样引用、哪里先停

| 卡片 | 可重用陈述 | 条件或剩余限制 |
| --- | --- | --- |
| 方法 | 把文档级定位信息作为逐块预索引信号，给查询补回切块后丢掉的指称。 | 这是生成补注，不是新的原始证据；检索结果用于事实判断时应回看原块、标出出处。 |
| 核算 | Gemini Text 004 的五图组 @20 等权可重建 5.70→3.72→2.90→1.92%，和正文 5.7→3.7→2.9→1.9 一致；普通混合重排对照是 3.48%。 | 相对失败率取决于基线，不能报成生成准确率。主图无分母、逐题配对和区间，讨论系统替换要重测。 |
| 反例 | Codebases-Vague 在小 K 下可因重排退步；Gemini Text 004 @5 是 12.1→12.7%，@20 却从 5.0 降到 4.1%。 | 只能确认可见的汇总柱，不能确定具体题目和失误机制；线上先区分候选覆盖和最终排序。 |
| 口径 | 248 是 Cookbook 公共示范的查询行数；Pass@k 是带多目标块的逐题平均召回。 | 数据和代码可核查，不代表主实验所有题均已发布；已有输出亦不能代替逐题结果或新品模型实测。 |

**证据缺环。** 正文及附录没有五图组完整原题/标签、生成或人工标注规则、题数与重叠、逐题排名或消融样本共同性、随机性与误差，未披露正文实验所用块边界/重叠明细、融合参数、Cohere 具体型号、附录 NDCG 的评价配置，或端到端答案评分和测得的延迟分布。正文切块注意事项有上标 1，所读网页未能定位对应说明。公开的 Cookbook 解决了一部分实现和分母问题，但不能填这些主实验的缺环。评价上最稳妥的结论是：**此方法在公布的索引与检索条件下可以改善相关资料进入短名单的机会；应看匹配的基线、自己的 K 和证据任务再决定投入。**

原件版本便于复查：附录 II 的旧官方链接与 CDN 公开 PDF 返回同一份 12 页字节，SHA256 **24d4a563ebaa787ed82697d08642c0c216cdfc35e47e2c62aabc5926bc8b3a88**；附录 I 未加压缩参数 PNG 为 **587585fe2f311abdf30ec41f0bb5553e1858233e7213702d114abdd0869ab118**。正文按 [Methodology](https://www.anthropic.com/research/contextual-retrieval#methodology)、[Performance improvements](https://www.anthropic.com/research/contextual-retrieval#performance-improvements)、[Reranking](https://www.anthropic.com/research/contextual-retrieval#further-boosting-performance-with-reranking) 和 [Appendix I](https://www.anthropic.com/research/contextual-retrieval#appendix-i) 回查。作者和示范代码贡献以[正文末 Acknowledgments](https://www.anthropic.com/research/contextual-retrieval#:~:text=Acknowledgments)为准。
