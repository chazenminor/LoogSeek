# Gemma Scope 2：模型内部的“显微镜”到底测到了什么？

> ID: MK-20261213-LR-541
>
> Google #163 · 2025-12-19 · Language Model Interpretability Team · [发布文章](https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/) · [Gemma Scope 2 技术报告](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf) · [Google 发布总目录](https://huggingface.co/google/gemma-scope-2)
>
> **材料类型**：解释工具与权重发布，附 Callum McDougall 等六人的技术报告。精读范围为报告 18 页，包括图 1–8、表 1、式 (1)–(11)、附录 A 与 B；另查十个公开仓库的文件清单、选定配置及一组逐潜变量频率统计。下文区分原文、读图近似、公开数据复算、教学反例和待做验证。未运行 Gemma、未重训字典。

[发布文章](https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/)展示了两种很有吸引力的画面：某些文本片段对应强激活；把一个方向调强，模型就换了一种说话腔调。它们看似分别给出了“看见”和“控制”的证据。但前者没告诉你模型是否靠这条信号作判断，后者没告诉你在**没有人为放大**时模型是否这样工作。

**这套工具最值得用的地方，是把一句“模型懂了什么”拆成可以分别失败的三个预测。** 给你一段没见过的文字，能否预测哪个潜变量会亮？把原来的一段计算替换成这些潜变量的组合，原模型的输出分布还剩多少？再按这幅简化图改动一个环节，真实模型的变化是否符合预测？三问对应**解释激活、保留功能、验证机制**。报告对前两问给出了一批测量，对第三问给出工具与研究议程。把三者合起来说成“读出了模型真实的思维过程”，会抹掉这篇报告最有研究价值的缝隙。

有两处读完原图和数据后尤其值得回头看：

- 图 7 的 1B、16k 字典上，**第 13 层比第 22 层更容易重建，替换后预测损失却增加得更多**。只按局部误差挑工具，恰会漏掉下游对误差的敏感性。
- 另取 Google 公开的 1B 指令版第 22 层数据，前 1/16 的潜变量占**频率总和约 69.56%**，却只占按各自观测长度反推的**累计触发次数约 10.25%**。两者并不冲突。这个差别说明，连“这群特征占了多少”也要先确定统计单位。它不是图 8 的原数据。

## 01｜先选测量对象：你要解释状态，还是解释把状态改掉的那一步？

设一个 token 进入第 $\ell$ 个 Transformer 块。注意力把上下文中的信息取来，写回残差流；前馈子层（MLP）读其中的状态，生成一笔新的写入。把若干归一化细节收到符号中，记注意力之后的残差为 $r$，送入 MLP 的向量为 $x=N_{\rm pre}(r)$，经过 MLP 和输出归一化的写入为 $y$，这一块的末端状态就是 $r+y$。

假设模型读到英文 *bank*，前文可能在谈存款，也可能在谈河岸。某方向在第 13 层末端对金融语境响应。它可能是这一层刚计算出的语义，也可能早在第 7 层就有了，经过六次残差相加仍然保留。只观察 $r+y$，两种来路都说得通。这是图 1 同时放下四个测量点的理由。[报告 §2.1–2.2][paper2]；[图 1 及位置说明][paper5]

