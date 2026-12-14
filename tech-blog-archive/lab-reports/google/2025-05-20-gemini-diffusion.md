# Gemini Diffusion：每秒生成 1,479 个 token，写一条短消息也快吗？

- **稳定 ID**：MK-20261213-LR-486
- **阅读对象**：2025-05-20 Google I/O 同日发布的 [Gemini Diffusion 实验研究模型](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-diffusion/)，以 [Google DeepMind 配套模型页](https://deepmind.google/models/gemini-diffusion/)的原始速度栏、编程与数学对照表及方法脚注为主。本文不是 2026 年的 DiffusionGemma 评测，也不是 Gemini 2.5 Pro 或 2.5 Flash 的新版评测。
- **先回答标题**：1,479 token/s 说的是**不含另列开销的平均采样速度**。原页同时给出 0.84 秒开销，未告诉我们手机或编辑器里何时先看到**稳定可读内容**、何时收到完整正确的答案。在“固定付这笔开销、采样匀速”这个演算条件下，100 token 的采样只约 0.068 秒，合计约 0.908 秒；这不是短消息实测，也不能据此宣布比 Flash-Lite 快或慢。 [速度原栏](https://deepmind.google/models/gemini-diffusion/#diffusion-speed)。

## 1｜首发其实提出了三个不同的命题

短发布只有三个主要动作：介绍从噪声逐步生成文本或代码的研究方向；描述实验演示速度更快而编程表现相当，并引导候补登记；把后续更快的 2.5 Flash-Lite 作为另一条研发线。同日开发者稿把演示速度宣传为此前最快模型的 **5 倍**；模型页才写出明确的数值、编程对照和两个方法脚注。它们是同一公司的配套发布，**不是三次独立复验**。 [首发正文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-diffusion/)；[同日开发者稿](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-developer-updates-io-2025/)；[I/O 总结第 31 条](https://blog.google/innovation-and-ai/products/google-io-2025-all-our-announcements/)；[配套表](https://deepmind.google/models/gemini-diffusion/#performance)。

| 命题 | 直接证据是什么 | 要跨过去还缺什么 |
| --- | --- | --- |
| 并行细化文本是可用的生成方式 | 首发和模型页明确把实验模型描述为从噪声到文本／代码、按块并行细化 | 具体噪声状态、注意力和块间依赖、步骤调度、训练目标、保留或修订哪些位置；无法用结果反演这些 |
| 实验模型的采样很快 | 速度栏写 1,479 token/s，另列 0.84 s，不含开销的跨评测采样平均 | 双方的逐请求计时、出入长度、同批量同硬件的两列速度和误差、首稳定片段与完成的事件定义 |
| 速度换来的质量损失不大 | 能力表有 6 项良性编程、1 项数学与另 3 项其他能力；编码有同向和反向例子 | 用途对应的难度和任务权重、配对结果、容许差值，以及等质量下的全程用时 |

### 1.1 先固定对照的版本，不把展示入口当模型接口

| 日期或材料 | 这里指的具体对象 | 不应该混同 |
| --- | --- | --- |
| 2025-02-05／02-25，[2.0 家族发布](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-model-updates-february-2025/)、[GA 公告](https://developers.googleblog.com/en/start-building-with-the-gemini-2-0-flash-family/) | 2.0 Flash-Lite 先预览，2 月 25 日有正式 API 标识 `gemini-2.0-flash-lite` | 4 月卡仍把某列明确写成 Public Preview；名称相同不锁定评测设置 |
| 2025-05-20，[短发布](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-diffusion/)、[模型页](https://deepmind.google/models/gemini-diffusion/#performance) | **Gemini Diffusion** 是实验演示；能力对照明确为 AI Studio API 的 `gemini-2.0-flash-lite`，该对照使用默认采样设置 | 公开文档未给 Diffusion 测试端点、权重快照或相同设置；演示候补入口不是标准 API 或一般可用服务的证明 |
| 同日和随后，[API 日志 05-20](https://aistudio.google.com/docs/changelog#05-20-2025)、[06-17](https://aistudio.google.com/docs/changelog#06-17-2025) | 同日另有 `gemini-2.5-flash-preview-05-20`；6 月 17 日才列 `gemini-2.5-flash-lite-preview-06-17` | 短文末尾的“即将到来”不是把 2.5 Flash 或 2.5 Flash-Lite 当作当日能力对照 |
| 2026-06-10／07-31，[后续公告](https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation/)、[报告 v1](https://arxiv.org/abs/2608.00146v1) | **DiffusionGemma** 是建立在 Gemma 4 上的独立实验开权重模型，团队明确承接 Gemini Diffusion 的研究 | 后续论文可以示范怎样测文本扩散，不能补填 2025 模型的权重、分块、设备或计时条件 |

原短文和开发者稿的网页结构化发布时间都为 **2025-05-20 17:45 UTC**；模型页是无逐项版本日志的可变网页，本稿记下检得的原始字节校验值。开发者稿的“5 倍”一行写的是此前最快模型，但没有逐行列出计时分母或 Flash-Lite 的采样／开销实测。能力基线有精确 API 名，与速度比较缺失的计时口径是两回事。本稿不靠发布会视频或第三方字幕补全协议，没有运行任何演示。 [首发](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-diffusion/)；[开发者稿](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-developer-updates-io-2025/)；[原模型页](https://deepmind.google/models/gemini-diffusion/)。

## 2｜机制精读：省掉的是哪些串行依赖，又增加了什么？

### 2.1 从“承诺一个后再猜下一个”，变成“先共同起草一段，再不断细化”

令 $c$ 为输入提示，$x_{1:N}$ 为输出 token。传统从左到右模型可写成

$$
p_\theta(x_{1:N}\mid c)=\prod_{i=1}^N p_\theta(x_i\mid x_{<i},c)。
$$

顺序依赖的是**已经接受的输出前缀**。训练可在已知前缀下并行算许多位置，推理时的下一步却需要前一段已确认的结果；朴素采样通常每前进一步才新增一个已确定 token。KV 缓存减少了重复算历史的成本，不能单独消去这条依赖链。反过来，串行分解也不意味着任何 AR 服务都必然每次计算只交付一个 token。Leviathan 等的 speculative decoding 用候选与验证并行多个位置，目标仍是原来 AR 模型的分布；会成批加速的实现不只扩散。Gemini Diffusion 的首发没有说明速度基线是否使用了同类加速。 [AR 加速原论文](https://arxiv.org/abs/2211.17192v2)；[Google 机制说明](https://deepmind.google/models/gemini-diffusion/#overview)。

对条件式文本扩散，一个用于理解而非复刻 Gemini 的抽象是：$z_T$ 是当前段的噪声态，模型拿到整段的当前状态和条件 $c$，做一串 $z_t\rightarrow z_{t-1}$ 的细化，最后从洁净态 $z_0$ 读出最终段。训练学习从被扰动的表示恢复文本，生成从噪声侧开始，而不是把用户的提示本身破坏了再重建。**同一轮多个位置的预估**可以并行，不意味着几个位置统计独立：共享提示和上轮的段内状态已让它们相互关联，下一轮也可以从更新后的状态中重新调整。

一个不涉及模型实测的例子：要生成一行“在二楼图书馆见，时间改成 15:30”。地点和时间来自不同上下文，段内多个位置可以先各有暂定候选，再在同一轮或多个后续轮里对齐。若最后标点或括号显示句法约束，尚未冻结的前半段还有改动空间。反过来，若文字的第 20 项必须由刚生成的第 19 项确定，段内物理并行不自动解决这一逻辑依赖；边界如何收敛，是模型要学习而非“并行”一词已经证明的能力。AR 也可以在后来输出纠正说明或另开修订轮；两者差别在**单次生成中哪些中间位置仍可变**，不是一类能改错、一类原则上不能改。

### 2.2 为什么有潜在速率优势，又为什么没有结构的因果证据

用 $B$ 表示某块最终有多少**有效** token、$K$ 表示该块需要多少步，忽略其他工作时，每步平均产生的最终贡献可粗看作 $B/K$。一块的每次前向可能比单 token 前向更重，还可能有整理前块、分块提交、停止判定和输出末尾不足一块等成本。粗略比较是 $K\,C_{\text{block}}$ 与 $B\,C_{\text{token}}$，而不是只拿 $K$ 与 $B$ 比大小。这两个 $C$ 是同一执行条件下的每步用时，不能从 1,479 反求两者。并行可以用更多同时计算换更短的关键路径；哪一步受内存搬运、算力或服务调度限制，要看设备、上下文、批次和模型。可见速率也不等于 FLOP 更少、能耗更少或账单更低。 [Google 的机制和速度栏](https://deepmind.google/models/gemini-diffusion/#overview)；[后续报告 §6 的条件化测量示范](https://arxiv.org/html/2608.00146v1#S6)。

| 模型页描述 | 支持的最低解释 | 不能由公开材料判定 |
| --- | --- | --- |
| 噪声逐步变成文字或代码 | 有多次细化，不按朴素逐 token 提交 | 噪声是掩码、可替换 token 还是连续表示；状态转移、训练损失、预训练来源 |
| 一次处理成块 token | 更新覆盖多个位置，存在缩短串行链的工程机会 | 每块长度、每轮确认了几个 token、输入和块之间是否因果、双向注意力是全局还是局部、缓存实现 |
| 可在生成过程中修改 | 可调整候选状态，已看到的输出是否还能改取决于界面 | 是否普遍减少事实错误或逻辑错误；没有公开同模型关掉修订的对照，也没有逐轮纠正率 |
| 更连贯、更适合编辑 | 这是可检验假说，和“生成时可改”机制相容 | 原表没有文本连贯性人评、局部编辑保持率、同长度同质量和同算力消融；单轮代码得分本身未识别因果 |

这也说明，**Google 的图像／视频类比只说明去噪生成的思想，不说明文本直接用了视觉模型的数学**。例如 Austin 等 2021 年的 D3PM 在离散空间讨论了不止一种扰动；Arriola 等 2025 年的 Block Diffusion 又给出了块间 AR、块内扩散和缓存可以共存的另一种方案。它们是解释可能性的公开研究，不是 Gemini Diffusion 的构造证明。2025 年首发并未声称发明文本扩散这个类别。 [D3PM 原文](https://arxiv.org/abs/2107.03006)；[Block Diffusion v3](https://arxiv.org/abs/2503.09573v3)；[Google 首发](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-diffusion/)。

## 3｜速度审计：1,479 不是 TTFT，0.84 也不是已经测过的 TTFT

### 3.1 先看原栏写了什么，再给时间轴取名字

[模型页 Speed 原栏](https://deepmind.google/models/gemini-diffusion/#diffusion-speed)依次写**不含开销的采样速度 1,479 token/s**、**开销 0.84 s**，脚注把速度描述为所列评测的采样平均。原文没有列出按任务的采样速度、开销的起止事件、试次、离散程度、输出分布、由哪种 tokenizer 计数、请求数／token 数／基准等权中的哪一种，也没有说明同设备批量和并发。有些这些量在不同口径下可能相关，但不能互相代填。特别是不能把服务故事里的网络、排队、预填充或屏幕渲染任意一项划给 0.84 秒。

| 想回答的问题 | 需要的观测量 | 2025 公开证据是否给出 |
| --- | --- | --- |
| 一旦开始采样，平均输出多快？ | 按特定 token 口径计的采样段速度；注意这是生成的有效输出还是所有内部候选 | 有 1,479 的汇总标签，内部计数及统计方式未披露 |
| 第一个 token／块多久可见？ | 从同一请求起点量到首片到达的 TTFT 或 time to first chunk，注明客户端还是服务器 | 未给对应起止事件；不能把 0.84 贴成 TTFT |
| 首次有稳定可读的文字需要多久？ | 量到首个随后不撤回的可读片段；区分 UI 若展示草稿／占位和若只交付确认块 | 未给块稳定性、提交或流式策略 |
| 获得完整并且正确的一条消息要多久？ | 请求到完整显示，以及按任务验收正确；尾部用时、失败和超时也要纳入 | 无逐请求长度、完成延迟或质量联表 |
| 多人同时用时，每人快还是服务总容量更大？ | 每位用户的、以及全服务所有请求合计的吞吐；分别报告并发、输入长度和硬件 | 无批量、资源与请求分布；不能换算成 GPU 吞吐或单位成本 |

一般服务时钟可以标记成“发送 → 进入服务/输入处理 → 开始生成 → 首次输出 → 首个稳定片段 → 截止并显示”。网络、生成、发送和渲染可能交叠，不一定能写成几项实测时间简单相加。一个模型可以“生成整条”更早，却把首个可读块保留得更久；也可以先给一段占位，但用户还得继续等一个被修正的版本。官方没有这条时间轴，而这才是短消息体验要观察的东西。

### 3.2 可重算锚点一：把原栏的两个数放进假设问题，不装作重复实验

设一次请求只付固定 $h=0.84$ 秒，长度为 $N$ 个 token，采样始终用同一个 $r=1479$ token/s，不计其他时间。对这个**演算模型**：

$$
t_{\mathrm{sample}}=\frac{N}{r},\quad T(N)=h+\frac{N}{r},\quad
R_{\mathrm{eff}}(N)=\frac{N}{T(N)}=\frac{r\,N}{rh+N}.
$$

| 假定输出长度（token） | 采样段（秒） | 计入这笔开销（秒） | 此模型折算 token/s | 固定开销占比 |
| ---: | ---: | ---: | ---: | ---: |
| 20 | 0.0135 | 0.8535 | 23.4 | 98.4% |
| 100 | 0.0676 | 0.9076 | 110.2 | 92.6% |
| 250 | 0.1690 | 1.0090 | 247.8 | 83.2% |
| 1,000 | 0.6761 | 1.5161 | 659.6 | 55.4% |
| 2,000 | 1.3523 | 2.1923 | 912.3 | 38.3% |
| 4,000 | 2.7045 | 3.5445 | 1,128.5 | 23.7% |

- **≈1,242 token** 是模型自己开销与采样两项相等的长度：$1479\times0.84=1242.36$。这不是两款模型的速度交叉点。
- 在同一假设下，要让有效速度达到采样速度的 **90%**，需 $N\ge9rh=11181.24$，按整数至少 11,182 token。这只是方程的门槛，不保证该演示能输出这么长；也不是增加输出长度就让一条短消息更快。
- 输出 n token 常被误听成 n 个字。两套分词对同一中文或代码文本可能给出不同 $N$；若用户看到的是一段字或一次补丁，应同时看可见文字或任务耗时。是否含内部中间态或不可见推理 token，2025 公开协议也未说明。

该算例的用途是识别量级和缺失的时间项。即使 1,479 是逐请求速度的等权均值，也不等于总 token 除总时间。例：两个等长 100 token 的纯示意请求，分别 500 与 2,500 token/s，速率均值 1,500，但花费 0.2 加 0.04 秒，合计速度只有 833.3 token/s。没有逐样本 $N_i,t_i$，一般不能用 $\overline{N}/\overline r$ 求平均采样用时，更不能估 p95。 [官方输入值](https://deepmind.google/models/gemini-diffusion/#diffusion-speed)。

### 3.3 同日的“5 倍”为什么还不解决短消息？

若两款模型都能近似成 $T_D=h_D+N/r_D$ 与 $T_F=h_F+N/r_F$，输出相同 token 长度而且 $r_D>r_F$，当 $h_D>h_F$ 时才有正的分界长度

$$
N_*=\frac{h_D-h_F}{1/r_F-1/r_D}.
$$

举一个**反例构造**：假定 5 倍恰好比同口径的采样率，则 $1479/5=295.8$；再自行指定对照开销 $h_F=0.30$ 秒。可算得 100 token 时 Diffusion 的上述算例约 0.908 秒，对照约 0.638 秒，Diffusion 慢；1,000 token 时约 1.516 对 3.681 秒，Diffusion 快。条件下交叉点约 **199.7 token**。295.8、0.30 和 199.7 **都不是 Flash-Lite 的历史测量**，这是同一个速度比可以容许相反短消息结论的例子。若首片策略、长短和开销分布再变，这个模型自己也不够。要引用 5 倍，用“同日 Google 对实验演示的速度宣传”，不把它改写成“用户从发送到读完省 80%”。 [同日开发者稿](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-developer-updates-io-2025/)；[模型页测量标签](https://deepmind.google/models/gemini-diffusion/#diffusion-speed)。

## 4｜能力审计：原表的“相当”是概括，逐项看才知道代价在哪儿

[原模型页 Performance 和紧接的 Methodology 脚注](https://deepmind.google/models/gemini-diffusion/#performance)把这些列都标成 **pass@1，不做多数投票**。Flash-Lite 用 AI Studio API 的稳定标识 `gemini-2.0-flash-lite` 和默认采样设置。SWE-bench Verified 的星号另限定为**非代理、单轮编辑、最大提示长度 32K**。32K 描述这一行的评测设置，不是 Gemini Diffusion 统一的输入上下文上限，也不是输出长度。脚注没有给 Diffusion 采样设置、每题实际运行几次、完成或被排除的题数；表里的 pass@1 不能自行升级成“已确认每题只跑了一次”，也不能说是在同成本下的受控对照。

| 原表的良性编程／数学评测 | Gemini Diffusion | Gemini 2.0 Flash-Lite | 差值（百分点） | 什么被测到，什么还未判定 |
| --- | ---: | ---: | ---: | --- |
| LiveCodeBench (v6) | 30.9% | 28.5% | +2.4 | 日期标记的编程题，尚缺 Google 实际取样窗口、题集和样本权重 |
| BigCodeBench | 45.4% | 45.8% | −0.4 | 有多个接口或库的函数实现；未标 Full／Hard、Complete／Instruct 或是否汇总 |
| LBPP (v2) | 56.8% | 56.0% | +0.8 | 独立函数题的第二版可以多语言评测；未给语言集合、排除和配权 |
| SWE-bench Verified | 22.9% | 28.5% | −5.6 | 只按一次编辑轮后的测试是否通过看，不是可以检查仓库、修改并反复验收的完整流程 |
| HumanEval | 89.6% | 90.2% | −0.6 | 短 Python 函数、功能测试；同一题两模型哪些通过不明 |
| MBPP | 76.0% | 75.8% | +0.2 | 入门短程序，原始题库、测试拆分、编辑过的版本不可互代 |
| AIME 2025 | 23.3% | 20.0% | +3.3 | 竞赛题的最终整数答案；官方没有在这里给 AI 样本清单、采样次数或解题轨迹 |

算术直接来自原始 HTML 表的七行；其余领域只确认在原表另列，没有纳入这篇评测分析，也没有读取这些领域的具体评测题。上表的任务解释与原页数值不是同一个来源；详见 [LiveCodeBench 作者论文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/94074dd5a072d28ff75a76dabed43767-Abstract-Conference.html)、[BigCodeBench 作者论文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a6a90bcc2aa470c3871b2d39a67d26e8-Abstract-Conference.html)、[LBPP v2 数据卡](https://huggingface.co/datasets/CohereLabs/lbpp/blob/1f617e6ffbe5235490016a5fe735c1326cef1b0a/README.md)、[SWE-bench Verified 数据说明](https://www.swebench.com/verified)、[HumanEval §2](https://arxiv.org/html/2107.03374v2#S2)、[MBPP §2.1](https://arxiv.org/html/2108.07732v1#S2.SS1)及 [2025 AIME 发布方公告](https://maa.org/news/aime-thresholds-are-available/)。

六个编程项目恰好三胜三负。若出于检查而给每个项目等权，差值和是 **−3.2 个百分点**，均差约 **−0.53 个百分点**；只取其他五项（不含 SWE），均差变成 **+0.48 个百分点**。后一个数不是更正确的读法，它展示了粗略结论如何取决于对仓库级单轮编辑的重视程度。尤其 +2.4 的竞赛题结果不能抵消某个实用场景的 −5.6，无论两行都被标记为“Code”。作者没有报一个总编程分，也没有公布等效区间、重复误差和配对记录，因而我们没有足够证据把“相当”解释成统计等效。

**pass@1 与一次尝试的关系。** 原 [HumanEval §2.1](https://arxiv.org/html/2107.03374v2#S2.SS1)给出多候选的计算式：若一题有 $n$ 个候选、其中 $c$ 个通过，pass@$k$ 的估计是 $1-\binom{n-c}{k}/\binom nk$；当 $k=1$ 时刚好是 $c/n$。每题只出一次并把 0/1 等权平均，是这个口径的特例；多次出样后估计**一个**候选的成功机会也不属于“多数投票”。不能用这一事实断言 Google 用了多次出样，但它解释了为什么要先声明分母假设再倒推题数。尤其 pass@1 不是“让模型给多个输出，测有没有一个能过”，也不直接等于某个人自己验收一次的成功率。

### 4.1 可重算锚点二：从小数网格检查几个经常被误当成确数的分母

以下先假设是**等权题、每题一个 0/1、结果四舍五入到 0.1 个百分点**。用 $k$ 表正确数、$n$ 表题数，枚举整数 $k$ 是否能使 $100k/n$ 落在显示值上下各 0.05 个百分点的区间。匹配只是“可行”，不等于查到作者的正确数；不匹配否定的是这组联合假设，不是否定原报告。

| 可由公开定义锁定的候选分母 | 由原表复算 | 审计结论 |
| --- | --- | --- |
| **AIME 2025**：MAA 分别组织 I、II，每套 15 题；若合并为 30 题 | $7/30=23.333\%$，$6/30=20.000\%$；只取一份 15 题时 $3/15=20.0\%$，而 23.3% 落在 3 与 4 题之间 | 30 题、单跑、等权条件下净差是 **1 题**；官方给分不足以恢复到底用过哪些题、多少次或怎么聚合。 [当年 AIME I/II 日期](https://maa.org/news/aime-thresholds-are-available/)；[MAA 编排指南，第 6 页](https://maa.org/wp-content/uploads/2025/08/2025-2026-Hosting-MAA-Competitions-Guide.pdf#page=6) |
| **HumanEval**：原论文的 164 题 | $147/164=89.634\%$，$148/164=90.244\%$，各自都兼容报分 | 至多确定这是很自然的条件解释，不知道两模型是否错同一题。 [原论文 §2.2](https://arxiv.org/html/2107.03374v2#S2.SS2) |
| **SWE-bench Verified**：发布方的人审全集 500 个实例 | 每过一题改变 **0.2 pp**；$k/500$ 四舍五入后不能是 **22.9%** 或 **28.5%**。若假设 498 题，$114/498=22.892\%$、$142/498=28.514\%$ 又都合；按 1,000 个有效判断汇总也能构造吻合的例子 | 原表至少不能按“500 题、题均等、各一个二值”解释。32K 的过滤、截断或其他选择与多次采样都可能改变分母，未公布清单，不据此选定 498。 [Verified 原始发布](https://openai.com/index/introducing-swe-bench-verified/)；[Google 星号](https://deepmind.google/models/gemini-diffusion/#performance) |
| **MBPP**：原文 974 任务，通常采用原文设定的 500 题测试集 | 按测试集，$380/500=76.0\%$、$379/500=75.8\%$；光看小数，甚至 $740/974=75.975\%$、$738/974=75.770\%$ 也一样舍入 | 974 是全任务库存，不是建议的测试分母。作者还单独报告人工核订的 426 题版本和不同子集；不把全库或任一整理版写成实际测试。 [MBPP 原作 §2.1](https://arxiv.org/html/2108.07732v1#S2.SS1) |
| **BigCodeBench**：Full 一种规格有 1,140 题 | 45.4% 兼容 517 或 518 个成功，45.8% 兼容 522 个；连给定题数也不一定恢复唯一分子 | 原作者同时支持 Full／Hard 和两种提示，还介绍自己的榜单以贪心为主的协议；Google 没指定使用其中哪项，不能拿公共榜的框架补空。 [数据卡](https://huggingface.co/datasets/bigcode/bigcodebench/blob/1871d027c2755a0868778411011b774d2e67bd55/README.md)；[作者榜 Notes](https://bigcode-bench.github.io/) |
| **LBPP**：原 LBPP v1 为 161 Python 题，v2 增五种语言 | 56.8%、56.0% 都不在 161 题一次等权二值的格点上；卡还要求排除一个测试用标记，不能用发布数简单推出分母 | v2 各语言多数题近似平行翻译，也有各语言独有项；不能默认六语言独立、一律各 161 题或所有语言同权。 [原 v1 论文](https://aclanthology.org/2024.findings-emnlp.772/)；[v2 固定修订](https://huggingface.co/datasets/CohereLabs/lbpp/blob/1f617e6ffbe5235490016a5fe735c1326cef1b0a/README.md) |

AIME 的条件性“净多一题”也不等于两模型只在一道题不一样。假如真是同一 30 题且两模型各做对 7 和 6 题，两个正确集交集可以有 0 到 6 题，题级不同的个数是 $13-2j$，可以是 **1、3、5、7、9、11、13**。所以，逐题配对是判断“容易的题都对、只有哪个难点不同”以及估计差值不确定性的前提。对于仓库编辑，更要先固定题是否在输入长度内、被截断或不可评分怎样进入分母；剩下的结果才适合与别的框架作比较。原始发布的 500 人审意味着题更适合被测试，不意味着本次 32K 协议自动保留了那 500 个样本。

## 5｜可重算锚点三：公开的 LiveCodeBench v6 能核什么，不能核什么？

LiveCodeBench 的作者论文讲的是从不同在线竞赛来源收集带日期的题，把测试题按发布时间分段，避免把旧题的分数当作新题泛化的唯一证据，并把代码生成与其他任务分开。[维护者仓库](https://github.com/LiveCodeBench/LiveCodeBench)明确写 v6 是从 2023 年 5 月累计到 2025 年 4 月的 **1,055 道题**；这不是原论文试验部分的静态样本数，也不是所有公开榜截图必定采用的题数。题有日期不意味着模型一定没有见过题，尤其这次没有公开 Diffusion 的训练截止时间和逐项数据；新颖性是要问的条件，不是版本后缀自带的属性。 [ICLR 原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/94074dd5a072d28ff75a76dabed43767-Abstract-Conference.html)；[作者榜](https://livecodebench.github.io/leaderboard.html)。

### 5.1 读榜的原始结果文件，复算展示口径和日期效应

我在维护者榜所加载的 [公开静态成绩 JSON](https://livecodebench.github.io/performances_generation.json)上只查了题键、日期、模型标签和公开分数。文件共有 **29,540 条成绩 = 28 个模型设置 × 1,055 个不同的题键**，没有重复的模型和题键对；最早题日期 **2023-05-08 UTC**、最晚 **2025-04-07 UTC**。检查原页面聚合：按筛选日期取各题 `pass@1` 的算术均值，不按生成 token 数加权。只用静态字段筛选，未调用模型、下载题目／答案或运行成绩脚本。下面各行是检测**换日期范围会怎样**的对照，不是表中 Gemini Diffusion 和 2.0 Flash-Lite 的替代成绩。

| 维护者文件中的公开设置 | 整个 v6：1,055 题 | 2024-10-01 至 2025-02-01：210 题 | 2025-01-01 至 2025-05-01：182 题 |
| --- | ---: | ---: | ---: |
| 2.5 Flash Preview 05-20 | 804/1,055 = **76.21%** | 134/210 = **63.81%** | 108/182 = **59.34%** |
| 2.5 Pro Preview 06-05 | 889/1,055 = **84.27%** | 159/210 = **75.71%** | 135/182 = **74.18%** |
| 2.5 Pro Preview 05-06 | 873/1,055 = **82.75%** | 160/210 = **76.19%** | 124/182 = **68.13%** |

这三行的逐题成绩都是 0 或 100，才可以写成百分数对应的通过题数。第一个设置仅换日期窗，76.21−59.34 = **16.87 个百分点**；两个 Pro 的次序在完整集和 210 题窗口之间甚至反过来。这是不同日期子集的观察，不能从中判定是“时间”造成困难；题的难度、来源和题目结构也随区间变。实验意义是证实日期窗口足以改变读数、单位和排序。源文件包含四个 Gemini 设置（另一个为 2.5 Flash Preview 04-17），**没有**本报告两列模型的对应标签。这不能证明 Google 的内部评测没做，也不能用这份文件重复它；两个表的可复核任务不同。 [原成绩文件](https://livecodebench.github.io/performances_generation.json)；[维护方界面](https://livecodebench.github.io/leaderboard.html)。

补一处有实际误差的对照：Google 的 [2.0 Flash-Lite 模型卡，PDF 第 4 页／印刷第 3 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Lite-Model-Card.pdf#page=4)的 Code 行是 **LiveCodeBench v5，UI 10/01/2024 至 02/01/2025，Flash-Lite（Public Preview）28.9%**。看过原表列标题，旁边的 34.5% 属于 **2.0 Flash（GA）**，不是 2.0 Flash-Lite。同名 Flash-Lite 在 5 月 Diffusion 模型页的 **v6 / AI Studio 默认采样**对照是 **28.5%**。两者的日期窗口／版本／端点条件不齐；不能说从 28.9 退化到 28.5，也不能用 28.9 替换对照让 +2.4 变成 +2.0。我们在 v6 公布结果文件上划出的 210 题也不是对 v5 卡实际选择的复现。 [2025-02-25 GA 日志](https://aistudio.google.com/docs/changelog#02-25-2025)；[五月 v6 表](https://deepmind.google/models/gemini-diffusion/#performance)。

### 5.2 把原表的 30.9/28.5 放入各分母，只排除越界解释

若假定 Google 用了 v6 **全部 1,055** 题、单轮每题一个二值，30.9% 和 28.5% 分别兼容 $326/1055=30.9005\%$、$301/1055=28.5308\%$。而在上面实际数出的 182 或 210 题窗口内，同样假设下，两列百分数都不是合法的 0.1 pp 舍入格点。这不能证明真实窗口是全集：不同窗口或每题多样本平均同样可能得到表值。可确定的是，没有官方窗口＋每题原成绩，就不能把纯算术兼容的“净多 25 题”写成 Google 已交付的题目级结果。

静态核对的复核口径：以 `(platform, question_id)` 判题键，以 `(model, platform, question_id)` 判成绩唯一性；时间戳换成 UTC 日，按上述两个闭区间取样，等权平均字段 `pass@1`，仅 0/100 行再把 100 的条数换成分子。这个程序只复查**榜的公开数据**，未重测模型。 [原始 JSON](https://livecodebench.github.io/performances_generation.json)；[官方 v6 目录](https://github.com/LiveCodeBench/LiveCodeBench)。

## 6｜同一个 1,479 再次出现：2026 报告提供的不是 2025 年实验的隐藏脚注

2026 年 6 月的 [DiffusionGemma 发布](https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation/)明确说它建立在 Gemma 4 和 Gemini Diffusion 研究之上。其 [2026-07-31 固定版技术报告](https://arxiv.org/abs/2608.00146v1)在 §3.1–3.4 对**这个新模型**写清块间按序扩展、256-token 的画布内并行去噪、历史缓存如何接入，并区分每步处理的整块位置与每步真正产生的有效输出（TPF）。这给出了“块并行”可以怎样落地的一个见证，不给 2025 的实验体偷偷指定 256、硬件或注意力。 [后续报告 §3](https://arxiv.org/html/2608.00146v1#S3)。

最容易抄错的是后续报告表 3：**DiffusionGemma 的思考 TD 列也报 1,479 TPS**，无思考 TD 列为 **1,512**。表注明确，这是新模型在单张 H100、FP8、批量 1 条件下，按覆盖的七项评测汇总、排除预填充时间；两列的尺度不能与 2025 的 0.84 秒拼起来。报告还给了单一指定负载的另一种速度估算：用平均 **19.74 TPF** 除以一次 **13.56 ms**，可复算 **1,455.75 TPS**（文中约 1,456）；这个数来自固定形状下的每步时间与跨评测 TPF 的组合，和表 3 的 1,479 并不是同一统计量。 [后续报告 §6 指定负载](https://arxiv.org/html/2608.00146v1#S6)；[表 3](https://arxiv.org/html/2608.00146v1#S7.T3)。

二次核对也有明确缺口：从后续表 4 提取表 3 所称七项的**采样速度**格点，思考列为 1365.4、1207.8、1278.3、1526.7、1838.2、1509.8、1682.7；逐项等权简单平均是 **1,486.99 TPS**。无思考列 1333.0、1330.2、1333.4、1367.5、1981.2、1545.4、1706.5，简单平均 **1,513.89 TPS**。两个结果与表 3 的 1,479/1,512 分别差约 8.0 和 1.9 TPS，不能仅靠表 4 的一位小数舍入解释。按样本或时间重新聚合、或不同计时实现均可能，但没有适当原始权重或记录来定因；**只确认表 3 与表 4 简单等权的口径未对齐**，不认定哪张表错。更不能把这里的新模型重算差额拿来解释 2025 的数字。 [表 3 原表注](https://arxiv.org/html/2608.00146v1#S7.T3)；[表 4 原表注](https://arxiv.org/html/2608.00146v1#S7.T4)。

后续报告另外提供两个可直接读的反例，说明为什么在 2025 年确实需要更多测量，而不是只要一个速度值：

1. **模型输出得更快，但完成任务更慢。** 表 4 的 AIME **2026**，思考／无思考的采样时钟分别为 **1,365.4／1,333.0 TPS**，思考列更快约 **2.43%**；但它平均生成 **6,445／1,309 token**，报告的生成完成用时为 **4.72／0.98 s**，前者约 **4.82 倍**，而正确率由无思考 **50.8%** 到思考 **69.1%**。同表 LiveCodeBench v6 的思考／无思考为 **7,534／1,847 token**、**5.89／1.39 s**（约 **4.24 倍**）、**69.1／60.6%**。把前两个长度分别除以各自该行的 TPS 1,278.3／1,333.4，可得到约 5.894／1.385 秒，与表的数量级和舍入一致，但不保证逐请求比率等于平均。表中所谓 E2E 完成用时**明确排除预填充**，仍不是浏览器从发送到看到答案的计时。 [后续表 4](https://arxiv.org/html/2608.00146v1#S7.T4)。
2. **单用户速度与整台设备的吞吐分开。** [图 12 原图](https://arxiv.org/html/2608.00146v1/assets/inference_figures/throughput_plot_merged11.png)左图横轴是每用户 token/s、纵轴是整 GPU token/s；右图在同并发下以 Gemma 4 AR（MTP，多 token 预测）为 1。并发 1 时两种倍率都标 **4.11×**；并发 16 时每用户是 **1.22×**、整机 **1.35×**，不能把 4.11 当作高并发服务保证。图为特定 PG-19 负载，DiffusionGemma 曲线只标到并发 16；不要用这张图给 2025 的演示补出队列容量或高并发交叉点。 [后续报告 §6 / Figure 12](https://arxiv.org/html/2608.00146v1#S6.F12)。

因此，新论文的价值在于把单步效率、采样速度、输出总长度和完成时间放回同一页；它没有独立复现 2025 的演示，也不把当年的“编程相当”变成后来开权重模型的性质。

## 7｜怎样把这篇发布用对：按“按时拿到可接受答案”算，而不是只按 token 算

若看短消息，重点是**首个稳定可读内容**与**可接受的完整回复**；若看长段落，采样率和输入长度开始更重要；若看代码，正确性还要过测试、对已有行为是否保持、是否容易审阅。一个统一但不会把差异抹平的量是 $P(\text{截止时间前已完成且通过验收})$。这要求同一次请求的时间与结果能对起来，而不是把跨请求平均速率和另一张表的平均成功率直接相乘。真实测试之前，至少要明确：

| 读者的使用目的 | 应向实测要哪种结果 | 怎样避免错比 |
| --- | --- | --- |
| 快速写一句短回复 | 相同提示和可见长度范围下的首稳定文本时间、完整交付时间和是否满足要求 | 分开记录突发块、临时草稿和完成；用实际用户时钟、配对的中位数及尾部 |
| 普通函数与合理规模的长代码输出 | 在同长度预算／提示下，多少请求在时限内生成能通过同一测试的结果 | 淘汰较慢样本或被截断样本不能只改一边的分母；逐题报告新成功和新失败 |
| 对项目仓库做一次编辑 | 对同一可读输入、同样上下文容量或明示筛选，用完整性、测试、无关编辑量来验收 | 把单轮编辑和可反复查看、修改、重试的工作流分开；32K 不得暗推跨提示窗口的性能 |
| 用于服务或比较成本 | 真实并发与长度分布下，完整时间与每用户／总吞吐、单位有效交付成本 | 确认硬件配额、负载和计时事件；原发布只够填采样数字，不够预算成本、能耗或容量 |

还有一个只用于说明量纲的决定规则。假设对固定良性任务每轮耗时恒为 $T$、通过概率恒为 $p$、各轮独立且验收不耗时，则首次通过的期望耗时为 $T/p$。比较两个模型，有效速度优势必须满足 $T_D/T_F<p_D/p_F$ 才换来更早的期望成功。用原表的百分数**只作条件代入**：在 SWE 单轮编辑一行，$0.229/0.285\approx0.804$，即扩散侧每轮时间需约为对照的 **80.4% 以下**；在 LiveCodeBench 一行，$0.309/0.285\approx1.084$，即较高的单轮成功率在这种假设里能容许最长约 **1.084 倍**时间。现实任务难度不同，同题失败高度关联，用户也没有零成本判定；这里没有任何两侧 $T$ 的实测配对，因此不能得出重试建议或实际节省比。这个算式只说明应该测**正确交付所花的时间**，而不是用六行通过率给一项速度打统一折扣。 [原任务分数与脚注](https://deepmind.google/models/gemini-diffusion/#performance)。

**我会怎么引用：**“2025 年的 Gemini Diffusion 实验演示，Google 在所报告评测中测得排除另列 0.84 秒开销的平均采样速度 1,479 token/s。在与 AI Studio 默认设置的 Gemini 2.0 Flash-Lite 比较时，六项编码指标三正三负；竞赛代码与单轮 Verified 仓库编辑的方向相反。它展示的是文本扩散在某些设置下可以高采样率生成，**不足以判定短消息更快、校验质量等效或整个架构导致了某个数值**。” [首发](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-diffusion/)；[官方性能及速度](https://deepmind.google/models/gemini-diffusion/#performance)。

## 8｜核对位置、材料身份和未解决问题

按 Understand 的“问题、方法、证据、边界”恢复原文，再用 Audit 检查会改变结论的几处：**计时成本是否包含、单轮表是否能用于倒推、公开榜的分母是否真相同、2026 的同数值是否是同实验**。本稿读了发行短文及配套模型页所有发布段落、速度栏、能力表的良性编程和数学各行及脚注、开发者发布对应段，以及必要的一手测试定义和 2026 辅助图表。不使用发布会演示的剪辑时长；未运行模型、工作流或未验证代码，也没有读取题库正文、修复样例或内部生成轨迹。

| 一手材料 | 本次定位 | 核对类型 |
| --- | --- | --- |
| [2025-05-20 发布短文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-diffusion/)与[开发者发布](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-developer-updates-io-2025/) | 实验状态、研究动机、速度宣传和历史时间 | 核正文与日期。开发者文的 5 倍不构成公开双边计时结果 |
| [DeepMind 模型页](https://deepmind.google/models/gemini-diffusion/) | Overview、Capabilities、Performance、Speed；1,479、0.84、基线和星号 | 直接核源；速度演算和七行差值是读者复算 |
| [Flash-Lite 原卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Lite-Model-Card.pdf#page=4)与 [LCB 结果 JSON](https://livecodebench.github.io/performances_generation.json) | 第 4 PDF 页 v5 的列别；维护方 v6 公布结果的行数、模型和日期 | 直接看原图与列名；依静态数据独立数题、算分。不构成 Gemini Diffusion 复测 |
| [AIME 官方公告](https://maa.org/news/aime-thresholds-are-available/)、[HumanEval 原文](https://arxiv.org/html/2107.03374v2#S2)、[SWE Verified 定义](https://www.swebench.com/verified) | 30/15、164、500 的公开候选题数 | 由源定义和发布舍入位重算条件界；局部排除不等于实际分母已经查实 |
| [DiffusionGemma v1 §6 与 §7](https://arxiv.org/html/2608.00146v1#S6)、[图 12 原图](https://arxiv.org/html/2608.00146v1/assets/inference_figures/throughput_plot_merged11.png) | 同名近邻、TPF/TPS、表 3/4 以及单用户／整设备并发倍率 | 后出的**不同实验**；读原图、重算均值和比值，仅用来说明缺失口径会怎样影响读法 |

源快照指纹用于分清后续可变网页的版本，不能证明作者的实验被独立复制：

- 2025 首发 HTML 467,927 bytes：`0707e0a8088c5e600b9a5fdac0c7d21a1ebf504c45fb3e1dc8574186cf9b5930`；开发者发布 HTML 444,475 bytes：`2bc05f1c8ce4faafe16daf26d4e24a9fe59592b1e5aa85859e999391f9c423b7`。
- 技术模型页 HTML 135,525 bytes：`d60f2ef3047f580ecb5d3a64f573616f6898deceed0d0d2153ee23835c398eaf`。
- Flash-Lite 官方卡 PDF 168,161 bytes：`fafcad388912b4108943b9332399c34e55001e102cb67432a78e32d05db62757`；LiveCodeBench 静态 JSON 6,950,346 bytes：`17f9a1d69e3f6290fc8b967a4dd13fbb46e34dd05716fdee793780a1cfadd0c1`。
- DiffusionGemma v1 HTML 741,849 bytes：`56b88e72fce4f29f6fb65cd911cfe4d2e2e751b1e8c49e12b853e12dd0322ac0`；其 Figure 12 PNG 403,143 bytes：`ec215259518311b31bf30f1d0f165ba921c7cb73a203cfcadbd5199a02389671`。

**还不能回答的核心问题**：在当年公开测试中，0.84 秒从哪里量到哪里、实际 Flash-Lite 有多快、短请求的 p50/p95 和首次稳定界面内容如何、每项取样与配对如何、失效评测如何计数、Gemini Diffusion 的具体模型和消融怎样。没有发现可把这些缺项补上的 2025 原始逐请求记录或完整实现。得不到这些资料不会否定作者公布的采样平均；它规定了这条数字能证明到哪一步。
