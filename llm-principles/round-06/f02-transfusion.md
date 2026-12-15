# Transfusion｜同一个 Transformer，为什么写字要按顺序，画图却要允许「回头看」？

[本轮导读](README.md) · [原理地图](../README.md) · [ICLR 2025 收录页](https://proceedings.iclr.cc/paper_files/paper/2025/hash/12678c3948153f4bc391f51e2082bd6e-Abstract-Conference.html) · [正式版 PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf) · [预印本 v1](https://arxiv.org/html/2408.11039v1)

**Zhou、Yu 等，Transfusion: Predict the Next Token and Diffuse Images with One Multi-Modal Model。** 下文页码、图表号按 ICLR 2025 的 24 页版本。2024 年 8 月的 [arXiv v1](https://arxiv.org/abs/2408.11039v1) 里，对照、扩展训练、限噪分别在表 3、9、8，正式版改为表 1、6、11。最容易混淆的数字 0.029 在两个版本的受控对照中都出现了。[正式版 p.7](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=7) · [v1 §4.2](https://arxiv.org/html/2408.11039v1#S4.SS2)

设想一张图：左边是镜子，右边是一只猫。若左上角先生成，模型把镜中倒影画定以后，右边的猫只能迁就它。换一种过程，让倒影和猫都从噪声中逐步成形，每一步都可以用右边修正左边。**决定哪个方向可以传信息的，是此刻要预测什么。** 把尚未生成的下一个词给模型看会泄题；给它看当前整张带噪图，却没有告诉它哪一部分是这次加入的噪声。这是帮助理解的例子，论文没有测镜面一致性。[图 1、4，pp.2、4；§3，p.5](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=4)

这篇论文最值得记住的是两条不同的结果。第一，在线性接口下，只改变图内可见性，FID 就从 61.3 降到 20.3；接口换成 U-Net，几乎相同的改动只带来 16.8 → 16.7。第二，和离散图像路线相比，同名义训练预算下 FID 从 29.6 降到 16.8；常被提起的「34 倍」则来自另一种读图方式。前一组是架构消融，后一组是两套训练方案的比较，不能串成一条因果链。[表 1，p.7](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=7) · [表 3，p.8](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=8)

## 1　统一到哪一层？沿一条混合序列走一遍

给模型一段文字、紧接一张图，再接一个问题。图 1 把图像画成四块，是示意，不是实际分辨率。Transfusion 统一的是**块与块、词与块传递信息的主干**。文字仍有词嵌入与词表输出层；图像仍有预训练的变分自编码器（VAE）和专用接口。这里没有要求主干把图像画成一串词，也没有把绘画请求交给外部的成品绘图模型。[图 1，p.2](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=2) · [图 3、§3，pp.4–5](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=4)

| 在哪里 | 数据的形状或操作 | 容易误解之处 |
|---|---|---|
| VAE 编码 | 256×256 图像 → 32×32×8 连续潜表示 $x_0$ | 每个潜位置名义上对应 8×8 像素，不是把那块原像素原封不动搬进去 |
| 训练时加噪 | 在潜空间形成 $x_t$，形状不变 | 先加噪，再切块；监督目标是所加的噪声 |
| 2×2 线性接口 | 32×32 个潜位置，每 2×2 个合并，得到 16×16＝256 个位置；每块投影前有 2×2×8＝32 个数 | 每个位置是一条连续向量，不是 32 个词，也不是一个码本 ID |
| 共享主干 | 按行排入文字之间；7B 主干宽度 4096，32 层、32 个头 | 排列次序决定存放位置，不自动决定生成次序 |
| 图像输出 | 图像接口把各位置的输出映回噪声预测；迭代后再用 VAE 解码 | 一次前向估计整图噪声，不等于一次前向生成清晰成图 |

形状按[图 3，p.4](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=4)、[表 8 与附录 B.1，pp.17–18](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=17)复算。图 3 中的 U-Net 下采样、上采样块是线性接口的替代方案，不是另一个独立的扩散主干。引言的「无信息损失」应窄读为**不再额外把连续潜向量量化成有限码字**：VAE 本来就在压缩，附录 C 还有重建、感知、对抗与正则损失，不能推出像素级可逆。[p.1](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=1) · [附录 C，p.20](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=20)

### 掩码控制的是谁能看谁，目标函数控制的是看完要答什么

下图把正文图 4 缩成两个图像块。行是发起查询的位置，列是它可读取的内容，● 表示可见，· 表示不可见。$w$ 是图前最后一个词，$q$ 是图后第一个词，$A,B$ 是同一张图在同一噪声时刻的两块。[图 4 与 §3，pp.4–5](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=4)

~~~text
             w    BOI    A     B    EOI    q
w            ●     ·     ·     ·     ·     ·
BOI          ●     ●     ·     ·     ·     ·
A            ●     ●     ●     ●     ·     ·
B            ●     ●     ●     ●     ·     ·
EOI          ●     ●     ●     ●     ●     ·
q            ●     ●     ●     ●     ●     ●
~~~

唯一越过普通下三角的格子是「A 看 B」。一般规则是：键位置不晚于查询位置，**或**两者同属一张图的内部块。图前的词不能偷看图，图不能看后面的提问，第一张图也不能看第二张图。注意 $q$ 那一行已经读到了 $q$，预测的却是下一个词；预测 $q$ 的是 EOI 所在行。图像行则在原位置估计噪声，不做文本式的错位预测。[图 1，p.2](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=2) · [图 4、§3，pp.4–5](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=4)

对 256 块的图，若只数图内允许的有向注意力位置，含对角线的因果掩码有 $256\times 257/2=32{,}896$ 个，双向有 $256^2=65{,}536$ 个，新增 32,640 条从后块到前块的可见关系。这个数说明信息通路变了，不是 GPU 运算量或整机延迟的倍率。更关键的是：若把同一掩码搬到逐码字预测上，后面的真实码字可能正是前面的标签，训练会泄题。[读者推导，依据图 4 与 §3，pp.4–5](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=4)

## 2　训练时抽一个时刻，出图时要走过许多时刻

**训练。** 文字分支根据前缀给真实下一个词分配概率，错得越自信，负对数损失越大。图像分支对每张图取噪声时刻 $t$ 和高斯噪声 $\epsilon$。记 $\bar\alpha_t$ 为截至该时刻保留信号的系数（各步 $1-\beta_s$ 的乘积），$c$ 为允许读取的上下文。按式 2 可直接采样下面的 $x_t$，无需先模拟前面所有步；模型据此估计噪声。[式 1–3，pp.2–3](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=3)

$$
x_t=\sqrt{\bar\alpha_t}\,x_0+\sqrt{1-\bar\alpha_t}\,\epsilon,\qquad
\widehat\epsilon=\epsilon_\theta(x_t,t,c)
$$

$$
\mathcal L=\mathcal L_{\mathrm{LM}}+5\,\mathbb E\!\left[\lVert\epsilon-\widehat\epsilon\rVert^2\right]
$$

文字按词元计损失，图像按整图计扩散损失，同一步共同更新主干。式 4 的权重在这里取 5；它与训练时两类数据各占约一半位置、推理时某一实验恰好也取 5 的引导系数都不是一个量。仅凭这三个数字，算不出两种任务对共享参数各贡献多少梯度。[§3 式 4，p.5](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=5) · [附录 B.1，pp.18–19](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=18)

**单坐标手算。** 设一个潜坐标 $x_0=2$，本次噪声 $\epsilon=-0.5$，$\bar\alpha_t=0.64$，则输入 $x_t=0.8\times 2+0.6\times (-0.5)=1.3$。若预测 $-0.3$，该坐标平方误差为 $0.04$；用式 2 反解的干净值估计是 $(1.3-0.6\times (-0.3))/0.8=1.85$。为什么不能照抄输入？同样的 1.3 也可以由 $x_0=1.25$、$\epsilon=0.5$ 产生。其他图块和文字改变哪种解释更可信。此为教学反演，不是论文观测值，也不是把 1.85 当作下一步 $x_{t-1}$ 的采样公式。[按式 2–3 推导，p.3](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=3)

**生成。** 主干先按词表输出，遇到 BOI（图像开始）后，解码器依目标尺寸放入整幅高斯噪声。每轮以同一前缀及当前带噪图为条件，并行预测所有块的噪声，按采样日程得到更干净的状态，**覆写原图像槽位**。它不能翻查之前的噪声版本。完成后程序追加 EOI（图像结束），再切回语言模式。因而 BOI 是模型可预测的切换信号，EOI 不必靠模型逐块猜出。[§3 Inference，p.5](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=5)

这里有两种时钟：文字模式每生成一个词向右移动；图像模式位置基本不动，噪声时刻向前推进。训练日程 1,000 个时刻，评测通常采样 250 步。以 256 个图像位置为例，一条条件分支累积处理 $250\times 256=64{,}000$ 个图像位置次，但序列里仍只需为这张图放 256 个图像位置。无分类器引导（CFG）还要比较有、无条件的预测，增加计算。这是位置计数，不是一次出图耗时，更不能据此断言比逐码生成快。[§2.2，p.4](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=4) · [附录 B.1，p.19](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=19)

## 3　最能解释机制的实验：同一个部件，为何有时关键、有时几乎无用？

先看 0.76B 主干、2×2 潜块。行间只比较同一接口下的掩码变化；本节架构消融用 5,000 个样例计算 FID、CLIP，CFG＝3。FID 越低表示生成图与参考图的特征分布越接近；CLIP 越高表示图文更匹配；CIDEr 衡量生成图注与参考图注的一致性。[表 3、§4.3，p.8](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=8) · [评测设置，pp.6–7](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=6)

| 图像接口：因果 → 图内双向 | FID ↓ | CLIP ↑ | CIDEr ↑ | 文本套件准确率 ↑ |
|---|---:|---:|---:|---:|
| 线性 | 61.3 → 20.3 | 23.0 → 24.0 | 12.7 → 16.0 | 51.4 → 51.7 |
| U-Net | 16.8 → 16.7 | 25.3 → 25.4 | 23.3 → 25.4 | 52.0 → 51.9 |

**可观察的是条件差异。** 两行 FID 分别下降 41.0 与 0.1，相差 40.9 分。作者的解释是，U-Net 块内部已能双向交换信息，即使共享主干仍用因果掩码，图像通路也未被完全截断。这个解释比「图像一定要双向 Transformer」更精确。要单独验证，还得在参数量与其他计算尽可能一致时关掉 U-Net 内部的双向通道。表 3 未给重复训练区间，0.1 的波动不宜强解；表头把准确率方向标成向下，也与表 1、表 7 及任务定义冲突，此处按准确率越高越好读。[表 3 与 §4.3.1，p.8](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=8) · [表 7，p.17](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=17)

**再看一个反向问题：图像在前时，文字究竟看见了什么？** 训练配对中约 80% 是先图注后图像，另 20% 是先图后图注。在后一种顺序里，图是文字要读的证据，却仍被扩散目标加噪。若噪声几乎淹没画面，模型只能靠常识猜图注。这项消融只对这 20% 样本限制训练噪声时刻 $t\le500$，没有把生成步数改成 500，也不是把每张图噪声幅度直接除二。[p.5 脚注 1](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=5) · [附录 B.2，p.19](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=19)

限噪后，U-Net 2×2 配置的 CIDEr 在 0.76B 上从 25.4 到 29.4（+15.75%），7B 上从 33.7 到 35.2（+4.45%）。这是「图像作为输入证据时，保留可读性有用」的直接支持，不是通用视觉推理提升的证据。另有一处原文要保留疑问：附录称其余指标变化小于 1%，但按表 11 印出的 7B FID，$(16.0-15.7)/16.0=1.875\%$。在常规四舍五入到一位小数的前提下，即取 15.95 与 15.75，差距也约 1.25%。宜写「其余变化较小」，不照搬统一的 1% 上限。[附录 B.2 与表 11，pp.19–20；百分比为复算](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=20)

## 4　Chameleon 对照：固定了什么，什么仍然纠缠在一起？

先分清两只「变色龙」。表 1 是作者按 Chameleon 路线**重新训练**的基线，图像输入为 256×256，码本有 16,384 项。[Chameleon 原论文 §2.1](https://arxiv.org/html/2405.09818v1#S2.SS1) 记录的是 512×512、每图 1,024 个离散码、8,192 项码本。表 6 则引用外部模型已有成绩。不能把原模型的每图成本、表 6 的 FID 26.74 和表 1 的训练预算拼成一个实验。[§4.1，p.6](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=6) · [表 6，p.10](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=10)

- **尽量匹配的部分。** 主干取 0.16、0.37、0.76、1.4、7B 五档。文本来自 Llama 2 语料，图文来自 3.8 亿对授权 Shutterstock 数据；两类来源以序列位置约 1∶1 混合。受控终点每批约 200 万位置，25 万步，合计约 0.5T（5,000 亿位置）。两套自编码器的训练数据、计算与编码/解码架构匹配。主比较中 Transfusion 用双向图内注意力和 2×2 **线性**接口，不带 U-Net；CFG 取 5。[pp.6–7](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=6) · [附录 B.1、C，pp.18–20](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=18)
- **一起改变的部分。** 对照在潜空间投影后做向量量化，用码本约束替换 KL 正则，图像也按离散词元逐个预测。为稳定训练，还引入 QK 归一化、后归一化和分母损失，学习率用 $10^{-4}$，而 Transfusion 是 $3\times 10^{-4}$。因此可以说一整套路线占优，不能把所有增益归因于去掉量化或换损失其中一项。[§4.1 及脚注 3，p.6](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=6) · [附录 C，p.20](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=20)
- **未被总预算保证的部分。** 同样多的序列位置，不保证同样多的完整图像、相同的有效信息量，或相同的硬件时间。附录 B.1 脚注 7 明说压缩率提高可以看到更多图。受控表没有列出双方实际读入的图文对数，不应把相同来源和相同位置预算升级成「逐图配对相同」。[p.18 脚注 7](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=18)

文本侧还有一道更窄的检查。0.76B 纯文本基准的七任务平均零样本准确率是 53.7；加扩散图像任务后为 52.7。另一条路线只作稳定化改动先到 51.9，再加离散图像任务到 48.9。前者相对纯文本也付出 1.0 个百分点，后者合计损失 4.8 个百分点。这里保持每批约 100 万文本词元，多模态行另加约 100 万图像位置，不是固定总计算。作者提到词表竞争与参数容量两种解释，表 2 并没拆开它们；表 3 线性双向行另报 51.7，也不要当成表 2 的同一观测。[表 2–3，p.8](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=8) · [p.17 脚注 4](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=17)

### 图 5 要读两遍：先竖着读，再横着读

图 5 的横轴是训练计算代理量 $C\approx6ND$，$N$ 为模型规模，$D$ 为训练词元或图像位置数；纵轴分别是六个指标，**两轴都取对数**。表 1 前两行是最大受控模型的报告结果；末行来自多个训练规模的趋势线。下面把两种读法放在同一行，以免把质量比读成计算比。[图 5、表 1，p.7](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=7) · [任务、方向及样本口径，表 7，p.17](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=17)

| 指标 | Chameleon 7B／0.5T | Transfusion 7B／0.5T | 匹配 Chameleon 的训练计算量估计（基线＝1） |
|---|---:|---:|---:|
| C4 困惑度 ↓ | 8.41 | 7.72 | 0.489 |
| Wikipedia 困惑度 ↓ | 4.69 | 4.28 | 0.526 |
| 七任务平均零样本准确率 ↑ | 59.1 | 61.5 | 0.600 |
| COCO 5k 图像转图注 CIDEr ↑ | 18.0 | 27.2 | 0.218 |
| COCO 30k 文生图 FID ↓ | 29.6 | 16.8 | 0.029 |
| COCO 30k 文生图 CLIP ↑ | 24.3 | 25.5 | 0.319 |

**竖读：同预算，差多少？** 在下排中间的 FID 图，固定 $C\approx6\times (7\times 10^9)\times (0.5\times 10^{12})=2.1\times 10^{22}$ FLOPs。取表中两个终点，差 12.8 个 FID 单位，相对下降 $12.8/29.6=43.24\%$；按比值是 $29.6/16.8\approx 1.76$。这是分布距离下降，不能说每张图片「好 43%」。计算量也只是按名义参数和位置数复算，非实测 GPU 时长。[§4.2、图 5 与表 1，p.7](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=7)

**横读：同一个 FID，计算预算差多少？** 固定基线终点的目标水平，在红色趋势线上反查预算（蓝色为 Chameleon）。若拟合式写成 $\log M=a+b\log C$，反解为 $C=\exp((\ln M-a)/b)$（取自然对数）。论文给出的相对预算是 0.029，据此折算约 $6.09\times 10^{20}$ FLOPs，相对预算的倒数约 34.48。红线交点在图中 $10^{20}$ 与 $10^{21}$ 之间，量级相符。**可从表中复算的是换算和倒数，不是重新拟合出的 0.029**：表中未列全部坐标、回归系数与置信区间，不能把这个位置写成作者专门在该预算上重训并逐点验收的结果。[图 5、表 1 末行，p.7](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=7)

为什么同样两套模型，在 FID 上约 34 倍，到 CLIP 上只剩约 $1/0.319\approx 3.13$ 倍？因为是在六张不同的曲线上分别求交点。尤其当斜率绝对值很小时，纵向差距除以小斜率后会变成很长的横向距离。这个实验没有证明用 2.9% 的预算就能同时匹配图文对齐、图注、语言能力，更没有测出推理便宜 34 倍。[基于图 5、表 1 的推论，p.7](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=7)

## 5　把一张图压到 16 个位置，省的究竟是什么？

32×32 潜网格每边按 $k$ 个潜位置成块，进入主干的位置数就是 $(32/k)^2$。下表只取 0.76B 主干的对应行，固定的是整批位置预算，非每张图的计算或训练看过的图数。[表 4，p.9](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=9) · [表 9 完整线性对照，p.19](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=19)

| 潜块边长 $k$ | 每图位置 | 线性 FID ↓ | U-Net FID ↓ | U-Net 图注 CIDEr ↑ | U-Net 文本准确率 ↑ |
|---|---:|---:|---:|---:|---:|
| 2 | 256 | 20.3 | 16.7 | 25.4 | 51.9 |
| 4 | 64 | 25.6 | 16.0 | 29.9 | 50.7 |
| 8 | 16 | 43.5 | 16.1 | 29.5 | 49.2 |

若只读摘要，会以为 16 块就是推荐答案。实际上从 64 压到 16，U-Net 的三个表列指标都略退；用线性接口，压缩代价更明显。若目标是保持这组图像指标并兼顾文本，我会先试 64 块，再单独量 16 块到底省了多少延迟。所谓 64 倍来自最细的 1,024 位置与 16 位置之比；相对受控实验的 256 位置则只有 16 倍。两者都没有计入 U-Net、VAE、前缀、采样循环与硬件利用率。[p.2](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=2) · [表 9，p.19](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=19)

U-Net 的优势是否只是模型变大？7B 时接口新增参数比例约 3.8%，同表中线性接口约 0.3%，FID 仍从 18.6 降到 16.0，CIDEr 从 27.2 升到 33.7，文本准确率却从 61.5 到 61.1。这支持局部图像处理结构有价值，但没有严格做等总参数、等图数、等实际运算量的替代对照。尤其不要拿这里的线性 18.6 与表 1 的 16.8 判断退步：前者为 5k、CFG 3，后者为 30k、CFG 5。有限样本的 FID 估计本身也有依赖模型的偏差。[表 5，p.9](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=9) · [设置，pp.6–7](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=6) · [Chong 与 Forsyth，CVPR 2020，PDF p.1](https://openaccess.thecvf.com/content_CVPR_2020/papers/Chong_Effectively_Unbiased_FID_and_Inception_Score_and_Where_to_Find_CVPR_2020_paper.pdf#page=1)

## 6　大模型展示了可行性，没替小模型消融回答因果问题

**扩展配方又换了。** 表 6 的版本是 7B 主干加约 0.27B 的 U-Net 接口，仍用 2×2 潜块，也就是每图 256 个位置，**不是 16 个**。总量约 2T，含 1T 纯文本词元与约 35 亿次图文配对。每轮混合约 6.92 亿对，含增采、重复与多来源，不能说 35 亿张独立图片。末段 1% 提高高审美样本权重，CFG 也按基准调节。复算 $3.5\times 10^9\times 256=8.96\times 10^{11}$ 是图像块总量，尚未加图注等文字，故「另约 1T」不能全算成图块。[§4.4，p.9](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=9) · [表 6，p.10](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=10) · [附录 B.1，pp.18–19](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=18)

这时 FID 为 6.78、GenEval 为 0.63、语言套件准确率为 66.1。表 6 中 DeepFloyd 的 FID 为 6.66，分布距离更小；GenEval 为 0.61，提示符合度略逊；SD 3 的 GenEval 是 0.68，还涉及合成图注。单看「生成分布像不像」和「是否按要求组合对象」已经会给出不同排序。表中外部结果的数据、冻结编码器和采样策略不同，例如 Parti 每条提示先采 16 张再重排。这里能说同一套模型兼具两类能力，不能用 16.8 → 6.78 估计把训练量扩大到四倍的净贡献。[§4.4 与表 6 脚注，pp.9–10](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=10)

**图 2、7–9 与图 6、10 也要分开看。** 前一组是文生图样例，可以检查数量、相对位置与文字拼写，但没有全部尝试的分母。后一组是另用约 8,000 条「输入图、编辑指令、输出图」样本微调后，在 EmuEdit 测试样例上的人工观察。比如「移除盘中的蛋糕」要同时检查蛋糕是否消失、盘子和无关背景是否保留。现有图例能提出这两个判据，不能给出通过率，更不是预训练即有的零样本编辑成绩。[图 2，p.3](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=3) · [§4.5 与图 6，p.10](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=10) · [图 7–10，pp.21–24](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=21)

## 带回原理地图的三个判断

1. **先找标签，再画掩码。** 如果要预测的是尚未出现的离散符号，未来真值必须遮住；如果要估计的是同一带噪场里的扰动，其他位置是证据。以此判断哪些信息可共享，比按「文字或图片」机械分配单双向注意力更可靠。[§3，p.5](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=5)
2. **再问图像是目标，还是证据。** 同一张图作为生成目标需要足够的噪声覆盖，作为图注的依据又必须能辨认。只改变图在前的样本就能改善图注，这比把更多混合训练一概称为正迁移更有解释力。[附录 B.2、表 11，pp.19–20](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=19)
3. **最后写下分母。** 评价训练方案读同预算终点，讨论到达某一质量的预算读等指标拟合，讨论产品响应速度则要另测端到端延迟。要进一步分辨优势从何而来，我会优先要求一张补表：在相同图文对曝光次数和在相同总位置数下分别比一次，另列实际计算与出图时间。两种约束若得出不同排序，才知道压缩带来的样本数量变化有多重要。这是建议的检验，不是已发表结果。[图 5、表 1，p.7](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=7) · [p.18 脚注 7](https://proceedings.iclr.cc/paper_files/paper/2025/file/12678c3948153f4bc391f51e2082bd6e-Paper-Conference.pdf#page=18)