| 工具与公开配置实例 | 它看见什么，重建什么 | 适合问的问题 | 容易误读之处 |
|---|---|---|---|
| [注意力输出 SAE](https://huggingface.co/google/gemma-scope-2-1b-pt/raw/b738dc06961818c011fb2e44a316352ca0f4e873/attn_out/layer_13_width_65k_l0_medium/config.json) | 各头输出拼接后、输出投影 $W_O$ 和该处输出归一化之前的向量，进出相同 | 哪些头输出的组合携带某种信息？ | 不是注意力权重矩阵；一个联合字典方向也不等于一个头 |
| [MLP 输出 SAE](https://huggingface.co/google/gemma-scope-2-1b-pt/raw/b738dc06961818c011fb2e44a316352ca0f4e873/mlp_out/layer_13_width_1m_l0_medium/config.json) | 已经计算出的 $y$，再重建 $y$ | 该层写入里能分出哪些方向？ | 编码器看过答案，不能据此声称会从输入算出答案 |
| [残差 SAE](https://huggingface.co/google/gemma-scope-2-1b-pt/raw/b738dc06961818c011fb2e44a316352ca0f4e873/resid_post/layer_13_width_65k_l0_medium/config.json) | 第 13 层结束时的 $r+y$，原位重建 | 读到这里，哪些信号仍在场？ | 旧状态和新写入混在一起，不能单独定位来源 |
| [普通转码器](https://huggingface.co/google/gemma-scope-2-1b-pt/raw/b738dc06961818c011fb2e44a316352ca0f4e873/transcoder/layer_13_width_65k_l0_medium/config.json) / [带旁路的转码器](https://huggingface.co/google/gemma-scope-2-1b-pt/raw/b738dc06961818c011fb2e44a316352ca0f4e873/transcoder/layer_13_width_65k_l0_medium_affine/config.json) | 只读 $x$，预测原 MLP 的 $y$ | 什么输入激起哪笔写入？ | 要近似一段函数，不只是压缩输出；模型仍有近似误差 |

**图画得比实现简。** 图 1 的转码器支路画在 LayerNorm 框下方；§2.2 明说从预 MLP 的 RMSNorm **之后**取值。抽查 1B PT 第 13 层两种转码器，输入是 `pre_feedforward_layernorm.output`，输出是 `post_feedforward_layernorm.output`。注意力 SAE 则钩在 `self_attn.o_proj.input`。定位时应以文字定义和对应版本的配置为准。仅凭示意箭头挪到归一化之前，已经改变了需要逼近的函数。层号从 0 开始，编号 13 对应第 14 个块。

## 02｜稀疏字典为什么有用，又为什么能把你骗得很彻底？

[式 (1)–(2)][paper2]把一个 $n$ 维激活写成许多候选方向中的少数几个：

$$
f(x)=\sigma(W_{\rm enc}x+b_{\rm enc}),\qquad
\widehat x=b_{\rm dec}+\sum_{i=1}^{M}d_i f_i(x),\qquad M\gg n.
$$

$d_i$ 是解码矩阵的第 $i$ 列，决定往哪里写；$f_i$ 是这次往那里写多少。编码器的行则决定在什么输入上产生读数。编码和解码方向初始化时相关，但训练后不绑定。这个系统扩大了候选表，再限制每次使用的条目数。和“一枚神经元代表一个词”相比，它允许许多神经元共同组成一个方向，也允许同一神经元参与许多方向。

为什么作者特地叫它 **latent（潜变量）**？因为字典是从激活样本和损失函数学出来的，既受被测模型约束，也受我们选择的稀疏代价约束。后者有时会奖励错误的解释。

**教学反例：连完美重建也不能认出概念。** 输入只有四种，等概率出现；前两维独热表示圆或方，后两维独热表示红或蓝。字典 A 有四个标准基向量，分别是两种形状和两种颜色，每次点亮两个。字典 B 也只有四个方向，每个储存一种完整组合，归一化后用系数 $\sqrt{2}$ 重建，每次只亮一个。两者重建误差均为零；若只按线性非零数计费，B 更便宜。可真实模型若独立读取“是不是红色”，B 却给它编了两个不同故事。一个非常容易命名、很稀疏、重建完美的“红圆”仍可能是解释器合并出来的东西。这个例子说明一种可能性，不声称某个 Gemma 潜变量如此；相关动机见 [Matryoshka 原研究 §2–3](https://arxiv.org/pdf/2503.17547) 和 [本报告 §5][paper12]。

这也解释了为什么“字典越宽，概念越真实”并不成立。宽字典既可能分开本来纠缠的意义，也可能把同一规律拆成若干带题材、语言、位置的碎片。后面图 7 测的是性能曲线，图 8 测的是频率排列。两者都没有提供上述二选一所需的概念真值。

## 03｜把一段计算换成可追踪的读写：TC、旁路与跨层模型

[普通 transcoder 的目标][paper2]是从 $x$ 预测 $y$。与上面的 SAE 相比，变掉的是等式左边的监督目标。若目标近似 $y=Ax+g(x)$，给每一种近似线性的变换都分配一批必须点亮的潜变量，稀疏预算很快就会用掉。[带仿射旁路的版本][paper3]增加一条稠密路径：

$$
\widehat y=b_{\rm dec}+W_{\rm skip}x+\sum_i d_i f_i(x).
$$

它不是 Transformer 把原状态加回来的恒等残差。这里 $W_{\rm skip}$ 是**解释器额外学的矩阵**，直接预测 MLP 写入的一部分；普通 TC 无此项。一种合理期望是让它吸收线性传递，让稀疏部分专门处理新出现的非线性结构。不过表达式并未强迫两路正交，也没有给出唯一分解。若一个门在观测范围内总是打开，其贡献近似仿射，也可由旁路吸收。稀疏图变短，可能因为重复工作少了，也可能因为一部分重要计算离开了你正在数的节点。[普通转码器的原始动机](https://arxiv.org/abs/2406.11944)；[博客所链 skip 研究，式 (1)](https://arxiv.org/pdf/2501.18823)

再把问题沿着深度展开：

| 结构 | 输入约束和输出范围 | 能缓解的歧义 | 它仍不能证明什么 |
|---|---|---|---|
| 逐层独立 SAE / TC | 每层分别学自己的字典 | 易定位、可在某一层单独替换 | 两层都叫“金融”的项不保证是同一方向，也不保证是两次独立计算 |
| 弱因果 crosscoder | 拼接同一底模四处残差；每个潜变量只从一层编码，可以向本层和此后的已选层解码 | 允许早期读到的同一信号解释多个后继状态，不得从后层偷看答案重建前层 | “弱因果”是结构上的无倒流约束；早期信号也许只是预测了后层会重新算出的同一内容 |
| 跨层转码器 CLT | 从各层 MLP 输入编码，合起来重建各层 MLP 写入；本层产生的潜变量可对本层和后层写入作贡献 | 不必把同一潜在计算在每一层都拆成新节点 | 允许跨层解释不等于发现真实捷径；带旁路时，每条仿射旁路仍然只连**同一层**的输入、输出 |

这里的“跨层”是网络深度，不是聊天轮次，也不是跨两个模型的比较。原始 [crosscoder 工作](https://transformer-circuits.pub/2024/crosscoders/index.html)还可对齐不同模型，GS2 这里明确选同一模型不同深度。CLT 的作用可用 $\widehat y_t=b_t+S_t x_t+\sum_{\ell\le t}D_{\ell\to t}f_\ell(x_\ell)$ 理解：只允许源层不晚于目标层；$S_t$ 可选。这个简写省掉 token 位置与门控细节，是对架构的展开，不是正文另有一条编号公式。[§2.6][paper4]；[续文][paper5]；[CLT 原方法](https://transformer-circuits.pub/2025/attribution-graphs/methods.html)

**看似直达的边究竟有多直接？** 设源潜变量写出 $d_i f_i$，固定当前提示的注意力分配和归一化分母，把中间不经另一非线性特征的线性传递合成 $A$。它对目标编码器门前读数的贡献才可写作 $f_i w_j^\top A d_i$。跨位置时 $A$ 依赖本次注意力，门后还要看是否越过阈值。图能解释在这次路由下传了什么，不自动解释为何选这条路；另换一个上下文，边的强度乃至出现与否都可能改变。

## 04｜训练在奖励什么？从能否点亮，到点亮以后是否有用

### 一道跳变的门，三种不同的计费方式

[式 (3)–(5)][paper3]里，$z_i$ 是线性门前值，$\theta_i>0$ 是每个潜变量学习的阈值。JumpReLU 输出 $z_i\mathbf{1}[z_i>\theta_i]$。若阈值是 0.4，输入 0.39 得零，0.41 得 **0.41** 而不是 0.01。门决定“选不选”，打开以后的幅度不再扣掉阈值。相比对激活绝对值收费，它允许把筛选与估计幅度分开；相比每个 token 只留固定前 $K$ 个，它允许复杂位置使用更多项。

把这次点亮的个数记为 $L=\|f(x)\|_0$，目标记为 $L^\star$。原文在平方重建误差之外讨论三种约束：

1. **线性计数** $\lambda L$：每多用一项都付相同代价，最后平均会亮几个还取决于输入尺度、层和字典大小。
2. **围绕目标计费** $\lambda(2/L^\star)(L-L^\star)^2$：用少了和用多了都罚。按式 (5) 逐样本再取期望时，二次项还含有 $\operatorname{Var}(L)$；它比“只让整批平均等于目标”更强。不知道具体实现的聚合顺序时，两种约束不能混称。若把 $L$ 暂当连续变量，边际斜率为 $4\lambda(L-L^\star)/L^\star$，在 $2L^\star$ 处是 $4\lambda$，不是 $\lambda$。因此原文比较梯度量级的说法不能当成严格等幅恒等式；真实门值是离散的，阈值训练还要经过估计器。
3. **给过度常亮者再收费**：同为平均亮 50 项，既可能是每次都亮固定的 50 项，也可能是数万项随上下文轮替。仅约束总数分不开二者。作者给二次项另加惩罚，专门压低高频潜变量；图 2 里的频率形状因此不是未经干预的模型属性。[§2.3 续][paper4]

阈值略微移动通常不改变输出，恰好越界时又会跳变，普通逐点梯度不能有效训练这道门。作者用直通估计器，以阈值附近样本估计变化；带宽影响门附近哪些样本贡献估计。报告中的 0.001 既是带宽数值，又碰巧是初始阈值，两者作用不同。过窄可用样本少，过宽会把离门较远的样本也纳入近似。[JumpReLU 原方法](https://arxiv.org/pdf/2407.14435)；[§3.2][paper7]

### 为什么还要穿过语言模型再优化一次？

局部均方误差 $E$ 不知道下游在读哪个方向。对少数选定的解释器，作者再引入原预测分布与替换后分布的散度 $K=D_{\rm KL}(p\|\widehat p)$，让梯度经过下游网络回传。[§2.4，式 (6)–(7)][paper4]；[端到端字典学习原研究](https://arxiv.org/abs/2405.12241)

$$
J=\frac{E+\alpha\beta K}{1+\beta},\qquad
\alpha=\operatorname{stopgrad}\!\left(\frac{E}{K+10^{-8}}\right).
$$

若 $K$ 不太小，表面看 $\alpha K$ 约等于 $E$，为什么还有效？因为这个比例只在前向更新，反向把它当常量。实际梯度为 $(\nabla E+\alpha\beta\nabla K)/(1+\beta)$，**第二个方向没有被约掉**。$\beta=0$ 才回到纯局部重建；$\beta=1$ 大致平衡两项的数值，不保证两项梯度同长或同向。这个设计同样有代价：只要当下输出不敏感，模型内部其他用途的细节仍可能丢失。正文没有给每个公开目录与端到端微调状态的一一映射，不能把全部图表归功于这一步。

## 05｜数据和初始化先规定了这架“显微镜”习惯看什么

[§2.5][paper4]、[§3.1][paper5] 与 [§4 开头][paper7]合起来才说明了训练和评测的关系。

| 阶段 | 作者说用了什么 | 不能偷换成什么 |
|---|---|---|
| 预训练版 PT 的解释器 | 用与 Gemma 3 预训练文本同分布的文本，收集该底模激活 | 不是公开了原训练语料，也不是已验证全部图像、长对话和专门领域 |
| 指令版 IT 的解释器 | 用户提示来自 OpenAssistant/oasst1、LMSYS-Chat-1M；由对应 Gemma 生成回复，拿实际生成轨迹做微调 | 两个数据集提供提示；不能把原始成对答案当成本次全部目标，也不能把数据集名称当作实际使用条数 |
| IT 初始化 | 继承相应 PT 的解释器再调 | 不是两个从独立种子训练、天然逐项对应的字典；同编号延续有一部分是初始化带来的 |
| 默认评测 | §4 明说若无特殊说明按 Gemma 3 预训练分布；图 5 则另指 1B IT 的特定输入 | 不能以“发布了 IT 工具”代替各模型在多轮聊天、分布外或安全压力集上的实测 |

要判定“指令调优创造了一个新概念”，至少有三处变化需拆开：底模参数换了，输入和生成文本换了，测量字典也换了。可以先用一组共同的、按相同位置对齐的文本给两个底模做强制前向，在每个底模上都尝试 PT 与 IT 字典，先看交叉重建误差，再读方向是否仍可匹配。再单独比较自由生成。如果差异只在自由生成出现，解释可能是两种模型**访问了不同语境**；若只在换字典时出现，解释可能是观测工具漂移。这是建议的交叉设计，报告没有给出完整四格。

**为什么工程细节也会改变科学比较？** 不同层的向量范数相差很大，原样相加会使大尺度层主导平方损失。作者训练时对每层用固定尺度让平均平方范数为 1，不是把每个 token 都压到单位球面。训练后将尺度折回参数，编码前减解码偏置的操作也折入了编码器。不要对已经折好的权重再做一次同样处理；这和底模内部的 RMSNorm 是两回事。解码列从 He-uniform 出发再单位化，更新前去除平行于列的梯度分量，更新后重新归一；编码器以解码转置起步、随后各自学习。这让“方向”和“写入量”更容易分清，却不消除字典的多解性。[§3.1][paper5] 与 [§3.2][paper7]；[上代报告附录 A](https://arxiv.org/pdf/2408.05147)

作者列出的优化器为 Adam，参数 $(0,0.999)$，数值稳定项 $10^{-8}$，批大小 4,096；学习率前 1,000 步从峰值的 0.1 倍以余弦升至 $7\times10^{-5}$。另有两个容易看混的 50,000 步：一个把惩罚强度 $\lambda$ 从零线性拉高；一个用于跨层初始化后把偏高的目标 $L^\star$ 降下来。前者改变违约成本，后者改变想达到的预算。这些数字不足以复原每一种训练的总步数、总 token、损失权重和真实开销。[§3.2–3.3][paper7]

## 06｜表 1 与十个仓库：逐层都有工具，不是每种工具都有全部组合

[表 1][paper6]中的 Layers 有两种含义。单层行的四个编号是四个独立位置；crosscoder 行的四个编号是一款模型联合处理的四处位置。`All` 在逐层转码器表示每层各训一个，而 CLT 的 `All` 表示联合覆盖各层。两者即便都写“全层”，分母也不一样。所核 PDF 中左侧模型名列只见表头；下表按 §3.1 的层集、[Google 模型卡](https://huggingface.co/google/gemma-scope-2-270m-pt)与实际目录对齐，括号链接锁定具体提交。

| 底模 | 零起算的范围 | 约 25%、50%、65%、85% 处的选层 | 全层单层配置 | 选层单层配置 | crosscoder | CLT | 每版配置 | 发布快照 PT / IT |
|---|---|---|---:|---:|---:|---:|---:|---|
| 270M | 0–17 | 5、9、12、15 | 360 | 196 | 8 | 8 | 572 | [b218cd5](https://huggingface.co/google/gemma-scope-2-270m-pt/tree/b218cd5d69dc2fa71cff448b68d625e6c9702d49) / [4980130](https://huggingface.co/google/gemma-scope-2-270m-it/tree/49801301620db3e196553c903380aa21f42506fa) |
| 1B | 0–25 | 7、13、17、22 | 520 | 208 | 8 | 8 | 744 | [b738dc0](https://huggingface.co/google/gemma-scope-2-1b-pt/tree/b738dc06961818c011fb2e44a316352ca0f4e873) / [b0fa294](https://huggingface.co/google/gemma-scope-2-1b-it/tree/b0fa29457c3601df0a70c48a15534c738d7c10e0) |
| 4B | 0–33 | 9、17、22、29 | 680 | 196 | 8 | 0 | 884 | [a0ffd61](https://huggingface.co/google/gemma-scope-2-4b-pt/tree/a0ffd6132a985bc84077a66d1a1033e10b604fa8) / [3e94b68](https://huggingface.co/google/gemma-scope-2-4b-it/tree/3e94b68be95290aada5b7525cf431d3040f81bb1) |
| 12B | 0–47 | 12、24、31、41 | 960 | 196 | 8 | 0 | 1,164 | [bbabd1e](https://huggingface.co/google/gemma-scope-2-12b-pt/tree/bbabd1e4a3964914f5bf0f5f99b56c2a2da09802) / [4c419f1](https://huggingface.co/google/gemma-scope-2-12b-it/tree/4c419f1ba0be8b7754d4151d4f26c23b92a9029e) |
| 27B | 0–61 | 16、31、40、53 | 1,240 | 196 | 6 | 0 | 1,442 | [5bf702a](https://huggingface.co/google/gemma-scope-2-27b-pt/tree/5bf702afc144f3ba57b65bb3f76b12616385a213) / [5c58dd4](https://huggingface.co/google/gemma-scope-2-27b-it/tree/5c58dd4cddd52cef653059d85e12a86bf6222a28) |

**复算方法。** 在[总入口](https://huggingface.co/google/gemma-scope-2)所列的十个库里，按相对路径数 `config.json`，不是数大文件、图、样例或目录前缀。每种规模的 PT 和 IT 配置路径集合逐项相同，合计每版 4,806、两版 **9,612 份配置**。它们不是 9,612 次相互独立的实验，更不是已逐个验证可运行的权重包。

- 全层 `_all` 目录每层 20 份。三个 SAE 位点各两宽、两档稀疏度，共 12；转码器再区分有无旁路，共 8。表 1 标作 16k、256k 和目标 10、100；目录使用 `16k`、`262k` 与 `small`、`big`。
- 四个专门选层通常另有 196 份：残差 52（四层 × 四宽 × 三档，再加四个可见的 `seed_1`）；注意力 36、MLP 36、转码器 72。表 1 的三档标作 10、50、150，旁路也做成对版本。脚注 c 提到种子；不能仅由文件名推定每一格重复次数。相同层、宽和档位可能又在全层目录出现，未据此判定权重相同或不同。
- 模型卡把小、中、大列为范围，不能把表中名义目标直接代进实测曲线。例如 1B 第 13 层 `65k_l0_medium` 的 [PT](https://huggingface.co/google/gemma-scope-2-1b-pt/raw/b738dc06961818c011fb2e44a316352ca0f4e873/resid_post/layer_13_width_65k_l0_medium/config.json)、[IT](https://huggingface.co/google/gemma-scope-2-1b-it/raw/b0fa29457c3601df0a70c48a15534c738d7c10e0/resid_post/layer_13_width_65k_l0_medium/config.json) 实际均写 width 65,536、l0 60；[另一个种子](https://huggingface.co/google/gemma-scope-2-1b-pt/raw/b738dc06961818c011fb2e44a316352ca0f4e873/resid_post/layer_13_width_262k_l0_medium_seed_1/config.json)是 262,144、60；[1B IT CLT](https://huggingface.co/google/gemma-scope-2-1b-it/raw/b0fa29457c3601df0a70c48a15534c738d7c10e0/clt/width_262k_l0_medium_affine/config.json) 的 `262k` 却写 262,080、50。层级、宽度标签、配置值和样本实际均值必须分栏。

### 三个会影响选型和复核的差异

**其一，百万宽的 MLP 字典。** 表 1 注 a 称百万宽仅放出残差 SAE，但 1B 的两个库里，`mlp_out` 各有 12 个百万宽配置，所以选层合计是 208。抽查第 13 层 [PT](https://huggingface.co/google/gemma-scope-2-1b-pt/raw/b738dc06961818c011fb2e44a316352ca0f4e873/mlp_out/layer_13_width_1m_l0_medium/config.json) 和 [IT](https://huggingface.co/google/gemma-scope-2-1b-it/raw/b0fa29457c3601df0a70c48a15534c738d7c10e0/mlp_out/layer_13_width_1m_l0_medium/config.json)，width 均为 1,048,576，进出挂点都是 MLP 输出归一化之后，不只是文件夹起名像 MLP。

**其二，27B 的联合残差字典。** 表 1 将百万宽也列进这一组。实查 27B 的 PT、IT 各见三种宽度、两档稀疏度，未见百万宽 crosscoder 的配置。可对照 [27B 的 524,288 宽配置](https://huggingface.co/google/gemma-scope-2-27b-pt/raw/5bf702afc144f3ba57b65bb3f76b12616385a213/crosscoder/layer_16_31_40_53_width_524k_l0_medium/config.json)与 [1B 的 1,048,576 宽配置](https://huggingface.co/google/gemma-scope-2-1b-pt/raw/b738dc06961818c011fb2e44a316352ca0f4e873/crosscoder/layer_7_13_17_22_width_1m_l0_medium/config.json)。表列训练范围、当前目录和实际可加载性是三个不同事实；未见配置不能推断作者没训练过。

**其三，CLT 的发布分片。** 只有 270M、1B 有 CLT 配置，每版各八种。对这 32 个目录再数 `params_layer_*.safetensors` 的层号，而不只看配置存在：

| 快照 | 对照同模型层数，列齐连续编号的目录 | 未列齐的情况 |
|---|---:|---|
| [270M PT，递归清单](https://huggingface.co/api/models/google/gemma-scope-2-270m-pt/tree/b218cd5d69dc2fa71cff448b68d625e6c9702d49/clt?recursive=true) | 1/8 | 另两组各见 17 片、两组各 1 片、三组 0 片 |
| [270M IT，递归清单](https://huggingface.co/api/models/google/gemma-scope-2-270m-it/tree/49801301620db3e196553c903380aa21f42506fa/clt?recursive=true) | 7/8 | `width_262k_l0_big_affine` 仅见编号 0–3 |
| [1B PT](https://huggingface.co/google/gemma-scope-2-1b-pt/tree/b738dc06961818c011fb2e44a316352ca0f4e873) / [1B IT](https://huggingface.co/google/gemma-scope-2-1b-it/tree/b0fa29457c3601df0a70c48a15534c738d7c10e0) | 各 8/8 | 每组都列有 0–25 |

270M 同名的大档旁路版 [PT 配置](https://huggingface.co/google/gemma-scope-2-270m-pt/raw/b218cd5d69dc2fa71cff448b68d625e6c9702d49/clt/width_262k_l0_big_affine/config.json)、[IT 配置](https://huggingface.co/google/gemma-scope-2-270m-it/raw/49801301620db3e196553c903380aa21f42506fa/clt/width_262k_l0_big_affine/config.json) 都标为所有层、宽 262,080、l0 150，公开索引却分别列出 0 和 4 片；对照中档 [PT](https://huggingface.co/google/gemma-scope-2-270m-pt/raw/b218cd5d69dc2fa71cff448b68d625e6c9702d49/clt/width_262k_l0_medium_affine/config.json)、[IT](https://huggingface.co/google/gemma-scope-2-270m-it/raw/49801301620db3e196553c903380aa21f42506fa/clt/width_262k_l0_medium_affine/config.json) 都可见 18 片。以上以固定提交的文件清单和目录树交叉核对。**这不是安装失败报告**：没有下载张量、执行加载或查其他镜像；也没有依据判定差异是版本变化、打包方式还是缺件。若必须做 PT/IT 成对研究，至少先选两边都列齐的配置，再核对形状和运行输出。

## 07｜先把“保真”拆成两种，再看图 7 的反向排序

[§4.1][paper8]固定字典宽度、扫目标稀疏度，再用**平均实际点亮项数**作横轴。横轴向右表示同时激活的项更多，即更不稀疏。总共取 2,048 条、每条长度 1,024，计 2,097,152 个位置；聚合剔除填充、开头和结尾标记，这是掩码前上限，不是 209 万个独立样本。三个纵向问题不能共用一种答案。

| 问题 | 统计量 | 参照物 |
|---|---|---|
| 局部向量还原得像不像？ | $\mathrm{FVU}=\sum_j\lVert u_j-\widehat u_j\rVert^2/\sum_j\lVert u_j-\bar u\rVert^2$，越低越好 | 恒猜这一处的样本均值记为 1；SAE 的 $u$ 是原激活，TC 要对照原写入 |
| 替换后，语言模型预测真值的损失多了多少？ | $\Delta\mathrm{LM}=\mathrm{CE}_{\rm replaced}-\mathrm{CE}_{\rm original}$，一般越小越好 | 未替换的模型；比较真实下一个 token 的交叉熵 |
| 模型生成的解释能否预测哪些样本触发？ | 自动解释分，越高表示在指定分类任务上表现越好 | 正负样本及评判方法；不是输出分布，也不是人类正确理解率 |

$\Delta\mathrm{LM}$ 也不等于式 (6) 的 KL。假设在一个位置，替换使真实词的预测概率从 0.4 升至 0.6，这一位置的真值损失就下降了；两个分布的 KL 却不可能为负。只有在用原模型分布对候选词取期望等特定条件下，交叉熵差才等于那一方向的 KL。即便平均损失接近零，不同 token 上的得失也可能相抵。

**可算反例。** 让 $u=(\pm10,\pm1)$ 的四种符号组合等概率，预测只读第二个符号，原模型给正确类 0.99。解释器 A 保留第一维、丢掉第二维，FVU 仅 $1/101$，但输出变为两类各半，正确类损失增加 $\ln(0.99/0.5)\approx0.683$ nat。解释器 B 保留第二维、丢掉第一维，FVU 高达 $100/101$，预测却纹丝不动。两种重建都只保留一维，区别在于误差朝向。这是人为构造，不是报告中的语言模型实验。

更一般地，设下游输出分数对这一处的局部导数为 $J$，则误差 $e$ 对输出分数的一阶影响约为 $Je$。FVU 只关心 $e$ 的平方长度和这处原本的变异量。比较两层时，**分母和下游映射同时改变**，没理由期待排序一致。报告称残差 SAE 相比 MLP、注意力 SAE 的替换损失通常更高，FVU 却近似。一个解释是带错了整条已有残差，比只带错新增的一笔写入更伤；但若不同时测绝对残差能量和方向敏感度，这只是竞争解释之一。

### 图 7 贯穿读：不要拿第 1 行替第 2 行下结论

[原图 7][paper11]实际是 **1B 的残差 SAE**，四列依次为 7、13、17、22 层，行依次为 FVU、替换损失增量、自动解释分。§4.1 的概括提到了各规模中层和位点比较，但这一页没有画出所有规模、所有位置。图例写 16k、64k、250k、1m；第三条在表 1 写 256k，目录里又见 262k。下文不据简写反推未标注的具体检查点。

只取同一张图的 **16k** 线。以下为按对数刻度从标记中心读取、取两位左右有效数字的近似，不是作者提供的原始表。横轴是各自实际值，不是严格配平。

| 层号 | 左端实际平均点亮数 | 左端 FVU | 左端损失增量 | 右端实际平均点亮数 | 右端 FVU | 右端损失增量 |
|---|---:|---:|---:|---:|---:|---:|
| 13 | 约 20 | 0.071 | 0.83 | 约 150 | 0.050 | 0.36 |
| 22 | 约 22 | 0.22 | 0.72 | 约 160 | 0.13 | 0.32 |

从左到右，同一层允许多亮一些项，局部重建与预测大体都改善。**竖向比较则换了次序**：第 13 层两端的归一化局部误差都比 22 层小，替换后的损失增量却都更大。图中能看到这个交叉，不能据此把原因唯一归为“第 13 层更关键”。层间方差、误差方向、替换位置离最终读出多远、实际 $L_0$ 都没有被同时控制。下一项有辨别力的测量是在共同 $L_0$ 区间配对，报告原始误差范数，再比较真实误差和同范数随机方向的下游变化。

宽度增加通常也能把误差曲线压低，但不是逐点保证。看第 7 层：16k 的替换损失线从中点到最右端略回升，FVU 还在稍降；最稀的几条宽字典曲线彼此贴近或换序。底行多数分数约在 0.76–0.89，第 7 层 16k 从约 0.86 降到约 0.76，1m 末端仍在约 0.85。作者说解释性没有显著受损，图里没有给出误差条、等效界值或显著性检验，适合读成“总体没有像误差曲线那样剧烈改变”，而不是已经验证各档等价。对只想检查某一个语义方向的人，增加几十个同时点亮的项也是真实的阅读成本。

## 08｜图 2 和图 3：低频特征比较好命名，为什么不代表常用计算也好解释？

[图 2][paper8]换了评测规模：50,000 条长度 1,024 的序列，掩码前 5,120 万位置，仍剔除特殊 token。横轴是 $\log_{10}$ 激活频率，纵轴是对数显示的潜变量个数。横轴从 −6 移到 −4，意味着每百万位置从约亮一次变成亮一百次。五个 PT 尺寸的残差图中有大量低频项，1B、27B 等还可见另一片较宽的高频肩部。图没有把每层每宽各自列出，不能把叠在一起的肩部解释为两个已识别的语义类别。频率为零的项在对数轴上没有有限位置，最左边一根柱子也不能直接告诉你有多少死特征。

设所有潜变量在同一组有效位置上统计，$p_i$ 为第 $i$ 项亮起的比例。交换求和顺序即可得：

$$
\sum_i p_i=\frac{1}{T}\sum_{t=1}^{T}\sum_i\mathbf{1}[f_i(x_t)>0]
=\mathbb{E}_{t}L_0(t).
$$

这是频率总和，不是所有项频率的均值。宽 65,536、平均亮 50 项时，一项的平均频率约为 0.076%，但常见的几项可能占掉相当多的实际触发。作者称强化高频惩罚时能消掉频率超过 10% 的项。这是一个能调出来的训练结果，不等于所有版本都设了硬上限，更不说明底模没有常用信号。

[图 3][paper9]的横轴还是触发频率，纵轴却换成**给定解释后的分类得分**。先让模型看某潜变量触发和不触发的序列，写出解释；再把解释连同随机混排的正负样例交给模型，让它判断哪些会触发。这里的真值来自解释器自己的门，不是“这句话客观上是什么概念”，也不是人类观察员评定了电路。§4.3 和图中层号限定为 1B PT 残差的四层，不能按图注中泛指多个规模的措辞外推。

- 四层在很低频处平均分多在 0.9 以上，较高频段总体下降。13 层最右点约 0.5，7 层右侧先跌到约 0.67 又回到 0.83 左右。可说有趋势，不能说每层单调，更不能把单一端点当全体高频项的均值。
- 间隔很大的低频点之间画了一条长线，不是那些中间频率全都被密集验证了。正文未充分交代每个点有多少潜变量、生成解释与评分样本如何隔离、正负比例、评判模型与分数校准。没有这些信息，0.5 也不能直接解释成随机猜测的水平。其他论文给出的评判器和每类示例数不能代填这里的空白。
- 罕见词形往往容易用精确短语描述。一个更广、跨语境使用的方向可能更难写成短定义，也可能真的混合了几件事。应把负例换成**相同词形、不同语义**和**不同词形、相同语义**，再问分数是否保持。只有随机负例时，词面捷径也能得高分。

图 3 和图 7 底行并不矛盾：前者在字典内部按频率分组，后者比较整款工具的汇总分。给每个潜变量一票，和每次激活一票，回答的又是两件事。要了解高频使用中的表现，后者更有参考价值，最好还附上按输出影响加权的结果；这三个分数不能用一个未说明权重的均值代替。

## 09｜图 8 与独立复算：为什么前 6.25% 可以同时占 69.56% 和 10.25%？

把宽字典变窄有两种做法：训练完硬砍掉后半，或训练时就要求只用前面一部分也能工作。Matryoshka 采取后者。可以想成让多个嵌套前缀分别交一份重建答卷：最前面的项参与多份答卷，末尾的项只能修补较宽字典的残差。于是早期项倾向承担复用性高的工作。[原方法 §3 的嵌套目标](https://arxiv.org/pdf/2503.17547)给出这一直觉的数学形式，不能据它假定 GS2 完全照搬了前缀采样和权重。GS2 没有逐个配置列出这些细节。

[附录 A][paper16]与[图 8][paper17]展示的是 1B **PT** 残差 SAE 的 7、13、17、22 层。横轴是拿前多少项，纵轴是这部分频率之和占全部频率的比例。实线按原序，虚线按频率从大到小事后重排。对于同一组非负频率，后者是固定项数下的上界；随机打乱的期望才是对角线。四层实线都在两者之间，约前 5 万项已经累计八成以上的频率。**前缀偏向高频，但不是严格按频率排序。** 只要一个很少出现的特征每次出现都能减少很大误差，它也可能值得放在前面。没有配对的无嵌套训练对照和逐前缀重建、行为结果，不能把图 8 读成“早期项必代表高级概念”或“已解决特征拆分”。

### 从同一发布包另取一个可以复算的样本

Google 还在 [1B IT 第 22 层残差配置](https://huggingface.co/google/gemma-scope-2-1b-it/raw/b0fa29457c3601df0a70c48a15534c738d7c10e0/resid_post/layer_22_width_65k_l0_medium/config.json)旁公开了 [逐项频率数组](https://huggingface.co/google/gemma-scope-2-1b-it/resolve/b0fa29457c3601df0a70c48a15534c738d7c10e0/resid_post/layer_22_width_65k_l0_medium/feature_frequencies.npy) 和 [逐项 token 数数组](https://huggingface.co/google/gemma-scope-2-1b-it/resolve/b0fa29457c3601df0a70c48a15534c738d7c10e0/resid_post/layer_22_width_65k_l0_medium/n_tokens_per_feature.npy)。两者均为长度 65,536 的一维数值数组。这里用它们检查“频率集中”的含义。**模型是指令版，宽度也不同；这是额外核算，不是复现 PT 图 8，也没读取文本样例。**

先将频率数组记为 $p_i$，用原有顺序计算 $C(k)=\sum_{i\le k}p_i/\sum_i p_i$；把同一组数降序排列后再算一遍。总和为 59.15444，最大单项约 9.208%，中位数约 0.00260%。频率至少 1% 的只有 1,574 项，占字典 2.40%，却占频率总和 54.48%。所以大量潜变量可以很罕见，同时过半的频率总和只来自一小批常见项。这里没有对应的逐项自动解释分，不把图 3 的分数转贴到它身上。

| 保留项数 | 若完全打乱，期望份额 | 原序频率份额 | 事后降序的可达上界 |
|---:|---:|---:|---:|
| 4,096 | 6.25% | 69.56% | 79.85% |
| 8,192 | 12.50% | 84.76% | 91.54% |
| 16,384 | 25.00% | 91.81% | 97.38% |
| 32,768 | 50.00% | 95.92% | 99.76% |

如果在这里停下，很容易说“平均每个 token 点亮 59.15 项，前 4,096 项包办了近七成触发”。但上一节的恒等式有一个条件：**用同一批位置作分母**。打开第二个数组 $n_i$，最小 14,803，最大 82,843,803，中位数 38,665,206，显然不是同一长度。

怎样知道这两个文件确实有对应关系？逐项计算 $p_i n_i$，65,536 个乘积到最近整数的最大偏差小于 0.0001。按原序对齐、取 $h_i=\operatorname{round}(p_i n_i)$，得到下面的列联表。1,000 是看到乘积集中位置后选的描述性分界，并非事先规定的实验阈值。

| 每项的 token 数 | 推回的次数少于 1,000 | 推回的次数至少 1,000 | 潜变量合计 |
|---|---:|---:|---:|
| 达到最大长度 82,843,803 | 28,157 | 0 | 28,157 |
| 未达最大长度 | 1,017 | 36,362 | 37,379 |
| 合计 | 29,174 | 36,362 | 65,536 |

这和“常亮项较早收集到足够样本，罕见项继续观察”相容，但并非每个较短窗口都到了 1,000 次，也没有从这两个文件确认具体停止规则、语料顺序和掩码。只能说乘积高度支持按项计算次数这一解释。现在两种读法可以同时写清：

- **加发生率**：前 4,096 项为 $41.14633/59.15444\approx69.56\%$。把每项换算到同样的暴露量后，估计它们占多少活动。若各项观测窗口并非可交换，估计还会受语料顺序或停止规则影响。
- **加各自窗口内推回的次数**：同样的 4,096 项为 $4{,}450{,}768/43{,}442{,}094\approx10.25\%$。越早结束观察的项，后续再亮也不会算进这个数。它衡量现有统计窗口中的计数构成，不是共同语料上的部署频率，也不是不同 token 的去重数。

因此 59.15 与配置 l0 60 很接近，可以作为数量级检查，**不能直接称为同一固定评测集实测的平均非零数**。要拿它和图 7 做精确比较，需要让全部潜变量同时在同一批位置计数，并说明序列、掩码和聚合规则。这里发现的是公开旁证的分母限制，不是证明作者图 8 用错了分母。

## 10｜图 4 与图 5：同一条旁路，怎样同时改善误差和图的简洁度？

### 图 4 只衡量输出重建

[图 4][paper9]左边是逐层转码器，7、13、17、22 层各有一组；右边是 CLT。横轴为实际 $L_0$，纵轴为 FVU，都是对数刻度。**此图实线有旁路，虚线无旁路**。同色线才是该层内部的比较，不能把浅层与深层本来就有的误差差异记为旁路的功劳。图例层号与 1B 选层相符，但图注没有完整绑定底模版本、字典宽度和训练种子。

左侧第 7 层中间两点的横坐标都接近 60，FVU 从无旁路约 0.022 到有旁路约 0.016；第 22 层中间两点的横坐标接近 90，FVU 约从 0.20 到 0.19。右侧 CLT 只有两对：低档两点约为无旁路 $(68,0.21)$、有旁路 $(60,0.16)$，高档约为 $(163,0.18)$、$(150,0.14)$。这些都是读图值，点并没有在横轴严格重合。可见加入旁路改善了图中的重建与稀疏度折中，幅度有层间差别。不要用左右面板的绝对高低判定 CLT 和单层 TC 的总冠军；重建目标集合不同，右图也没有交代每层如何加权合并。

为什么还不能说“稀疏特征本身更好”？同样点亮 60 项时，带旁路版另有一整块稠密矩阵在工作，若输入和输出同为 $d$ 维，就多出 $d^2$ 个系数。一个极限反例是目标恰好为纯线性变换：旁路自己就能零误差，稀疏支路完全不必亮。这个代理在局部重建上完美，你却没有从潜变量列表学到它做了什么。应另报**只有仿射项**能做到多少、再加稀疏项增加多少；比较同总参数或同计算成本的普通 TC，并保留相同输出质量下的节点数。图 4 没有做齐这三组对照。

### 图 5 只衡量一张归因图里的影响集中度

[图 5][paper10]切到 **Gemma 3 1B IT，一条机构名称缩写前缀**。蓝色为 CLT，橙色为逐层 TC（图中 PLT），**虚线这次才是有旁路**，与图 4 恰好相反。横轴是各自图中取了多大比例的节点，线性刻度 0–1；纵轴是按影响从大到小累计后占总影响的份额。按同一条竖线读，约为：

| 取各图排名最前的节点 | CLT 有旁路 | CLT 无旁路 | PLT 有旁路 | PLT 无旁路 |
|---|---:|---:|---:|---:|
| 20% | 91% | 88% | 83% | 76% |
| 40% | 97% | 96% | 94% | 92% |

越靠左上，说明高排名节点吸收了越多本图计量的影响。这个例子中，跨层表示和旁路的差别在较小前缀更明显，随后各线必向 1 汇合。**91% 绝不是保住了 91% 的回答准确率，也不是删掉其余节点后还会保留 91% 的输出。** 甚至不能单凭横轴推出绝对节点更少。假如甲图有 2,000 点、乙图 500 点，甲图的 20% 仍比乙图的 40% 多一倍。§4.4 另有对节点、边数的概述；图 5 本身不给总节点数、总边数、误差节点处理明细、跨提示分布或置信区间。

这个“影响”究竟是什么？作者指向 [Anthropic 原始归因方法的 Computing Node Influence](https://transformer-circuits.pub/2025/attribution-graphs/methods.html)。该法将指向每个目标节点的边先做非负化，再把该节点入边归一到和为 1；原方法讨论了取绝对值或截去负贡献的选择。以“行是目标、列是来源”记矩阵 $A$，多步影响按 $A+A^2+\cdots$ 汇合，再以关注的输出词概率加权对应行。路径上的系数相乘，多条路径再相加。GS2 没列出该例全部图构造开关，不应擅认采用了哪一种去符号细节。

这一定义有两个后果。第一，若信号甲增加分数、信号乙同量降低分数，两者在带符号的净变化里可以相消，但在绝对值计量里都可很重要。第二，节点的影响可以沿同一条路径反复分配给不同中间节点。它不是互不重叠的概率贡献。“取前 20% 的份额”是在既定图内排序，改变稠密旁路如何表示、误差节点是否参加排序，分母也可能改变。

更关键的区别是**三种看似都叫“替换成功”的结果**：

1. 用原底模给出的真实中间输入，逐层预测 MLP 输出，测的是局部重建。
2. 用解释器一路前推，让后层吃到前层的近似结果，误差可能累积，后层的输入也可能偏离训练分布。这才考验不靠原轨迹纠错的端到端替换。
3. [原方法的局部替换图](https://transformer-circuits.pub/2025/attribution-graphs/methods.html)固定当前提示下的注意力与归一化分母，并把各位置、各层的原值与近似值之差补回。这样可以在原输入处按构造对齐输出；不保证输入稍变或删掉一条边后仍对齐。不能用这种对齐成绩为第二种替换背书。

因此，图 5 最有价值的作用是提出一个**更短的候选解释**。要判断候选是否更好，应在同一批提示、同一输出目标、共同的无纠错替换质量下，同时报节点和边的绝对开销、经过稠密路径和误差项的份额，以及在未冻结的真实模型上干预时能预测多大变化。这些问题不能靠再多画几条归一化曲线解决。

## 11｜图 6：为什么先分别训练再拼接？图里的层号能信到哪里？

跨层表示如果从头学，既要决定“这个方向叫什么”，又要决定“从哪一层开始用它，写给哪些层”。[§3.3][paper7]先让单层字典各自并行学习，再取前缀初始化联合模型。直接拼接的缺点是同一信号可能在多层重复入选。作者从早到晚挑选，在早层取一个潜变量后，用它的**解码向量**与后来层的**编码向量**做点积，标记后来层最相似的候选，后续挑选时避开。读和写方向不绑定，这不是“两个单位解码向量的余弦去重”。

这样做鼓励跨层覆盖，也带来有方向的先验：较早入选的项优先，后层真正独立重算、但方向相似的项可能被当作冗余。先以入选项预期活动数之和设偏高的目标，再逐步降到联合目标，避免刚拼合就剪掉大半活动。代价是某些后续观察到的“早期方向跨层延续”，可能既反映底模结构，也反映字典出发点。最好加上随机起步、只拼接不排重、相反遍历顺序和相同总计算量的比较。

[图 6][paper10]所画的不是误差或加速比。横轴是**各自训练进程完成比例**，纵轴是解码权重相对于初值的平均余弦。上方标 270m 的四条曲线从 1 下降，终点约 0.43、0.48、0.60、0.66；下方标 1b 的终点大致落在 0.50–0.62。说明末态仍有初始方向成分，同时漂移也不小。余弦 0.5 对单个向量是 60°，既不是保留了 50% 的潜变量，也不能把平均余弦直接换成平均角度。图中没有随机起步基线、语义配对或墙钟时间轴；作者关于省时的理由合理，却不能从横轴 0 到 1 算出加速倍数。

**原图这里有一个必须保留的疑点。** 上图图例印着 Layer 12、22、32、43。270M 在公开目录中只有 0–17 层，选的是 5、9、12、15；1B 也只有 0–25 层，选的是 7、13、17、22。按报告定义，两者都装不下这套图例，改成从 1 开始计数也无法解释。没有作者勘误或绘图数据之前，只读分面标题和曲线范围，**不把绿色线硬改名为哪一层，也不据此得出越深保留越好的规律**。

## 12｜附录 B 的工程取舍：训练时谁跟谁竞争，会改变最后看到的特征

“发布的是 JumpReLU”与“训练时每一步都用了 JumpReLU”应分开理解。[附录 B 开场与 B.1 末段][paper17]一面说最终仅收入 JumpReLU SAE，按此规模不值得直接给 JumpReLU 用稀疏核；一面又说多层模型和转码器通常先以 BatchTopK 训练，再按经验分位数转换为 JumpReLU 推理。前者可指交付架构，后者指训练路径。两段可以相容，但仅从 `architecture: jump_relu` 不能倒推出某个目录的完整训练史，也不应把 §3.2 的二次惩罚照抄成每个阶段唯一的训练目标。

**式 (8)–(11) 的差别可以用两行数字看懂。** 取两个 token，门前值分别为 $(9,8)$ 和 $(2,1)$，$K=1$。逐 token TopK 留 9、2；BatchTopK 在整批取 $KB=2$ 个，留下 9、8，第二个 token 一个都没有。总数相同，计算预算分配完全不同。固定阈值推理又不看同批其他 token；若把第二个 token 换成 $(12,11)$，批内竞赛会让第一个 token 从亮两个变成全灭，而固定门对第一个 token 的结果不变。按项分位数校准可逼近平均频率，不保证每次活跃集合或共现关系一致。对要画跨层图的人，应该额外核对转换前后同一位置的集合重合和关键边的保留，而不只是均值。

[§1 末][paper2]和[附录 B.2][paper18]解释为什么要做这种取舍。若有 $L_{\rm in}$ 个输入层、每层 $F$ 个潜变量、$L_{\rm out}$ 个输出层、每个写入长 $d$，解码权重的布局是 $(L_{\rm in},F,L_{\rm out},d)$。固定每层宽度、令两侧层数都随 $L$ 增长，就有约 $L^2Fd$ 个槽位；只允许向本层与后层写也只是把成对关系变成三角形，仍是二次量级。若每个 token 全局只取 $K$ 个活跃项，按索引收集所需解码向量，写入开销近似 $KL_{\rm out}d$。**约线性依赖层数，前提是总活跃预算不跟层数一起增长**。这不是权重体积、编码器、通信或训练总时间全部变成线性。

实现沿潜变量轴切到 $S$ 个设备分片，各自汇总后再跨片相加。按附录写法，逐样本 TopK 在每层每片分到 $K/(L_{\rm in}S)$，BatchTopK 在每片跨批选 $KB/S$。后一种容许层之间不均匀分配，但不同片的候选仍不直接竞争。两片各留一个时，第一片的 9、8 和第二片的 2、1 会选出 9、2，而真正的全局前二是 9、8。广播全局索引可以恢复这种竞争，却要付出更多索引收集开销。作者又用了近似 TopK，认为召回参数 0.75–0.975 可用，并提到候选规模略高估、实际耗时略增。这个召回说的是**近似选出的索引与精确 TopK 有多少重合**，不是发现了多少概念，更不是安全事件的检出率。附录没有给整套工具逐配置的耗时、硬件账单和误差传到最终归因图的幅度。

## 13｜若要把“金融语义”从一个好名字变成机制假设

[§5 的两页][paper12]把特征匹配、拆分、未捕获的非线性结构、伪组合、真实失效诊断以及与简单方法比较，都列为**开放问题**；[续页][paper13]甚至把“Gemma 3 4B 怎样做加法”列为未来研究。不能因为报告引用了别的模型的电路发现，就说这次已经在 4B 上找到同一算法。下面是一套可以推翻解释的设计，不是作者已做完的实验。

先把标签写成带方向的预言：“在句末要判断主题时，这群方向跟随金融语义而非字串 *bank*；减少这群方向的写入会相对削弱金融选项。”这样，四格数据缺一不可。下表仅为例句种子，实际评测要有多套留出的句式、实体与词汇。

| 语义 | 有 bank | 无 bank |
|---|---|---|
| 金融意思 | She deposited her salary at the bank. | She deposited her salary at the credit union. |
| 河岸意思 | She watched the ducks from the river bank. | She watched the ducks from the shore. |

把题材判断放在四句后相同的读出位置，另做一组变换语序、把消歧线索放在关键字前或后的样本。只在 *bank* 本身比较，会让无该词的两格没有对齐对象；若解释声称词出现时就完成了消歧，必须另看模型在该位置之前到底读到了哪些信息。比较短答案时还要核对分词；多 token 选项应报告完整选项的对数概率差，不能只拿其中一个首 token 代替。

### 把实验组织成四道可失败的检验

1. **预测未见样本。** 在发现集给少数方向命名，固定候选、阈值和读出位置，再在留出模板上画四格分布。只跟列走是词形，只跟行走才支持语义；只在“金融且 bank”那格亮更像组合特征。增加含相同动词却改变主题的难负例、同义改写和不同长度，防止模型实际认的是 *deposited*。比较词面规则、简单线性探针、随机同维方向及底模输出本身，防止把复杂测量工具的成本误作增益。
2. **先验证替换，再解释局部。** 在同一份输入上报告原模型、仅替换一个位点、连续替换多个层各自的选项对数概率差、输出 KL、真值损失和翻转数；单列无法保留原判断的样本。若只有补回原误差才能复现，就把归因限定为“给定原轨迹的局部解释”。若只在替换成功的样本上研究，还要报它们占最初总样本的比例。
3. **让图在真模型上冒险作预测。** 在看测试结果前写下哪次干预应改变哪个后续读数、往哪个方向改变最终选项。对正常的语义样本，比较移除候选写入、移除同层同范数同频率的无关方向、交换匹配语境中的候选写入，以及恢复该写入。既看预期差异能否恢复，也看无关语法、其他词义是否一起坏掉。干预强到脱离正常激活范围，能制造效应却不能解释自然过程。单项删除没效果也可能是有冗余，再查预先定义的同类项组。
4. **检验测量工具自身是否稳健。** 换种子、宽度、稀疏度、是否带旁路及 PT/IT 字典，允许一对多的特征匹配，比较整组对目标的效应是否重现。按语义模板或文档分组重采样，不把同句的多个位置当独立重复。若只在某个字典编号上成立，保留为该解释器的现象；若跨字典仍能预测未冻结底模的定向变化，才有更强的局部机制证据。

[SAEBench 的独立研究](https://arxiv.org/abs/2503.09532)也把特征分离和实际用途与常见代理指标分开评估。它支持为什么要设计上述对照，不是对这 9,612 份配置的独立验收。

**压力测试缺口。** 文章中对异常行为、幻觉和推理忠实度的讨论说明了用途。正文的文本重建、自动分类、单提示归因图和训练动态，没有提供按领域、语言、长短上下文、聊天轮次与难例分层的防御性检出率、误报率、校准和干预副作用。若要把一项读数用于审核，至少要在独立标注的正常与异常集合上，与只看最终答案的基线做同误报率比较，并报告真实低基率下的阳性预测值。安全案例在这里仅表示测量需求，不把示例图当成防护验证。

## 14｜把读数带回问题：该选哪一支镜头？

| 真正想做的事 | 先用什么 | 选择前最要紧的核对 |
|---|---|---|
| 对某一层做语义检索 | 先用选层残差 SAE，参考[模型卡](https://huggingface.co/google/gemma-scope-2-270m-pt)从中档和 64k 或 256k 级别起步 | 把频率、词面难负例、换种子后的分裂或合并一起看；推荐档位不是普适最优点 |
| 判断信息由本层新写入，还是早已存在 | 同时看残差、MLP 输出 SAE 和 TC，必要时检查注意力输出 | “能从输出读出”和“能从输入预测写入”不能互相替代；比较开关旁路及只用旁路 |
| 解释深度方向上的复用 | 四层 crosscoder，或在两个小模型上选择分片配齐的 CLT 和逐层 TC 配对 | 分清跨层残差重建与跨层写入预测；同输出保真、同节点预算下再比较图 |
| 判断一个解释能否用来诊断真实错误 | 在真实输入和原模型上检验事先写明的方向预测与对照 | 同时列出替换失败、无关任务损伤、误报和不能归因的剩余部分 |

[发布文](https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/)的三个规模数字也各有分母：270M 至 27B 是所观测的 Gemma 3 底模规格；约 110 PB 是制作这些解释工具涉及的数据存储量；超过一万亿参数是所训练工具的累计规模。它们既不是一个新万亿参数底模，也不是一次推理开销、用户下载量或验证过的电路数。文章另举大规模专用模型的潜在用途，明确说这套工具并非在该示例模型上训练。覆盖一个参数档位不等于兼容由它衍生的每个模型。

**版本与复算定位。** [官方博客](https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/)署名团队，题头为 2025-12-19；旧索引另见 12 月 16 日。[技术报告首页][paper1]印 2025-09-16，所核 PDF 元数据创建与修改时间均为 2025-12-19 UTC，SHA-256 为 `016cfde402faa58702b7cc47cfd606ec05253bd6f4c281e6a6c087a4d28cdccd`。按博客编目，不认定有三批独立实验。[2408.05147](https://arxiv.org/abs/2408.05147) 是上一代 Gemma Scope，不能作为本报告的编号。第 06 节的提交快照最后修改时间在 2026 年 1 月，反映所核版本，不追溯为首发当天的清单。第 09 节两数组分别为小端 float64 与 int64，各 524,416 字节，SHA-256 前 16 位为 `e7b718e7624b794c` 和 `15d97797414f72e3`。除报告内附录及上述官方公开材料，未取得图 2–8 的逐点源表。读图的近似数不作显著性推断。

**最终判断**：Gemma Scope 2 让“这里有什么信息”“它怎样被写进去”“哪条路径值得验证”可以用不同工具分别追问。最重要的分界不在图看起来多像一条因果链，而在于：**不再借用原轨迹的答案以后，这张图还能不能提前说对一次新变化？**

[paper1]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=1
[paper2]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=2
[paper3]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=3
[paper4]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=4
[paper5]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=5
[paper6]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=6
[paper7]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=7
[paper8]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=8
[paper9]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=9
[paper10]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=10
[paper11]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=11
[paper12]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=12
[paper13]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=13
[paper16]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=16
[paper17]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=17
[paper18]: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior/Gemma_Scope_2_Technical_Paper.pdf#page=18
