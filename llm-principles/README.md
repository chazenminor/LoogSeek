# LLM 原理地图：从预测下一个词元到完成一项任务

**范围：2017 至 2026-12-15。** 以技术问题组织论文，不把发布时间当成技术继承关系。这里讲原理，独立于公司档案与其复核批次。

[精读书单](reading-list.md) · [第三轮：补齐原书单 35/35](round-03/README.md) · [① 架构与训练](readings/01-architecture-training.md) · [② 后训练与推理](readings/02-post-training-reasoning.md) · [③ 推理系统](readings/03-inference-systems.md) · [其他前沿实验室](../frontier-labs/README.md)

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
