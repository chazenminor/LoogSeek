# Gemma 3n：E2B 为何有 50 亿参数？

> ID: MK-20261213-LR-489 · Google 历史索引 #118 · 原始报道：2025-06-26 · 逐篇精读返工
> 主来源：[Google Developers Blog 首发](https://developers.googleblog.com/en/introducing-gemma-3n-developer-guide/) · [Google 模型概览](https://gemma.ai/models/gemma-3n/) · [Google 模型卡](https://gemma.ai/models/gemma-3n/model-card/) · [谷歌发布的 MatFormer 配置数据](https://huggingface.co/datasets/google/gemma3n-slicing-configs/tree/cf93a642430e7e6891ca38537b5c8d8dd9ba5a7e) · [联合发布实现 Transformers v4.53.0](https://github.com/huggingface/transformers/tree/v4.53.0/src/transformers/models/gemma3n)

## 1. 大模型不一定全部挤在同一块内存里

Gemma 3n 的核心不是「把 50 亿个权重压缩成 20 亿个」，而是把端侧推理分解为不同类的约束：有哪些权重必须频繁访问，哪些只需按 token 查表，哪些只在图像或音频到来时有必要运行，哪些会随着序列拉长不断增长。然后分别改变**网络实际运行的层和宽度、权重存放的位置、要不要启动模态编码器、还有读写 KV 状态的次数**。这四件事都有条件地省钱，但省的不是同一本账。E2B 不是一个 2B 总参数检查点，不是 2 GB 整机内存保障，也不是以 MoE 路由将每个 token 送给 2B 大小的一组专家。

把这篇文章当成一堂「按资源瓶颈拆模型」的课，会比把它当做一张端侧排行榜更准确。一个看似反直觉的事实：Google 的 E2B 附图说 **标准路径加载 5.44B；轻路径仍需查可缓存的 2.55B 类嵌入数据，只把必须驻留并运行的文本核心算为 1.91B**。如果换成含图像的工作负载，1.91B 就不再描述全部启用模块；如果换成满窗和多个并发，权重不变，KV 和激活仍会涨。

**材料边界与版本。** 本次按 PaperMods Understand / Audit / Cards 复核原博客的图、5 月预览、原始配置数据、可公开读取的正式权重元数据、模型卡和发行前后的实现。只读取参数元数据和公开源代码，未调用任何模型、下载大型权重或实测设备。首发没有把 [Gemma 3: Technical Report](https://arxiv.org/abs/2503.19786)列为 3n 专属技术报告；它只适合作同家族的前代对照。MatFormer、LAuReL、AltUp、USM 是对应部件的研究原文，不能把它们单独论文的实验结果拼成 3n 联合消融。本稿没找到首发时单独公开的、覆盖完整 3n 训练和移动端测试设置的技术论文，因此把公开的证据颗粒度写出来，不补推训练 token、端侧硬件或未公开的音频指标。Gemma 4 后来也用了 E2B/E4B 型号名，不是这一代。

| 时间线 | 能归给这个版本的内容 |
|---|---|
| [2025-05-20 I/O 预览](https://developers.googleblog.com/en/introducing-gemma-3n/) | 先宣布 3n 架构和模型能力；早期 Android .task 包仅文本和视觉，应用的 4,096 预算不能代表整个模型的 32K 规格。Arena 图为 5 月 19 日快照。 |
| [2025-06-26 完整发布](https://gemma.ai/models/releases/#june-26-2025) | E2B/E4B 两个大小，分别有 PT 与 IT，共四个发行变体；提供小模型和定制切片方案，首发明确说同一部署实例的实时 E2B↔E4B 切换尚未交付。 |
| [同期合作方 Transformers 集成](https://huggingface.co/blog/gemma3n)与公开源代码 | 可验 FFN、音视适配、文本 decoder 与配置；不同框架的发布支持矩阵不同，如合作文当时把 llama.cpp 标为文本输入。有模型权重不等于每个推理栈可读每个模态。 |
| [后续官方文档](https://gemma.ai/models/gemma-3n/)、更换包的官方 Gallery、[2025-12 NPU 实测](https://developers.googleblog.com/en/mediatek-npu-and-litert-powering-the-next-generation-of-on-device-ai/) | 补充部署证据；不能用后来的量化包、运行器和新硬件反推首发平台的支持或速度。当前官网模型卡也是活动文档，本文明确把它的 FP32 结果与首发图分开。 |

## 2. 参数与内存至少有四个分母

### 2.1 直接读原图，算回 5.44B

[首发 PLE 原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image6_BdtLmLG.original.jpg)和[现版概览原图](https://gemma.ai/assets/gemma-3n/gemma-3n-parameters.png)对 E2B 使用相同四块。以下 **B=10⁹ 参数**，不能把参数数直接读成 GB。后两行是按已公布模块量作的预算示例，不是实际设备的显存计量。

| E2B 要执行的输入 | 文本核心 | 视觉 | 音频 | PLE 类参数 | 图示/推算的加速器权重规模 |
|---|---:|---:|---:|---:|---:|
| 标准路径，全加载 | 1.91B | 0.30B | 0.68B | 2.55B | **5.44B** |
| 轻路径，只做文本 | 1.91B | 跳过 | 跳过 | 2.55B 类数据走缓存/外置 | **1.91B** |
| 轻路径，有图或有声音（二选一） | 1.91B | 可加 0.30B | 可加 0.68B | 同上 | 约 **2.21B 图 / 2.59B 音** |
| 轻路径，图和音都驻留 | 1.91B | +0.30B | +0.68B | 同上 | 约 **2.89B** |

标准到纯文本轻路径减 **3.53B**（64.89%）：其中 **2.55B** 的处理方式改变，另 **0.98B** 来自没有加载两个模态模块。单独把 PLE 外置而继续保有两个编码器，算出的 2.89B 不是 1.91B；单独关闭编码器而不把这类嵌入移出去，则是 1.91+2.55=4.46B。这也解释为什么有些部署「不开音频就不跑它的编码器」，但权重文件不会变小。E4B 的官方话术是约 4B **有效**和约 8B **总**，未把 E2B 的整张分组图无条件套给 E4B。

### 2.2 公开发布的 safetensors 元数据是另一项可核对的数量

以 Google 发布者的 IT 权重为例，核对公开 [E2B 元数据](https://huggingface.co/api/models/google/gemma-3n-E2B-it?expand[]=safetensors&expand[]=sha)和 [E4B 元数据](https://huggingface.co/api/models/google/gemma-3n-E4B-it?expand[]=safetensors&expand[]=sha)，各自固定到[三分片目录](https://huggingface.co/google/gemma-3n-E2B-it/tree/5e092ebca197cdcd8d8b195040accf22693501bc)与[四分片目录](https://huggingface.co/google/gemma-3n-E4B-it/tree/c1221e9c62e34a43ab7ffacd1be0ea71f126ef10)加总。没有下载需要授权访问的原始权重或读取相应资产的受限配置，而是用公开文件列表、模型卡与实现交叉验证。

| Google IT 发布资产 | 公开参数计数 | 只加总权重分片（不含 tokenizer、文档） | 减去理论 BF16 张量字节的差 |
|---|---:|---:|---:|
| E2B，5e092ebc… | **5,439,438,272** BF16 | **10,879,085,840 B = 10.88 GB ≈ 10.13 GiB** | 209,296 B |
| E4B，c1221e9c… | **7,849,978,192** BF16 | **15,700,181,712 B = 15.70 GB ≈ 14.62 GiB** | 225,328 B |

理论值是参数数乘 2 字节。两行实际分片之和只比它们略大，与容器头部等开销的量级一致，但不把差额逐字节归因于某个元数据字段。模型卡的 benchmark 说用 **FP32 执行**；公开文件存为 **BF16** 是两种不同口径，它们同时为真。厂商另有端侧低位宽包，不能用这些文件大小作低位宽下的内存预测。

**一个保守的量纲检查。** 只拿文本轻路径的 1.91B 来算，BF16 原始权重约 3.82 GB；理想打包 INT4 仅给 0.955 GB，不含 scale、编码器、运行时工作区和 KV。E4B 约 4B 的有效权重，理想打包按 BF16 8 GB / INT4 2 GB。普通用户看到「低至 2/3 GB」应理解为预设设备、包、精度、路径下的可达到说法；首发所引用的正文没有给该数对应的上下文、batch、两个模态是否启用、内存测量边界、实际位宽与全部运行时配置。**文件、CPU/共享内存、加速器驻留权重、整机瞬时峰值**各自需要单独报告。运行时映射文件到内存时还涉及是否真的常驻、怎样数共享页；不等于多块内存简单相加。

### 2.3 PLE 为什么是「移动查表」，不是移除语义

标准模型只在入口把 token ID 转为向量；Gemma 3n 除主要 embedding 外，为每个 token 另拿到一组按层分配的低维输入，再结合主 embedding 的投影，在相应 decoder 层以门控、归一化后加入残差。直观上，不能仅凭这个结构就说哪一层储存了词形或哪一层储存语义；首发未作相应的定位消融。可以确认的是，机制提供了每层单独的、可学的词元侧信息。按当前输入只取一小撮条目，比把大表固定在加速器更有可行性，尤其是部署有高效 CPU / 快速存储查表时；代价是传输、随机访问及处理批量时的数据搬运。把表换放在快闪、把缓存构建在 CPU 或在运行期跳过数据不等同：前两个仍服务同一个 PLE，硬删除会改变模型。

[首发附近的固定 Transformers 配置](https://github.com/huggingface/transformers/blob/v4.53.0/src/transformers/models/gemma3n/configuration_gemma3n.py#L199-L231)中，per-layer 词表 262,144、宽 256，主 embedding 宽 2,048、输入词表配置 262,400（含两类模态保留位的口径）；[建表和查表实现](https://github.com/huggingface/transformers/blob/v4.53.0/src/transformers/models/gemma3n/modeling_gemma3n.py#L1514-L1558)把层表组织成词表大小×(层数×每层宽度)。读者独立计算：E2B 的 30 层表是 **262,144×30×256=2,013,265,920**，再加约 0.537B 的主 token 表，合计约 **2.5507B**，与发布图中的 2.55B 相符。因单层表本身约 2.013B，**不能把 2.55B 全写成那个单张 PLE 张量**；总和吻合是发布图聚合口径的量级强佐证，不是逐项核对所有实际张量的清单，也没证明所有后端可外置同一套输入和输出权重。E4B 同算法按 35 层得到 2.349B 逐层表+约 0.537B 主表 ≈2.886B 嵌入组；再从约 7.85B 扣图示约 0.98B 编码器，剩约 3.98B 与 4B 的命名吻合，同样是口径估算而非 E4B 官方逐张清单。

**条件执行不等于条件加载。** [Transformers v4.53.0](https://github.com/huggingface/transformers/blob/v4.53.0/src/transformers/models/gemma3n/modeling_gemma3n.py#L1950-L1961) 的多模态对象构造时有语言、视觉和音频网络；前向仅见到图像张量/音频特征才调用相应编码器。常规地整模型加载到某设备，只传一段文本可能省掉编码器**计算**而不自动释放两塔**权重内存**；若要拿到图示最小数字，需要支持分块加载或者特化文本模型的后端。PLE 的结构、运行栈支持外置、手机上实际能节省多少是三份证据。

## 3. MatFormer 省的是执行宽度/深度，PLE 省的是驻留；两者不要互相归功

### 3.1 E4B 套出 E2B 不是离线量化或任意删除

[MatFormer 原论文](https://arxiv.org/html/2310.07707v2)先把 Transformer 前馈层（FFN）按中间维度排成可嵌套前缀，训练时让不同宽度一起学习，而不是只训练最大版后随意截断。Gemma 3n 在此基础上还有**受控的深度选择**。对照[发布图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image1_3h2xBRA.original.jpg)、[MatFormer Lab](https://colab.research.google.com/github/google-gemini/gemma-cookbook/blob/main/Gemma/%5BGemma_3n%5DMatFormer_Lab.ipynb)和[固定配置 CSV](https://huggingface.co/datasets/google/gemma3n-slicing-configs/resolve/cf93a642430e7e6891ca38537b5c8d8dd9ba5a7e/configs.csv)：

- E4B 文本主干 **35 层、7 个五层块**，每层 FFN 中间维 16,384；E2B 是 **30 层、6 块**，每层中间维 8,192，主隐藏维均为 2,048。小版不是简单拿前 30 层：从 E4B **跳过第 5 个五层块，原始 0 起索引 20–24**。四局部、一全局的块格式保持，给后面的 KV 共享留下供值层。
- 对门控 FFN，忽略 bias/规范化，每层有 gate/up/down 三块矩阵，约 3×2,048×FFN 宽度个权重。全层相加，E2B 的这部分约是 E4B 的 **30×8,192/(35×16,384)=42.86%**。这是 FFN 权重的比，不是模型总参数比例、更不是设备吞吐反比。
- Mix-n-Match 给实操者的是不同层采用 8,192 或 16,384、按受限规则跳某些层的**固定模型构型**。实验室脚本明确保留局部/全局取 KV 共享的源层（E4B 原索引 18、19）；切掉共享段的层时一起修正共享层计数。宽度和深度不能随意抽任何维度、塞回原 checkpoint 即得一个等质模型。MatFormer 共同训练提供能用的起点，后续搜索选点看的是某一评分。
- 首发交付了**预提取小模型**及构造中间模型的材料，不是某后端在同一会话中按当前手机负载无损改变模型宽度/深度。即便后端增加这种功能，切换 FFN 会改变形成 K/V 的历史表示；没有同一个权重复用就保证前缀缓存能直接沿用的结论。请求级挑固定变体，与已运行请求的途中切换也是两件事。

### 3.2 用官方 CSV 核读发布图：更大不是在这个选择指标上必然更好

发布图纵轴标 **5-shot MMLU**，图注又明确是 **PT（pre-trained）**，横轴为有效参数。不是下节模型卡的 IT 0-shot。直接读[博客原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image4_5lfhlBO.original.png)有官方两端、8 个星标、一个 Gemma 3 4B 圆点；[CSV](https://huggingface.co/datasets/google/gemma3n-slicing-configs/resolve/cf93a642430e7e6891ca38537b5c8d8dd9ba5a7e/configs.csv)有 **16 行数据：2 个端点，8 个 layer-level 及 6 个 block-level**，后六者不是另外六个已画的星。按其印刷坐标和字段比对，8 个星与 layer-level 序列一致，曲线只是图线而非所有中间宽度的实际读数。CSV 文件以 PT 准确率标注，没有附逐题预测，读图的 5-shot 只归给图所表述的比较和与之相合的点。

| 配置或成对对照 | 有效参数 B | PT MMLU，% | 可以复核的比较 |
|---|---:|---:|---|
| 标准 E2B → E1.96B（layer-level） | 1.91→1.96 | 50.90→53.40 | 同为 30 层且跳过原 20–24，只把索引 4 的一层 FFN 加宽；约多 0.0503B FFN 权重，观察到 +2.50pp。按注意力周期它是首个全局层。 |
| layer / block 两个同尺寸配置 | 2.98 / 2.98 | 59.50 / 59.50 | 都有 15 个宽 FFN、同为 35 层，所在层不一样，表格精度内同分。并非每一种细粒度选择都优于块级。 |
| E3.18B → E3.39B（layer-level） | 3.18→3.39 | 61.80→63.00 | 多 0.21B，+1.20pp。 |
| E3.59B / E3.79B（layer-level） | 3.59 / 3.79 | 63.40 / 63.40 | 多 0.20B 未带来更高的报表分；这两个点均高过全宽端点。 |
| E4B 全宽端点（Main model） | **3.98** | **62.30** | E3.59B 比它少 0.39B 有效参数（9.80%），在这张表上高 **1.10pp**。 |

按 CSV 数值，三条 layer-level 配置 E3.39、E3.59、E3.79 **高于**全宽端点。CSV 最后一行 block-level 的**配置名**写 E3.79B，**数值字段**却是 **3.74B**，准确率 62.00%；上表用字段值和 layer-level 分开，不假定为同一个对象。Gemma 3 4B 圆点属于前代、原图约 59 分，不在这 16 条 3n 配置 CSV 里。数据集读我说明这些是用 **MMLU 选择**的候选，不是随机配置或第三方独立复评。没有未参与选型的 MMLU 变体重测、同样配置的量化、音视/长输入或实际运行时序，因此更谨慎的结论是「在作者筛出的规模点和该 PT 指标上，有中间版更划算」；并非任何任务都有更小也更好的免费替代。可用 MMLU 选型，再用独立评估判断这种优势能否迁移，不能选、报同一个数就当第二份证据。

### 3.3 另外三个组件的作用边界

- **AltUp** 维持多路状态，但每层用轻量预测/校正，让一个主路跑主要注意力和 FFN，再更新其余路；它处理的是**同一 token 内不同表示流的计算分配**，不是在网络外做 MoE 式专家选择。[AltUp 原论文](https://arxiv.org/abs/2301.13310)比较其他规模与任务，不能拿其节省值替代 Gemma 3n 的实测；[v4.53.0 配置](https://github.com/huggingface/transformers/blob/v4.53.0/src/transformers/models/gemma3n/configuration_gemma3n.py#L221-L231)给默认 4 路。
- **LAuReL** 把残差旁路从原样相加变为有可学习变换的路径，低秩方式把增加开销限制在小矩阵上；[LAuReL 原论文](https://arxiv.org/abs/2411.07501v4)的测试并非这次端侧发行中的单因素试验，默认秩 64 也不能直接折算成终端加速比。
- **统计门控稀疏**：代码为前 10 层配置 0.95 的目标稀疏，在门控 FFN 中按均值和方差阈值置零 ([固定实现](https://github.com/huggingface/transformers/blob/v4.53.0/src/transformers/models/gemma3n/modeling_gemma3n.py#L1016-L1055))。这里是**特定层的激活阈值目标**，不是 95% 参数不存，也不是少算 95% 整网 FLOPs。默认实现有稠密 Linear；没有专门内核时，数值零和实际调用更少矩阵乘仍是两件事。在同模型直接改位宽、改 MatFormer、开/关 PLE、改稀疏门控，是四个不同的消融。

## 4. KV、音视频和 32K：运行时为上下文做的是另一笔预算

### 4.1 共享分的是 K/V，不是把上半网络删掉

Gemma 3n 配置按 4 个本地滑窗注意力 + 1 个全局注意力重复，文本本地窗 512，8 个 query 头共享 2 个 KV 头、每头 256 维。E4B 后 15 层、E2B 后 10 层**复用**前面最后一个同类（本地或全局）注意力的 K、V；相应层仍计算自己的 Q、输出、FFN 等，所以这不同于「预填充只跑 20 层」。这一点可同时从[Transformers v4.53.0 的源层定位和前向](https://github.com/huggingface/transformers/blob/v4.53.0/src/transformers/models/gemma3n/modeling_gemma3n.py#L1280-L1369)、[Google Lab 的切片修正](https://colab.research.google.com/github/google-gemini/gemma-cookbook/blob/main/Gemma/%5BGemma_3n%5DMatFormer_Lab.ipynb)及[后来 Google JAX 文本配置](https://github.com/google-deepmind/gemma/blob/main/gemma/gm/nn/gemma3n/_gemma3n.py)互证。后者用于验数，不作为首发完整多模态实现的替身。

**读者的逻辑缓存账，不是设备实测。** 假设单请求，BF16 K 和 V，且运行器真正实现滑窗环缓存、共享层不各自物理分配，20 个产 K/V 的层为 16 本地 +4 全局，每层每 token 需 `2（K、V）×2头×256×2字节=2,048 B`，共
`2,048×[16×min(L,512)+4×L]` B。代入 L=4,096 是 **48 MiB**，L=32,768 是 **272 MiB**；两种 3n 的这项逻辑分量相同。用同一几何模型假想 35 层全独立，32K 是 7×64+28×1=476 MiB；比较只隔离「是否把相同类型上下层的缓存另存」。真实运行器可能预分配静态缓存、为长输入暂存更大的矩阵，位宽、批量和投影的使用也可能不同。此推算不等于峰值内存，也不把 476 当成原版 Gemma 3 4B 所用的缓存。后者结构和训练同 3n 并未同条件隔离。

### 4.2 媒体如何成为 token，以及 60 FPS 为何不能译成「持续读懂整场」

| 模态 | 输入进入共享 decoder 前发生什么 | 首发能断言的输出/边界 |
|---|---|---|
| 文本 | tokenizer、主要 embedding 与 PLE，进入 decoder | 自回归只产文本。训练覆盖 140 多种语言、首发称多模态理解覆盖 35 种，与每种语言都有同等级可用性不同。 |
| 图像 | 256×256、512×512、768×768 是官方标准化尺寸；MobileNet-V5-300M 将图送进多尺度融合适配，给 decoder **每张 256 个软 token** | 分辨率改变清晰度和 encoder 开销，但按这份模型卡不改变那 256 个位置；不是每个像素都被保留，也不是把图像拼成 256 个常规词元。 |
| 视频 | 视觉序列的有效帧进入视觉主干；帧采样、编码、拼接到输入由使用的运行器处理 | 首发称理解视频，[Transformers v4.53.0 处理器](https://github.com/huggingface/transformers/blob/v4.53.0/src/transformers/models/gemma3n/processing_gemma3n.py#L103-L165)却只实际处理 images/audio/text；虽签名有 videos，函数体没有直接转换它。可用哪些容器、怎么抽帧和同时进音轨取决于运行栈，不能单凭这层入口当作原生容器解码。 |
| 音频 | 单声道声学特征进入基于 [USM](https://arxiv.org/abs/2303.01037) 的音频编码器，再投成软 token；首发 160ms/码元，即 **6.25 token/s** | 首发实现为 **最多 30 秒/片段**；支持 ASR（转写）和 AST（转译）输出文字，不产音频。称底层支持流式的研究设计，不是这个产品已经有任意长音频、状态在线持久或无缝字幕。 |

声音路径有一个对预算很实际的细节。[初版 feature extractor](https://github.com/huggingface/transformers/blob/v4.53.0/src/transformers/models/gemma3n/feature_extraction_gemma3n.py#L267-L297)默认最高 480,000 个样本并截断，16kHz 刚好是 30s。160ms 对应速率在 30s 为约 187.5 个位置，处理器默认展开成 **188 个音频占位**并加起止标记，短片段的特征不足时[实现以音频填充值补足](https://github.com/huggingface/transformers/blob/v4.53.0/src/transformers/models/gemma3n/modeling_gemma3n.py#L2104-L2135)。所以 30s 的 188 与 card 的 6.25/s 一致，但在这份处理器里短音频并不自动按实长省出全部序列长度；两个短片段可能各预留 188 个位置。即便应用自己分段，也必须另测跨段衔接、丢词、时间对齐、语种词错率与端到端延迟。Google 示例给出英↔西/法/意/葡较好的观察和提示方式，并未给出同一测试集上的 WER/翻译置信区间，不能当作这些语言所有口音、远场或长会议均已验证。

**32K 是共享总窗，不是输入 32K 加输出 32K。** 模型卡的输出上限要扣掉已用的输入；代码位置上限为 32,768。按每帧恰好 256 个视觉位置，仅图像数字的空想上限是 128 帧，放入边界标记、提示词、历史、声音和生成长度后更少。如果按广告的 60 FPS 一帧不漏送进去，只算视觉 token 就约 **2.13 秒**填满窗口；这个反算的前提刻意忽略其他开销，用于说明**视觉 encoder 的单帧处理率 ≠ decoder 的持续视频理解率**，不是实测处理时长。选择抽帧和足够长的时序状态，通常比追求处理所有帧更接近实际任务。[输入/输出规格](https://gemma.ai/models/gemma-3n/model-card/#inputs-and-outputs) · [博客音频及视觉段](https://developers.googleblog.com/en/introducing-gemma-3n-developer-guide/)。

## 5. 多个「2×」和「13×」来自不同阶段，不能相乘

一次交互的首字时间往往包括冷启动/排队、媒体预处理、预填充、首次采样；随后生成每个词元又是另一段。预填充吞吐以**输入 token/s**记，解码吞吐以**输出 token/s**记，视觉吞吐以**帧/s**记。评测中若使用批量、多请求同时跑，吞吐和一个人等首字的延迟还会分离。

| 报告中的数 | 比的是谁、看的是哪一段 | 不能推出什么 |
|---|---|---|
| 5 月预览「约 1.5× 更快开始回应」 | [预览文](https://developers.googleblog.com/en/introducing-gemma-3n/)与 **Gemma 3 4B** 比手机上的起答速度；把 PLE、KV 共享、激活量化列为共同背景。 | 不清楚单项机制贡献，原文未给本组逐台设备、缓存状态、提示长度和统计误差；不是只测 KV 缓存。 |
| E2B「最高 2× 推理」 | [发行文 MatFormer 段](https://developers.googleblog.com/en/introducing-gemma-3n-developer-guide/)在 E4B 与已经抽出的小模型之间给上限，不公开完整同设备曲线。 | 不是所有机器或任务上两倍，也不能指认为只提速 prefill 或等比改善延迟。 |
| KV 分享「2×」 | 同一发行文的比较对象是**前代 Gemma 3 4B**，读的是 **prefill**，不是 E2B 对 E4B 的生成速度。 | 名叫 prefill 的数字有特定上下文和 kernel；不能分拆纯 KV 消融，更不能直接宣布 TTFT 或解码翻倍。 |
| 视觉「13× / 6.5×」 | Google Pixel Edge TPU，**MobileNet-V5-300M 编码器**相对 Gemma 3 的 **SoViT** 基线，数值分别为有/无量化；原文还报 **少 46% 视觉参数、内存为约 1/4**。两者包含不同架构和蒸馏条件，视觉端的参数差也不能计作 3n 全模型的节省。 | 不是原模型加速比乘另一个量化倍率；不知道两条计时各自精度覆盖及分辨率/中间工作区，不能推出端到端回答 13 倍、更不保证每帧时序质量。原文「可处理 60 FPS」是另一个视觉吞吐口径。 |

### 5.1 有条件的实测：同机/同一测试窗口里，prefill 和 decode 确实不同

[2025-06-24 LiteRT-LM v0.7.0 固定说明](https://github.com/google-ai-edge/LiteRT-LM/tree/v0.7.0#supported-models-and-performance)列 **逐通道 4-bit、上下文 4,096** 预览产物，跑实际 **1,024 输入 token +256 解码 token**，Android 有 performance lock。读表配对得到的倍率不是首发原文「最高 2×」的那次测量，但可回答设备变化的尺度：

| 同机、后端 | E4B→E2B prefill（token/s） | E4B→E2B decode（token/s） | 速率比（两列分别） |
|---|---:|---:|---:|
| MacBook Pro（2023 M3），CPU | 170.1→232.5 | 20.1→27.6 | **1.37× / 1.37×** |
| Samsung S24 Ultra，CPU | 73.5→110.5 | 9.2→16.1 | **1.50× / 1.75×** |
| Samsung S24 Ultra，GPU | 548.0→816.4 | 9.4→15.6 | **1.49× / 1.66×** |

取同一 E2B 在 S24 上由 CPU 切到 GPU，prefill 变成 **7.39×**（816.4/110.5），decode 却从 16.1 降到 15.6，约 **−3.11%**。这比「手机 GPU 理应总更快」更有工程辨识力。表中 5,836.6 prefill /84.8 decode 的 NPU 行是 **Gemma 3 1B / 1,280 上下文**，不是 3n 的 NPU 结果。结果只覆盖设备/精度/后端和该长度，没有媒体验证、热降频、冷启动或手机完整峰值测验，也不说明长输入上哪个比例还成立。

[2025-12-08 Google/MediaTek 的另一组测试](https://developers.googleblog.com/en/mediatek-npu-and-litert-powering-the-next-generation-of-on-device-ai/)在 Vivo X300 Pro 上（Dimensity 9500），[原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Perf_data_12-04.original.png)给 E2B a16w4、4K 上下文：CPU/GPU/NPU 的 prefill 为 **209 / 510 / 1,671**，decode 为 **15 / 18 / 28**。精确地说 NPU 预填充相对 CPU **8.00×**、GPU **3.28×**，解码相对分别 **1.87× / 1.56×**；文章开头的「最高 12×/10×」是更广的跨模型表述，不适用于 E2B 两段。图中 a16w8 的 EmbeddingGemma 是毫秒级嵌入延迟，不是另一个输出 token/s。两个报告的芯片、时间、格式乃至具体测试预算不同，其数字不能拼成从 S24 升级所获的纯硬件倍数。

### 5.2 内存数字也要跟包和应用走

[官方 Gallery 预览清单](https://github.com/google-ai-edge/gallery/blob/main/model_allowlist.json)中的 20250520、4,096 上下文两款 int4 .task 仅写文本/视觉：文件分别 **3,136,226,711 / 4,405,655,031 字节**，清单的 estimatedPeakMemoryInBytes 为 **5.50 / 6.50 GiB**，是项目给的**估计峰值**，不是跑满 32K 的每台设备测量。[官方 Gallery 1_0_9 的后续清单](https://github.com/google-ai-edge/gallery/blob/main/model_allowlists/1_0_9.json)把完整音视的 int4 .litertlm 包标为 **3,655,827,456 / 4,919,541,760 字节**，仍为 4,096；它另设 **8 / 12 GB** 的最低设备内存字段。这是环境门槛、不是该模型真实峰值，更不是加速器 VRAM。预览 .task、LiteRT-LM v0.7.0 的两个 preview .litertlm、正式音视 .litertlm、HF BF16 主权重分别是不同交付物，不能把字段里的大小混成同一个模型「下载约 2GB」。这些可查记录没有反证「某特定短请求/路径可低至 2GB」，但足以反证「只要有 2GB 就可跑任一官方端侧配置」。

## 6. 能力评测：按 PT/IT、版本、精度、指标类型分四列读

### 6.1 Arena 1303 是 6 月 25 日某种榜单条件下的一个点

5 月的[预览 Arena 原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image3_OjwrVp1.original.png)上，5 月 19 日的 Gemma 3n（图内称有效 4B）为 **1283，95% CI +11/−14**（读者展开 1269–1294）；6 月首发的[原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Gemma_3n_Chart_1_RD1-V01_1.original.png)用 6 月 25 日榜单，图注标有 “Style control removed”，保留发布方的这一榜单口径，E4B **1303，+6/−8**（1295–1309），同图 Gemini 1.5 Pro 1320、Llama 4 Maverick 1292、GPT-4.1-nano 1288、Phi-4 1223。图里间距不是百分数，几种基线没有成对置信区间，也没有披露每个模型的投票分母。

这两个图里共同出现的 GPT-4.1-nano/Llama 4 Maverick/Phi-4 点数也分别涨了 **+20/+26/+21**。因此 **1283→1303 是快照差，不是同投票集、同模型版本的质量净升 20 Elo**；连相对于 nano 的点差两次都为 +15。5 月和 6 月图的脚注都把有效 4B 写成总 7B，但发行正文约 8B、正式 E4B IT 资产实数 **7.84998B**。记录原图与发行资产的口径不一致，不把脚注当成另一种精确参数表；是否排除了某部分模块或使用另一快照资产，原图未说明。官方「首个低于 10B 达 1300」是按当时公开榜索引给出的说法，该图支持其展示点过线，不证明全历史榜排除所有模型，且区间本身包含 1300 以下。Llama MoE 的 17B 激活参数与 Gemma 的常驻权重，也不是同一个尺度。

### 6.2 官方模型卡：E4B 多数更高，不等于所有任务翻倍

下表从[模型卡](https://gemma.ai/models/gemma-3n/model-card/#benchmark-results)的 **FP32** 结果选取有辨识力的条目，差是索引中 E4B−E2B，不在不同量纲相加。模型卡没有公布所有条目的推断超参、抽样数、区间或每题原始结果，因此差分本身不是统计显著性判断。MMLU 的 IT 0-shot 和 §3 的 PT 5-shot 不可互换；看到 64.9 和 62.30 不可当同一评测的两次矛盾测量。

| 任务（照卡的命名） | 配置与统计量 | E2B→E4B | 同一行变化 |
|---|---|---:|---:|
| ARC-c | PT，25-shot Accuracy | 51.7→61.6 | +9.9pp |
| DROP | PT，1-shot Token F1 | 53.9→60.8 | +6.9 F1 点 |
| MGSM 多语数学 | IT，0-shot Accuracy | 53.1→60.7 | +7.6pp |
| Include 多语知识 | IT，0-shot Accuracy | 38.6→57.2 | **+18.6pp** |
| WMT24++ | IT，0-shot ChrF 字符级 F | 42.7→50.1 | +7.4 ChrF 点，不是译对的句子份额 |
| ECLeKTic | IT，0-shot，卡列专用分 | 2.5→1.9 | **−0.6 分** |
| GPQA Diamond | IT，0-shot，卡列 RelaxedAccuracy/accuracy | 24.8→23.7 | **−1.1pp** |
| LiveCodeBench **v5** | IT，0-shot pass@1 | 18.6→25.7 | +7.1pp |
| LiveCodeBench **未标版**（Additional 表） | IT，0-shot pass@1 | 13.2→13.2 | 报表精度内持平 |
| MMLU 主行 / MMLU (Pro) | IT，0-shot Accuracy | 60.1→64.9 / 40.5→50.6 | +4.8pp / +10.1pp |
| HumanEval | IT，0-shot pass@1 | 66.5→75.0 | +8.5pp |

逐行数当前模型卡：**11 条 PT，E4B 的显示值均更高；18 条 IT，是 15 高 / 2 低 / 1 平**。这些行有共享题库、同类能力和重复版本，不能把 29 条当独立实验做显著性检验，更不适合无权重条件下宣布「平均领先多少」。LiveCodeBench 连续发布含不同累计版本和时间子区间，[原 benchmark 文档](https://github.com/LiveCodeBench/LiveCodeBench#versioning)区分 release_v5 与子时间段；卡中的未标版行没给确切题目窗或运行协议，保留为两个条目，不把相同显示分数解释成同一题集，亦不任选有利数字对外报告。另有 MMLU (ProX) 8.1→19.9、OpenAI MMLU 22.3→35.6，与标准 MMLU 或 Global-MMLU 不是同一张卷，任务选择会改变「值不值得多花内存」。

**缺口是音视与端侧配对。** 上面列的公开表不能用来度量音频场景的 WER、转译质量、音轨干扰、帧间事件顺序、端到端量化后性能。模型卡给数据类别与清洗原则，以及单独的内部安全评估说明，提到测试提示主要为英语；这与 140+ 训练语言不是一个分布，不应外推到所有语种和模态。端侧不主动联网可带来隐私机会，但实际是否本地闭合、应用记录和同步了什么，不是仅凭模型卡就能保证。

## 7. 最该留下的认识：端侧质量是一组条件，不是模型大小的同义词

**可确认。** 3n 在一个已有近 8B 总参数的发行权重里提供不同的文本子网络，能把大块嵌入与非必需的模态编码器从稀缺的执行内存中移开；看图案可以核算 E2B 的条件式 1.91B。模型卡给 32K 公共窗与音视输入，但官方早期/后续若干端侧包配置为 4K，在小设备上选择少模态、短窗口、低位宽，才是部署的实际接口。联合训练和嵌套结构让一个中间模型可能赢过全宽模型的**一个也用于选型的基准**，不说明量化部署也普遍赢。

**若要复用这条工程路线，我会优先做下面三类检查。**

1. **分账测部署。** 固定设备、模型 revision、转换包、位宽、线程与温度条件；对纯文本、单张图、单段音频分别比启用/跳过编码器、全部驻留/PLE 外置；记录实际包字节、冷/热启动、主存峰值、加速器峰值、传输数据，与 1K/4K/接近窗口时的 prefill、TTFT 与逐 token 解码。这样能分清是存放方式、省了一次编码，还是计算本身更少。
2. **分离结构与选题。** 等宽而改变深度，或等深而仅改变一层 FFN；用已固定选型集选择切法，再在未选型的文本、多语、音视分布上盲测。做有/无相同切片初始化的对照，才能把预训练嵌套、层位和规模的影响分开。比较同端侧量化输出，不把模型卡 FP32 差值直接用作手机权重版本的差值。
3. **真实媒体任务按时间采样。** 对同一片段保持事实不变，改变场景中关键信息所在帧或声音分段的位置；分别报告文字任务正确率、音频词错率、翻译、时序问答、首字、尾部延迟与内存。让「看到了什么」与「能够记住并回答什么」各有测量。不用编码器每秒能处理多少帧替代整条应用链可以理解多长的媒体。

**可复核入口。** [首发 E2B 加载图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image6_BdtLmLG.original.jpg) · [固定的配置 CSV](https://huggingface.co/datasets/google/gemma3n-slicing-configs/resolve/cf93a642430e7e6891ca38537b5c8d8dd9ba5a7e/configs.csv)（SHA-256 `2a069bce112754c46501ce1fe8d9ab10de392fc065d53450a6fd514966b757df`）· [Transformers v4.53.0 模型、入口及配置](https://github.com/huggingface/transformers/tree/v4.53.0/src/transformers/models/gemma3n) · [模型卡 PT/IT](https://gemma.ai/models/gemma-3n/model-card/#benchmark-results) · [LiteRT-LM v0.7.0 规格与实验](https://github.com/google-ai-edge/LiteRT-LM/tree/v0.7.0#supported-models-and-performance)。上文百分比、缓存与理想权重字节明确是读者运算；本稿未进行推理、训练或设备实测。
