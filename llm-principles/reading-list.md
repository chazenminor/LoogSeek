# LLM 精读路线：从一层注意力到一次可靠的回答

[LoogSeek 首页](../README.md) › [原理地图](README.md) › **原始书单 · Reading list**　｜　[六问索引](README.md#questions) · [按症状排查](README.md#diagnose)

**找讲解还是找原文？** 下表每行的篇名打开一手资料，「讲解」直达本库精读。要查全部 61 项，去[原理总表](../catalog/README.md#principles)。这里保留初版 35 项，另有[扩展 26 项与诊断课](#extensions)。

[架构与预训练 · A](#a) · [后训练与推理 · B](#b) · [推理系统 · C](#c) · [精读标准](#三组共用的验收标准)

**第一版：2017–2026。** 这份书单独立于公司档案。首轮覆盖 16 项，[第二轮](round-02/README.md)补 12 项，[第三轮](round-03/README.md)补齐余下 7 项。35/35 是讲解覆盖，不是全文复现。

贯穿三组的问题：给模型 100 行价目表，问三件商品的总价。为什么有时看错行（A），有时算错或无法解释（B），有时答对却等太久（C）？每次只改一个环节，分别测选行、算术、引用、首词元时间和后续间隔。

**前置知识：**点积、矩阵乘法、条件概率、对数。读 A03 前补幂律和约束优化，B02 前补交叉熵、KL 与二项逻辑模型，C01 前分清 FLOPs、存储容量与带宽。P0 为首轮主线，P1 为重要分叉，P2 为迁移检验。年份按作者预印本或官方发布首发计。

<a name="a"></a>

## A｜模型怎样利用前文？

[首轮讲解](readings/01-architecture-training.md)：A01 → A05 → A02 → A06 → A03 → A08 → A07 → A13。区分可见信息、训练目标和计算分配。

| 编号 | 一手原文 | 精读任务 |
|---|---|---|
| A01 · P0 | [Attention Is All You Need](https://arxiv.org/abs/1706.03762) · 2017 | [讲解](readings/01-architecture-training.md#a01注意力把回看哪里和带回什么拆开) · 读图 1 和 §3。手算三词元的一个注意力头，对比编码器、因果掩码、交叉注意力。 |
| A02 · P0 | [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) · 2020 | [讲解](readings/01-architecture-training.md#a05a02把各种任务放入同一个续写接口) · 固定权重，对比零、单、少样本。找一项多给例子没帮忙的任务，再看数据重叠分析。 |
| A03 · P0 | [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556) · 2022 | [讲解](readings/01-architecture-training.md#a06a03有限算力是模型大一点还是多读一点) · 读三种估计方法，画等训练算量曲线。计入推理后，原最优点还适用吗？ |
| A04 · P1 | [BERT](https://arxiv.org/abs/1810.04805) · 2018 | [讲解](round-02/01-objectives-data.md#a04bert为什么能看右边却不能直接照抄) · 给同一句画双向与因果可见性矩阵。遮盖目标的损失不能直接跟自回归困惑度排位。 |
| A05 · P0 | [原始 GPT 技术报告](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) · 2018 | [讲解](readings/01-architecture-training.md#a05a02把各种任务放入同一个续写接口) · 对照预训练目标和下游输入变换；标出微调时更新什么，再比 A02 的提示。 |
| A06 · P0 | [Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361) · 2020 | [讲解](readings/01-architecture-training.md#a06a03有限算力是模型大一点还是多读一点) · 读损失曲线斜率，核对训练停止点、词元数和计算口径为何与 A03 不同。 |
| A07 · P0 | [Switch Transformers](https://arxiv.org/abs/2101.03961) · 2021 | [讲解](readings/01-architecture-training.md#a07a13moe有八位专家每次请两位) · 手排一批词元，模拟专家容量溢出。分别统计总参数、激活参数、负载、通信。 |
| A08 · P0 | [RoFormer / RoPE](https://arxiv.org/abs/2104.09864) · 2021 | [讲解](readings/01-architecture-training.md#a08rope怎样在点积里装进距离) · 从二维旋转推到点积依赖位置差；判断恒等式为何不保证远距离检索。 |
| A09 · P1 | [DataComp-LM](https://arxiv.org/abs/2406.11794) · 2024 | [讲解](round-02/01-objectives-data.md#a09dclm为什么加进好书成绩反而下降) · 比对去重、质量筛选：模型、词元数、任务固定了吗？小规模结果能否外推？ |
| A10 · P1 | [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401) · 2020 | [讲解](round-02/02-retrieval-vision.md#a10rag先平均再相乘和先相乘再平均) · 对比 RAG-Sequence 与 RAG-Token 在哪一步对文档求和。分别记录漏召回和误读。 |
| A11 · P2 | [Ai2：Olmo Hybrid 官方博客](https://allenai.org/blog/olmohybrid) · 2026 | [讲解](round-03/a11-olmo-hybrid.md) · “少用 49% 词元”以达到相同 MMLU 表现为终点；代码和长上下文要另外核对。 |
| A12 · P2 | [Visual Instruction Tuning / LLaVA](https://arxiv.org/abs/2304.08485) · 2023 | [讲解](round-02/02-retrieval-vision.md#a12llava给语言模型装一个视觉转接头) · 追踪图像特征投影路径、两阶段冻结范围、视觉指令数据与评判来源。 |
| A13 · P0 | [Mixtral of Experts](https://arxiv.org/abs/2401.04088) · 2024 | [讲解](readings/01-architecture-training.md#a07a13moe有八位专家每次请两位) · 对照 A07 单专家与八选二；区分共享和专家参数，不用总数除以四替代激活量。 |

<a name="b"></a>

## B｜怎样学会有用地回答，怎样确定它答得对？

[首轮讲解](readings/02-post-training-reasoning.md)：B01 → B02 → B04 → B11。分开测训练偏好、答题时采样和事后解释。

| 编号 | 一手原文 | 精读任务 |
|---|---|---|
| B01 · P0 | [InstructGPT](https://arxiv.org/abs/2203.02155) · 2022 | [讲解](readings/02-post-training-reasoning.md#b01instructgpt预测文本不等于选出有用答案) · 看示范、排序、奖励、策略更新；查提示和标注者来源，偏好与公开任务分数分别怎么变。 |
| B02 · P0 | [Direct Preference Optimization](https://arxiv.org/abs/2305.18290) · 2023 | [讲解](readings/02-post-training-reasoning.md#b02dpo能否不单独训练一位评分老师) · 从 KL 约束推到偏好损失，标参考策略和系数，手算归一化常数为什么相消。 |
| B03 · P1 | [DeepSeek-R1](https://arxiv.org/abs/2501.12948) · 2025 | [讲解](round-03/b03-deepseek-r1.md) · 只作原理对照：分开 R1-Zero、R1 的冷启动和多阶段训练、蒸馏；判断哪些结果能归于强化学习。 |
| B04 · P0 | [Scaling LLM Test-Time Compute Optimally](https://arxiv.org/abs/2408.03314) · 2024 | [讲解](readings/02-post-training-reasoning.md#b04推理时计算多找几条路还是沿原路检查) · 并行采样与顺序修订的难度曲线；把生成、验证、难度估计都计入预算。 |
| B05 · P1 | [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903) · 2022 | [讲解](round-02/03-reasoning-verification.md#b05给模型看什么样的小票) · 尽量只改单步回答与附过程提示，记录尺度、任务和失败例；准确率不证明解释忠实。 |
| B06 · P1 | [Self-Consistency](https://arxiv.org/abs/2203.11171) · 2022 | [讲解](round-02/03-reasoning-verification.md#b06五张小票按哪一栏投票) · 把十次生成按答案投票，对比多数票、至少出现一次正确和随机一次正确。 |
| B07 · P1 | [Let’s Verify Step by Step](https://arxiv.org/abs/2305.20050) · 2023 | [讲解](round-02/03-reasoning-verification.md#b07把票数换成审核分能救回少数派吗) · 比过程监督与结果监督对同批候选的排序；区分生成器能力、选优质量和候选数。 |
| B08 · P1 | [DAPO](https://arxiv.org/abs/2503.14476) · 2025 | [讲解](round-03/b08-dapo.md) · 读动态采样、词元损失和超长输出消融；用一长一短答案比较按样本或按词元平均。 |
| B09 · P1 | [LiveBench](https://arxiv.org/abs/2406.19314) · 2024 | [讲解](round-02/04-benchmarks-agents.md#b09livebench先把考卷和计分办法钉住) · 核对题目时间窗、更新频率、版本和客观判分；降低数据污染风险不是排除污染。 |
| B10 · P2 | [τ²-Bench](https://arxiv.org/abs/2506.07982) · 2025 | [讲解](round-02/04-benchmarks-agents.md#b10τ-bench答得像完成了不等于世界变对了) · 画一个用户和助手都能改的状态表，分开终态、沟通与工具错误；查重试一致性。 |
| B11 · P0 | [Language Models Don’t Always Say What They Think](https://arxiv.org/abs/2305.04388) · 2023 | [讲解](readings/02-post-training-reasoning.md#b11过程文字能否解释模型为什么这样答) · 观察提示偏差如何改变答案而不出现在解释，注意人工核查比例的分母。 |
| B12 · P2 | [Ai2：Olmicro 官方博客](https://allenai.org/blog/olmicro) · 2026 | [讲解](round-03/b12-olmicro.md) · 数学后训练图每尺寸挑最佳运行且题池不同；分开 MATH-500、AIME、采样数与截断规则。 |

<a name="c"></a>

## C｜相同的答案，能不能更快、更省？

[首轮讲解](readings/03-inference-systems.md)：C01 → C02 → C03 → C09。区别搬运、显存碎片、串行轮次与存储精度。

| 编号 | 一手原文 | 精读任务 |
|---|---|---|
| C01 · P0 | [FlashAttention](https://arxiv.org/abs/2205.14135) · 2022 | [讲解](readings/03-inference-systems.md#flashattention桌上只放得下一页怎样算对加权平均) · 手算两块在线 softmax 的运行最大值、分母与加权和，指出仍然存在的二次计算量。 |
| C02 · P0 | [PagedAttention / vLLM](https://arxiv.org/abs/2309.06180) · 2023 | [讲解](readings/03-inference-systems.md#pagedattention书不必放在一整排连续书架) · 给长短请求分 KV 块，数尾部空位，分开分页、前缀共享与写时复制。 |
| C03 · P0 | [Speculative Decoding](https://arxiv.org/abs/2211.17192) · 2022 | [讲解](readings/03-inference-systems.md#投机解码大模型怎样批改草稿才不偏) · 手算两项分布的接受率、残差采样与恢复分布；加入草稿成本，找反而变慢的条件。 |
| C04 · P1 | [Grouped-Query Attention](https://arxiv.org/abs/2305.13245) · 2023 | [讲解](round-02/05-serving.md#c04gqa同一份价目表不必每人各存一份) · 固定查询头数变更 KV 头数，重算缓存，核对从旧检查点继续训练的成本和质量。 |
| C05 · P1 | [AWQ](https://arxiv.org/abs/2306.00978) · 2023 | [讲解](round-03/c05-awq.md) · 区分量化对象与用于统计指导的数据；分别报告权重压缩、实际显存和延迟。 |
| C06 · P1 | [Sarathi-Serve](https://arxiv.org/abs/2403.02310) · 2024 | [讲解](round-02/05-serving.md#c06sarathi-serve把长输入切块让旧请求继续说话) · 画长输入分块、短请求解码交错的调度线，看首词元与后续间隔的高分位数。 |
| C07 · P1 | [DistServe](https://arxiv.org/abs/2401.09670) · 2024 | [讲解](round-02/05-serving.md#c07distserve分成两条队伍还得交接资料) · 对比预填充/解码共置与分离，计入互联带宽和 KV 迁移，只数满足延迟目标的请求。 |
| C08 · P2 | [Together AI：FlashAttention-4 官方博客](https://www.together.ai/blog/flashattention-4) · 2026 | [讲解](round-03/c08-flashattention4.md) · 对照 B200 上矩阵乘法、指数运算和共享内存；记精度、长度、对照版本，勿外推到整个服务。 |
| C09 · P0 | [KIVI](https://arxiv.org/abs/2402.02750) · 2024 | [讲解](readings/03-inference-systems.md#kivi同样压到-2-位键和值为什么要横竖分开) · 查按通道量化键、按词元量化值的证据；计入高精度残段、元数据和质量代价。 |
| C10 · P1 | [SGLang](https://arxiv.org/abs/2312.07104) · 2023 | [讲解](round-03/c10-sglang.md) · 三条提示画出前缀树并手算可复用 KV；用无共享前缀及缓存淘汰作反例。 |

## 三组共用的验收标准

1. 记录原始链接、版本、实际读过的章节、图表和未获得的材料；区分摘要、作者博客、论文和团队外复现。
2. 讲清原方案在哪一步失效或太贵，给可手算的例子，指出类比在哪儿失效。
3. 定义符号、形状、单位、约束和近似条件；推一步关键等式并检验边界。
4. 定位至少一张图或表，记基线、样本、预算、指标和结果，找一个失效或不可比条件。
5. 分开作者结论、读者推断和未证实的推广。多张同论文图表不是独立复现。
6. 回到价目表题，设计只改一个变量的对照，注明是原文测量、手算还是尚未执行的实验。

<a name="extensions"></a>

## 原书单之后 | Extensions

[按轮次和编号选读](README.md#各轮精读) · [按问题选读](README.md#questions) · [查诊断案例](round-12/README.md#症状)

**第四轮扩展（原书单外 4 项）：**[分词、多语言与训练并行](round-04/README.md)，包括 SentencePiece、分词器效果对照、ZeRO、Megatron-LM。原书单仍为 35/35。

**第五轮扩展（原书单外 4 项）：**[长上下文证据诊断](round-05/README.md)，对读 RULER、NoLiMa、BABILong、LongBench v2。原书单仍为 35/35；第四、五轮共补充 8 项。

**第六轮扩展（原书单外 3 项）：**[原生多模态](round-06/README.md)，对读 Chameleon、Transfusion 和 Qwen2.5-Omni。原书单仍为 35/35；第四至第六轮共补充 11 项。

**第七轮扩展（原书单外 3 项）：**[优化器与训练数据](round-07/README.md)，对读 AdamW、Muon 与 FineWeb。原书单仍为 35/35；第四至第七轮共补充 14 项。

**第八轮扩展（原书单外 3 项）：**[长任务、工具可靠性与可解释性](round-08/README.md)，对读 METR 时间跨度、τ-bench 与 Sparse Feature Circuits。原书单仍为 35/35；第四至第八轮共补充 17 项。

**第九轮扩展（原书单外 3 项）：**[重试、过程约束与状态核验](round-09/README.md)，对读 Reflexion、ToolSandbox 与 AgentFaultBench。原书单仍为 35/35；第四至第九轮共补充 20 项。

**第十轮扩展（原书单外 3 项）：**[示例怎样传递规则](round-10/README.md)，对读 Induction Heads、Function Vectors 与 Which Attention Heads Matter for In-Context Learning?。原书单仍为 35/35；第四至第十轮共补充 23 项。

**第十一轮扩展（原书单外 3 项）：**[从看见按钮到做完事情](round-11/README.md)，对读 SeeClick、VisualWebArena 与 AndroidWorld。原书单仍为 35/35；第四至第十一轮共补充 26 项。

**第十二轮整合（不新增论文）：**[故障诊断地图](round-12/README.md)。按实际症状检索、对读与复核原书单和补充精读；总数仍为 61 篇（35＋26）。

**仍待深入：**适合作为下一阶段的问题：如何在界面、任务族和流程同时变动时仍然可靠恢复，以及这些评测能否预测真实使用中的失败。新文献以能增加机制理解或改变结论为准，不按榜单刷新次数更新。

[回到原理地图](README.md) · [全仓索引](../catalog/README.md)
