# 引文存在、原文支持、数字抄对，是三次不同的核查

> ID: MK-20261213-LR-552
>
> Google 增量 G03 · 2026-12-01 · [Google DeepMind 首发](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/)
>
> 证据底稿：[Willmore 等，Accurate Scientific Dataset Curation with Gemini](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf)（2026-12-01，23 页）与 [Welbl、Cemgil 等，Checking Scientific Citations with Antigravity](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf)（封面 2026-11-30，14 页）。两份公开技术报告随同一发布引用，分别覆盖数据整理和引文审核；**引文实验并非只能从博客读取**。以下也对读官方演示所显示的 [Lin 等 2018 原始论文](https://www.nature.com/articles/s41598-018-21510-x)，只做公开文献证据与汇总数字静态核验。

[首发的林业截图](https://lh3.googleusercontent.com/wYzM5bncpu889G1LPuXv9syJWst6EgUUVzRzBnsn0KZh-nc6xY4o3MvOsAC9xacoVWpjHLCxyORCElVXjbDVbVi0uq8uZmdgM9PuWUydxCspphvSsA=w1440)有一个具体值 **22.9174**。找得到对应论文、把光标定位到原文、核算这个小数，三件都可以做对。但如果表头写成“这块样地的精确 GPS 纬度”，结论还是多走了一步：原文高亮的是**区域范围**，小数是取中点后才出现的表示。它体现了这次发布最有用也最容易被误解的进展：把可核验的中间环节暴露给第二位读者，比给文献打一个统一的“可信”分更有价值。

## 1｜三个核查有不同输出：链接、读数和论断，不该共用一个通过标记

| 问题 | 核验所需对象 | 通过后仍不知道什么 |
|---|---|---|
| **文献是否存在、是否是这份？** | DOI、题名、作者、年份、版本等，区分作者手稿、预印本与正式版 | 能否取得该稿正文、是否支持所引结论；未检索到也不等于作品不存在 |
| **数字是否正确且可追溯？** | 原 PDF/附表的页、行、列、脚注、单位；原读数到标准化表格的换算和舍入 | 该字段是否代表请求的对象、统计分母有无变、来源是否重复、质量如何 |
| **原文是否支持这句话？** | 引文上下文真正归属于哪份作品，所选证据及其限定条件，逐分句检查 | 支持仅限该原文说明；该研究是否高质量、是否过时、有无反向研究，都还没有回答 |

两份报告针对的是把这三种证据分开交付。**Paper Finder**负责找公开可用的正确版本及附件；**Dataset Curator**把取出的值与源位置配对；**Citation Checker**再让读者分别检查书目匹配、归属和支持。可下载正文与只核到书目须分开；受限来源应标明不可访问，不能把查无全文当作反驳或绕过访问控制。报告中的版本与发布时可用功能是历史证据，本次没有安装插件、运行代理或传出稿件。

## 2｜Dataset Curator：为何点击单元格能帮忙，又不能替代读表？

[整理报告 §§2.1–2.2、图 1–2](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=3)的真正切入点在抽取前。研究者先界定纳入对象与例外，再约定行的粒度、字段类型、单位和缺失值。例如同一地点有两个时间点，又有不同处理，不先约定“每次测量一行”还是“每个样地一行”，后面即使全部摘录正确也无法审定重复。作者系统把正文、图表、补充 PDF 或工作表拆成可保留来源的位置，抽取时同时存**标准化字段**与**原文短引**，将后者在已取得文档中重新定位。点击会显示源页或源单元格，定位失败则保留警告；可视化缩短的是从数据回到证据的距离。

有两道重要的限制：

1. **确定性针对的是位置查找，仍需核对推理。** 数字可能确实出现在高亮处，却属于另一个列头或是对照组。原始数值、角色身份、换算、区间或置信范围，任一项判断错了都能造出看似“有出处”的错记录。被复制到后来论文的同一数据也可以各自有正确来源，并不能算两次独立观测。
2. **默认核查粒度随规模变。** [报告 p.4](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=4)写明完整单元格/框定位因为有开销，自动运行的条件是 **不超过 10 个文档且不超过 100 页**；较大的批次默认只保留较轻的页级来源，完成后可选择做完整核查。[博客](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/)描述的每个点击都能回到来源，应读作系统可提供的能力，不能拿来宣布默认大批量结果的所有单元格都走过这一轮。某一字段找不到原句、全文无法取得、图需读曲线而非直接抄值，都应成为单独状态。

### 从发布截图沿回真实原文：22.9174 是什么量？

[官方截图](https://lh3.googleusercontent.com/wYzM5bncpu889G1LPuXv9syJWst6EgUUVzRzBnsn0KZh-nc6xY4o3MvOsAC9xacoVWpjHLCxyORCElVXjbDVbVi0uq8uZmdgM9PuWUydxCspphvSsA=w1440)的右侧显示第 29 行和高亮纬度字段，左侧是一次演示的 9 篇开放资料与 87 页，表里显示 41 行。本文没有这 41 行的抽取目标集、人工答案、全量导出或计时重跑，**截图行数不是准确率**。但这一个字段可以独立核算：

- **书目。** [期刊元数据](https://api.crossref.org/works/10.1038/s41598-018-21510-x)和[期刊原文](https://www.nature.com/articles/s41598-018-21510-x)对应 Lin 等，Scientific Reports **8:3070**，2018 年，DOI **10.1038/s41598-018-21510-x**。博客将此文列为界面中的真实来源，不是原文发表了该模型展示。
- **定位和运算。** [原 PDF 第 2 页，Study site](https://www.nature.com/articles/s41598-018-21510-x.pdf#page=2)给出纬度 $22^\circ50'2''$ 到 $23^\circ00'3''$N、经度 $120^\circ39'59''$ 到 $120^\circ45'2''$E。将两端都化为度，再取中点，纬度 $(22.8338889+23.0008333)/2=22.9173611$，经度 $(120.6663889+120.7505556)/2=120.7084722$；四位小数正是图示 **22.9174 / 120.7085**。这是能解释该值的变换；图没有证明代理按哪段代码得到它。保留“文中范围→读者推定的中点”与原端点比只存小数更稳妥。
- **支持范围。** 文中说的是研究地点范围，并不报告第 27–29 行各自有独立的点测量；不能以这三行重复坐标证明三个独立的实测样地位置。**同一篇原文也有需保留的冲突。** [摘要](https://www.nature.com/articles/s41598-018-21510-x.pdf#page=1)对 23 年生未疏伐林分写 **96.8 Mg C/ha**，[结果第 4 页](https://www.nature.com/articles/s41598-018-21510-x.pdf#page=4)却给 **88.1 Mg C/ha**；对中、重度两组都给 84.1、74.7。以 88.1 为分母，$84.1/88.1=95.46\%$、$74.7/88.1=84.79\%$，跟结果段 **95.5%／84.8%** 对上；以 96.8 为分母只得约 **86.9%／77.2%**，而[末段摘要式小结](https://www.nature.com/articles/s41598-018-21510-x.pdf#page=6)又把第一项写为 96.5%。因此对于本文结果段的归属句，可明确引用 88.1 及对应处理组；如果要把“23 年生未疏伐库存”作为唯一值纳入数据库，则应保留冲突待核，不能因两处都能高亮就自动合并或任选。二者还是**存量**而非每年积累率。这个矛盾是对 2018 年论文的读者复核，不是说发布截图的另一列已经做错。

## 3｜F1 的“跨基准平均”如何生成：把质量与可完成性分开

[整理报告 Table 1](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=4)每一行是不同的数据集、目标列和用来比对的人工整理。作者只纳入可取得的开放全文，超过 200 篇时取前 200 篇；三组被截到 200，共 **600/1,036 = 57.9%** 的论文槽位。按 12 行重加确为 **1,036 篇次、56,714 条金标准行**，没给可证明跨组去重的名单。最不平衡的一组只有 19 篇，却占 32,602 行，即 **1.83% 的篇次 / 57.48% 的参考行**。因此“每个基准一票”和“每篇一票”、合并所有 TP/FP/FN，回答的是不同问题；从一排 F1 也不能反解后两种，真正的整体微 F1 需要原始匹配计数。

[Appendix A Table 3](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=19)给出每组目标和真正计分的字段。原则通常是**记录一对一匹配**，并非整份论文所有列都要正确。以安全的两个例子为准：林业表定义 13 个数据字段，但评分集中在物种、国家、林龄、碳库存、测量类别及是否从生物量转换，批量另要求正确关联论文；截图的纬经度虽能被核验，不是报告里这组 F1 的主要计分列。系外行星表区分已证实发现与候选，评分只核指定字段、批量关联来源，不把早期候选记录塞进表。重复抄同一条记录，即使两条都被查到，一对一匹配也只允许一条作为该目标的命中；多给或漏给会改变精确率与召回率。作者完全按结构化字段和容差评分，不是 LLM 主观“看起来正确”；但字段映射、容差和人工表本身仍需审读。报告也承认有金标准拼写与记录错误，能确认并有领域人力才修正，由此不能将“未匹配”全归于模型捏造。

[Table 2](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=5)保留了不同系统：六种 Gemini 使用 Antigravity SDK v0.1.20，Claude Fable 5.2 使用 Claude Code v2.1.296，GPT-6.2 Astra 使用 Codex v0.154.0；可设推理强度者作者设 high。单论文是给定一份一份要求整理再聚合；批量是每基准给定一份**完整论文列表**，不是让模型自由从网络找齐整个领域。因此此处对比模型、框架和提示组合，不能把跨厂差全归给模型；两个模式也都不是检索召回的定标。

### 重算图 3A/C：单组缺项足以改变“这项技能提升了多少”

以下从[图 3C 原图](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=6)逐格转写两位小数的 F1，按同一模型同组做平均；与原图大致吻合。只保留有记录的组和把缺项纳入全部任务评价是两套分母。

| 批量模型 | 无／有技能，图上宏均值（0–1） | 共同完成组：读图重算无→有 | 补齐情况与解释 |
|---|---:|---:|---|
| Gemini 4 Neon | 0.61／0.63 | 11 组，**0.6064 → 0.6136**（+0.0073） | 原先缺 1 组，有技能该格 0.82；其加入后，把有技能均值从 0.6136 抬到 **0.6308** |
| GPT-6.2 Astra | 0.60／0.59 | 11 组，**0.5973 → 0.5864**（−0.0109） | 原先缺另 1 组，有技能该格 0.61；12 组重新加权为 **0.5883** |
| Gemini 4 Argon | 0.62／0.57 | 12 组，**0.6225 → 0.5667**（−0.0558） | 图面 3 升、1 平、8 降；下降不靠缺项解释 |
| Gemini 4 Carbon | 0.66／0.65 | 12 组，**0.6625 → 0.6492** | 4 升、4 平、4 降；结果差异与新增的人工核对功能分开 |
| Claude Fable 5.2 | 0.68／0.65 | 12 组，**0.6775 → 0.6533** | 图面同样显示有技能 0.65；不能从这个精度判 Carbon 独占第一 |

Neon 的 11 组对比是 $6.67/11$ 对 $(7.57-0.82)/11$；这一点先于任何统计推断。原来的 0.61→0.63 同时包含同题质量与新增有结果那组，否则容易把覆盖率改善误写成分数单项改善。两组未输出的情形作者记录为拒答；此处只在覆盖率计数中单列，不从结果提炼绕过办法。转写数有舍入误差，0.0073 是近似，小于单格四舍五入误差在差值里可能累积的范围；也没有每次运行误差和同题配对置信区间，不足以声称 Neon 同组显著获益。对必须交付全部数据的使用者，另报 **有结果 11/12 vs 12/12**，可以预先定义缺项记零的服务 KPI，但这不是作者原来的抽取 F1。

[图 3B](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=6)的另一条信息常被忽略：带技能的 3.5 Flash 从单篇 **0.54** 降到批量 **0.12**，差 **0.42 个 F1 单位**；带技能 Carbon **0.70→0.65**，差 0.05；Fable **0.68→0.65**，差 0.03。不同运行模式对较弱系统的影响可能远大于给同型号加一个技能。带技能与不带的方向在诸多组并不一致：例如同样 **200 篇**，Carbon 带技能在现代天文目录的显示值是 **0.91**，在农业管理数据上只有 **0.12**。控制篇数不足以控制附件可达性、标签歧义或任务粒度；这些是作者追踪错误时看到的可能机制，不是随机干预得出的贡献百分比。

### 成本表的价格恰好不跟 token 数同序

[图 4 A–C](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=8)对应的是 2026-12-01 标准 API 价折算的 token 成本，计输入、缓存读写、推理与输出，不含框架软件、机器、自动评分或人工复核。带技能 Carbon **\$1.05/篇** 与 Fable **\$1.71/篇**在图上同为 0.65；不带时 Fable 则约 **0.68/\$1.30**，Carbon **0.66/\$1.19**。带技能 Neon 的 **\$0.38/篇**约是带技能 Carbon 的 **36.2%**，相差约 0.02 的宏 F1；这是当时的组均图，不是当前账单、点击一次的固定价格或直接乘未来所有论文的成本预测。图中 Carbon 用量由 **1.31M → 1.65M token/篇**，价格却由 **\$1.19 → \$1.05**；总 token 数不是单价相同的计费单位，缓存与其他类别的成本结构会变，图形不披露每个波动的因果分解。若改用系统完成率或实际复核人时选方案，排序仍可能变，报告没有足够的数据重算总拥有成本。

### 农业案例给出人工互补线索，不是又一次全基准验证

[整理报告 §3.3 与图 5A](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=9)是六篇留出的作物研究的双读场景，四位领域专家参与，每篇各两轮独立整理，作者估计约 **382 人时**；合并参考时每篇保留一份人工记录作比较。它不是“机器人 382 人时对照”或随机省时实验。图 5A 中 Gemini 3.8 Flash **P 0.78 / R 0.89 / F1 0.82**，Carbon **0.66 / 0.91 / 0.74**，人工 R1/R2 **0.66 / 0.66 / 0.60**，图的纵轴是每篇均值。对两个已经平均的 0.66 取调和平均仍为 0.66，并不应等于“每篇 F1 再平均”的 0.60。小样本中 Carbon 召回最高、F1 不最高，和主基准的宏排序也不能互换。作者复核某张表中机器抓齐 25 行、人工轮次只留 10 行，说明人工参考会漏、模型也会将证据较弱的条目多收。后续候选整理只是提假说，使用的一个输入亦未公开；图 5B 并无随后实验结果或独立复现。这里不把作物分析的后续操作或敏感数据当成可复制工作流，只保留证据分层。[图 5](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=10)。

## 4｜Citation Checker：报告里的三个分数分别在什么集合上测？

[引文报告图 2 与系统段](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=5)是五段，而非一次搜索后直接判真伪。先解析文档中的引文位置和书目元数据；再以文献索引、网页结果和字段细比区分确切匹配、细小漂移和重大不符；只有已匹配的且确有可检查归属的项目，才在有取得权限的情况下进入全文重建；随后判定归属论断是否被对应原文逻辑支持，最后校验结构、展示双方上下文。**DOI 查到后来正式版不代表某一版已有同一结果**。核验若需要全文而得不到，保留“无全文”，不把摘要代替全文审查。

其中两个机制直接服务于可复查性。[引文报告 pp.5–6](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=6)先把复合句拆成含条件的可核对论断，保留引用者自己的解释与术语背景不过度转嫁给被引论文；再让模型选被引文档中的句子坐标，最终由确定性步骤从源文节取原句。坐标可取回和逻辑支持是两回事；一条句子确实包含关键词，不表示足以支持“在所有体系里都成立”。系统将**包含任何未获支持、互相矛盾或只部分支持的承重子项**归到 inconclusive；缺全文另有 NO_FULLTEXT。两者都不应自动被写成“事实为假”。如果两份论文在同一句后并列，各自是否只支撑某一部分也应分开。报告图 3 的自造例展示了邻近引文须分归属，但不是一项综合可靠性实验。[图 3](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=9)。

| 要测的不是同一项 | 原实验选样、阈值与对照 | 报告数值（不是本文重跑） |
|---|---|---|
| **书目重大不符**：网页与索引匹配能识别多少有问题条目？ | 17 篇稿件、969 条参考，其中 74 条重大不符、895 条可接受（包括小差异）。同一批 17 篇各运行 5 次，非 85 篇独立论文。[引文报告 pp.7–8](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=8) | Argon：精确率 **90.2% ±0.7%**、召回率 **70.1% ±1.8%**、F1 **78.9% ±1.0%**。正类是重大问题，不是“能搜到的文献” |
| **ACI：从引用者的上下文认出什么是明确归属于被引论文的论断** | 从 OpenAlex 学科类别约均匀抽 200 个开放引文上下文；人工修订初始提取并容许弃注，最后 **402** 个论断点（**265** 明确、**137** 模糊），多数由一人标注、有一部分共识复核。[pp.8–9](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=9) | Carbon **74.1% / 90.8% / 89.1%**（precision / recall / 在**引用者原文**中的 groundedness）；3.8 Flash **70.6% / 81.6% / 90.4%** |
| **支持判定：在给出待判论断和匹配材料的条件下判支持** | 另有 **200 个已标注论断例**，正负大致平衡；其中 50 个双人盲独立判定，作者报约 85% 一致。无法标注的例可退出，对复合论断采用全要素门槛。[pp.9–10](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=10) | Carbon **95.1%** precision、**76.2%** recall、**84.6%** F1、**86.0%** accuracy；3.8 Flash **96.0%**、**72.3%**、**82.5%** F1 |

有三个很影响读法的细节：

- **重大不符的金标准不是全人工双盲。** 两个预判系统都会说“存在”时不再送人工；分歧和双双判缺的交人工，总共约 **250/969**。预判之一也用了文献索引和属性比较，与新流程共享部分信号；它可能漏掉双方同时接受的错配，但没有送检数据可估方向或幅度。74 条正类的 **7.64%**是这份人为加难集合的比例，不是学界普遍错误率。“全部判存在”可有 **92.36%** 的选样表观 accuracy，却找不到一条重大错误。作者选择给 precision 和 recall 正是在避免这个陷阱。[报告 p.7](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=7)。
- **ACI 的两侧并非用同一标签边界。** Precision 查模型明确归属的点是否得到人工全体归属点支持（含模糊点），recall 查人工明确归属点是否出现在模型所有预测；groundedness 另向**引用者原稿**追溯，而不是向被引论文求证。条目间的“支持”又由 NLI 判定，而不是字符串交集或另一组全部专家裁决。Carbon 对明确金标准点的召回更高，但在引用者原稿的 groundedness 反低 **1.3 个百分点**；多抓未必比少抓更忠实。[报告 p.9](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=9)所说的抽取能力和裁判质量必须一起记。
- **95.1% 只描述被判为支持的那一类里有多少确实支持。** 它不覆盖丢失于书目匹配、没被提取、取不到原文、或没有人工标准的论断。85% 人类一致来自 50 个双注例，86% 模型准确率来自 200 个被选例，两项分母并不一样；作者说接近该一致水平，不能再扩写成“已经达到或超过所有领域专家”。训练集是否包含相同证据、各领域及转写质量长尾上的表现，都没有完整披露。[报告 p.10](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=10)。

## 5｜两个可以复算、却不该拿来编造整数台账的地方

**书目试验：指标对得上，样本年份不能擅自裁决。** [12 月 1 日博客](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/)将 9 篇对照写作已发的 **ICLR 2026**；[11 月 30 日署期技术报告 p.7](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=7)写 17 篇源于 OpenReview 的 **ICLR 2025**，其中 8 篇被第三方标记并遭拒。两处人数、总条数和分数一致，不等于出处一致。第三方 [GPTZero 的公开 ICLR 2026 说明](https://www.gptzero.me/news/iclr-2026/)只能确认它就该届发过筛查报告，不能证明作者这 17 篇具体名单和取样过程。未见公告附稿件标识及版本，因此保留**队列年份未决**，不把两种文字合成为一个已复核事实，也不把作者的学术诚信评判扩到未标注对象。

两项中心值的调和平均
$2(0.902)(0.701)/(0.902+0.701)=0.78890$，可回到报告的 **78.9% F1**；但不是每次恰好抓住多少条的证明。若是单次对全部 74 个重大问题直接汇总，51/74=68.9%、52/74=70.3%，没有一个整数直接四舍五入成 **70.1%**；就连假设五次均完整且等权合在一起，70.1% 的一位小数区间对应 $[259.185,259.555)$ 个正例命中，也没有整数。报告写明五次，但没交逐次分母、按篇还是按轮平均、缺项处理和 ± 是标准差、标准误还是区间。中心值可能来自别的聚合口径，不能因此判作者的评估错误，正确写法也不是给出“恰好发现 52 条”。实际适用还取决于疑难引用在目标语料中的比例、版本习惯和有全文的覆盖。

**支持判定：在恰当的前提下，可以找到一个与公布数字完全一致的矩阵。** 假设 200 个例全部各判一次、支持为正类、三项指标都是同一个二元混淆矩阵并四舍五入到一位小数。枚举整数四格并要求总数 200，唯一相合的是：

| 条件复原，不是作者发布的逐例结果 | 真实支持 | 真实不支持 |
|---|---:|---:|
| 判为支持 | 77 | 4 |
| 未判为支持 | 24 | 95 |

由它得 $77/81=95.06\%$、$77/101=76.24\%$、$(77+95)/200=86.0\%$，F1 $154/(154+4+24)=84.62\%$。这解释“精确率 95.1%”与“还可能漏掉约四分之一的支持论断”并不矛盾；它与作者口述的近乎均衡正负也相合。[原公开指标](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=10)。但作者没有给四格、逐项标签和单独 inconclusive 或无全文处置。若报告用了平均分、重复评分或针对某类排除，矩阵就不代表实际计数。也不能用这一组的 $76.2\%$ 乘另一集合 ACI 的 $90.8\%$ 得到全篇有效比例：链式相乘要求**同一个可追踪样本轴**上的条件通过率，两份表没有可用于连接的判例轨迹。

## 6｜怎么把结果用在 PaperMods，而不把可点击性误写成结论可信？

本文最值得迁移的是**结构化交接**：复核者能分辨一条话哪一步成立、哪一步仍没证据。

1. **一个来源标识可以挂多份版本，但每条证据对具体版本负责。** 至少留稳定标识、版次和原始页/表/行列。辅助来源、引用者和真正提供数据的研究不是同一个实体。共用队列、重复分析或复制的表，多条引用仍要挂同一个数据簇，不能累计为多份独立证据。
2. **一个字段保留三层表示。** 原短引和单位；标准化值及变换沿革（包括是否推定、取中点、绝对/相对转换）；适用时保留独立样本单位、分母、时间、对照和限制。若有林业原文那类冲突，把两个来源位置并列，订出哪个用途可引用哪一处；不要覆盖另一个数值。
3. **一个主张明确状态和补证条件。** 分开记录“书目匹配”“有整篇材料”“确为当前引用的原意”“充分支持”“研究可否外推”。可用状态包括已定位但未复算、支持但范围窄、没有原文、证据冲突或待领域复核。不能把自动路径的停止写成验证失败或已证实错误。

若评估系统是否真省时间，最有判别力的不是再看一个截图，而是同样的开放文献与任务定义，保留全链路分母，对一小组高影响论断与数据抽样复核。报告每篇有多少条预定义目标、命中多少参考作品、有全文并进入判定多少、在哪个环节弃权、自动结果中多少经人工纠正。还要记录人工校对用时，而不仅是模型的 API 价或答复等待时间。可以按“无可取得全文”“表格转载”“文字能支持数值但不支持结论”“单位与分母易混”分层，保留吻合与难例；这只需要公开材料和合成对照，不需要让代理主动访问任何私密稿件。**一个第二读者能否仅据证据包重建甚至推翻同一条判断，比一次成功演示更能说明这条工作流值不值得采用。**

### 可复用证据卡

| 卡 | 已核实的内容 | 下游引用不得省略 |
|---|---|---|
| **位置与变换** | [原截图](https://lh3.googleusercontent.com/wYzM5bncpu889G1LPuXv9syJWst6EgUUVzRzBnsn0KZh-nc6xY4o3MvOsAC9xacoVWpjHLCxyORCElVXjbDVbVi0uq8uZmdgM9PuWUydxCspphvSsA=w1440)与 [Lin 原 PDF p.2](https://www.nature.com/articles/s41598-018-21510-x.pdf#page=2)的两个区间中点同图上值，且 [摘要](https://www.nature.com/articles/s41598-018-21510-x.pdf#page=1)与[结果段](https://www.nature.com/articles/s41598-018-21510-x.pdf#page=4)内部有存量数值差 | 位置相符不证明所取值是点测量或全篇数字一致 |
| **整理质量** | [Table 1](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=4)和 [图 3C](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=6)重算数据规模和共同完成 F1；[图 4](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=8)为历史 API 成本组合 | 定义好评分字段与分母，未输出不能悄悄移走，训练或文献检索覆盖未由 F1 评定 |
| **书目匹配** | [报告 pp.7–8](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=7)与[博客](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/)关键数值一致，但对照来源年份不齐，金标准混合自动标注和人工折返 | 重大不符不是不存在的全部，5 次跑同 17 篇不是样本扩增；不造队列名单 |
| **论断归属与支持** | [ACI 与支持评测 pp.8–10](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=9)、[原表述](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf#page=10)；200 例矩阵为读者在条件下的独立复算 | 引用者语句、被引全文、规则抽取范围分开，不能从条件性能外推全稿可靠性 |
| **案例用途** | 林业原图有交互溯源；作物小样本[图 5](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf#page=10)有性能与人类分歧对照 | 真实作业有演示价值，但非全量专家验收，更没有在本文中证明新科学结论或普遍节省某个固定比例 |

**材料与方法。** 按 PaperMods 0.5.6 Understand / Audit / Cards 阅读公开首发、两份作者报告及相关方法/附录，实际核看整理报告图 3–5A 与博客的林业界面；可人工转录的格与源数做独立算术校验。覆盖包括出版身份、结构化抽取与来源验证机制、完整指标的报告范围和已知数据缺口。没有复现基准、运行代理或安装工具，没有访问私密稿件，未展开原件的生物操作或自动执行流程，也未将报告中示意性的科学主张当实验结果。
