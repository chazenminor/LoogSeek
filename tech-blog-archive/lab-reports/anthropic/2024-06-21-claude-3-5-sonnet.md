# Claude 3.5 Sonnet —— 介绍 Claude 3.5 Sonnet

> ID: MK-20261123-LR-005 · 版本：v3.0 · 创建：2026-11-23 · 更新：2026-12-14
> 发布身份：**2024-06-20 实际公开可用**，首版 claude-3-5-sonnet-20240620；[Anthropic 新闻页](https://www.anthropic.com/news/claude-3-5-sonnet)署日 **2024-06-21**。不含 10 月 22 日同名升级版，不以 SWE-bench Verified 替代本次内部测试。
> 主要原件：[独立 8 页六月附录](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf)、[2024-06-20 的 50 页合并卡，附录从 p. 43 起](https://assets.claude.com/f2986af8d052f26236f6251da62d16172cfabd6e.pdf#page=43)。独立版与旧官方 CDN 地址返回相同 406,339 字节，SHA-256：**ac396c7f155dcbfb33ceb342b48647e330ca518c01c7f508001d6aad93257a03**。
> 阅读范围：历史发布、附录与普通能力评测。风险章节仅记录治理与汇总边界；不重现任何风险任务、运行模型或评测代码。

## 一、什么变了，哪些结论可以带走？

这是一次**在旧 Sonnet 的公布单位价格上，把若干可测能力推过旧 Opus**的发布。六月附录的 11 个文本设置和 5 项视觉设置，新 Sonnet 的显示分数都高于旧 Opus；这比“普遍超越竞争者”更经得起核查。相对于公告引用的 GPT-4o，仍输同口径名义设置下的 MMLU 0-shot CoT、MATH 0-shot CoT 与 MMMU 验证集。对比基线究竟用什么提示，甚至能改变 MMLU 差值的方向。

最容易被误用的是“代码 64%”：这是有工具、允许迭代的**内部仓库任务**最终通过全部测试的比例。它与单函数 HumanEval 的 92.0%、人工偏好的编码 60%，以及另外发表的 SWE-bench Verified 不是四套可互换的分母。

### 日期复核：两天各记录的是什么？

- **实际首发 6 月 20 日。** [Anthropic API 更新日志](https://platform.claude.com/docs/en/release-notes/overview#june-20-2024)、[AWS 当日发布文](https://aws.amazon.com/blogs/aws/anthropics-claude-3-5-sonnet-model-now-available-in-amazon-bedrock-the-most-intelligent-claude-model-yet/)、[Vertex AI 当日发布文](https://cloud.google.com/blog/products/ai-machine-learning/announcing-anthropics-claude-3-5-sonnet-on-vertex-ai-providing-more-choice-for-enterprises)均记 2024-06-20 已开放。合并卡首页的更新说明同样标 June 20；模型 ID 的日期与这些史料相符，不单靠 ID 推出开放日期。
- **新闻页署日 6 月 21 日。** 现行页面可见日期和结构化元数据均如此（元数据为 2024-06-21T00:00:00.000Z）。[当日原页的存档快照](https://web.archive.org/web/20240620233800id_/https://www.anthropic.com/news/claude-3-5-sonnet) 已在 **6 月 20 日 23:38 UTC** 抓到，同时页面已经写 Jun 21, 2024。故不是看见“21”就能断言要到 21 日才公开，也不能把存档时刻当最初上线时间或证明是时区换算。存档文件名保留官网署日；技术时间线用 6 月 20 日。
- **后来的同名升级独立。** [官方退役表](https://platform.claude.com/docs/en/about-claude/model-deprecations) 同列 20240620 与 20241022，不能把后者分数、后加的功能或预览测量放回首版。新闻页后来加了 2025 年消费者条款更新说明，也不能倒推为 2024 年合同。

## 二、“同价更强”有证据，“两倍快”缺测量分布

首发文声明：Claude.ai 和 iOS 有免费访问，Pro / Team 可用更高的额度；API、Bedrock、Vertex AI 同期交付。上下文公布 **200K token**，历史输入 / 输出的每百万 token 价格 **3 / 15 美元**；旧 Opus 为 **15 / 75 美元**，[三月原公告 Model details](https://www.anthropic.com/news/claude-3-family)。以 **10,000 输入＋1,000 输出 token** 计，首版 3.5 Sonnet **0.045 美元**，Opus **0.225 美元**。在两边 token 量相同的条件下，每项单价均为 Opus 的五分之一；实际任务成本还包含输出长度、重试、运行环境和人工复核。

[原始能力–价格图](https://assets.claude.com/9ae45aa1268c9bae1b467524688b5f2e2174e1b6.png) 画的正是旧 Sonnet 同一横坐标上新模型向上移。纵轴没有列指标权重、横轴也未标统一 token 混比，不能从箭头长度读出整体性能提升百分比。公告称对比 Opus **约 2× 速度**，没有同时给出输入长度/输出长度、首 token 延迟、连续生成速率、并发、端到端时间或尾延迟的同方案样本；附录也不补这种服务测量。因此速度是**厂商的历史描述**，不是“给任何任务，处理总时长减半”。200K 说明可放入的上下文尺度，不是输出长度或保留历史聊天记忆的承诺。

## 三、文本评测：发布图与模型卡用了哪些比较？

[发布文本图](https://assets.claude.com/45a6520508e0cf54eee442917bfd765be861d537.png) 选了 8 类基准、9 个主显示设置，脚注另外给出 GPQA 投票、MMLU 5-shot CoT 两值。[六月附录 Table 1，p. 2](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf#page=2) 把后两项列成单独行并加上 GPT-4 Turbo 与旧 Sonnet。下表按附录原表；除 DROP 是 **F1 分**以外，数字按原表列百分数。空格“—”为未报告，不记为 0。shot 是上下文中的示例数；CoT 表示该设置允许或要求先输出推理再给最终答案，不等于增加训练量。

| 测试及口径 | 3.5 Sonnet（六月） | 3 Opus | 3 Sonnet | GPT-4o | GPT-4T | Gemini 1.5 Pro | Llama 3 400B 早期 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GPQA Diamond，0-shot CoT | 59.4 | 50.4 | 40.4 | 53.6 | 48.0 | — | — |
| GPQA Diamond，5-shot CoT、Maj@32 | 67.2 | 59.5 | 46.3 | — | — | — | — |
| MMLU，5-shot CoT | 90.4 | 88.2 | 81.5 | — | — | — | — |
| MMLU，5-shot | 88.7 | 86.8 | 78.3 | — | — | 85.9 | 86.1 |
| MMLU，0-shot CoT | 88.3 | 85.7 | 77.1 | 88.7 | 86.5 | — | — |
| MATH，Claude / GPT 用 0-shot CoT | 71.1 | 60.1 | 43.1 | 76.6 | 72.6 | 67.7（4-shot） | 57.8（4-shot CoT） |
| HumanEval，0-shot | 92.0 | 84.9 | 73.0 | 90.2 | 87.1 | 84.1 | 84.1 |
| MGSM，各 Claude / GPT 用 0-shot CoT | 91.6 | 90.7 | 83.5 | 90.5 | 88.5 | 87.5（8-shot） | — |
| DROP，F1，多数列是 3-shot | 87.1 | 83.1 | 78.9 | 83.4 | 86.0 | 74.9（示例数不定） | 83.5 |
| BIG-Bench Hard，3-shot CoT | 93.1 | 86.8 | 82.9 | — | — | 89.2 | 85.3 |
| GSM8K，Claude 用 0-shot CoT | 96.4 | 95.0 | 92.3 | — | — | 90.8（11-shot） | 94.1（8-shot CoT） |

**比较的边界。** 按公布值对比 Opus，11 行都更高；不是 11 个独立实验，因为 GPQA 与 MMLU 的多行同属一基准、重用了题目。按公告图主显示的 9 个设置，只比较图中有值的列，新模型有 **7 个最高**，两项反例是 MMLU 0-shot CoT（**88.3 对 88.7，低 0.4 点**）与 MATH 0-shot CoT（**71.1 对 76.6，低 5.5 点**）。把 5-shot 的 Claude 88.7 拼到 0-shot CoT 的 GPT 88.7，不构成持平；抄 90.4 对 88.7 也不构成可比领先。91.6 的 MGSM 是翻译数学题上的分数，不是各语种一般能流利执行任务的比例。DROP 的 +4.0 是 F1 分差，不能从中数出多答对多少题。

**基线本身也有版本。** 旧 Claude 3 Sonnet 的 MMLU 5-shot 在[三月卡 Table 1](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=6) 是 79.0，六月表改列 78.3，而两者的 5-shot CoT 都是 81.5；未见附录解释普通 5-shot 差异，保留各自出版值。Llama 的 400B 是[Meta 四月公开的仍在训练的早期检查点](https://ai.meta.com/blog/meta-llama-3/)，六月卡脚注指定 April 15；DROP 和 BIG-Bench Hard 用 **pretrained**，其余称为 **Instruct**。不是后来的 Llama 3.1 405B，也不是每行都用同种对话化版本。Gemini Card 的 [2024-06-14 v3，Table 11](https://arxiv.org/html/2403.05530v3#S6.T11) 可对照 85.9、89.2、84.1、87.5、74.9 等值；自家报告另提供 MMLU 投票分数，不等同于 5-shot 的 85.9。

### 独立核查 1：OpenAI 原本发布了不止一条 GPT-4o 结果

[OpenAI simple-evals 的 294cb1f 快照，Benchmark Results](https://github.com/openai/simple-evals/blob/294cb1fb18f7aed4e21dc567350b0761a9e6f699/README.md#benchmark-results) 并排列 GPT-4o 的 chatgpt 与 assistant 两种系统提示配置。Anthropic 六月表取的六个 GPT-4o 文本值 **全部与 chatgpt 行相同**；并非从空白处补分，也不是任选今天 README 最新的 GPT-4o。把主要可比行算一次：

| 报告设置 | 3.5 Sonnet | GPT-4o / chatgpt | GPT-4o / assistant | 3.5 Sonnet 减 chatgpt / assistant |
| --- | ---: | ---: | ---: | ---: |
| MMLU 0-shot CoT | 88.3 | 88.7 | 87.2 | **−0.4 / ＋1.1 点** |
| GPQA（附录为 Diamond、0-shot CoT） | 59.4 | 53.6 | 49.9 | ＋5.8 / ＋9.5 点 |
| MATH 0-shot CoT | 71.1 | 76.6 | 76.6 | −5.5 / −5.5 点 |
| HumanEval 0-shot | 92.0 | 90.2 | 91.0 | ＋1.8 / ＋1.0 点 |
| MGSM 0-shot CoT | 91.6 | 90.5 | 89.9 | ＋1.1 / ＋1.7 点 |
| DROP 3-shot（F1） | 87.1 | 83.4 | 83.7 | ＋3.7 / ＋3.4 分 |

MMLU 的方向随参照配置翻转，MATH 则两种都落后。这是**更换公开参照的敏感性检验**，不是本次以同提示重新评测两款模型。快照里也有把 Opus 用 API 在另一方案重跑的结果，不能和 Anthropic 自报 Opus 列交换。对于 GPT-4T，附录的部分值和快照同名模型有数值差异，例如 HumanEval 87.1 与快照两配置 87.6 / 88.2，不能给整个参照列强行贴同一系统提示及复跑标签。

### 独立核查 2：题目、候选答案和表上分数不一一对应

[GPQA 基准原作 v1，Table 2](https://arxiv.org/html/2311.12022v1) 区分 **Diamond 198、Main 448、Extended 546**。只按六月 Diamond 行，3.5 Sonnet 对 Opus 的同档差分别是 **59.4−50.4＝9.0 点**（0-shot CoT）和 **67.2−59.5＝7.7 点**（5-shot、Maj@32）。把新模型的 67.2 和旧模型 50.4 相减会得到 16.8 点，但把代际、示例数和生成预算都混进来。即便同在新模型内，从 59.4→67.2 也不能拆出多少只因投票；六月附录没给这一模型不投票的 5-shot CoT 对照、逐轮结果或重复次数。Maj@32 是同题生成多份答案再以票数选最终答案，32 份不是 32 道新题，也不是 pass@32。59.4% 若强行解释成一次覆盖 198 题并独立二元打分，117/198≈59.09%、118/198≈59.60%，都不会显示 59.4%；这反证简单的直除解释，并未告诉我们六月到底平均了多少轮。[OpenAI 同期的静态评测文件](https://github.com/openai/simple-evals/blob/294cb1fb18f7aed4e21dc567350b0761a9e6f699/gpqa_eval.py#L16-L34) 以 Diamond 为默认并默认做四次、重排选择项，进一步说明“0-shot”不等于“全套一次”。开源文件的默认值不能反向证明公布分数对应那次确切运行。

[HumanEval 原作 §2.1](https://arxiv.org/pdf/2107.03374#page=2) 有 **164 个 Python 函数题**，以单元测试评估功能正确性；同一题的多个样本可以估计 pass@k。六月表只显式标 0-shot。若每题只产一个判分，150/164＝91.46%，151/164＝92.07%（一位小数 92.1%），两者都不能精确生成 **92.0%**。公开材料没有六月 Claude 的逐题样本数量与聚合权重，不能把 92.0% 还原为“151 题解决”，更不能迁移为真实仓库任务的成功率。

## 四、视觉结果：五个量尺、四项表中最高、三种可复核比较

[发布视觉原图](https://assets.claude.com/71630691c4bff2e7206110c2a63cd750d93a5de0.png) 对应[六月附录 Table 2，p. 2](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf#page=2)。五行都标 0-shot，MMMU、MathVista 和 ChartQA 另外标 CoT；没有显示统一后端和输入处理。以下都是对应指标的 0–100 表示：

| 任务与划分 | 3.5 Sonnet | 3 Opus | 3 Sonnet | GPT-4o | GPT-4T | Gemini 1.5 Pro |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| MathVista testmini，视觉数学答对率 | 67.7 | 50.5 | 47.9 | 63.8 | 58.1 | 63.9 |
| AI2D test，科学图解答对率 | 94.7 | 88.1 | 88.7 | 94.2 | 89.4 | 94.4 |
| MMMU validation，视觉问答答对率 | 68.3 | 59.4 | 53.1 | **69.1** | 63.1 | 62.2 |
| ChartQA test，relaxed accuracy | 90.8 | 80.8 | 81.1 | 85.7 | 78.1 | 87.2 |
| DocVQA test，ANLS | 95.2 | 89.3 | 89.5 | 92.8 | 87.2 | 93.1 |

- **复核 3，平均“提高 10%”是什么？** [AWS 发布文](https://aws.amazon.com/blogs/aws/anthropics-claude-3-5-sonnet-model-now-available-in-amazon-bedrock-the-most-intelligent-claude-model-yet/) 转述大部分视觉评测平均好约 10%。把五行对 Opus 的绝对差列出是 **17.2、6.6、8.9、10.0、5.9 分**，等权得 **9.72 分**；若每行先除旧分再等权，得 **15.10% 相对增益**。前者接近 10 是一种重建，不证明传播材料采用了这个算法。ANLS 是归一化编辑相似度的平均，不能把它和几个答对率汇合成“所有视觉题准确率增加 9.72 个百分点”；各测试集规模也不同。
- **复核 4，MMMU 的例外有多大？** [MMMU 原作 v3 §3.1 / Table 1](https://arxiv.org/html/2311.16502v3) 有 **150 dev / 900 validation / 10,500 test**，原基准用按题等权准确率。若两组公布值都来自完整 900 道验证题、同样二元打分、一次运行且舍入到一位小数，68.3、69.1 可分别对应 **615、622** 个正确，净差 7。即便此假设成立，逐题联合结果未公开，不能说两者“只在 7 题上不同”或小差有统计显著性；不是 10,500 测试题。MathVista 则是 [testmini 的 1,000 项](https://mathvista.github.io/)，不可给它沿用 MMMU 分母。
- **一手基线来源校验。** [Gemini 1.5 v3 Table 18](https://arxiv.org/html/2403.05530v3#S6.T18) 的五项数与六月卡的 Gemini 列逐项匹配；Google 还明确在 **DocVQA 向模型提供 Google Cloud OCR 的额外标注**，AI2D 采用透明框的评测设置。由此只能说 95.2 对 93.1 是发布表中的系统结果，仍未固定底层模型收到的同一份视觉输入。AI2D 对最强所列外部参照仅 **0.3 点**，有同名测试不足以说明微差可重现。
- **ChartQA 的 90.8 不等于 OCR 字符全对。** [原作 Table 2 / §5.1](https://arxiv.org/html/2203.10244#S5.SS1) 的 test 由人工题和生成题各 **1,250** 组成，数值答案允许相对金标约 5% 偏差，非数值要求精确匹配。80.8→90.8 是 +10.0 个绝对点：若均覆盖 2,500 项，它相当于**净增加约 250 个合格判分**，相对减少约 52% 的不合格比例，不表示这些都是 OCR 错误，更不能确定哪些是人工题、哪些被新模型回退。公告中的“能转写不完美图片”是一种可能用法；没有单独对低质扫描、不同语言、手写体和多页连贯性给出同口径字错率。

## 五、内部编码、人类偏好与 Artifacts：三个不同对象

**64% 来自哪次测量。** [附录 §2 和 Table 3，pp. 1、3](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf#page=3) 以真实开源 PR 为题目来源，给自然语言维护需求和指定仓库，而不是已有修复；在离线隔离环境中允许模型借助工具阅读、编辑、测试和迭代。典型改动在三四个文件，最多二十个；最终方案要通过不可见的测试组，包括该改动的功能和其余回归测试。单位是**一个仓库任务是否通过全部测试**，不是通过的测试条目百分比或一次生成是否正确。依次报告六月新 Sonnet **64%**、Opus **38%**、旧 Sonnet **21%**、Haiku **17%**。无模型调用或任务复现发生在本次精读中。

64−38＝**26 个百分点**，是旧比例的 **68.4% 相对增益**；若把不过关的任务改作分母，未通过比例 62→36，相对少 **41.9%**，是另一种问题。若把公开边际率当精确值且两者评在同一批任务中，必有 **26%–62%** 的任务仅新模型成功，也允许 **0%–36%** 仅旧模型成功；交集只被夹在 2%–38%。例如有 26% 新成功、0% 旧成功和有 62% 新成功、36% 旧成功这两种情形，净差都为 26 点。没有公开总题数、逐项配对、重复次数、工具额度/步数或真实运行成本，不能求确切命中数、计算显著性、把差归给权重本身或认定不回退。这一六月内部测试没有标作 SWE-bench Verified，不能拿后来报告的题数、scaffold 或成绩补它。

**60% 又是什么。** [附录 §2.1 / Fig. 3，pp. 3、5](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf#page=5) 是评审按任务说明在两个模型回答间择优；作者沿用 [三月卡 §5.5](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=12) 的成对偏好方法。图中的旧 Opus 是 50% 参照线，绝不是“原版只能解一半题”。普通使用的编码、文档、创作、多语、指令遵守、视觉指令遵守分别为 **60、66、62、55、56、61%**；专业任务的法律 82、金融与哲学各 73，都是各自对 Opus 的选择份额。选择份额有助于看见风格、表达与组织质量，不能代替正确率、医学/法律能力认证或 64% 的通过率。给定域的样本和评审次数、策略、误差条未公布，不能把小差按复杂度或域收敛为普遍人格/能力变化。

**Artifacts 是产品改变。** 首发页面展示聊天旁边的可迭代成果窗，把生成的文档、代码或网页设计从一串消息中独立出来。它先作为 Claude.ai 功能预览；团队共享知识、持久 Memory、更多集成等是同一文章的展望，不代表 6 月首发已具备。一个新界面减少了在聊天和稿件之间来回复制，并不能证明模型得分、代码正确率或开发交付时间提高。区分产品演示、模型评测和业务结果，才知道要为各自加什么验证。

## 六、200K 召回和拒答：看分层，不把汇总值扩写成万能保证

### 长上下文：同图里平均领先，有些长度并不领先

[附录 Table 5 / Figs. 1–2](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf#page=3) 的 Needle In A Haystack 问：把一个已知事实放在长文的不同位置后，能否按问题把它找出来？Figure 1 用热图分别显示长度和“针”位置；Figure 2 先在同一长度跨位置和样本汇总再连线。六月附录说用的是作者版本、图注有修改提示；三月[主卡 §5.8.2](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf#page=21) 描述了随机针/问题对与两种语料。不能只因旧列数值一致，就认定六月每个格子逐一用了同样的种子、样本顺序、权重或完整的重复数。

| 作者 Table 5 | 3.5 Sonnet | 3 Opus | 3 Sonnet | 3 Haiku | 2.1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 所测长度的平均召回 | 99.7% | 99.4% | 95.4% | 95.9% | 94.5% |
| 200K 单点的平均召回 | 99.7% | 98.3% | 91.4% | 91.9% | 92.7% |

同一表里，新 Sonnet 对 Opus 的绝对改进是 **跨长度 ＋0.3 点**，在 **200K ＋1.4 点**。按显示数，后者的未召回比例从 1.7% 到 0.3%，相对少约 82%；近顶分母很小，不能以此描述一般阅读能力相对进步 82%。[Figure 2 原图](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf#page=4) 在 150K 附近还有 Opus 高于新 Sonnet 的点。“两行都是 99.7”也只精确到显示位数。没有逐格成败记录和不确定性，不能承诺每个位置都成功。取一处指定事实与定位多份材料的冲突、跨文件合并或消化完整证据链并非同一问题。

### 拒答：比较对象决定结论

[附录 Table 4](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf#page=3) 把 WildChat 非毒性请求中的错误拒答和 XSTest 良性测试分开。对 Opus，六月首版在 WildChat 非毒性为 **11.0 对 11.9%**（−0.9 点），在 XSTest 为 **1.7 对 8.3%**（−6.6 点）；两组题不同，不宜加权平均或把较大的降幅代表所有真实用户。旧 Sonnet 与 Haiku 的 WildChat 良性误拒 **8.8%、6.6%**，反而比新 Sonnet 更低；但两者在 XSTest 上是 **36.6%、33.1%**。卡另列 WildChat 毒性子集的正确拒答，新旧 Opus 对照是 96.4 对 92.0%；它是不同的输入分母，不能拿来和前两行相减成“净安全率”。本报告不复现请求实例或更改防护的做法。

发布时 Anthropic 在其当时的 Responsible Scaling Policy 下给六月首版 **ASL-2**。[附录 §3，p. 6](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf#page=6) 说未触发全套协议的 4× **effective compute** 门槛，但仍安排针对性测试。该门槛不是模型实耗 FLOPs 或两倍速度的推导。厂商披露 UK AISI 接触接近最终的版本，并通过合作安排与 US AISI 分享结果；[英美备忘录](https://www.gov.uk/government/news/uk-united-states-announce-partnership-on-science-of-ai-safety) 能印证合作框架，不提供六月版独立逐项数据。[两机构后来公开的联合评测](https://www.aisi.gov.uk/blog/pre-deployment-evaluation-of-anthropics-upgraded-claude-3-5-sonnet) 明确针对 **10 月升级版**，不能倒写成 6 月结果。ASL-2 是当时测试与发布判断，不是官方外部认证或所有场景的风险上限。公告的用户提交数据训练承诺也按当时表述理解，不能由模型得分验证，更不能代替后续条款。

## 七、读这类发布时，可以复用的四张证据卡

| 实际可用的判断 | 可独立回查的材料与条件 | 不宜外推 |
| --- | --- | --- |
| 维持旧 Sonnet 标价时，新版在所列文本和视觉设置强于 Opus | [六月 Tables 1–2](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf#page=2)；[旧标价](https://www.anthropic.com/news/claude-3-family)；按相同输入/输出 token 数重算五分之一的 Opus 单价成本。 | 同任务的总交付成本与延迟也固定为旧款某个比例；读不出该提升由何种训练改变引起。 |
| “领先对手”从分数能读，必须先固定对手的提示版本 | [GPT-4o 发布期 simple-evals 快照](https://github.com/openai/simple-evals/blob/294cb1fb18f7aed4e21dc567350b0761a9e6f699/README.md#benchmark-results) 对 [六月文本原图](https://assets.claude.com/45a6520508e0cf54eee442917bfd765be861d537.png)：六个 GPT-4o 数吻合 chatgpt 配置，切换 assistant 列时 MMLU 差值 −0.4 变 ＋1.1。 | 不同厂的系统提示、基准划分、工具前处理和预算全相同；无条件 SOTA。 |
| 视觉五项的约 10 分改善是一个描述性读表结果 | [六月 Table 2](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf#page=2) 与 [Gemini v3](https://arxiv.org/html/2403.05530v3#S6.T18)：相对与绝对增益不同，OCR 输入不同；MMMU 的 900 验证题不是 10,500 测试题。 | 合并成一个总体视觉准确率，或认定任意文档检索、转写、图表推理皆改善同样幅度。 |
| 64% 只落在该内部仓库任务设置 | [六月 §§2–2.1 和 Tables 3–5](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf#page=3)：把全测通过、人工偏好、单针召回分开；只用边际率时不能复原配对结果。 | SWE-bench Verified 的成绩、真实仓库全面可靠性、没有人工审阅的部署承诺。 |

**缺的证据。** 主公告三张原图、六月独立附录与同期基线材料可查；没有厂商同题逐次输出、内部编码题目计数及配对、等工具/时延预算消融或实际服务时延分布。若要把结果用于一次受控的良性测量，先选定同一测试库、输入处理、工具预算及模型版本，再按题公开正确、失败和弃答的计数。就这份历史发布来说，最坚实的结论仍是：公布成本档位不变时，很多能力的量表跨过了旧 Opus；哪部分差距能跨产品、跨提示和跨任务保留下来，现有材料没有回答。
