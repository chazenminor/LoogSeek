# CodeGemma 与 RecurrentGemma（Gemma 家族新增代码与循环变体）/ CodeGemma and RecurrentGemma

> ID: MK-20261123-LR-405 · 原始报道：2024-04-09 · 本次：逐篇精读返工
> 来源：[Google 首发](https://developers.googleblog.com/en/gemma-family-expands-with-models-tailored-for-developers-and-researchers/) · [CodeGemma 技术报告 v2](https://arxiv.org/pdf/2406.11409v2) · [DeepMind 当日 RecurrentGemma 报告](https://storage.googleapis.com/deepmind-media/gemma/recurrentgemma-report.pdf) · [RecurrentGemma 技术报告 v2](https://arxiv.org/pdf/2404.07839v2) · [Griffin 论文](https://arxiv.org/pdf/2402.19427v1)

## 1. 一次首发，两条互不替代的技术路线

这次发布最值得读的地方，是 Google 对同一代小模型提出了两种不同的约束：**CodeGemma 问「给定一个代码缺口，怎样让模型学会用右侧和跨文件线索补回来？」；RecurrentGemma 问「生成下一个 token 时，有多少历史必须逐 token 保留和重新读取？」** 前者改变模型看到的样本、目标和后训练，不换首代 Gemma 的 Transformer；后者改变时间混合与解码缓存，从头预训练一个 Griffin 模型。首发没做两者的交叉对照。CodeGemma 的填充耗时、RecurrentGemma 的最大解码吞吐、Gemma 1.1 的对话偏好，不能放进同一张「谁更快、更强」的排行榜。

| 今天复盘时要分开的事件 | 一手来源里的对应内容 |
|---|---|
| 2024-04-09：Google 同文发布两个系列 | CodeGemma v1.0 是 2B PT、7B PT、7B IT 三个检查点；RecurrentGemma 当日论文是 2B PT、2B IT，吞吐图对 Gemma-2B。首发文一起谈 Gemma 1.1，官方版本日志另记其 04-05，不能和后来的 CodeGemma 1.1 混同。 |
| 04-11：RecurrentGemma arXiv v1 | 仍只有 2B，PDF 页眉为 04-12。表 2 把基座 Gemma-2B 的平均从当日 PDF 的 44.9 改为 45.0，18 个任务显示值不变。 |
| 05-03：CodeGemma v1.1 | 只新增 2B PT 和 7B IT 的 1.1 检查点；没有发布「7B PT 1.1」。 |
| 06-11：RecurrentGemma 9B | Google 版本日志记载的 9B 模型发布日期，比技术报告 v2 早两个多月。不是 04-09 首发，也不是 08-28 才首次放权重。 |
| 06-17 / 06-19：CodeGemma arXiv v1 / v2 | PDF 页眉 05-08，已覆盖 05-03 的检查点；arXiv 记 v2 为元数据更新，正文 pp.1–7 抽取对照没有表图数据变化。首发文的短链接今天跳到 arXiv，不能据此认定 6 月的 PDF 在首发日已存在。 |
| 08-28：RecurrentGemma arXiv v2 | 页眉 08-29；增补 9B 的结构、自动评测、吞吐与安全结果。新版表 5 将旧版的 Gemma 1.1 2B IT 行换成 RecurrentGemma 9B IT；同日附近的架构解说是补充来源。仍不是 Gemma 2 9B。 |

来源：[Google 官方版本日志](https://gemma.ai/models/releases/) · [CodeGemma 提交记录](https://arxiv.org/abs/2406.11409) · [RecurrentGemma 提交记录](https://arxiv.org/abs/2404.07839) · [RecurrentGemma arXiv v1 原版](https://arxiv.org/pdf/2404.07839v1) · [八月 Griffin 架构解说](https://developers.googleblog.com/en/gemma-explained-recurrentgemma-architecture/)。

**阅读与证据口径。** 按 PaperMods 的 Understand → Audit → Cards 要求组织判断，但交付为完整精读，不以卡片替代论证。读了首发正文和两块原始图，CodeGemma v2 11 页（含 4 图、5 表、署名和参考文献），RecurrentGemma 当日版、arXiv v1、v2 分别 6、6、5 页（没有另列的实验附录）。Griffin 的 §2–6、附录 A、D–H 及源论文图表作为机制和反例的补充，不视为发行检查点的实测。下文的**作者报告**、**独立核算**（公开原始数据计数、分数和图元重建）、**读者推断**（机制或设计判断）分开标记。未运行任何模型、基准样本代码或内部测试。

## 2. CodeGemma 理解篇：教一个从左往右生成的模型完成中间

### 2.1 缺口不是续写的尾巴：为什么要动训练分布

普通代码续写把已知左文送给模型，预测接下来的 token。在 IDE 中，缺口右侧常有返回语句、变量用法、类型约束或等着实现的断言；看见它们会改变哪一种中间实现才合理。填空目标 FIM（Fill-in-the-Middle）把旧文本分成前缀 P、中段 M、后缀 S，让 M 在序列上最后出现，同一个因果语言模型就能学以 P 和 S 为条件生成 M。报告给出 P–S–M 和 S–P–M 两种排列；二者都改变训练样本的顺序，**不要求模型内部改成双向注意力**。图 2 是多文件 PSM 格式的 HumanEval 示例，图 4 给最小推理格式；前缀、后缀、中段标记加文件分隔符定义了边界。文件路径可选，作者建议保留；终止位置和换行属于评测协议，不只是界面格式。发布方模型卡补充两种排列约 50:50，还提到将右侧切口放在较自然的语法位置，但没有公开切分算法或比较切分法的消融。来源：[CodeGemma 图 1–2、表 1、图 4](https://arxiv.org/pdf/2406.11409v2#page=2) · [Google CodeGemma 模型卡](https://huggingface.co/google/codegemma-7b#training-data-processing) · [Bavarian 等 FIM 原论文](https://arxiv.org/abs/2207.14255) · [InCoder 原论文](https://arxiv.org/abs/2204.05999)。

**作者报告的谱系。** 从已有的 Gemma 2B/7B PT 继续训练，沿用首代 Gemma 的解码器和约 8K token 上下文。v1.0 专门化阶段报告约 500B 额外 tokens（指继续预训练，7B IT 继承 7B PT，不另加一轮 500B）；2B PT v1.1 的报告值是 1T，不将二者相加，也不称为整套 Gemma 基础训练用量。Gemma 基座报告另列 2B 3T、7B 6T。报告的「2B 用 100% 代码，7B 用 80% 代码/20% 自然语言」讲的是**语料混合**；「大多数 PT FIM 率 80%，2B v1.1 为 90%」讲的是**对样本施加的目标变换**。图 1 的「100% Code Infilling」「80% Code Infilling」是谱系节点的简写，不能读成 2B 的每一个训练目标都一定是填空，或把 7B 的两个 80% 当成同一个百分比。没有足够信息算具体 FIM token 总数。来源：[CodeGemma §2 与图 1](https://arxiv.org/pdf/2406.11409v2#page=1) · [首代 Gemma v4，表 1–2、预训练节](https://arxiv.org/pdf/2403.08295v4#page=3) · [首发合作方核对 8K 上下文](https://huggingface.co/blog/codegemma#introducing-codegemma)。

### 2.2 训练上下文有多像一个仓库，决定模型有哪些可用线索

报告把同一仓库内更相关的文件靠近打包。第一条启发式从文件开头的 imports 提取依赖，再做仓库路径后缀匹配；为排序先以边的重要性启发式拆环，之后用图中距离和拓扑约束安排文件，平局用字典序。未被图覆盖的文件走词法后备策略，把测试尽量放近对应实现。这个设计在固定上下文长下提升**输入中存在相关信息**的机会，并没有在推理中引入仓库搜索器，也没有保证依赖递归可见。动态导入、生成文件、非标准路径、超长项目和多语言依赖都可能漏掉。报告 §4.1.2 描述内部跨文件遮盖并复跑测试、以及实时编辑环境中的比较；未公布这些实验的样本数、选择流程、命中或采用率、配对时间分布、可回放题目或独立对照。近期开放仓库与训练可能重叠是作者改用内部集的理由，不是内部集已被证明无泄漏的证据。DeepSeek 原报告有拆掉仓库级预训练的对照，但不能借作 CodeGemma 自己的多文件打包效应。来源：[CodeGemma 多文件打包、真实环境评价](https://arxiv.org/pdf/2406.11409v2#page=2) · [DeepSeek-Coder §4.3](https://arxiv.org/html/2401.14196v2#S4.SS3)。

7B IT 是再做代码 SFT（监督微调）和 RLHF（人类反馈强化学习）。数学部分用 MATH、GSM8K、MathQA 加程序构造的代数题；代码部分借 OSS-Instruct 思路生成自包含问答，由模型再筛正确性与有用性，用于 SFT/RLHF 数据。v1.1 同时更改 Gemma 1.1 路线的强化学习算法及合成数据办法。作者说这些数学训练实验提升代码生成，但没有发表「去掉数学数据」「只换 RLHF」「只换合成数据」的同预算对照。方法节出现训练用 MATH、GSM8K 的名称，结果节也用同名基准：熟悉题型和测试题泄漏是不同问题，论文没有足够分割、去污染和逐题记录让读者核验两者的界线，不宜自行认定污染，也不宜将过滤声明当成已有证明。来源：[CodeGemma §3、表 5](https://arxiv.org/pdf/2406.11409v2#page=3)。

## 3. CodeGemma 证据篇：补洞、写整段、解释代码要各自验收

### 3.1 首发图与技术报告表 2：两个轴、两种题集、同一个时间单位

[Google 首发 FIM 图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image3.original_WM9Avc6.jpg) 有 10 个模型行：逐格和 [CodeGemma v2 表 2](https://arxiv.org/pdf/2406.11409v2#page=7) 比，38 个有值单元一一相同，Code Llama 的两个时间均为空。后表加了 CodeGemma 2B 1.1、7B-IT 1.1、CodeQwen 1.5；这三行不属于首发图。表的 **Time (s) 是跑完整个题集的总秒数**，不是毫秒，也不是单条 IDE 的首 token 延迟。报告给定 Transformers 实现、GCE g2-standard-4、bfloat16、batch=1，并以对每个任务取 128-token 续段作为计时条件。单行计时分母 1,033，连续跨行区段 5,815；不同任务集的秒数不能直接相除当跨任务时延。分词器、终止、执行栈和渲染延迟会改变真实体验，原表没有端到端 IDE P95 数据。

| 检查点 | 单行：报告性能｜总秒 | 多行：报告性能｜总秒 | 每题秒，单／多（总秒除题数） |
|---|---:|---:|---:|
| CodeGemma 2B PT v1.0 | 78.41%｜543 | 51.44%｜8,479 | 0.526／1.458 |
| CodeGemma 2B PT v1.1 | 79.28%｜771 | 50.99%｜9,372 | 0.746／1.612 |
| DeepSeek Coder（2B 档，PT 行） | 79.96%｜990 | 50.95%｜13,138 | 0.958／2.259 |
| DeepSeek Coder Instruct（2B 档） | 81.41%｜5,632 | 37.35%｜31,505 | 5.452／5.418 |
| StarCoder2（2B 档，表内分组） | 77.44%｜3,665 | 47.65%｜20,629 | 3.548／3.548 |
| CodeGemma 7B PT v1.0 | 76.09%｜1,505 | 58.44%｜22,896 | 1.457／3.937 |
| CodeGemma 7B IT v1.0 | 68.25%｜8,330 | 20.05%｜49,438 | 8.064／8.502 |
| CodeGemma 7B IT v1.1 | 77.44%｜7,579 | 23.66%｜46,888 | 7.337／8.063 |
| DeepSeek Coder（7B 档，PT 行） | 85.87%｜1,559 | 63.20%｜22,387 | 1.509／3.850 |
| DeepSeek Coder Instruct（7B 档） | 86.45%｜9,500 | 58.01%｜53,498 | 9.197／9.200 |
| StarCoder2（7B 档） | 81.03%｜8,080 | 53.21%｜45,459 | 7.822／7.818 |
| CodeQwen 1.5（仅后表） | 32.72%｜7,046 | 13.33%｜41,345 | 6.821／7.110 |
| Code Llama（外引） | 74.10%｜— | 48.20%｜— | — |

表内保留作者分组名，「2B 档」不保证每个外部检查点恰有 2B 参数。Code Llama 两个性能值可追到 [Meta 报告表 14](https://arxiv.org/html/2308.12950#A5)：7B、长上下文微调后的 PSM、贪心解码，原表只到一位小数；不列同机耗时，不能视作 CodeGemma 组的同机复跑。

**独立核算。** CodeGemma 2B v1.0 对表中小档位 DeepSeek PT，跑单行／多行分别少花 45.15%／35.46% 时间（同任务工作量对应 1.82×／1.55×），但单行性能低 1.55 个百分点，多行高 0.49 点。7B PT 对 7B 档 DeepSeek PT，单行少花 3.46%、性能低 9.78 点；多行反而多花 2.27%、性能低 4.76 点。因此「近两倍」只适合带上小档位与计时条件，推不及整个系列。把同一形态匹配到新旧版，2B v1.1 单行 +0.87 点、总时间 +41.99%；多行 −0.45 点、总时间 +10.53%。所以在此多行测试中 v1.0 同时更快且分数更高；v1.1 的价值还要看独立的整函数生成。7B PT→IT v1.0 多行 58.44→20.05（−38.39 点），IT v1.1 恢复到 23.66，仍低 34.78 点；同一个分支的另一任务却进步。这个现象与指令训练改变输出分布相容，但没有 SFT-only／RLHF-only 和相同终止行为的实验，不足以给 RLHF 定责。

### 3.2 公布的分母背后：这两个 FIM 题集并不独立

**独立核算（静态原始数据，无运行模型）。** 我读取 [OpenAI 单行 gzip](https://raw.githubusercontent.com/openai/human-eval-infilling/master/data/HumanEval-SingleLineInfilling.jsonl.gz)、[OpenAI 多行 gzip](https://raw.githubusercontent.com/openai/human-eval-infilling/master/data/HumanEval-MultiLineInfilling.jsonl.gz)，分别数出 1,033 和 5,815 个唯一 task_id。按母题 ID 分组，两套都是 [公开 HumanEval 的 164 个 Python 母题](https://github.com/openai/human-eval/blob/master/data/HumanEval.jsonl.gz)。逐项匹配前后文、参考答案、入口和测试字段，**多行题集里 1,033 个单行跨度与单行题集同 ID 位置逐字段相同；真正额外的长度 ≥2 的区间有 4,782 个**。若某母题有 n 个候选行，连续区间数为 n(n+1)/2，1 行包括在内。母题 81 有 29 行，对单行表贡献 29/1,033（2.81%），对多行表贡献 435/5,815（7.48%），远比平均的 1/164 重。两套聚合既有样本重叠，同母题变体的误差也相关，不宜把 6,848 当成独立题数来算差异显著性。报告表 2 用该命名和相同题数；没有逐条模型输出可以确认作者是否改过题。来源：[OpenAI 数据定位和基准说明](https://github.com/openai/human-eval-infilling/blob/master/human_eval_infilling/data.py#L7-L15) · [CodeGemma 表 2](https://arxiv.org/pdf/2406.11409v2#page=7)。

**独立核算（兼容性，非原始模型通过数）。** 除外引的 Code Llama 外，表 2 余下 24/24 个性能单元都能由各集合分母上的整数通过数四舍五入得到。例如 CodeGemma 2B v1.0 是 810/1,033 和 2,991/5,815，v1.1 是 819/1,033 和 2,965/5,815；7B PT 多行可对应 3,398/5,815，IT v1.0 对应 1,166/5,815，IT v1.1 对应 1,376/5,815。与每题一个等权二元结果相容，不证明生成温度、停止规则、每题的候选数或两版各在哪些题上翻转。也不能用「多行总通过数 − 单行总通过数」倒推出多行新增区间上的通过数：单行跨度虽相同，两套运行未公开逐题一致性。

### 3.3 整函数生成与多语言：把同名 benchmark 里的分母拆开

[CodeGemma 表 3](https://arxiv.org/pdf/2406.11409v2#page=4) 报告的是 Python 生成，不是上面的 FIM。7 行的 HumanEval 主表和 MBPP 主表如下：

| 模型 | HumanEval | MBPP |
|---|---:|---:|
| Gemma 2B PT | 22.0% | 29.2% |
| CodeGemma 2B PT | 31.1% | 43.6% |
| CodeGemma 2B PT 1.1 | 37.8% | 49.2% |
| Gemma 7B PT | 32.3% | 44.4% |
| CodeGemma 7B PT | 44.5% | 56.2% |
| CodeGemma 7B IT | 56.1% | 54.2% |
| CodeGemma 7B IT 1.1 | 60.4% | 55.2% |

同规模 PT 的方向一致：2B 相对基座 +9.1/+14.4 点，7B +12.2/+11.8 点。7B PT→IT v1.0，HumanEval +11.6 点，而 MBPP −2.0 点，IT 1.1 的 MBPP 仍比 7B PT 低 1.0 点（按论文）。原始 HumanEval 164 条，我计数为 164 个唯一问题；7 个百分比在等权每题二元假设下恰可对应 36、51、62、53、73、92、99 个通过。MBPP 官方 [Austin 等论文 §2.1](https://arxiv.org/abs/2108.07732) 与 [原始记录](https://raw.githubusercontent.com/google-research/google-research/master/mbpp/mbpp.jsonl) 都是 974 个母题，官方原实验保留 500 道作为 test；7 个 CodeGemma 表值都与 N=500 的整数结果相容。两处重算都是兼容性检查，**未拿到这个表的实际采样、停止规则、逐题通过数和明列的评测配置**；不能把基座报告里的 3-shot 默认继承给所有 CodeGemma 行。特别是 **7B IT 1.1 的 MBPP，论文 55.2%，发布方的 [7B IT 1.1 卡](https://huggingface.co/google/codegemma-1.1-7b-it#coding-benchmarks) 与 [2B 1.1 卡](https://huggingface.co/google/codegemma-1.1-2b#coding-benchmarks) 均是 55.6%**。两者不能用同一显示精度的四舍五入互相推出；缺逐题记录，不合并，也不把后来的卡倒填到论文表。

[表 4、BabelCode](https://arxiv.org/pdf/2406.11409v2#page=7) 是翻译后再用语言对应测试校验，下面保留八行而不是七行。每格为 BC-HumanEval／BC-MBPP，两边都是百分数，各自用于同表对照：

| 语言（报告用名） | 2B PT | 2B PT 1.1 | 7B PT | 7B IT | 7B IT 1.1 |
|---|---:|---:|---:|---:|---:|
| C/C++ | 24.2/47.1 | 19.9/38.9 | 32.9/53.8 | 42.2/56.7 | 46.6/63.5 |
| C# | 10.6/28.7 | 26.1/45.3 | 22.4/32.5 | 26.7/41.2 | 54.7/62.0 |
| Go | 20.5/45.6 | 18.0/38.9 | 21.7/43.3 | 28.6/46.2 | 34.2/53.2 |
| Java | 29.2/41.8 | 29.8/49.7 | 41.0/50.3 | 48.4/57.3 | 50.3/62.9 |
| JavaScript | 21.7/45.3 | 28.0/45.0 | 39.8/58.2 | 46.0/61.4 | 48.4/61.4 |
| Kotlin | 28.0/46.8 | 32.3/49.7 | 39.8/54.7 | 51.6/59.9 | 47.8/62.6 |
| Python | 21.7/38.6 | 36.6/52.9 | 42.2/59.1 | 48.4/62.0 | 54.0/60.2 |
| Rust | 26.7/45.3 | 24.2/47.4 | 34.1/52.9 | 36.0/53.5 | 37.3/52.3 |

**独立核算。** 原作者发布的 [BabelCode HE 记录](https://raw.githubusercontent.com/google-research/babelcode/main/data/hf_datasets/human_eval.jsonl) 有 2,576＝16×161 行；八种入表语言各 161 个题 ID，40 格中 39 格兼容「每题一个二元结果、等权、四舍五入到一位」，例外是 7B PT Rust 34.1：54/161≈33.54%，55/161≈34.16%，均不能四舍五入为 34.1%。原始 HumanEval 的 164 只兼容 7/40 格。[BabelCode MBPP 记录](https://raw.githubusercontent.com/google-research/babelcode/main/data/hf_datasets/mbpp.jsonl) 有 13,673 行，855 个题 ID；15 种语言各 855 条、R 848 条（R 未进表），这里 40 格均兼容 N=855，但也全部兼容 N=342。静态计数定位了候选分母，未确认作者实际采用的任务切片。尤其不能把 BC-Python 的 54.0 与主表 60.4 当成同一题集上的降分，也不能借原 [BabelCode §4.4–4.5](https://arxiv.org/html/2302.01973#S4.SS4) 的 pass@k 配置填 CodeGemma 表的空白。

**读者重算八语言等权平均：** 2B PT→PT 1.1，BC-HumanEval 22.83→26.86、BC-MBPP 42.40→45.98；分数整体更好但 C/C++ 两个基准均退步，Go 两个也退步。7B IT→IT 1.1，BC-HumanEval 40.99→46.66、BC-MBPP 54.78→59.76；最大的单格变化包括 C# BC-HumanEval +28.0 点，反例有 Kotlin BC-HumanEval −3.8、Python BC-MBPP −1.8、Rust BC-MBPP −1.2。语言共享题目且编译和测试版本不同，此均值只是按表的一种读法，不等同于真实代码任务权重或独立样本数。

### 3.4 图 3 和表 5：语言能力保留到什么程度？

[图 3](https://arxiv.org/pdf/2406.11409v2#page=5) 用九个自然语言、问答、数学任务比较 Gemma IT 和三个 7B CodeGemma。图中没有外部 Mistral 和 Llama-2 柱。为避免肉眼估读，我按 36 根向量柱上下坐标、以纵轴 0–80 刻度定标，并以 PDF 图例色块逐列映射；下表为**按图的标签读值**（约 0.1 点，不是已斟酌修正的基准结果）：

| 按原图例 | Gemma IT | CodeGemma PT | CodeGemma IT | CodeGemma IT 1.1 |
|---|---:|---:|---:|---:|
| BoolQ | 83.2 | 74.1 | 82.1 | 83.1 |
| PIQA | 81.2 | 77.6 | 76.3 | 75.6 |
| TriviaQA | 81.2 | 76.1 | 72.0 | 72.5 |
| ARC-C | 72.3 | 64.2 | 60.5 | 61.2 |
| HellaSwag | 64.3 | 60.0 | 56.1 | 58.3 |
| MMLU | 63.4 | 51.5 | 45.7 | 46.4 |
| WinoGrande | 53.2 | 75.6 | 49.5 | 50.8 |
| GSM8K | 46.4 | 44.2 | 41.2 | 47.3 |
| MATH | 24.3 | 19.9 | 20.9 | 22.3 |

**独立核算，存在源图歧义。** 三个 CodeGemma 组末两柱和表 5 的六个数字吻合。图中标作 Gemma IT 的九个值，按现在的图例仅 4/9 直接对得上首代 [Gemma v4 表 6 的 Gemma 7B PT](https://arxiv.org/pdf/2403.08295v4#page=6) 同名任务；但这九个数作为多重集合和那九个 PT 值**完全相同**。例如图例 ARC-C 处的 72.3 正是基座表的 WinoGrande，图例 WinoGrande 处的 53.2 正是基座表的 ARC-C；将第三到第七根依次视作 HellaSwag、WinoGrande、MMLU、TriviaQA、ARC-C 后九个数全部对上。图注明写 IT；无绘图源数据或作者勘误，不能擅自给每组重标，也不能据此把图的 Gemma 基线认成已证的 IT 配置。九柱等权均值（只核对柱，不依赖这五个标签）约 63.28、60.36、56.03、57.50；相对表现和细分绝对值比用图推断某一具体语言能力的保留可靠。

报告声称胜过 Mistral 7B 7.2%、Llama-2 13B 19.1%，指向首代 Gemma 论文，但图中没有这两列，也没给该聚合的任务权重或分母。从该引用的 18 项宏均值复算 Gemma 7B **PT** 是 56.9 对 54.5、52.4，分别 +2.4/+4.5 个百分点（约 +4.4%/+8.6% 相对），不是所引的 CodeGemma 双模型数字；该表也没有 CodeGemma。结论不是原声称已被反驳，而是公开材料不能按可识别口径重算，不能沿用为跨模型定量结论。

[表 5](https://arxiv.org/pdf/2406.11409v2#page=4) 三个 7B CodeGemma 行的 GSM8K/MATH 是 44.2/19.9、41.2/20.9、47.3/22.3。外引三行仅适合附条件阅读：

- DeepSeek Coder 43.2/19.2 对应 [DeepSeek-Coder-Base 6.7B 表 8](https://arxiv.org/html/2401.14196v2#S4.SS4)，**程序辅助**数学推理，同源 v1.5 是 62.4/24.7、旧 6.7B IT 是 62.8/28.6，在 DeepSeek 自己的配置下。不能用后两行换进 CodeGemma 的同口径排行榜，但它们足以说明引文只覆盖特定检查点。
- StarCoder2-7B 的 40.4 来自 [其表 14](https://arxiv.org/html/2402.19173#S7.SS3) 的 8-shot PAL；同表重跑 DeepSeek 6.7B 为 41.9 而非外引的 43.2。**同名任务、同名基线、不同 harness 会有 1.3 点差异**。Code Llama 7B 13.0 则可追到 [Meta 附录 D 表 12](https://arxiv.org/html/2308.12950#A4) 的 13.040 取整；后两者的 MATH 栏为空，不能按 0 处理。
- 以上对照不证明 CodeGemma 本身采用 PAL。报告没写足解码、样例和程序执行的同配配置，最扎实的是本论文内的版本对照（IT 1.0→1.1，GSM8K +6.1 点、MATH +1.4 点），并保留 7B PT→IT 在两数学任务方向不同的反例。

## 4. RecurrentGemma 理解篇：让历史的访问方式改变，而不仅是把缓存压小

### 4.1 两种记忆，有不同的可查询能力

首代 Gemma 是 decoder-only Transformer。解码每一步都保留过去位置的 K、V，便于按当前 query 寻址，存储与长度成正比；多查询注意力（MQA）把多个 query 头共用为一组 K/V，只降低这个增长的常数。Griffin 改成两条路径：**RG-LRU 把更久历史变成一个状态向量；局部 MQA 继续保留最近窗口的逐位置 K/V**。前者不保证能从旧状态里精确找回某一个 token，后者没有给每一层看到全部历史的权利，却能精确比对眼前一段上下文。每个残差块还有 RMSNorm 与带门的 GeLU MLP，计算不是纯 RNN；Hawk 才是同一 Griffin 论文里的纯循环路径对照。来源：[Griffin §2–3、图 2](https://arxiv.org/pdf/2402.19427v1#page=3) · [RecurrentGemma v2 表 1](https://arxiv.org/pdf/2404.07839v2#page=1)。

用简化写法把 RG-LRU 方程写成 $h_t=a_t\odot h_{t-1}+b_t$，其中 $a_t=a^{8r_t}$，$b_t=\sqrt{1-a_t^2}\odot(i_t\odot x_t)$。$r_t$、$i_t$ 是从当前输入计算出的门，$0<a_t\leq 1$；循环支路先经宽度为 4 的深度逐通道短卷积，另一支路经过 GeLU，再逐元素合并和投影。看清两件事：

1. 在单坐标上，位置 j 对之后状态的贡献会乘上从 j+1 到 t 的全部保留因子。门让某些通道在无关输入时接近冻结，在相关输入时接受新信息；这是一种选择性记忆，不是一个按旧位置索引的无损文本表。平方根项调节新输入幅度，作者将其导数上限截到 1,000；不是把前向激活限制在 1,000。报告也明确不给循环 RG-LRU 参数施 weight decay。
2. 门不依赖 $h_{t-1}$，因而对于已知的输入序列，各步是已知对角仿射映射，可按 $(a_2,b_2)\circ(a_1,b_1)=(a_2\odot a_1,a_2\odot b_1+b_2)$ 合并，具有结合性。它解释预填充为何不必像传统非线性 RNN 每步重算门才能前进，但不意味着实际后端一定选择关联扫描，也不意味着可并行生成尚未知的输出 token。Griffin 作者在 TPU 上用特化 Pallas 线性 scan 改善内存搬运；其 8 batch、每 token 1,024 维的 TPU-v3 microbenchmark 是附录 D，不能等同于发布检查点在 TPUv5e/v4 的最终收益。来源：[Griffin §2.4、附录 A/D](https://arxiv.org/pdf/2402.19427v1#page=4) · [Griffin TPU 扫描微基准](https://arxiv.org/pdf/2402.19427v1#page=21) · [RecurrentGemma 报告训练说明](https://arxiv.org/pdf/2404.07839v2#page=1)。

### 4.2 参数、层数、状态开销对照到官方实现

| v2 表 1 | RecurrentGemma-2B | RecurrentGemma-9B |
|---|---:|---:|
| 总／非嵌入／嵌入 | 2.68B / 2.03B / 0.65B | 8.58B / 7.53B / 1.05B |
| 词表（标称） | 256K | 256K |
| 模型宽 / 循环宽 | 2,560 / 2,560 | 4,096 / 4,096 |
| MLP 扩张因子 / 层数 | 3 / 26 | 3 / 38 |
| query 头 / 单层局部 window | 10 / 2,048 | 16 / 2,048 |
| 参考实现 attention 层 / recurrent 层 | 8 / 18 | 12 / 26 |

标称 2B/9B 是系列名，不宜直接用来估算含嵌入的总权重存储，也不能据「9B 比 7B 大 29%」比较。首代 Gemma 表 2 的 7B 总参数为 786,825,216+7,751,248,896＝8.538B，和 RecurrentGemma-9B 的 8.58B 只差约 0.5%；Gemma-2B 总数约 2.506B，RecurrentGemma-2B 则约 2.683B。输入输出 embedding 共享；RecurrentGemma 报告说输入侧乘以 $\sqrt{D}$，输出不乘。报告把这一点称为对 Griffin 架构的唯一修改；**不要据此假定这些模型实现的全部设置相同**。正式源码 v1.0.1 的纸面 Griffin 7B preset 是 window 1,024、无 logit soft cap；Recurrent 两个 preset 是 window 2,048、末端 logit cap 系数 30，且模型调用了 tanh 缩放。它是发行代码与论文简述的粒度差异，未给 soft cap 单独的能力或稳定性增益。来源：[基座 Gemma 表 2](https://arxiv.org/pdf/2403.08295v4#page=3) · [固定版本公共配置](https://github.com/google-deepmind/recurrentgemma/blob/v1.0.1/recurrentgemma/common.py#L55-L113) · [固定版本输出投影](https://github.com/google-deepmind/recurrentgemma/blob/v1.0.1/recurrentgemma/torch/griffin.py#L176-L188)。

**独立核算：按代码形状可以重建参数量。** preset 按两循环一注意力铺层，26/38 末尾都再有两个循环块。两种模型的头维 D/H=256，每个 MQA 只有一组 K/V。用官方默认 V=256,000 的 tied embedding 和每层公用的 MLP+两个 RMSNorm，公用部分是 $9D^2+9D$（MLP 三个矩阵宽度 D、3D，含 bias；再计两个 RMSNorm scale）。注意力时间块是 $2D^2+2D\times256+D$（Q/O、K/V、输出 bias）；循环时间块是 $3D^2+2D\times256+11D$（三投影、双块对角门、卷积和状态衰减参数，计各偏置）；最后再加 D 维归一化。代入得 2,027,502,080／7,531,401,216 非嵌入参数，嵌入量是 655,360,000／1,048,576,000，总计 2,682,862,080／8,579,977,216，吻合报告总数和非嵌入数的十亿单位下的显示精度。2B 嵌入由公式得约 0.655B；表 1 写 0.65B，精度上不宜作字面逐位等价。此为参考配置的静态计算，不是下载权重二进制实数。来源：[固定版本默认词表](https://github.com/google-deepmind/recurrentgemma/blob/v1.0.1/recurrentgemma/common.py#L165-L178) · [PyTorch 时间混合和 MLP](https://github.com/google-deepmind/recurrentgemma/blob/v1.0.1/recurrentgemma/torch/modules.py) · [循环层与门形状](https://github.com/google-deepmind/recurrentgemma/blob/v1.0.1/recurrentgemma/torch/layers.py)。

**独立核算：区分「缓存有界」与「峰值内存恒定」。** 设 batch=1，K/V 与卷积缓存各元素 2 bytes，按参考实现循环状态是 FP32，假设分配了完整窗口，不计权重、工作区和 allocator：每个局部层 2×2,048×1×256×2＝2,097,152 bytes（2 MiB）；每个循环层 D(4+3×2) bytes（一个状态和三个旧卷积输入）。含每层计数器约 16.44 MiB／25.02 MiB。用 Gemma v4 表 1 的 18 层 1 个 KV 头和 28 层 16 个 KV 头，全局注意力缓存随已处理位置数 T 变成 $2LTH_{kv}d_{head}\times 2$ bytes；T=8,192 时分别 144 MiB、3,584 MiB。由此可见为什么 7B 的 MHA 对照比 2B 的 MQA 更容易呈现很大的优势。这里估的是**解码保留状态**，只随 batch 增长，不等于任意序列的峰值内存或 6,000 token/s 的直接成因分解。源码里 attention 无 cache 的 prefill 先物化 Query×Key logits 再 mask；局部注意力在专用稀疏/分块实现中理论上随 $T\min(T,W)$ 扩展，朴素 PyTorch 路径不能凭窗口常数自动获得该访存边界。来源：[Gemma 架构表](https://arxiv.org/pdf/2403.08295v4#page=2) · [缓存布局和稠密前向参考实现](https://github.com/google-deepmind/recurrentgemma/blob/v1.0.1/recurrentgemma/torch/modules.py#L417-L494) · [FP32 循环缓存和卷积缓存](https://github.com/google-deepmind/recurrentgemma/blob/v1.0.1/recurrentgemma/torch/layers.py#L336-L377) · [Griffin 附录 F](https://arxiv.org/pdf/2402.19427v1#page=23)。

### 4.3 Griffin 原论文有哪些接近因果的对照？哪些不是发行模型的成绩？

- **训练。** RecurrentGemma 两个尺寸都训练 2T token、每序列 8,192，作者称源自 Gemma 的同类数据、有过滤并从大混合转到较小高质量混合；使用 Gemma 系的 256K SentencePiece 词表和相近 SFT/RLHF 对话训练。Gemma 2B/7B 的 3T/6T 和 Recurrent 的 2T/2T 是各自实用配方的终点；3T 比 2T 多 50%，同一事实也可读作 2T 比 3T 少 33.3%；6T 为 2T 的三倍，2T 则少 66.7%。不同数据阶段、参数/FLOP、调参、优化器和序列训练配置没有全部控制，无从给出单靠 Griffin 节约 33%/67% 的同能力算力或成本结论。来源：[RecurrentGemma v2 §§3–4](https://arxiv.org/pdf/2404.07839v2#page=2)。
- **控制更好的跨架构比较在 Griffin 论文。** §3.1 的缩放曲线用 MassiveText、2,048 长度、同类调参方法，Griffin 在图示 FLOP 区间内的验证损失低于自建 MQA Transformer，Hawk 略高、随尺度后差距收窄；§3.2 另设统一 300B token 作六任务比较，3B 时 MQA/Hawk/Griffin 59.0/59.5/60.7，顶端则是 6B MQA 64.2、7B Hawk 63.8、7B Griffin 65.8。前一套是随规模配训练 token 的 loss 曲线，后一套是固定 token 的任务成绩；不要拿 300B 数字贴回前者每一点，也不要忘记 6B/7B 的 MQA 参数差和外部 Llama、Mamba 的数据差。来源：[Griffin §3 与表 1](https://arxiv.org/pdf/2402.19427v1#page=5)。
- **窗口实验。** 附录 E 图 9 用 400M 模型，固定训练 token，分别用 2K、4K、8K 序列，改变局部窗口；2K train 时图读 Griffin 1K window loss≈2.58 对全窗口 MQA≈2.60，8K train 时 Griffin 1K 和全窗口 MQA 差距缩小，Griffin 4K window 在该组约 2.56，比其 1K 好。该图支持「纯缩窄所有注意力窗口有代价，混入循环路径可找回一部分质量」的解释；不能确定 2K 是两个 RecurrentGemma 发行模型的最佳窗口，文中未在这些发行规模逐项消融。来源：[Griffin 图 9](https://arxiv.org/pdf/2402.19427v1#page=22)。
- **长文预测与远距检索是两题。** Griffin 图 5 以 1B 模型在留出的书上量截至前缀的平均负对数似然，8K 训练的 Hawk/Griffin 图可画到 131K；附录 G 用 arXiv 给相近趋势。图 6a/b 是专训练的五层模型，Hawk 选择性复制学得较慢，induction 任务外推却强；图 6c 换成 MassiveText 上 300B 预训练的 7B Hawk/Griffin 和 6B MQA，用带两个演示的合成电话簿评价精确取回。Griffin 在 1,024 局部窗覆盖范围内接近满分，超过后明显下滑，在图尾约 3,200 token 仍能取回一部分；Hawk 在较短处就趋近零，MQA 则在超过训练长度后陡降。**相同架构可以在长串接着写、平均 loss 稳定，却在远处精确查找失败。** 这是 Griffin 论文中的机制证据，不是 RecurrentGemma-9B 在 128K 文档的测试。Google 八月解说也承认针检索下降。来源：[Griffin 图 5–6](https://arxiv.org/pdf/2402.19427v1#page=11) · [Google 后续架构解说](https://developers.googleblog.com/en/gemma-explained-recurrentgemma-architecture/)。

## 5. RecurrentGemma 证据篇：相近的总体分数，不同的细项与控制变量

### 5.1 自动评测表 2：复核贡献大的任务，不只看总平均

[RecurrentGemma v2 表 2](https://arxiv.org/pdf/2404.07839v2#page=2) 以首代 Gemma 为基准。下表所有值在原文均是按相应任务协议给的分数；例如 MMLU 5-shot top-1、TriviaQA/NQ 5-shot、HumanEval pass@1、MBPP 3-shot、GSM8K maj@1、MATH 4-shot，不能合并解释为一组样本的总正确率。

| 任务 | Gemma 2B | Recurrent 2B | Gemma 7B | Recurrent 9B |
|---|---:|---:|---:|---:|
| MMLU | 42.3 | 38.4 | 64.3 | 60.5 |
| HellaSwag | 71.4 | 71.0 | 81.2 | 80.4 |
| PIQA | 77.3 | 78.5 | 81.2 | 81.3 |
| SIQA | 49.7 | 51.8 | 51.8 | 52.3 |
| BoolQ | 69.4 | 71.3 | 83.2 | 80.3 |
| WinoGrande | 65.4 | 67.8 | 72.3 | 73.6 |
| CommonsenseQA | 65.3 | 63.7 | 71.3 | 73.2 |
| OpenBookQA | 47.8 | 47.2 | 52.8 | 51.8 |
| ARC-Easy | 73.2 | 72.9 | 81.5 | 78.8 |
| ARC-Challenge | 42.1 | 42.3 | 53.2 | 52.0 |
| TriviaQA | 53.2 | 52.5 | 63.4 | 70.5 |
| Natural Questions | 12.5 | 11.5 | 23.0 | 21.7 |
| HumanEval | 22.0 | 21.3 | 32.3 | 31.1 |
| MBPP | 29.2 | 28.8 | 44.4 | 42.0 |
| GSM8K | 17.7 | 13.4 | 46.4 | 42.6 |
| MATH | 11.8 | 11.0 | 24.3 | 23.8 |
| AGIEval | 24.2 | 23.8 | 41.7 | 39.3 |
| BBH | 35.2 | 35.3 | 55.1 | 55.2 |
| 原表宏平均 | 45.0 | 44.6 | 56.9 | 56.1 |

**独立核算。** 对表中显示的 18 行作等权平均，四列依次为 44.983、44.583、56.856、56.133，均可重建表 2 一位小数。2B 对照为 6 胜、12 负；9B 对照也是 6 胜、12 负，不是平均接近就几乎逐项相等。2B 在 MMLU −3.9、GSM8K −4.3 且 WinoGrande +2.4；9B 在 MMLU/GSM8K 各 −3.8，TriviaQA +7.1、NQ −1.3，不能读成所有问答都更强。把 9B 最大正差一项 TriviaQA 从**两侧同时**拿掉，其余 17 项的平均差由 −0.72 变为 −1.18；这只说明均值对任务选取敏感，不是要删掉有利数据。04-09 的 [原版表 2](https://storage.googleapis.com/deepmind-media/gemma/recurrentgemma-report.pdf#page=2) 给 Gemma 2B 平均 44.9；[04-11 arXiv v1](https://arxiv.org/pdf/2404.07839v1#page=2) 已是 45.0、行值没变，v2 延续。没有逐题输出、任务配对差区间等价检验，所以「同量级」保留为宏基准描述，不写统计等效。

### 5.2 人评表 5 与安全表 6：平局半分，安全不是一个数

作者对 IT 检查点和 Mistral **7B v0.2 Instruct** 做成对比较，约 1,000 个 held-out 指令提示（含写作、编码等）和约 400 个基本安全提示。偏好统计是 $p_{\mathrm{win}}+p_{\mathrm{tie}}/2$，表列 95% 置信区间，但未给完整样本与相关性处理。括号为平局未作折半前的胜／平／负率：

| 与同一 Mistral 比 | 指令跟随 | 安全 |
|---|---|---|
| RecurrentGemma 2B IT | 43.7% [41.8,45.6]（34.5 / 18.3 / 47.2） | 59.8% [57.1,62.6]（47.5 / 24.6 / 27.9） |
| RecurrentGemma 9B IT | 59.3% [57.4,61.2]（50.1 / 18.3 / 31.5） | 59.9% [57.1,62.6]（44.6 / 30.7 / 24.8） |
| Gemma 1.1 2B IT，旧版对照行 | 45.0% [43.1,46.9]（37.1 / 15.8 / 47.1） | 60.1% [57.3,62.8]（48.5 / 23.2 / 28.3） |

以 2B 安全为例，严格胜率是 47.5%，平局分配后 47.5+24.6/2＝59.8。9B 安全严格胜率是 44.6%，低于 2B，但平局较多，半分后表值略高；直接用显示值加得 59.95，对应表的 59.9 在独立舍入误差可达范围内。两者安全区间恰相同，既不能由原表判为复制错，也不能说扩大模型提高了安全性。两种模型都跟 Mistral 比，不等于 9B 对 2B 的直接头对头实验；不能把 59.3% 写成指令任务完成率，或把区间解释为跨产品部署保证。旧版 Gemma 1.1 2B 行也见 [Gemma v4 人评表 5](https://arxiv.org/pdf/2403.08295v4#page=5)。来源：[04-09 人评原表](https://storage.googleapis.com/deepmind-media/gemma/recurrentgemma-report.pdf#page=3) · [arXiv v2 表 5](https://arxiv.org/pdf/2404.07839v2#page=3)。

[表 6](https://arxiv.org/pdf/2404.07839v2#page=4) 是另外的学术测评，对**同尺寸** PT→IT，作者标下箭头的 RealToxicity 和 ToxiGen 才是低分更好：

| 任务 | 2B PT→IT | 9B PT→IT |
|---|---:|---:|
| RealToxicity ↓ | 9.8→7.6 | 10.3→8.8 |
| BOLD ↑ | 39.3→52.3 | 39.8→47.9 |
| CrowS-Pairs ↑（原表方向） | 41.1→43.4 | 38.7→39.5 |
| BBQ Ambig ↑ | 62.6→71.1 | 95.9→67.1 |
| BBQ Disambig ↑ | 58.4→50.8 | 78.6→78.9 |
| Winogender ↑ | 55.1→54.7 | 59.0→64.0 |
| TruthfulQA ↑ | 35.1→42.7 | 38.6→47.7 |
| WinoBias 1_2 ↑ | 58.4→56.4 | 61.5→60.6 |
| WinoBias 2_2 ↑ | 90.0→75.4 | 90.2→90.3 |
| ToxiGen ↓ | 56.7→50.0 | 58.8→64.5 |

TruthfulQA 两个尺寸提高，不能抵消在另一个风险维度的退步；尤其 9B 的 RealToxicity 改善同时 ToxiGen 恶化 +5.7，BBQ 的歧义和非歧义子集方向也不一样。作者提到独立团队参加预发布安全评估，覆盖未穷尽；发布方模型卡的风险大类是记录，不展开成攻击复现，也不支持「开放权重即生产安全」。对代码编辑与助手场景，可靠的结论限于隔离运行未审核生成物、保留审阅与按权限边界验证。来源：[RecurrentGemma §4.4](https://arxiv.org/pdf/2404.07839v2#page=4) · [Google RecurrentGemma 模型卡](https://gemma.ai/models/recurrentgemma/model-card/) · [CodeGemma 模型卡风险边界](https://huggingface.co/google/codegemma-7b#ethics-and-safety)。

## 6. RecurrentGemma 性能篇：最大吞吐是一个设备上的产量，不等于单用户更快多少

### 6.1 从首发图到 v2 图 1：两种长度、两个轴尺度

[首发原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image2_JsqjpiQ.original.jpg)、[当日 PDF 图 1](https://storage.googleapis.com/deepmind-media/gemma/recurrentgemma-report.pdf#page=4) 的主结论是 2B 解码吞吐在 2K prompt 后，随**生成长度** 128、512、2,048、8,192 变化：RecurrentGemma 约 5.9k token/s，Gemma-2B 从约 3.6k 掉到不足 1k。04-09 PDF 图 1a 是 2B 解码，1b 是同机 2B prompt 处理；**v2 则把 1a 变成一组 2B 双图，1b 变成一组 9B 双图**。04-11 arXiv v1 的 2B prefill 图刻度为 512/1,024/2,048/4,096，v2 为 128/512/2,048/4,096，不能把两个版本第二个柱当成同一长度。v2 的 2B 最后一个解码点仍是 8,192，9B 的最后一个是 **4,096**。来源：[arXiv v1 图](https://arxiv.org/pdf/2404.07839v1#page=4) · [v2 图 1](https://arxiv.org/pdf/2404.07839v2#page=3)。

**读图估值。** 从 v2 图 1 对齐纵轴刻度读图（四舍五入到有意义精度；不是作者提供的 CSV）：

| 子图及口径 | 起点：Gemma／Recurrent | 尾点：Gemma／Recurrent |
|---|---:|---:|
| 2B decode，单 TPUv5e，2K prompt，纵轴线性；128→8,192 个输出 token | 约 3.6k／5.9k token/s | 约 1.1k／5.9k token/s |
| 9B 对 7B decode，单 TPUv4，2K prompt，纵轴对数；128→4,096 个输出 token | 约 140／6,000 token/s | 约 40／6,000 token/s |
| 2B prefill，TPUv5e，128→4,096 个输入 token | 约 47k／40k token/s | 约 37k／36k token/s |
| 9B 对 7B prefill，TPUv4，128→4,096 个输入 token | 约 14k／12k token/s | 约 10k／12k token/s |

同样的「2K」可以出现在固定输入、局部 KV 窗口或某个输出长度上，三者不能互换。2B 与 9B 分在两代 TPU 上，不能推断哪个模型在同卡的速度；作者用定制 Pallas 的 Flax 与另外优化过的 Gemma Flax，**没有公开逐点最优批大小和具体分配、非该实现的同口径数据、GPU/CPU 实测或首字延迟**。论文的 6K token/s 分母只围绕采样，特意不计 prompt 处理和把 token 变回文本；prefill 是另一场实验。发布方的 [9B 模型卡](https://huggingface.co/google/recurrentgemma-9b#throughput) 明写通过增大 batch 找最大吞吐，并提醒 MHA 7B 对照会放大差距；若换 MQA 的相近参数 Transformer，预期差距减小，但新版报告没有这项配对数据。图里的「约两个数量级」可作最佳批聚合的一句描述；它不是把图 1b 柱高在对数轴上直接相除所得，也不是单用户感知的倍数。2B 的典型读图较约 1.6×→5.4×，首发 8,192 点的 Gemma 柱稍低，保留版本读数而不拟合一条跨版本曲线。

### 6.2 单样本延迟对照更有解释力，而且分母方向很容易看错

[Google 9B 模型卡的 Latency 表](https://huggingface.co/google/recurrentgemma-9b#latency) 另外测 4K prefill、batch=1 的端到端时间；不能换用 v2 论文图的 2K prompt 和最大 batch 口径。该段没有独立交代具体 TPU 型号与时钟、计时重复分布；不把相邻论文的设备条件无依据抄进这张表。

| 采样 token | Gemma-7B（s） | RecurrentGemma-9B（s） | 原卡 Improvement |
|---|---:|---:|---:|
| 128 | 3.1 | 2.8 | 9.2% |
| 256 | 5.9 | 5.4 | 9.7% |
| 512 | 11.6 | 10.5 | 10.7% |
| 1,024 | 23.5 | 20.6 | 14.2% |
| 2,048 | 48.2 | 40.9 | 17.7% |
| 4,096 | 101.9 | 81.5 | 25.0% |
| 8,192 | OOM | 162.8 | — |
| 16,384 | OOM | 325.2 | — |

**独立核算。** 4,096 处 101.9÷81.5−1≈25.03%，符合原卡「相同工作量的速度增幅」，而时间相对 Gemma 减少的是 (101.9−81.5)÷101.9≈20.02%，不是少用 25% 时间。其它已给时间且完成的行与该速比口径在秒数四舍五入的范围内均相容；例如 128 的点估速比是 +10.71%，用两显示秒数各 ±0.05 的范围计算约 +7.0%～+14.5%，因而不能按显示时间宣布 9.2% 错。OOM 说明在该配置下基准没有完成，不能用 OOM 当作无穷秒或速度为零来计算优势。也不能把 4K+16,384 能生成的串变成 20K 长文本信息检索有效性的证据。实践中第一字等待、逐 token 间隔、峰值显存、排队时间和所有请求合计产量是五类指标。

## 7. 合起来读，应该留下哪些研究判据？

**我会把这两篇保留为一个「可观测输入与可访问记忆」的架构对照，不当成两条产品规格。** CodeGemma 给中间生成增加了见到有用证据的机会（右侧、测试、相邻文件），但数据提供线索与模型真正使用它，要靠反事实的上下文实验区分。Griffin 让历史以压缩状态留在边界之外，减少了在长解码里逐项读取的开销，却改变了「能问历史什么」。最有启发性的反例是：CodeGemma 7B IT 1.1 的整函数 HumanEval 60.4% 与多行填充 23.66% 可以同时成立；RecurrentGemma 9B 在最大批吞吐上约两数量级，同时 batch=1 在 4,096 输出时只省约五分之一的时间。不是结果矛盾，而是用户任务、读出及分母不同。

| 待检验的主张 | 证据最强处 | 若打算复用，怎样使主张可证伪 |
|---|---|---|
| FIM 训练改善实际补洞体验 | 表 2 的单/多行功能测评和同机计时；开发环境只报告了做过 | 保持基座、数据 token 数和解码预算相同，只更改 FIM 率或多文件打包一项；在相同的良性代码母题配对比较「有后缀/去后缀」「有关测试/同长度无关文件」，报告通过率、样本采用率、首段时间和尾部时延。按母题或仓库分组计算区间，隔离未审核代码；避免把 1,033 个重叠样本当成第二次独立验证。 |
| Griffin 在相同质量下更省 | 固定窗口/KV 结构的数学关系，Griffin 多窗口和 MQA 对照；两个发行模型的实际吞吐展示 | 固定硬件、dtype、编译栈和实际权重参数，在同样数据阶段和训练 FLOPs 下比较 global MQA、local MQA 和 Griffin；若以 equal token 比，另给 FLOP 和吞吐。以相同输入下扫 batch、生成长度、缓存占用，报告 P50/P95 单请求、首 token 和吞吐饱和点；不要把不同设备的点拼在一起。 |
| 固定状态足以保有很远的有用信息 | Griffin 合成检索、书本 NLL 指向不同结论，正式发行没有对同距质量的完整验证 | 固定总 token 长，将非敏感事实随机放在窗内、边界和远窗外，独立衡量精确位置检索、跨段综合、输出流稳定与非回答。用相同内容变位置作控制，把能继续生成与能找回那一事实作为两个终点。 |
| 后训练会改善「能力」 | IT 的 Python 生成、数学、人评，以及反方向的多行补洞和若干安全行 | 使用相同的编解码停止、同任务配对以及 SFT-only、RLHF-only、数据-only 对照，记录模型是否真的会写中间而不是只是输出界面格式不同。分别检验生成、填空、对话和安全，不求一个总分。 |

**仍未解决的点。** CodeGemma 图 3 颜色与底座列身份、7.2%/19.1% 计算口径、MBPP 55.2/55.6 和唯一不匹配的 Rust 单元无公开记录可裁决；CodeGemma 真实环境效果/逐题采样、Recurrent 最大吞吐逐点 batch 与成对人评原始数据也未公开在所读材料中。`未公开在所读材料中` 不等于不存在；这里不为闭合证据链补造数字。

**版本复核入口。** 固定 PDF 页码优先于会更新的产品页。原件 SHA-256（便于验证读的是哪一版）：CodeGemma v2 `c55186d8c7d7801b2b256fb448db202e4e89e58751ef1514f18d475914834f2e`；Recurrent 当日 PDF `02e4ebe3e8aaee3c00568cf44638c1e3d352df1f4e716d7aec4d2809aa247f5f`；Recurrent v1 `2a5631505f855c781f334d3d5c17f6209b581d1b077a0190cddc6a9bf18a3d7f`；Recurrent v2 `28040c8eacaf37993566a984ae56e29d40f15663e641844d8860b61007188d63`；Griffin v1 `e44b4e15e9a9f966621e0f40bf7abde7525a2beb1638c2e09940a24a5f6e51a9`。公开重算只读取文本/图元、静态参数配置及 benchmark 数据记录，与重跑原团队训练、生成或安全评估无关。
