# Fuel your creativity with new generative media models and tools / 声音生成、镜头控制和素材管理，谁在解决哪一层问题？

> ID: MK-20261213-LR-487

Google I/O 2025 发布精读：Veo 3、Veo 2 更新、Imagen 4、Flow、Lyria 2 和 Lyria RealTime。只核普通创作、公开评测和静态资料；未生成、收听或运行任何媒体服务。

## 一、那一场 I/O，展示的是一个模型，还是一条制作流程？

台上一段完成的短片，很容易让人把画面、声音、摄影选择和剪辑都归功给刚刚亮相的模型。但 [Google 的制作复盘](https://blog.google/innovation-and-ai/products/generative-ai-io-keynote-2025/)给出了不同的归因：开场短片先有 Imagen 4 的画面素材，又有人请 Gemini 改写提示，Veo 3 生成可供挑选和修改的镜头；同一场活动的一些讲者片头用的却是 **Veo 2** 加后期动画。制作工具可以把这些环节接在一起，并不会让所有环节归为一个生成器。反过来，一个独立模型在图像偏好评测里得分高，也不说明导出这段成片时少返工了多少。

[5 月 20 日发布](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)实际给了四种不同的观察对象：生成原声视频的**模型能力**、在选中镜头上指定参考和运镜的**条件接口**、组织素材和结果的**制作界面**、以及创作者用这些东西做出来的**示范**。最可核的模型证据和制作证据也恰好分居两处：[Imagen 4 卡片](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf)给了整体偏好 Elo 和部分成对比较，[I/O 复盘](https://blog.google/innovation-and-ai/products/generative-ai-io-keynote-2025/)则给了舞台作品从素材、提示到人工修改的来路。把它们混成一个“创作效率总分”，反而看不出哪些能力真正新增了、哪些已经在旧模型上使用。

## 二、首发口径表：当天能看到它，不等于所有版本、所有入口都开放了同一件事

| 主体 | 5 月 20 日宣布解决的事 | 当日开放的证据与限定 |
| --- | --- | --- |
| Veo 3 | 生成画面的同时生成对白、声音事件、环境声等 | 发布指美国 Gemini 与 Flow 的 Ultra 用户；Vertex 日志另列为指定账号预览，Cloud 同日稿明确称 private preview。 |
| Veo 2 更新 | 图片参考、镜头控制、画面外扩、物件增删等编辑与生成条件 | 正文明说图片参考和镜头控制已在 Flow；其余在该段介绍，不代表同日都已在同一入口开放。Vertex API 在原文是之后要推出。 |
| Imagen 4 | 生成静图，在纹理、文字与多画幅上主张改进 | 发布列 Gemini、Whisk、Vertex、Workspace 等；当日 Vertex 日志实际列标准预览和 Ultra 实验型两项，不是所有版本 GA。 |
| Flow | 素材、镜头与场景的创作界面；组合 Veo、Imagen、Gemini | 美国 Pro 和 Ultra 可开始用 Flow；同日专文把 Veo 3 原生音频的早期入口单列给 Ultra。 |
| Lyria 2 / Lyria RealTime | 文字生音乐的交付与连续流式音乐的交互各有入口 | Lyria 2 扩展到 Shorts，Vertex 同日记 GA；RealTime 面向 Gemini API 与 AI Studio，和前者不是同一个交付方式。 |

[发布原文各节](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)；[Flow 专文](https://blog.google/innovation-and-ai/products/google-flow-veo-ai-filmmaking-tool/)；[Vertex 同日说明](https://cloud.google.com/blog/products/ai-machine-learning/announcing-veo-3-imagen-4-and-lyria-2-on-vertex-ai)及[逐日发布日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。这里的日期口径是历史信息，不是当前账户、套餐、地区或模型行为的承诺。尤其不能把“Flow 可开”简化为“所有 Pro 用户能生成 Veo 3 原声片段”，或把发布所写的 Vertex “可用”读成所有企业租户都已获得访问。两份官方资料合起来，能说明的是发布渠道及当时的分层状态。

## 三、Veo 3：画面和声音一起生成，不表示每个声音都对准了事件

如果一只木球滚过斜坡，普通无声视频只需看运动是否合理；带声音的版本还要检查滚动的声纹是否有相应动作、碰到纸盒时声响有没有早到、整段环境声有无突然断开。先有声音、声音好听、声画对得上是三种可以分别失误的事情。发布说 Veo 3 首次为这一模型系列提供原生音画，并举了环境声和对白等可能的输出；[Veo 3 技术报告第一页](https://storage.googleapis.com/deepmind-media/veo/Veo-3-Tech-Report.pdf#page=1)给出的高层解释是对时间音频潜变量与时空视频潜变量一起做扩散。这是对联合生成的机制说明，不是一条“任何声音事件自动贴准画面”的结论。[I/O Veo 3 段](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)。

[Veo 3 系列模型卡第 3 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-Model-Card.pdf#page=3)记的公开基准有三组。文本生视频是 Meta 的 **1,003 个**视频基准提示，文本到音画部分是 **527 个**提示；一般图生视频另用 **355 个图像–文字对**。作者做了片段并排的主观比较，报告总体偏好与提示遵循等结果，但原发布没有交代逐帧声画误差、观测事件统计与失败率，也没把模型卡逐表结果写入新闻稿。音画的对照还包括借助附加音频生成的方法，与直接比较无声画面时的模型组合不是一套。1,003、527、355 是输入规模，不是评审人数、视频入选率或对齐事件数。原始 [Movie Gen 论文](https://arxiv.org/html/2410.13720)也明写，两套公开基准的材料不同：视频由 1,003 条文本提示组成，音频基准以 527 条生成视频及其描述为主。Google 的引用不能代替它自己如何取样、如何配对的实验记录。

另一个容易错接的版本是：Veo 3 模型卡首发 **2025-05-23**，目前公开 PDF 标为 **2026-01-13 更新**，覆盖 Veo 3 家族；今天原发布所通往的 Veo 性能页已包含后来的 **Veo 3.1** 数据。即使看到 1,003／527／355 复用，也不能把后来的 3.1 曲线抄回 I/O 台上来证明 3.0 当日的具体胜率。可以引用有指向的比较口径与作者结论；在手头原始发布找不到逐题数据，特别是对短语音、多个事件或片段接缝，没有独立误差率来把“准确口型”改写成可靠的常规表现。[模型卡版本页](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-Model-Card.pdf)；[现版 Veo 页面](https://deepmind.google/models/veo/)。

## 四、Veo 2 的更新解决的是“怎么改这个镜头”，与 Veo 3 的音频不同轴

在 [I/O 原文 Veo 2 段](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)，参考图规定外观要素，镜头控制规定大方向的视点变化，外扩要补原画面边缘没有拍到的内容，而加减物件是在已有图像时间序列中改变局部。原文确实用“精确”描述转动、移动和变焦，披露的是工具意图；没有公开轨迹与目标轨迹逐帧误差，无法估计机械般的精确程度。镜头横向变宽也不同于把同一画面变清晰：需要补出来的新边缘，必须看材质、远景和运动是否随帧一致。

原图文给了“外扩并加一个城堡”与“移除一艘飞船”的展示标签，我只按作者标注记录为两种编排示例，未把展示片段当随机采样的结果。前一项甚至把外扩与添加同时放进同一个产物，一个好看的成品无法告诉我们只外扩时保真度如何。移除道具的工作还要分别确认“道具没有了”和“其余内容没有被误改”；两者有不同的判分。关键的时间点也在同段末尾：参考图和摄像机控制当时已在 Flow，更多功能进入 Vertex API 用的是将来时。专栏标题明写 **Veo 2**，不应拿它来当 Veo 3 的首发兼容性列表。[原文与同日 Vertex 发布日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)。

## 五、Imagen 4：模型卡确实有可量化的偏好证据，但 Elo 不是排版正确率

[Imagen 4 模型卡的评测页](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf#page=4)将总体偏好、提示–图像贴合以及视觉吸引力分列为人评维度，还提到自动度量。公开主柱图展示的是 **GenAI-Bench 的总体偏好 Elo**。原基准的 **1,600 条**组合提示覆盖对象与属性、关系、数量和比较等，并不专用于逐字排版。[基准原作者](https://arxiv.org/abs/2406.13743)说明这是综合构图集，不能把这样一套提示规模当成分配给文字笔画测试的样本数。

| 可从柱图复核的配置 | 总体偏好 Elo |
| --- | --- |
| Imagen 3-002 | 1,074 |
| Imagen 4（标准） | 1,091 |
| Imagen 4 Ultra | 1,153 |
| GPT Image 1 Medium | 1,152 |
| GPT Image 1 High | 1,173 |

[原柱图，PDF 第 4 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf#page=4)。标准 Imagen 4 比表内的 3-002 高 **17 个 Elo 点**，Ultra 比标准高 **62 点**，比 GPT Image 1 High 低 **20 点**。因此“谷歌同系列中照此指标更好”有支持，“标准 Imagen 4 就是这张表第一”不成立，“拼写准确率提高 17%”则混淆了单位。PDF 第 5 页另印成对热图：标准 4 对 3-002 的文字格是 **52.8／47.2** 两向，Ultra 和 GPT Image 1 High 是 **48.9／51.1** 两向。这里按原图方向读，**不是拿 Elo 差回推出的比例**。单从 1,153 和 1,152 也不能宣告 Ultra 稳定胜出，缺每对的票数、评分/平局处理与可验证的不确定性。图中的 Elo 区间或散点亦不是“文字拼对率”的区间。[热图与散点，PDF 第 5 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf#page=5)。

**读者复点了这张热图的覆盖。** 28 个模型配置意味着全对全有 28×27÷2=**378 对**。在公开 PDF 第 5 页，150 dpi 栅格按 28×28 格定位，取每格内侧小块判定有色与空白，改变色差门槛与中心位置后计数一致：只在离对角线 **1–6 格**的位置有成对显示，去除对称重复为 **27+26+25+24+23+22=147 对**，约是 378 对的 **38.9%**。对角线与其余格空白。结论是**这张图公开显示 147 对**，而不等于作者只评过 147 对；模型卡未交付我可以检查的全配对日志或 Elo 拟合输入，不能把空格补成零、也不能从这张图承诺所有模型两两都有公开直接证据。[热图原页](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf#page=5)。

## 六、文字、2K 与速度：同一发布里的三条不同主张

要检验文字可控性，可以先找有公开输入的例子，而不是只看精美的输出。[Vertex 同日稿](https://cloud.google.com/blog/products/ai-machine-learning/announcing-veo-3-imagen-4-and-lyria-2-on-vertex-ai)在两张静态宣传图旁保留了文字要求。我实际核看了[面粉包装样例](https://storage.googleapis.com/gweb-cloudblog-publish/images/1_FnBCxdG.max-2000x2000.png)：包装正面大字与小字的重量数字可辨，**5 磅、80 盎司、2.27 千克**都与提示的数字对应。这比只看纹理漂亮更接近“准确呈现指定多行文字”的一份实例。另一张[像素恐龙四格](https://storage.googleapis.com/gweb-cloudblog-publish/images/2_tf1CrD0.max-2000x2000.png)也能清楚读到标题与拟声字，但最后气泡原要求 **`Zzz...`**，发布图我读到 **`Zz...`**。只对这一短串做不计大小写的严格比对，少一个字母；看故事完全能懂，逐字验收却不应算满分。两张都是**公布的选例**，无法给出错误的频率，也没有同提示 Imagen 3 的选例或未选结果。I/O 原文另有[猫漫画](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/WM_1_ComicCat.width-1200.format-webp.webp)中清晰的分格标题与商品字样；没有公开目标字串时，只能判可读性，不能计字符全对。

原文的**最高 2K**是静态图的输出规格主张，不是这张在网页经过缩放的图片就能证明原尺寸、所有宽高比都出同尺寸或小字总能拼对。更关键的是“**快至 Imagen 3 的 10 倍**”写在“将发布的 Fast 变体”一句。模型卡的速度散点不能替这句话背书：作者明确将 **有 API 模型的 1,600 提示延迟中位数**、**无 API 的界面上 10 次的中位数**与**引入外部来源的延迟估计**三种方法纳入比较，且说明时间、负载、地点都会影响观测；图中没有把这次宣传的 Fast 作为清晰的一行给出可复算的十倍对照。它能帮助形成“同一时期公开偏好/耗时的大致位置”，不能换算成已发布标准版的平均加速或跨工作流成本降低。[I/O Imagen 原段](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)；[模型卡散点和延迟说明，第 5–6 页](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf#page=6)。

最后，官方卡列出准确对象计数、尺度、组合与空间推理仍难，也解释了为什么泛化偏好分高和局部文字、数目出错可以同时出现。举例说，海报既要特定短句、又要恰好三个图案，评分应单列排版可读、字串匹配和计数正确，而不是让构图好看把其他错误抵消。[模型卡限制](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf#page=6)。

## 七、Flow 解决的是如何把素材和候选镜头留在一起

[Flow 的同日专文](https://blog.google/innovation-and-ai/products/google-flow-veo-ai-filmmaking-tool/)从 VideoFX 的试验工作流出发展开：创作者可以导入已经有的素材，也可以让 Imagen 先生成静态素材；Gemini 参与自然语言表达，Veo 出视频候选；镜头控制、Scenebuilder 与素材管理帮助人把已经选择的素材、提示和片段留在同一个地方。Flow TV 又是公开展示和查看已有创作思路的入口，作品在这里被陈列，和在盲测中随机取样不是一件事。没有公开每一次界面动作的模型路由，不能从复用一张图就判定内部保留了同一场景的完整物理状态或使用了同一隐表示。

假设同一只图案明显的陶壶要出现三次。把它的参考图和说明在一个项目里重用，可能让人少找文件、少从别处复制提示、把候选对得更准；这个效率收益即使**生成器一分没涨**也可能存在。反过来，一个更会画壶的模型不保证你能迅速挑出对同一个壶的三个不同角度。若想衡量 Flow，每个项目至少应记录准备素材时间、每场生成尝试数、不合格镜头原因、人工修订和真正交付的时间。首发专文里美国 Pro 的 **100 次月度生成**是当期额度说法，不是“每月交付 100 个可用镜头”，也不能从它推估同一套剪辑下的时间。[Flow 产品说明与发布安排](https://blog.google/innovation-and-ai/products/google-flow-veo-ai-filmmaking-tool/)。

## 八、同一场大会的制作复盘，更接近工序证据，不是随机评测

Google 在 **6 月 10 日**回顾 5 月大会，给出 **219 张主主题演讲幻灯片由 AI 生成、48% 的演讲视觉素材用 Imagen 制作、80% 的演讲视频以某种方式用了 Veo 或 Imagen**。这是三种单位：张数、视觉素材份额、视频采用份额；“以某种方式用了”允许只涉及一部分制作工序。未公开每类素材完整清单与共同分母，**不能用 219 去乘 48% 或 80%**，也不能从这些比例推得每个视频都是 Veo 3 一次生成。[Google 制作复盘](https://blog.google/innovation-and-ai/products/generative-ai-io-keynote-2025/)。

1. **同场并行使用 Veo 2。** 复盘明确把讲者片头动画归于 AI Studio／Vertex AI Studio 的 Veo 2 图生视频，并说最终结合了简单的后期动画。它能纠正“同一场发布的新模型接管了所有镜头”的误读。没有读取或转述任何讲者肖像素材。
2. **开场短片确实用了 Imagen 4、Gemini 与 Veo 3。** 作者描述先生成普通场景参考图，请 Gemini 改写制作提示，再让 Veo 3 生成和改镜头；团队回看后还产生新的俯视、广角等版本。中间包含人的构思、复核和选择，文中另提有人通过代码环境操作，有人写自然语言，所以这也不是证明“成片只在 Flow 或只靠一次提示完成”的材料。
3. **周边 T 恤却使用另外两种 Gemini 型号。** 写要求时用 Gemini 2.5 Pro；再用 Gemini 2.0 Flash 图像生成出多个方案。团队尝试直接生成后主观更喜欢先改写提示的一组；复盘没给同等候选总数、盲评或对照分数。它支持“团队使用了事先描述约束、再生候选的协作方式”，不能把现场所有好看的字样再计成 Imagen 4 的成功样本。[复盘，片头、开场片与周边三节](https://blog.google/innovation-and-ai/products/generative-ai-io-keynote-2025/)。

Cloud 文章里的客户效率数字也按同样方式处理。例如其“成本、上市效率”改善来自**客户谈其试点**，而相关集成描述点的是 Veo 2；不是这篇发布给 Veo 3、Flow 或所有创意团队做的平均对照。不存在可复算的统一前后流程、人工投入和合格率分母。它可证明有团队尝试将工具嵌入制作，不能替模型或界面提供因果加速比例。[Vertex 同日发布案例](https://cloud.google.com/blog/products/ai-machine-learning/announcing-veo-3-imagen-4-and-lyria-2-on-vertex-ai)。

## 九、Lyria 2：交付一段音乐，和交付一段音画对齐的视频也不同

音乐新闻要从[4 月 24 日 Music AI Sandbox 更新](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)开始读。官方当时就称 Sandbox 由 **Lyria 2** 支持，并区分 Create、Extend、Edit 等创作功能；同篇已把 **Lyria RealTime** 描述为互动生成模型。5 月的新增新闻是 Lyria 2 的渠道扩张（Shorts 和 Vertex），以及 RealTime 通过 Gemini API / AI Studio 提供入口，并非两种模型都是 I/O 头一天才出现。[5 月产品稿](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)；[Vertex 5 月 20 日 GA 记录](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)；[Gemini API 当期日志](https://aistudio.google.com/docs/changelog#05-20-2025)。

[Vertex Lyria API 文档](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/lyria-music-generation)给了一种可落地的交付规格：文字生**器乐**，一个返回片段 **30 秒**、WAV、**48 kHz**。这描述的是该接口的音频产物，48 kHz 是每秒样本数而非响应速度，30 秒也不是说等 30 秒就能生成。更不意味着给任何一段视频，音乐都自动落在剪辑点。视频配乐项目可以用这一段当素材再由人或别的工具编排；Veo 3 的联合音画输出则是在同一生成任务上要处理画面事件与音轨之间的关系。把一个团队的最终配乐效果直接归于 Lyria 2 到视频的自动同步，遗漏了中间同样可以起作用的剪辑层。

官方音乐说明写“能表现不同风格、音色、构成与情绪”并附所选片段与客户用例；在已核实的一手发布里，没找到本次发布可重建的 Lyria 2 盲听分母、偏好评分或跨风格错误分布。不能把 WAV 的规格、客户用例或其他模型的同步结果替代这个缺口，也不应该说没公开比较就是质量差。[4 月作者说明](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)；[5 月 Vertex 产品案例](https://cloud.google.com/blog/products/ai-machine-learning/announcing-veo-3-imagen-4-and-lyria-2-on-vertex-ai)。本文没有收听任何真人或合成声，也不讨论声线复刻用途。

## 十、RealTime：现场有人调整音乐，和测得低延迟是两种证据

[Lyria RealTime 的发布与开发说明](https://aistudio.google.com/docs/changelog#05-20-2025)展示的是**不断给出新的器乐片段并接受后续控制**的工作方式，不是只在开始收到一句描述，然后等待一个固定长度 WAV。延续的声音是否能稳定随指令变化、变化从什么时候开始、音乐有没有因变化停顿，需要和音质偏好另外评估。一个单次交付的 30 秒文件，不能给连续控制提供这些时序数据。[早期功能介绍](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)；[Google I/O 制作复盘](https://blog.google/innovation-and-ai/products/generative-ai-io-keynote-2025/)。

复盘提供了一份具体而窄的现场证据：演出人员在上台前几周试用原型、准备 **16 条**音乐提示，并用物理控制器调整。我实际核看了[公开的软件静态图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/unnamed_1_1_UtjvKbs.width-1200.format-webp.webp)，数到 **4×4 个**控制位置，同一截图中有 **3 个**亮色环。这个对照足以核实“公开界面把 16 个提示放在可切换/叠加的操作空间”这样的说法，**看图无法听出哪三个元素在响，更无法从三个亮环估计它们各自的音量或模型响应时延**。作者还描述现场人员加了自己的键盘与其他演出成分，因此整段舞台听感也不是只由模型生成的独立测试。没有调整事件的时间戳、收到的新音频起点、连续性失败和网络延迟分布，暂不能判断典型端到端响应需要多久。[台前准备与演出过程](https://blog.google/innovation-and-ai/products/generative-ai-io-keynote-2025/)。

这项示例证明了有人能在现场把这个工具当作音乐交互的一环；而性能评估应给出从“准备好”到“听见对应变化”的时间及断续比例。工具是否真正为人省事，则是第三个问题：例如创作者要花多久选好控制项，哪些节奏仍需自己修整。三种问题没有一项能由“RealTime”这个产品名自行作答。

## 十一、来源标记不是生成质量，也不是这场发布给出的全面鉴定率

发布稿说 Veo 3、Imagen 4 与 Lyria 2 输出会继续有 SynthID，并给出从 2023 年以来**累计超过 100 亿件**带标记的图像、视频、音频和文本。这个数字是历史覆盖量，不是本次 I/O 三种模型分别的产量，分母也不是所有网络内容。不能由它推断检测准确率、素材权属，或一段影片是否在加工流程中被误归给某个模型。[发布末段](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)。

专门的 [SynthID Detector 同日公告](https://blog.google/innovation-and-ai/products/google-synthid-ai-content-detector/)将其描述为能扫描所提交材料是否包含 SynthID 并提示可能的片段，同时注明**当日先向早期测试者铺开**。发布一个门户与全体用户当日都已获准使用是两种状态；检出来源相关标记与证明画面事件真实发生也不是同一命题。这里只核发布口径，不测试门户、不提交媒体、不根据画面逼真与否作来源鉴定。更深入的检测专题应单独读，不能把它当音画和排版的质量指标。

## 十二、如果要证明“更快地做出同样好的作品”，还缺哪一层的对照

先将作者证据放到对应层级。**模型层**有 Imagen 4 的人评 Elo、部分可见配对与少量带条件的样例，也有 Veo 3 家族作者描述的公开视觉／音画输入基准。**接口层**有宣传稿、功能表、入口和发布日期，可查谁能从何处使用参考、运镜、生成、连续流等模式。**工作流层**有 I/O 开场制作的记录与现场演出证据，说明系统确实被人整合到工作中。它们都很具体；没有任何一层需要假装成另外一层才能有价值。

若未来拿到能复查的比较，我优先看三项：

- **只换模型的比较。** 同一个普通非人物素材、同样的提示、分辨率和候选预算，分别记录物件保持、字串误差或音画事件的绝对对齐。把一次输出和多人挑出的佳作分列；涉及声音时按是否播放声音标清可比条件。
- **只换工作流的比较。** 固定生成器版本和任务验收标准，再比较是否使用统一的素材、提示与场景管理。把排队与生成时间、人工查找与重跑、手动修订计在各自的栏里，而不是把一次响应的毫秒数当总制作时长。
- **同时留下失败。** 记录“总生成次数→进入候选→最终交付”的流转和退回原因。若用筹备好的作品，应明说何时改提示、重做镜头或加入后期。对实时音乐则记录从输入变化到听见所需变化的分布，区分模型首段返回和耳朵听到节奏已稳定。本文没有这些日志，不能据 219 张舞台幻灯片或几段选片写一个平均收益。

我的判断是：这些发布最实在的改变，**不只是加入了更多模型，而是让人可以在不同环节自由选择是提供声音、镜头条件、素材还是后期组织**。出海报看文字是否正确、做同一物件的一组镜头看跨镜头连续、把它们交付成片才看返工与制作时间。这样分开读，反而能看清 5 月实际释放了哪些可用的贡献，还不会拿一次成功表现替代尚未公布的普遍效果。[I/O 原文](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)；[模型卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf)；[实际制作复盘](https://blog.google/innovation-and-ai/products/generative-ai-io-keynote-2025/)。

## 十三、证据卡：快速回查不丢掉限定条件

| 卡片 | 可引用的事实 | 出处与限制 |
| --- | --- | --- |
| U1 音画和镜头控制 | Veo 3 的作者机制叙述是音画潜变量联合生成；五月已有的参考图与运镜写在 Veo 2 更新段。 | [Veo 报告](https://storage.googleapis.com/deepmind-media/veo/Veo-3-Tech-Report.pdf#page=1)与[五月原文](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)；不是逐帧同步证明，也不是 Veo 3 兼容表。 |
| A1 Imagen 配对与评分 | 标准 4 为 1,091 Elo，3-002 为 1,074；公开胜率图可见 147/378 种可能的配置配对，不知未画配对是否参加拟合。 | [柱图](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf#page=4)、[热图](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf#page=5)；不是文字准确率，缺逐条评审与全配对日志。 |
| A2 排版例与快版 | 面粉包装的目标重量可读；像素四格最后气泡少一个目标字母。10× 预告指另一个 Fast 变体。 | [目标与示范原文](https://cloud.google.com/blog/products/ai-machine-learning/announcing-veo-3-imagen-4-and-lyria-2-on-vertex-ai)、[静态像素图](https://storage.googleapis.com/gweb-cloudblog-publish/images/2_tf1CrD0.max-2000x2000.png)、[产品稿](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)；选例不是基准，API 中位数、UI 估计与外源估计不能混为同样的测速。 |
| U2 工作流与采用量 | Flow 负责组织候选与素材；大会复盘的 219、48%、80% 分别描述幻灯片、视觉、视频采用，且片头与开场片的模型角色不同。 | [Flow 专文](https://blog.google/innovation-and-ai/products/google-flow-veo-ai-filmmaking-tool/)、[舞台制作复盘](https://blog.google/innovation-and-ai/products/generative-ai-io-keynote-2025/)；无统一分母、生成次数或人工时间对照。 |
| A3 实时音乐的输入输出 | Lyria 2 的有限器乐片段不同于 RealTime 的连续回传；舞台软件静态图可复点 16 个控制位置。 | [Lyria 2 输出文档](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/lyria-music-generation)、[RealTime 演示静态图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/unnamed_1_1_UtjvKbs.width-1200.format-webp.webp)；控制点数不是听感、延迟或参与者数量。 |

## 十四、阅读覆盖与来源指纹

- 核读 [2025-05-20 Google 原发布](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/)、[Flow 同日专文](https://blog.google/innovation-and-ai/products/google-flow-veo-ai-filmmaking-tool/)、[Vertex 同日发布](https://cloud.google.com/blog/products/ai-machine-learning/announcing-veo-3-imagen-4-and-lyria-2-on-vertex-ai)与[版本日志](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/release-notes)、[6 月 10 日 I/O 制作复盘](https://blog.google/innovation-and-ai/products/generative-ai-io-keynote-2025/)、[4 月 Music AI Sandbox 说明](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)及公开模型卡/合规来源说明。直接查看 Imagen 4 模型卡第 4、5 页图表、公开的三张静态图样及 RealTime 静态控制界面。Veo 技术依据只用[普通音画生成的技术说明](https://storage.googleapis.com/deepmind-media/veo/Veo-3-Tech-Report.pdf#page=1)和[公开汇总评测](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-Model-Card.pdf#page=3)，无后续功能的机制外推。没有观看或收听发布样片，没有运行生成、上传或鉴定服务。
- **实际复核：** 模型卡的 Elo 差、可见胜率矩阵配对数和若干有方向的单元格；带公开目标的静态文字样例；大会分工与 219/48%/80% 对应的不同单位；Lyria RealTime 软件图的 4×4 布局。仍缺精确排版评测的输入和逐字结果、公开图未显示的对局分配、Fast 宣称的同条件测时、工作流的实际尝试与工时，以及音乐延迟与质量的统一试验。
- **指纹是源材料，不是本精读稿。** 本次读取的 [Imagen 4 模型卡 PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Imagen-4-Model-Card.pdf)为 773,927 字节，SHA-256 `23632fbcba0a1bb785eff161571238310410485255b435f9849326cc7b29360e`；[Veo 3 系列模型卡 PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-Model-Card.pdf)为 161,385 字节，SHA-256 `805ca645079c287664890bdea737e22ebc8a66aca6e8f0a03d0ffeca86c4d17f`。第二份 PDF 当前版本已更新到 2026 年 1 月，文内已按报道和卡片各自的归属使用。
