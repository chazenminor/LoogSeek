# Veo 3.1 与 Flow：参考图、首尾帧和续写约束的不是同一件事

> ID: MK-20261213-LR-530

Google 2025 年 10 月发布及 2026 年 1 月更新精读。只看普通物件、构图和公开汇总评测；未生成视频、访问账号或运行模型。

## 一、先把“可控”拆成三种观众能察觉的错误

假设要拍一只带缺口的蓝色陶壶。**参考图**可以告诉模型壶身的大致形状和材质，但若镜头绕到背面，那块缺口会不会跟着跑，是另一项要求。**首尾帧**能指定镜头开始时壶在左侧、结束时在右侧，却不保证它中途一直是同一只壶。**续写**则给了已经拍出的片段，问题变成新接上的时间段是否延续了原动作，以及画面和声音都过去很久以后，那个缺口还能不能保持。用户说“这一版更可控”时，先确认希望少掉其中哪一种错误。

2025 年 10 月 15 日，[Google Flow 发布](https://blog.google/innovation-and-ai/products/veo-updates-flow/)的一个关键点是为三种**已有接口**引入音频，并增加更细的编辑入口；不是从零发明三种控制。此次复核最重要的发现是：原短文的文字说明可以回答“用户提交什么、功能打算做什么”，但**公开人评其实已有另外一套分母**。DeepMind 为参考图、首尾帧、续写分别披露 **364、106、80 个内部比较例**。三套测试的输入、画面方向、对手片段时长、是否播放声音都有差别，其中一些胜负柱还**无法按一例一票、用它所列的样本总数重建**。这比复述几段示范或说“只有宣传片”更接近证据的现状。[DeepMind 官方性能页，内测图与脚注](https://deepmind.google/models/veo/evals/)。

## 二、Flow 是创作界面，Veo 3.1 是模型名，发布日期也不是同一个开关

| 时间与来源 | 可以据此确认的事 | 不该据此推断的事 |
| --- | --- | --- |
| 2025-10-15，Google 产品博文 | Flow 为参考图、首尾帧、续写带来实验性音频；介绍 Insert，Remove 在该文中仍用将来时。 | 产品演示不证明开发接口同日、同地区、同帐户支持所有模式。 |
| 同日，Google Developers Blog 与 Gemini API 更新日志 | Veo 3.1 和 Fast 为付费／公开预览；两份开发资料均列参考图、首尾帧与续写。 | 拿这两个公告不能判定每个调用者在发布当天每小时的开放状态。 |
| Vertex AI 模型线 | 10 月 15 日预览公告列第一/最后帧和参考图；11 月 17 日模型 GA 记录仍列首尾帧；12 月 8 日才另记 Veo 3.1 续写的 Preview。 | Vertex 的 Veo 2 编辑预览不是 Veo 3.1 同日开始物件编辑，也不是当前 Flow 的开关。 |
| 2026-01-13，Ingredients 专项更新 | 把基于参考图的原生 9:16 与 1080p／4K 升频分开。 | 不能把后来的纵向界面与导出规格倒填为 10 月的参考图生成配置。 |

[2025 年 10 月产品原文及脚注 2–3](https://blog.google/innovation-and-ai/products/veo-updates-flow/)；[同期开发发布](https://developers.googleblog.com/en/introducing-veo-3-1-and-new-creative-capabilities-in-the-gemini-api/)；[Gemini API 10 月 15 日记录](https://aistudio.google.com/docs/changelog#10-15-2025)；[Vertex AI 版本日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)；[2026 年 1 月更新](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)。**同日资料确有一句话不一致。** 产品博文脚注 2 说开发者 API 的三项功能即将到来；同日期开发博文正文与后来维护的逐日记录把它们列为预览发布。更准确的记法是“开发渠道记录 10 月 15 日进入预览，产品脚注仍写即将；实际逐账号放量时间未核实”。不能随意把脚注删除，也不必因此认定开发日志错了。产品脚注 3 说 Vertex 续写随后推出，12 月预览日志为这一分渠道解释提供了后续记录。

分发边界还影响今天能不能照着旧材料找到同一入口。这里的“预览”是**历史状态**：[Gemini Developer API 退役记录](https://aistudio.google.com/docs/deprecations#veo-deprecated-models)将这批 Veo 3.1 普通和 Fast 预览模型的关闭日期列为 **2026-10-22**，不是对 Vertex GA 或当前 Flow 各项功能的同一声明。功能精读固定于上述发布日期与评测快照，不把旧示例当现行操作指南。

## 三、参考图约束“要保留的东西”，但先要说清要保留的是哪一层

10 月的开发公告说明参考图输入最多 **三张**，用于提供物件、场景或风格；这是当时开发预览的说明，不推导所有 Flow 模式的组合能力。参考图不必是最终视频里的某一帧。同一张图可以作为外观参考，也可以只借它的纸质纹理或光照。这些目标发生冲突时，单说“画面很像”无法确定模型遵守的是某一张图的身份、两张图的共同风格，还是其中更显眼的元素。[开发公告“Ingredients to video”](https://developers.googleblog.com/en/introducing-veo-3-1-and-new-creative-capabilities-in-the-gemini-api/)；[Flow 原发布](https://blog.google/innovation-and-ai/products/veo-updates-flow/)。

Google 公开陈列的一个非人物示例恰好把这个区别摆在图上。我查阅了[标为 Input image 的静态参考图](https://lh3.googleusercontent.com/Vumr_GY8EfyqAAsdoUvoigxVUL7--Em7s5KfsWF85qeCH7VoiXxhbpLAT6c5xPnsemWmsm23HI6bp-3KAj_chrlewB5ivpBprvQlbnDiU2-Jlkr1MA=w768-h432-n-nu)与[同一示例视频位置的公开预览图](https://lh3.googleusercontent.com/drrHfIaeqeQm4kXlnH7VdB-NCjnUEz5rEufAZrUZHNOGmJE1tLsfHHG2J1lEI3yhCNEJI46rF4H5uxSyV8HQx6loLUppd8sjn8ZHeLz1rpXsJoBCfQ=w768-h432-n-nu)：前者是**橙色折纸狮子**，后者是**橙色折纸猫**，背景也从纸树林转为有折纸花和栅栏的小径。网页示例文字要求表现一只折纸猫，纸的硬折线和色彩可以被保留，物种和布景则应该变。这有力地支持“同样的图可以被当成风格约束”，却不是“同一个主体已经在多镜头被追踪”的证据。两张静态预览本身还不能证明片中每帧的脚步、光照和声音；我没有观看整段、也没有把这个现时官网陈列图误当成 10 月测试集的行。[DeepMind 模型功能页，Style consistency](https://deepmind.google/models/veo/)。

真正接近总体比较的是[参考图人评原图](https://lh3.googleusercontent.com/kWuVmxwZdKnIpqSfpzGMkN5ADvWSE_AW5BnlZWZnMLvUP0xYfmaEehCZYZ-ZzlITazOwJsNZo5BxIB8GAMuUcXeD99a80r7W4sM8tEquTqaev23B52Y=w1440-h810-n-nu)及[方法脚注](https://deepmind.google/models/veo/evals/)：**364 个例**，每例文字加 **1–3 张**参考图，供比较的每例一段生成视频，**1280×720**。Veo 的片段 **8 秒**，其他参评片段 **10 秒**且整段展示。图中总体偏好胜出比例对 **Kling 1.6（有声）为 92.4%**，对 **Runway Gen4 Aleph（无声）为 75.0%**；静音视觉质量对应 **84.2% / 78.0%**。这是**不同对手、不同播放条件的两次相对比较**，不是给定一个产品参考，生成首条即可交付的概率。评审允许平局，图里没单列“锁住同一物件的形状/颜色”分，更没有逐镜头的再识别或长时遮挡复核。能支持的表述是本协议下人评更常偏好 Veo 输出，不是供应商每次能保持物件分毫不变。

## 四、首尾帧把初末画面的位置写死了吗？指定两端，也只指定了两端

[Flow 原文“Frames to Video”](https://blog.google/innovation-and-ai/products/veo-updates-flow/)与[开发稿“First and last frame”](https://developers.googleblog.com/en/introducing-veo-3-1-and-new-creative-capabilities-in-the-gemini-api/)都写清输入的一张图是开始，另一张是结束，中间由模型补。这个接口比“参考图”多给出一个时间含义：同样是两张图片，第一张和第二张作为**有顺序的两个端点**使用，而不是两份可自由取舍的外观线索。发布说明也没有对编码前后做逐像素一致保证；更不用说中段的空间轨迹、物体拓扑、材质、光照和遮挡关系。若两端是一只壶在左右两处，补出“壶平移”“镜头平移”“壶经过遮挡再出现”都可能到达所给的两端。最难的中间如何连续，需要中间自己的证据。

[首尾帧人评图](https://lh3.googleusercontent.com/jgEJx1oPlKjxKToLAzHjAsZt4KhHFt4iJmXMq2QVPURZTGIGQbzPp9vp8j5qEusqngt_64DBwZJSlP-E9AIRL4brZAxWU1lOhdKtXAbEPvQZqJ3H=w1440-h810-n-nu)的分母为 **106 个内部例**；每例一条提示、两张端点图、一个用于评比较的输出，方向为 **720×1280**。Veo **8 秒**对其他 **10 秒**，后者完整展示。对 **Kling 2.1（有声）**总体偏好 **63.2%**；对 **Runway Gen3 Alpha Turbo（无声）**为 **93.5%**。图里还分别有从文本看是否贴合（图题 T2V Alignment）以及视觉质量；两对手下 Veo 的对齐胜出比例是 **64.2%、94.4%**，视觉质量是 **79.3%、94.4%**，均按其各自图例读。注意没在这些列里看到**首、尾帧各自命中率**或**中间无异常的帧占比**。读者可以认可作者报告的相对偏好，同时不声称此接口在 106 个例里有 106 个严格符合端点且中段连贯。[DeepMind 评测脚注](https://deepmind.google/models/veo/evals/)。

这个区别同样适用于示范：两张输入静帧可以确认作者指定了两个边界，选出来的一段衔接可以说明**至少能得到这样的作品**；没有每回合的参照帧、未选结果或中段逐段验收，不能从示范推出端点约束或时间一致性一定成立。

## 五、续写把上一段的末尾当条件：长成片和长历史是两项能力

[10 月 Flow 原文](https://blog.google/innovation-and-ai/products/veo-updates-flow/)和[开发公告](https://developers.googleblog.com/en/introducing-veo-3-1-and-new-creative-capabilities-in-the-gemini-api/)都说续写根据**上一段的最后一秒**衔接，并将“一分钟或更长”用于描述可以继续接长的作品。读者有必要把三件事分开：交给界面的源片段总长，当次可以用到多少时序信息，以及多次续写并排后成片有多长。发布的文字支持“末端信息参与本次衔接”，并没有公开架构和内部缓存，不支持“模型一定只看这一秒、没有别的条件”；同样也不支持“整段一分钟历史每一轮都在上下文里”。作为版本对照，后来 [Google Cloud 的 Veo 续写文档](https://docs.cloud.google.com/gemini/platform/models/video/extend-videos)对该 API 单次输入写 **1–30 秒**、新增 **7 秒**，总长最多 **37 秒**。这是产品接口的一次产出规格，不能倒推 10 月 Flow 一分钟说法为单次生成或不可能；也不能把它与下面用 8 秒片段进行对比的**评审展示口径**混为一条时长限制。

看一个信息不足的反例。取两段普通陶瓷工作台影片：前半段各把不同颜色的物件收进柜子，最后一秒都只留下同一格关闭的柜门。如果后续只给相同的末段和相同文字，两种真实历史在输入上是不可区分的；即使接缝很平滑，后续重新打开门时也不保证恢复正确物件。该反例不宣称 Google 的完整输入仅包含末段，而是说明**局部不跳变与全局状态记忆需要不同的验证**。同理，背景声能接上、落地声与动作同时、整分钟里音色不慢慢漂移，也不是一个指标。

[续写原图](https://lh3.googleusercontent.com/5ublDk1CWMn1ku6tF3_tmSvXPZ8YgnIX7FiOQ3gHzwXSairUzZxym3iKDOQxupnFM0SZ_LS2zmEXoVkKUTJzuBOmCiRjVhkOR8P-men-2tCFiXct=w1440-h810-n-nu)给的是 **80 个例**，输入信息据脚注含初始文本与续写文本，**720×1280**，Veo 展示 **8 秒**、对手 **6 秒**且完整展示。图中面向 **Kling 1.6** 与 **Runway Gen3 Alpha Turbo** 的总体偏好各为 **96.3%、95.9%**，两列均标“无声”；提示对齐各 **91.3%、89.8%**；视觉质量 **77.5%、91.8%**。特别是对 Kling，视觉质量柱有 **20.0%**为负向，不应被总体偏好柱遮掉。公开证据是这组短对比的综合偏好，图中没报**接缝逐帧偏移**、**第几次续写开始积累失真**或**长历史的状态保留**。用此图称“续写在这套对比常受青睐”可以，称“96% 的一分钟长镜头音画无缝”不可以。[DeepMind 评测脚注](https://deepmind.google/models/veo/evals/)。

## 六、图中的分母为什么重建不出来？三次一位小数核算

三个内测说明都写每例评一段生成视频；图上的百分数则是胜／平／负。一个常见读法是“每个模型配对都用该组的全部例，每例正好一个等权胜平负”，可直接检验：若总例数 N 同时也是票数，整数胜票 k 的比例只能取 100k/N，经常规四舍五入到一位小数。按[三张原百分比图](https://deepmind.google/models/veo/evals/)实算：

| 图中的一列 | 用公布例数直接试算 | 限定后的判断 |
| --- | --- | --- |
| 参考图对 Kling，总体偏好 92.4%，N=364 | 336/364≈92.31%，337/364≈92.58%，相邻值显示为 92.3% 和 92.6% | 在该假设下没有相应整数；不可声称“一共有 336 个图一致”。 |
| 首尾帧对 Kling，总体偏好 63.2%／4.7%／32.1%，N=106 | 67/106≈63.21%，5/106≈4.72%，34/106≈32.08% | **兼容** 67／5／34；这不是拿到原票数。 |
| 首尾帧对 Runway，总体偏好 93.5%，N=106 | 99/106≈93.40%，100/106≈94.34%，显示为 93.4% 和 94.3% | 同样的“全组一例一票”不解释这列。 |
| 续写对 Runway，总体偏好 95.9%，N=80 | 76/80=95.0%，77/80=96.25%，正常取整均不为 95.9% | 80 是案例描述，不能直接拿它复算赢了多少次。 |

入口：[参考图柱](https://lh3.googleusercontent.com/kWuVmxwZdKnIpqSfpzGMkN5ADvWSE_AW5BnlZWZnMLvUP0xYfmaEehCZYZ-ZzlITazOwJsNZo5BxIB8GAMuUcXeD99a80r7W4sM8tEquTqaev23B52Y=w1440-h810-n-nu)；[首尾帧柱](https://lh3.googleusercontent.com/jgEJx1oPlKjxKToLAzHjAsZt4KhHFt4iJmXMq2QVPURZTGIGQbzPp9vp8j5qEusqngt_64DBwZJSlP-E9AIRL4brZAxWU1lOhdKtXAbEPvQZqJ3H=w1440-h810-n-nu)；[续写柱](https://lh3.googleusercontent.com/5ublDk1CWMn1ku6tF3_tmSvXPZ8YgnIX7FiOQ3gHzwXSairUzZxym3iKDOQxupnFM0SZ_LS2zmEXoVkKUTJzuBOmCiRjVhkOR8P-men-2tCFiXct=w1440-h810-n-nu)。再交叉核一下，若假定续写 Runway 的三类图都来自一批等权结果，**49** 是一个相容的分母：总体偏好 47 胜、0 平、2 负；提示对齐 44、1、4；视觉质量 45、1、3。这里不是说公开资料真的只跑了 49 次，也不能据此断言弃掉 31 例。有可能各对手筛选不同、评审票数有权重、各指标有效数不同，或者只是发布数据的加工/舍入定义不同；没有逐例配对表与聚合脚本就无法区分。**能撤回的是“364／106／80 就是每根柱的票数”这一推断，不能撤回所有公开样本说明。** 也不要拿这些假定票数当实际观察，拟造置信区间。

## 七、另外三个公开分母，不是 364／106／80 的扩大版

[DeepMind 的 10 月评测快照](https://deepmind.google/models/veo/evals/)还有另一套公开基准：**1,003 条** Movie Gen 文本测试用在 T2V，**527 条**用于文本转音画的偏好和同步，**355 组** VBench I2V 图像–文字用于一般图生视频。它们不是“有 355 人对 364 个三参考图样本评分”，也不是把首尾帧对照扩大到 1,003 条。VBench++ 原论文把一般 I2V 纳入生成质量的细维度套件；Google 在这页呈现的是基于相关输入做人类比较。给一个起始图做镜头和给多张图指定跨镜头的外观，不是同一监督目标。[VBench++ 原作者论文](https://arxiv.org/abs/2411.13503)；[Veo 3 系列模型卡，评测页](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-Model-Card.pdf#page=3)。

**从发布者的原始数据做了一个静态交叉核对。** Meta 公开的[视觉文本清单](https://raw.githubusercontent.com/facebookresearch/MovieGenBench/main/benchmark/MovieGenVideoBench.txt)有 **1,003 个非空行**；用 Unicode NFKC、空白归一和大小写折叠后得到 **998 条不同字符串**，不能把总行数机械写成 1,003 个互不重复的语义事件。[音画 SFX+Music 文件](https://raw.githubusercontent.com/facebookresearch/MovieGenBench/main/benchmark/MovieGenAudioBenchSfxMusic.jsonl)有 **527 个 JSONL 记录、527 个不同 ID**；取其视频提示并用同法归一，与前一个清单的字符串**精确交集为 0**。这符合 [Meta 原论文 §3.5.2、§6.3.2](https://arxiv.org/html/2410.13720)的区分：视频清单从生成视觉工作要求出发，音频集则是另建的 527 个合成视频及相配的声音/音乐提示，主要检验能不能配合所给画面。它们不是因同属 Movie Gen 就任意可互换。这里的 0 只检查**静态文本完全一致**，不意味着题意没有交集；也没有拿到 Google 实际抽取的全部逐题清单，不能证明其改写、选择或呈现方式逐行等同于 Meta。此处只输出聚合计数，未下载对应影片或公布行内容。[Meta 公共基准仓库说明](https://github.com/facebookresearch/MovieGenBench)。

还有一处公开资料不能静默合并。[DeepMind I2V “总体偏好”图](https://lh3.googleusercontent.com/UWOMuD1iZyPbeEK_A0QsWOQts_xVsCt8LDnzeTGeCV0NdeG0OT-Yi73adsy_uwIKT7lLkRt9Px0VGuLsc2tRKz_7Fuqx30a8JFBXGiuJHoeF3ZR_5A=w1440-h810-n-nu)里明确把 **Veo 3** 列为一根对照柱，图上胜／平／负为 **68.2%、8.2%、23.7%**，同一页面总节标题及后面的 I2V 跟随提示、视觉质量文字才明确谈 **Veo 3.1**。然而这张总体偏好图旁的英文图注把被偏好输出写成 **Veo 3**。我倾向于按主节身份与该图的对照名把“对 Veo 3 的 68.2% 胜出”读成 3.1 相对旧版的结果，但这是**消歧推断**；没有逐对说明就不把这个图注当作确定的版本证据，也不把它用来支撑 364 例参考图以外的新结论。对照范围也随任务变，不能声称公开测试覆盖所有模型的所有接口。[Google 官方性能页 I2V 区](https://deepmind.google/models/veo/evals/)。

## 八、音频是新适配的条件，不是三套画面评测都在验声

10 月产品公告的准确表述是三种已有玩法开始有生成音频，并称当时是实验性、持续改善。“能输出一条音轨”只是接口门槛：例如桌上瓷盖确实能发声，是**音源相关性**；声音与落在桌面的一刻是否吻合，是**事件时序**；续写前后底噪和空间感是否连贯，是**跨边界一致性**。给声轨是否更让人喜欢，并不能替代这三种分别可验的要求。

三套内测总体偏好也不是都用了声。参考图与首尾帧图中分别标了 Kling 1.6、Kling 2.1 的有声对照，Runway 那两列标无声；视觉质量、提示对齐脚注说是**静音**，而续写图中两根总体偏好柱都标无声。这使 “96.3%” 尤其不能当成接缝声音评测。对声音更直接的图应找 [527 条的 Audio-video alignment](https://lh3.googleusercontent.com/iDPWEeZOMUVVmYvd3hOpjeLYA8xDObIdXmYp3que5hM8hJjm9KBnMGFmVpQY2o_9_xQCddymId1G_2oFHsEe01jpQchP3Voyq4Y_yqbmYzz8v4ZH8b8=w1440-h810-n-nu)：**Veo 3** 这根对照列标 46.9% 胜、15.0% 平、38.1% 负。胜的比例不到 50%，但已高于负；若读者只在非平局中取比例则约 **46.9÷85.0=55.18%**，若给平局半权则 **46.9+7.5=54.4%**。两种是我重算的不同口径，不是作者另报的成功率，也不是参考图／续写里的音画同步概率。[DeepMind 音画评测及播放条件](https://deepmind.google/models/veo/evals/)。

能安全引用的最底层模型说明来自[Veo 3 技术报告第一页](https://storage.googleapis.com/deepmind-media/veo/Veo-3-Tech-Report.pdf#page=1)：该代是对时间音频潜变量与时空视频潜变量做联合扩散。更新到 2026 年 1 月 13 日的[系列模型卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-Model-Card.pdf#page=2)说覆盖 Veo 3 和后续版；而技术报告自己明确介绍的是 Veo 3，其架构概述不能告诉我们 3.1 的参考条件注入位置、端点误差控制或续写状态保存实现。官方也称自然且一致的短语音与同步仍有改进空间。本文只读了这些非个人化的技术和汇总证据，未收听发布样片或以任何声音做试验。

## 九、已有片段上的物件编辑，不能给三种生成接口背书

10 月的 Flow 文宣分开说：**Insert** 要在原片段里加入新元素，并声称能处理随之而来的照明和阴影；**Remove** 在该日期仍说随后推出。开发接口的脚注明确说两者当时不在 Gemini API 可用范围；同一天的 Vertex 日志记的是 **Veo 2** 的添加／移除预览，而不是所有 Veo 3.1 通道已支持。纵深精读不应把“支持对片段编辑”泛化成“任何版本都能按指令改变任意对象”。[产品正文和脚注](https://blog.google/innovation-and-ai/products/veo-updates-flow/)；[Vertex AI 10 月 15 日日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。

有一份独立于前三项的编辑证据：[DeepMind Object Insertion 原图](https://lh3.googleusercontent.com/n456sgpF7fFSQBWti9QsvOHK-5HtsHhpwMeBx9PFzFxo1ahlz9mBzKl_-2bGhA2p5vgoZGJWXPmmny2TYYFOqusk_o7P9IRLdc8Mb2bK6H2h6imP=w1440-h810-n-nu)和[脚注](https://deepmind.google/models/veo/evals/)是 **124 个**输入视频加添加要求的例子，**1280×720 或 720×1280**，Veo 片长 6 秒、对手 5 秒，**无声**；对 Kling 1.6 和 Runway Gen4 总体偏好胜出各 **80.7%、70.2%**，视觉质量胜出各 **86.3%、82.3%**。这是插入后相对偏好，不是移除测试，更不验证未编辑区域逐帧完全保持，或对象后续一直正确遮挡与照亮。拿物件台面的例子说，评审更喜欢加了纸夹后的画面，不说明原有纸张布局的每个角落全被保住，除非明确比较原片与编辑版不属于新增物件的区域。

另一项常被借来暗示“效率”的 **2.75 亿**是 Flow 自推出数月的生成量；脚注指出混有 **Veo 2 与 Veo 3**，并未列有多少条被选用或节省了多少人时。开发博客列影视预演与互动故事客户的署名叙述，能说明用例，不能提供这些用例下的首轮交付概率、返工次数或花费。采用量、作品样例与对照试验是三种不同证据。[产品博文脚注 1](https://blog.google/innovation-and-ai/products/veo-updates-flow/)；[开发博客案例](https://developers.googleblog.com/en/introducing-veo-3-1-and-new-creative-capabilities-in-the-gemini-api/)。

## 十、一月的原生纵向与升频：一个决定图里放什么，一个决定交付像素

2026-01-13 的[更新](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)说的是**参考图模式**第一次给出原生 9:16 输出，另有改进过的参考图表现与 1080p／4K 升频；[Vertex 档案](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)同日也分两行记录参考视频的 9:16 与生成输出的升采样。这不是所有 Veo 功能当时才有竖屏：10 月的首尾帧和续写内测本身已在 **720×1280** 下比较，只是参考图内测使用 **1280×720**。两组宽高的像素数都为 **921,600**，取景方向却相反。原生纵向涉及在生成时如何把主体和空间安排到竖幅；从横幅裁切，即使能交付一个外形也是 9:16 的文件，也没有保留同样的内容。是否原生不能只看最终文件的宽高。[10 月内测说明](https://deepmind.google/models/veo/evals/)；[一月发布“Native vertical outputs”](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)。

升频的证据边界还要再窄一点。举惯用横版尺寸为例，1920×1080 有 2,073,600 个像素位置，3840×2160 有 8,294,400，是前者的 **4 倍**；这只是网格大小，无法证明模型在更高网格中原生进行了同样的生成，也无法验证新出现的纹理在相邻帧之间真实稳定。1 月文章主动使用“upscaling”一词，稿件应该保留它。脚注还只把 1080p／4K 升频列给 **Flow、Gemini API、Vertex AI**，不要把端上所有预览都说成可出 4K。[一月更新及脚注 1](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)。

一月稿所说主体、物件和背景更一致，合适的读法是**作者对该次更新的陈述和示例**。我查到的 364／106／80 三个对照图都标着 2025 年 10 月；在已核对的一手来源中没有找到按一月更新前后、同一参考物件、同一生成条件给出配对统计的资料。因此既不能拿 92.4% 作为一月提升幅度，也不能从 9:16 的存在推断竖幅的失败率已经等于横幅。画幅、交付分辨率与跨镜头一致性，应该在报告里有各自的一列。

## 十一、要让三种控制入口可比较，别把失败留在画外

如果要从这篇发布提炼一套可复用的评测思路，我会要求公开方保留**同一条任务的输入、所有计入尝试的片段、合格条件和最终选择**。只比较各功能被选来演示的那一个结果，会把“生成可行”“选得好”“改了很多次”三个原因混在一起。最低限度的证据可以很朴素：

| 研究问题 | 优先对照 | 要记录的未达标结果 |
| --- | --- | --- |
| 参考条件能保留何种属性？ | 把一个非人物物件的形状、表面标记与背景风格分别当条件，看不同条件参与时哪些保留、哪些有意改变。 | 边角或图案漂移、样式覆盖形状、遮挡后改样；区分“换的是主体”与“只换了背景”。 |
| 端点匹配是否和中段连贯同时成立？ | 在相同端点上按同一版本和画幅给评委看完整片段，同时单列首尾与中段。 | 两端不像输入，或两端通过但中途主体跳变；把音频指标与静音的时间连贯性分开。 |
| 续写只接得平还是保得久？ | 分开报告每个接缝的局部连贯、整段的跨接缝状态、改提示后该有的变化。 | 邻接帧匹配却把前段物件换了、事件在后段重复或消失、动作与环境声错开。 |

这些是读者希望获得的评测记录，不是本文已经做过的测试。还应报告模型版本、对手的时长与分辨率调整、首样是否固定、每个提示的生成预算、可接受门槛、每轮评了多少有效对、平局规则和评委意见如何合并。如果一套系统每个提示交一个首样，另一套在多次尝试后只交最好的，编辑人员看到的最终效果可以很好，但不能据此比较一次成功的概率。同一功能，也应区分“入选片段中一次都没露馅”和“所有提交回合中错误的频率”。[三类内部对照脚注](https://deepmind.google/models/veo/evals/)；[公开原始输入基准](https://github.com/facebookresearch/MovieGenBench)。

## 十二、回到原稿：这个发布最值得保留的判断

**已经支撑的事实**是，Flow 为已有三类时间/内容条件带来了音频支持，开发者记录提供了同批接口进入预览的证据；DeepMind 在明确条数、时长、方向的成对比较中给出了相对偏好。用户确实得到不必用同一个文本命令描述所有要求的三种输入方式；至少在一些能公开展示的示例里，这种区分也确实可见。1 月对参考图原生纵向的新增与升频的高分辨率交付，是各自具体的产品动作。[10 月发布](https://blog.google/innovation-and-ai/products/veo-updates-flow/)；[评测页](https://deepmind.google/models/veo/evals/)；[一月发布](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)。

**没有被这份资料直接建立的结论**是某个指定物件的一次重现概率、逐帧或逐接缝错误率、整部长片的持续记忆、采用之后的工时成本，或者在 4K 成片里每个纹理都来自等规模原生生成。这些都需要自己的分母与验收。我的取向是先用一句话给每种控制标记它负责的“在何处出错”：参考图看**跨镜头属性**，首尾帧看**边界和中段分别是否成立**，续写看**接缝到长段的状态**。这样读，比追问一个没有公共分母的“综合可控性第一”更容易判断哪些成果已经可引用。

内容来源的披露也应与画面做得像分开。一月原文把 SynthID 说明为 Google 工具对生成视频所用的标记，并另描述可作核验的产品入口；本文没有检测任何实际影片的标记，不据此判断素材来源，也不把视觉逼真当验证通过。[一月原文“Verify videos”](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)。

## 十三、证据卡：每个承重数字对应哪种读法

| 卡片 | 证据支持的说法 | 入口与边界 |
| --- | --- | --- |
| U1 参考图保留哪一层 | 折纸示例把狮子的纸材风格借给猫，不是在维持狮子身份；人评 364 例有总体偏好和视觉质量。 | [输入静态图](https://lh3.googleusercontent.com/Vumr_GY8EfyqAAsdoUvoigxVUL7--Em7s5KfsWF85qeCH7VoiXxhbpLAT6c5xPnsemWmsm23HI6bp-3KAj_chrlewB5ivpBprvQlbnDiU2-Jlkr1MA=w768-h432-n-nu)、[公开预览静态图](https://lh3.googleusercontent.com/drrHfIaeqeQm4kXlnH7VdB-NCjnUEz5rEufAZrUZHNOGmJE1tLsfHHG2J1lEI3yhCNEJI46rF4H5uxSyV8HQx6loLUppd8sjn8ZHeLz1rpXsJoBCfQ=w768-h432-n-nu)、[参考图人评](https://lh3.googleusercontent.com/kWuVmxwZdKnIpqSfpzGMkN5ADvWSE_AW5BnlZWZnMLvUP0xYfmaEehCZYZ-ZzlITazOwJsNZo5BxIB8GAMuUcXeD99a80r7W4sM8tEquTqaev23B52Y=w1440-h810-n-nu)。没有跨镜头逐物件追踪。 |
| A1 首尾帧与续写 | 106 例与 80 例分别是双端点和已有片段继续条件；特定对手的比较支持偏好，不是全片合格率。 | [首尾帧柱](https://lh3.googleusercontent.com/jgEJx1oPlKjxKToLAzHjAsZt4KhHFt4iJmXMq2QVPURZTGIGQbzPp9vp8j5qEusqngt_64DBwZJSlP-E9AIRL4brZAxWU1lOhdKtXAbEPvQZqJ3H=w1440-h810-n-nu)、[续写柱](https://lh3.googleusercontent.com/5ublDk1CWMn1ku6tF3_tmSvXPZ8YgnIX7FiOQ3gHzwXSairUzZxym3iKDOQxupnFM0SZ_LS2zmEXoVkKUTJzuBOmCiRjVhkOR8P-men-2tCFiXct=w1440-h810-n-nu)、[官网脚注](https://deepmind.google/models/veo/evals/)。无中段状态和反复续写的实测表。 |
| A2 样本与票数 | 364 例不可能一例一票直接造出 92.4%，80 例也不能造出对 Runway 的 95.9%。这是读者排除过窄解释，不是补出真实计数。 | [参考图人评](https://lh3.googleusercontent.com/kWuVmxwZdKnIpqSfpzGMkN5ADvWSE_AW5BnlZWZnMLvUP0xYfmaEehCZYZ-ZzlITazOwJsNZo5BxIB8GAMuUcXeD99a80r7W4sM8tEquTqaev23B52Y=w1440-h810-n-nu)、[续写人评](https://lh3.googleusercontent.com/5ublDk1CWMn1ku6tF3_tmSvXPZ8YgnIX7FiOQ3gHzwXSairUzZxym3iKDOQxupnFM0SZ_LS2zmEXoVkKUTJzuBOmCiRjVhkOR8P-men-2tCFiXct=w1440-h810-n-nu)。缺逐例、逐评委聚合。 |
| A3 两种声音结论 | 527 条是另一个音画基准。续写两组总体偏好均无声；同步图对 Veo 3 46.9% 胜、15.0% 平，平局处理改变口径。 | [声音对齐图](https://lh3.googleusercontent.com/iDPWEeZOMUVVmYvd3hOpjeLYA8xDObIdXmYp3que5hM8hJjm9KBnMGFmVpQY2o_9_xQCddymId1G_2oFHsEe01jpQchP3Voyq4Y_yqbmYzz8v4ZH8b8=w1440-h810-n-nu)、[内测说明](https://deepmind.google/models/veo/evals/)。未独立听声或检验接缝时序。 |
| C1 发布与规格 | 10 月产品脚注与开发预览说法并存；Vertex 续写后记 Preview。1 月原生 9:16 针对参考图，1080p／4K 说的是升频。 | [产品原文](https://blog.google/innovation-and-ai/products/veo-updates-flow/)、[开发预览记录](https://aistudio.google.com/docs/changelog#10-15-2025)、[Vertex 日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)、[一月更新](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)。不代表现在每个入口状态。 |

## 十四、阅读覆盖、复核方式与可追溯材料

- **已读。** [2025-10-15 Flow 发布及脚注](https://blog.google/innovation-and-ai/products/veo-updates-flow/)、[同期开发公告](https://developers.googleblog.com/en/introducing-veo-3-1-and-new-creative-capabilities-in-the-gemini-api/)、[Gemini API 日志](https://aistudio.google.com/docs/changelog#10-15-2025)、[Vertex AI 日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)、[2026-01-13 条件与规格更新及脚注](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)，以及[官方性能页](https://deepmind.google/models/veo/evals/)中的普通生成／编辑聚合资料。实际查看参考图、首尾帧、续写、插入、I2V 偏好和音画对齐的六幅公开数值图，以及折纸风格示例的两张官方静态图。只用[系列模型卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-Model-Card.pdf)和[技术报告](https://storage.googleapis.com/deepmind-media/veo/Veo-3-Tech-Report.pdf)中关于输入、架构边界及公开评测的非操作性部分，不把家族文档当 3.1 的条件生成细节披露。
- **已重算。** 以公开图中的百分比核对一例一票可行性，并明确区分相容比例与真正票数；用公开[视觉列表](https://raw.githubusercontent.com/facebookresearch/MovieGenBench/main/benchmark/MovieGenVideoBench.txt)和[音画 JSONL](https://raw.githubusercontent.com/facebookresearch/MovieGenBench/main/benchmark/MovieGenAudioBenchSfxMusic.jsonl)按非空行、ID 及归一文本哈希检查不同样本口径；对声画对位的公开胜平负演示了平局权重的影响。没有下载评测影片、打开用户媒体、运行模型、试听示例或再生成任何素材。
- **未核实。** 厂商各内部集合的完整输入、各对手和各指标的有效评票分母、是否做复抽与挑选、端点及中间参考帧逐条核验、同批素材迭代的长时间连续性，以及一月增强前后同口径的配对增益。只对已见公开结果做归因，不填补这些逐项未知。
- **指纹。** 本次读取的 [Veo 系列模型卡 PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-Model-Card.pdf)为 161,385 字节，2025-05-23 初发、2026-01-13 更新，SHA-256 `805ca645079c287664890bdea737e22ebc8a66aca6e8f0a03d0ffeca86c4d17f`。Meta 公开视觉文本和 SFX+Music 文件本次读取的 SHA-256 分别为 `ae02a4bbebcb55067dbeea369e43d52a4817d57fd0ac223071b9aa236ac027c4` 与 `e560c60c07094dbff26f2448ae4aefefce8a1ef216fc88d3898a7d539faa2fed`。这些是**来源文件指纹**，不是本篇精读稿的指纹。
