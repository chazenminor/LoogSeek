# LLM 原理地图：从预测下一个词元到完成一项任务

[LoogSeek 首页](../README.md) › [全仓索引](../catalog/README.md) › **LLM 原理 · Principles**　｜　[公司档案](../tech-blog-archive/README.md) · [前沿实验室](../frontier-labs/README.md)

**61 项精读，2017 至 2026-12-15。** 前三轮覆盖[原书单 35 项](reading-list.md)，第四至十一轮补充 26 项，第十二轮用财报题整合前十一轮，不新增论文。按编号计，和公司档案分开。

[六问索引](#questions) · [按症状排查](#diagnose) · [各轮精读](#各轮精读) · [学习路线图](#先拿一道题走遍地图) · [最小实验](#阅读时的最小实验)

**查编号**：在本页按 Ctrl+F 或 ⌘F，点击篇名直达讲解。查完整目录用[原理总表](../catalog/README.md#principles)，跨库查术语用[检索入口](../reader/README.md)。

<a name="questions"></a>

## 六问索引 | Questions

| 想弄懂什么 | 先分清哪两件事 |
| --- | --- |
| [01 · 模型究竟看见了什么？](#q1) | 资料在原件里，还是进了模型输入？ |
| [02 · 大模型怎样学出来？](#q2) | 每秒处理的样本多，还是一次更新耗时短？ |
| [03 · 信息怎样跨长度与模态传递？](#q3) | 能找回支撑句，还是能按顺序更新答案？ |
| [04 · 为什么给出这个答案？](#q4) | 候选里有正确答案，还是能挑中它？ |
| [05 · 服务到底快在哪里？](#q5) | 单个内核快，还是整项任务快？ |
| [06 · 怎样证明事情办完了？](#q6) | 助手说已保存，还是文件真的符合要求？ |

<a name="diagnose"></a>

## 按症状排查 | Diagnose

[两份财报例题](round-12/README.md#例题)中，用 120 还是 135 作分母，连增长排名都会翻转。下面七条直接跳到第十二轮的对照实验设计，例题不是模型实测。

| 看到的现象 | 先查哪一步 |
| --- | --- |
| 引用了真实数字，漏掉决定口径的附注 | [证据：附注进了输入吗？](round-12/README.md#证据) |
| 已看到 135，仍选 120 | [规则：用的是哪一版比较数？](round-12/README.md#规则) |
| 取数正确，增长率或名次不对 | [计算：是算式错，还是挑错答案？](round-12/README.md#计算) |
| 结论正确，写错文件 | [操作：实际写到了哪里？](round-12/README.md#操作) |
| 保存超时，不确定能否重试 | [恢复：缺的是写入还是回执？](round-12/README.md#恢复) |
| 文件已生成，仍不能交差 | [验收：最后一次修改后谁读回了什么？](round-12/README.md#验收) |
| 生成更快，按时交付反而更少 | [延迟：时间花在等待、生成还是核验？](round-12/README.md#延迟) |

[故障诊断地图](round-12/README.md) · [复制记录表](round-12/README.md#记录) · [按环节查 61 项](round-12/README.md#索引) · [回到六问](#questions)

## 按问题精读 | Readings

点击每问开头的案例可直达具体小节。合读的两个编号可能指向同一节；公司对照不计入 61 项。

<a name="q1"></a>

### 01 · 模型究竟看见了什么？（10 项）

**蓝杯价目表** · [模型报了昨天的价格。它拿错了表，还是看错了行？](round-02/02-retrieval-vision.md#回到蓝杯怎么分清是哪一步出了错)

- **分词与位置**　[D01 SentencePiece](round-04/d01-sentencepiece.md) · [D02 分词器评估](round-04/d02-tokenizer-evaluation.md) · [A08 RoPE](readings/01-architecture-training.md#a08rope怎样在点积里装进距离)
- **可见范围与预测**　[A01 Transformer](readings/01-architecture-training.md#a01注意力把回看哪里和带回什么拆开) · [A04 BERT](round-02/01-objectives-data.md#a04bert为什么能看右边却不能直接照抄) · [A05 GPT](readings/01-architecture-training.md#a05a02把各种任务放入同一个续写接口) · [A02 GPT-3](readings/01-architecture-training.md#a05a02把各种任务放入同一个续写接口)
- **检索、视觉与历史状态**　[A10 RAG](round-02/02-retrieval-vision.md#a10rag先平均再相乘和先相乘再平均) · [A12 LLaVA](round-02/02-retrieval-vision.md#a12llava给语言模型装一个视觉转接头) · [A11 Olmo Hybrid](round-03/a11-olmo-hybrid.md)

[回到六问](#questions) · [同节合读说明](../reader/compare.md#shared)

<a name="q2"></a>

### 02 · 大模型怎样学出来？（10 项）

**Megatron-LM §5** · [同一次计时，按论文口径算出的 52.38% 与换算的 39.3% 各计入了哪些运算？](round-04/d04-megatron-lm.md#5复算-502-pflops同一次计时为什么既能算出-52也能算出-39)

- **规模与专家**　[A06 Scaling Laws](readings/01-architecture-training.md#a06a03有限算力是模型大一点还是多读一点) · [A03 Chinchilla](readings/01-architecture-training.md#a06a03有限算力是模型大一点还是多读一点) · [A07 Switch](readings/01-architecture-training.md#a07a13moe有八位专家每次请两位) · [A13 Mixtral](readings/01-architecture-training.md#a07a13moe有八位专家每次请两位)
- **数据与优化**　[A09 DCLM](round-02/01-objectives-data.md#a09dclm为什么加进好书成绩反而下降) · [G03 FineWeb](round-07/g03-fineweb.md) · [G01 AdamW](round-07/g01-adamw.md) · [G02 Muon](round-07/g02-muon.md)
- **并行训练**　[D03 ZeRO](round-04/d03-zero.md) · [D04 Megatron-LM](round-04/d04-megatron-lm.md)

[回到六问](#questions) · [原始书单与前置知识](reading-list.md)

<a name="q3"></a>

### 03 · 信息怎样跨长度与模态传递？（11 项）

**BABILong §4** · [QA1 长度 128K：单句检索前五命中率 98%，这批题最后答对了多少？](round-05/e03-babilong.md#4--句子找到了事件的先后还在吗)

- **图像、音频与视频**　[F01 Chameleon](round-06/f01-chameleon.md) · [F02 Transfusion](round-06/f02-transfusion.md) · [F03 Qwen2.5-Omni](round-06/f03-qwen2-5-omni.md)
- **长文检索与组合**　[E01 RULER](round-05/e01-ruler.md) · [E02 NoLiMa](round-05/e02-nolima.md) · [E03 BABILong](round-05/e03-babilong.md) · [E04 LongBench v2](round-05/e04-longbench-v2.md)
- **示例学习与机制检验**　[J01 归纳头](round-10/j01-induction-heads.md) · [J02 函数向量](round-10/j02-function-vectors.md) · [J03 注意力头干预](round-10/j03-which-heads.md) · [H03 稀疏特征回路](round-08/h03-sparse-feature-circuits.md)

[回到六问](#questions) · [长文找证据：从公司档案到评测](../reader/compare.md#long-context)

<a name="q4"></a>

### 04 · 为什么给出这个答案？（10 项）

**DeepSeek-R1 §5** · [同是 86.7%，究竟是哪个模型、哪一版、几份答案投票？](round-03/b03-deepseek-r1.md#5同一个-867可能是哪一次答题)

- **偏好与解释**　[B01 InstructGPT](readings/02-post-training-reasoning.md#b01instructgpt预测文本不等于选出有用答案) · [B02 DPO](readings/02-post-training-reasoning.md#b02dpo能否不单独训练一位评分老师) · [B11 解释忠实性](readings/02-post-training-reasoning.md#b11过程文字能否解释模型为什么这样答)
- **生成与审核**　[B04 推理时计算](readings/02-post-training-reasoning.md#b04推理时计算多找几条路还是沿原路检查) · [B05 CoT](round-02/03-reasoning-verification.md#b05给模型看什么样的小票) · [B06 Self-Consistency](round-02/03-reasoning-verification.md#b06五张小票按哪一栏投票) · [B07 逐步验证](round-02/03-reasoning-verification.md#b07把票数换成审核分能救回少数派吗)
- **奖励与样本**　[B03 DeepSeek-R1](round-03/b03-deepseek-r1.md) · [B08 DAPO](round-03/b08-dapo.md) · [B12 Olmicro](round-03/b12-olmicro.md)

[回到六问](#questions) · [同一报告，评测与训练怎么对读](../reader/compare.md)

<a name="q5"></a>

### 05 · 服务到底快在哪里？（10 项）

**公司对照 · Gemma 3n §5.1** · [同一台 S24 Ultra 从 CPU 换到 GPU，预填充和解码都变快了吗？](../tech-blog-archive/lab-reports/google/2025-06-26-gemma-3n-developer-guide.md#51-有条件的实测同机同一测试窗口里prefill-和-decode-确实不同)

- **计算与存储**　[C01 FlashAttention](readings/03-inference-systems.md#flashattention桌上只放得下一页怎样算对加权平均) · [C08 FlashAttention-4](round-03/c08-flashattention4.md) · [C02 PagedAttention](readings/03-inference-systems.md#pagedattention书不必放在一整排连续书架) · [C04 GQA](round-02/05-serving.md#c04gqa同一份价目表不必每人各存一份)
- **压缩与解码**　[C05 AWQ](round-03/c05-awq.md) · [C09 KIVI](readings/03-inference-systems.md#kivi同样压到-2-位键和值为什么要横竖分开) · [C03 投机解码](readings/03-inference-systems.md#投机解码大模型怎样批改草稿才不偏)
- **调度与复用**　[C06 Sarathi-Serve](round-02/05-serving.md#c06sarathi-serve把长输入切块让旧请求继续说话) · [C07 DistServe](round-02/05-serving.md#c07distserve分成两条队伍还得交接资料) · [C10 SGLang](round-03/c10-sglang.md)

[回到六问](#questions) · [查交付延迟](round-12/README.md#延迟)

<a name="q6"></a>

### 06 · 怎样证明事情办完了？（10 项）

**τ-bench §5** · [同样试四次，「至少一次成功」和「每次都成功」为何能给出相反判断？](round-08/h02-tau-bench.md#5同样四次尝试为什么一个分数升另一个降)

- **评测版本与可靠性**　[B09 LiveBench](round-02/04-benchmarks-agents.md#b09livebench先把考卷和计分办法钉住) · [B10 τ²-Bench](round-02/04-benchmarks-agents.md#b10τ-bench答得像完成了不等于世界变对了) · [H01 METR 时间跨度](round-08/h01-metr-time-horizon.md) · [H02 τ-bench](round-08/h02-tau-bench.md)
- **从观察到操作**　[K01 SeeClick](round-11/k01-seeclick.md) · [K02 VisualWebArena](round-11/k02-visualwebarena.md) · [K03 AndroidWorld](round-11/k03-androidworld.md)
- **重试与状态核验**　[I01 Reflexion](round-09/i01-reflexion.md) · [I02 ToolSandbox](round-09/i02-toolsandbox.md) · [I03 AgentFaultBench](round-09/i03-agentfaultbench.md)

[回到六问](#questions) · [复制核验记录表](round-12/README.md#记录)

## 各轮精读

- 第一轮（16 项）：[① 架构与训练](readings/01-architecture-training.md) · [② 后训练与推理](readings/02-post-training-reasoning.md) · [③ 推理系统](readings/03-inference-systems.md)
- [第二轮：价目表的答案对了，证据也对吗？](round-02/README.md)（12 项）
- [第三轮：补齐原书单 35/35](round-03/README.md)（7 项）
- [第四轮：分词与训练并行](round-04/README.md)（D01–D04）
- [第五轮：长上下文证据诊断](round-05/README.md)（E01–E04）
- [第六轮：原生多模态](round-06/README.md)（F01–F03）
- [第七轮：优化器与训练数据](round-07/README.md)（G01–G03）
- [第八轮：长任务、工具可靠性与可解释性](round-08/README.md)（H01–H03）
- [第九轮：重试、过程约束与状态核验](round-09/README.md)（I01–I03）
- [第十轮：示例怎样传递规则](round-10/README.md)（J01–J03）
- [第十一轮：从看见按钮到做完事情](round-11/README.md)（K01–K03）
- [第十二轮整合：从症状定位故障](round-12/README.md)（不新增论文）

[分组书单与精读标准](reading-list.md#三组共用的验收标准) · [回到六问](#questions)

## 先拿一道题走遍地图

给模型两份不同年份的财报，问：“哪一年海外收入增长更快？请列出依据。”它得看懂表格，找对年份，辨清同比和绝对额，算出结果，再指出出处。答错时，增加参数、延长上下文、给它计算器，分别可能修复哪一步？

```mermaid
flowchart TD
    A["Transformer：信息怎样流动？"] --> B["预训练：知识与能力怎样学来？"]
    B --> C["数据、规模与稀疏专家"]
    B --> D["后训练：哪些回答更合适？"]
    B --> E["多模态、长上下文与检索"]
    D --> F["推理时计算：怎样探索和验证？"]
    E --> G["工具与智能体：怎样观察和行动？"]
    F --> G
    A --> H["计算与存储：怎样降低代价？"]
    H --> F
    H --> E
    G --> I["评测：究竟哪一步变好了？"]
    I -.反馈.-> B
    I -.反馈.-> D
```

箭头表示学习依赖或相互作用。比如检索可以接到基础模型上，无须等到智能体出现。

## 输入表示与训练基础设施

[第四轮](round-04/README.md)补两条基础线：分词器决定原始文字怎样占用模型的输入位置；并行策略决定一次训练步的状态和计算怎样分布到多张卡。前者要把分词长度和任务效果分开，后者要把能装下和跑得快分开。

## 2017–2020｜把上下文变成预测

[Transformer](https://arxiv.org/abs/1706.03762) 最初解决翻译问题。把注意力想成查资料：查询向量 $q_i$ 提出问题，键 $k_j$ 像索引，值 $v_j$ 是取回的内容。单个注意力头计算：

$$
a_{ij}=\frac{\exp(q_i^\top k_j/\sqrt{d_k})}{\sum_{m\in S_i}\exp(q_i^\top k_m/\sqrt{d_k})},
\qquad h_i=\sum_{j\in S_i}a_{ij}v_j .
$$

$d_k$ 是键的维度，$S_i$ 是可见位置。若两个缩放后的分数分别是 $\ln 3$ 和 0，权重就是 ¾ 和 ¼。它混合的是向量，不能据此断言第一份资料有 75% 的可信度。

**同一套积木，两种训练题。** [BERT](https://arxiv.org/abs/1810.04805) 让模型根据左右文补空；[GPT](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) 沿着已有前缀预测下一个词元。后者把整段文本的概率拆成：

$$
p_\theta(x_{1:T})=\prod_{t=1}^{T}p_\theta(x_t\mid x_{<t}).
$$

训练时已知整段文本，可用因果掩码并行计算各位置损失；生成时下一个前缀取决于刚生成的词元。[GPT-3](https://arxiv.org/abs/2005.14165) 展示了在提示中给几个示例就能改变任务表现，模型权重不必随之更新。

## 2020–2023｜分岔：记得多、找得到、用得起

| 问题 | 方法 | 代价或边界 |
|---|---|---|
| 同样训练预算，模型该多大？ | [Chinchilla](https://arxiv.org/abs/2203.15556) 联合考察参数量与训练词元数 | 训练损失最优的配置，未必适合长期高频服务。 |
| 能否扩大容量而不每次全算？ | [Switch Transformer](https://arxiv.org/abs/2101.03961) 把每个词元路由到一个前馈专家 | 专家要存储，分布式路由有通信开销，负载也可能不均。 |
| 新财报还没进训练集怎么办？ | [RAG](https://arxiv.org/abs/2005.11401) 先检索，再据文生成；[Flamingo](https://arxiv.org/abs/2204.14198) 把视觉信息接入语言模型 | 找到文件、读对表格、答案有依据，要分别检查。 |
| 长文怎样记位置、降开销？ | [RoPE](https://arxiv.org/abs/2104.09864) 用旋转编码相对位置；[FlashAttention](https://arxiv.org/abs/2205.14135) 分块减少数据搬运；[PagedAttention](https://arxiv.org/abs/2309.06180) 分页管理键值缓存 | 三者分别改变位置表达、运算调度、内存管理。精确全注意力的稠密两两比较仍随长度平方增长。 |

## 2022–2025｜分清“怎样教”和“答题时怎样算”

**改变权重。** [InstructGPT](https://arxiv.org/abs/2203.02155) 先让模型模仿示范，再用人类排序训练奖励模型并优化回答策略。[DPO](https://arxiv.org/abs/2305.18290) 从成对偏好直接优化策略。[Tülu 3](https://arxiv.org/abs/2411.15124) 还用可程序核验的结果训练模型。财报题里，核算除法容易；确认分子分母属于同一会计口径，则要读脚注。

**固定权重。** 可让模型[采样多条路径再投票](https://arxiv.org/abs/2203.11171)，也可[按题目难度分配验证和修改预算](https://arxiv.org/abs/2408.03314)。[Qwen3](https://arxiv.org/abs/2505.09388) 将思考预算作为可调选项。若每条路径都抄错同一个数，多数票只会让错误更一致。

**接上环境。** [ReAct](https://arxiv.org/abs/2210.03629) 把推理、行动和新观察交替起来。查到脚注后可以改用可比数据，再调用计算器。评测得记录取数、计算和引用各在哪一步失败。

## 2026｜几条支线开始合流

- **哪些层需要逐字回看？** [Mamba](https://arxiv.org/abs/2312.00752) 用选择性状态更新概括历史。[Olmicro（11 月 30 日）](https://allenai.org/blog/olmicro) 采用另一种递归机制 Gated DeltaNet，80% 递归层搭配 20% 全注意力层。值得测的是长文中部证据能否被取回，而不只看窗口长度。
- **稀疏和混合能一起用吗？** [Nemotron 3 Super](https://research.nvidia.com/labs/nemotron/Nemotron-3-Super/) 同时采用混合序列架构和 MoE。[Ai2 12 月 10 日预告](https://allenai.org/blog/google-cloud-neurips) 的下一版 Olmo 总参数 72.6B，每词元激活 4.1B；当时后训练仍在进行。激活比例不能直接换算成实测加速比。
- **谁判断任务做完了？** [MolmoWeb 2（12 月 2 日）](https://allenai.org/blog/molmoweb2) 用模型裁判评价整段网页操作。裁判打高分与用户要求真正满足之间，还需要独立核对。

## 阅读时的最小实验

回到财报题：保持问题和答案不变，依次给模型原始文档、正确段落、整理好的数值、计算器。每轮只改一项，分别记录取数正确率、计算正确率、引用支持率、延迟和成本。再把正确段落从开头挪到中间，参照 [Lost in the Middle](https://arxiv.org/abs/2307.03172) 检查位置效应。这样才能判断下一步该改检索、模型，还是工具。

[第五轮：长上下文证据诊断](round-05/README.md)把这个实验拆成三步：证据是否完整进入输入、模型是否找齐证据、给齐后是否能组合出正确判决。

[回到六问](#questions) · [按症状排查](#diagnose) · [各轮精读](#各轮精读) · [全仓索引](../catalog/README.md)
