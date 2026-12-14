# Music AI Sandbox, now with new features and broader access / 生成一段新音乐和接好下一小节是两种任务

> ID: MK-20261213-LR-481
>
> Google 历史索引 #88 · 2025-04-24 · [Google DeepMind 发布原文](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)
>
> 阅读性质：首发产品技术说明及公开证据核查，不是把宣传文章当成同行评审论文。范围包括同期与后续官方材料、Lyria 团队的版本化实时生成论文及相关公开评测。截至 2026-12-14，没有查到足以重建 **2025 年 4 月 Sandbox 三种操作**逐任务比较的一手受控报告；不同产品入口和模型版本分别记账。

一段新旋律好听，不能证明它接得上你已经做好的那段。即便确实接上了，也不能证明模型能**只改你点中的两拍，其他照旧**。这篇发布真正值得记的，是音乐生成的任务单位从「交一个提示，拿一段音频」变成「拿着已有的工程，在决定的地方引入一次提案」。它证实产品设有这种交互方式，但没公布那次提案同时满足「变化」和「保留」的几率。

## 1｜把 2025-04-24 放回产品时间线上

| 日期与一手材料 | 这次实际宣布了什么 | 不可倒填的说法 |
|---|---|---|
| 2023-08／11，[Music AI Incubator](https://blog.youtube/inside-youtube/partnering-with-the-music-industry-on-ai/)、[YouTube 实验预告](https://blog.youtube/inside-youtube/ai-and-music-experiment/) | 合作研发、让参与者试用构想；2025 回顾把 Sandbox 的起步追溯到 2023。11 月的 YouTube 文已把创作工具另列为与 Dream Track 不同的实验 | 不是同日发布了后来完整的界面；也不把 Shorts 的样例算为 Sandbox 用户试验 |
| 2024-05-14，[Google I/O](https://blog.google/innovation-and-ai/products/google-generative-ai-veo-imagen-3/) | 已公开用 Sandbox 协助制作的演示，说明 2025-04 不是首次对外展示 | 公共演示不等于公众可以自行访问工具 |
| 2024-10-23，[DeepMind 更新稿](https://deepmind.google/blog/new-generative-ai-tools-open-the-doors-of-music-creation/) | 明写 Sandbox 当时没有公开可用，以后让受邀测试者用多轨视图；已经提到循环段、声音变换和补空（inpainting），以及集成了 MusicFX DJ 所使用的模型技术 | 不能把编辑/补空的概念首发钉在次年 4 月。稿件顶部 **2025-05-01** 另有动力模型名称的更新注记，不是 2024 发布时就这样命名的证据 |
| **2025-04-24**，[Lyria 团队公告](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/) | 把 Lyria 2 纳入 Sandbox，公开解释 Create、Extend、Edit，向更多美国音乐人、制作人和词曲作者开放试验，有候补名单 | 不是所有地区或普通用户通用发布；未给每种操作所用的具体检查点、候补人数、入选概率或同一模型服务 ID |
| 2025-04-09／05-20，[Cloud Next](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-gen-ai-vertex-ai-updates/)、[Google I/O](https://blog.google/innovation-and-ai/products/generative-media-models-io-2025/) | 4 月 9 日 Vertex AI 已报告名为 Lyria 的文本生乐私人预览；5 月 I/O 把 **Lyria 2** 这一命名分别对应到 Shorts 与 Vertex AI，另把 **Lyria RealTime** 对应到 MusicFX DJ、API 与 AI Studio | 这些是不同功能窗口，不是一个入口已经拥有另一个入口的全部功能；5 月的 API 不能算作 4 月 24 日的 Sandbox 测试条件 |

这里还存在**链接漂移**：[四月文](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)中显示的 Lyria 2 链接今天可以落到更新的 [Lyria 家族页](https://deepmind.google/models/lyria/)，页面头部的新型号不能反过来解释 2025 的产品。核对历史时以有发布日期及版本标识的文字为准，而不是现在点进去看到的模型标题。

## 2｜Create、Extend、Edit 改变了哪些约束？

| 操作 | 官方给出的起点和控制 | 高难度处是要同时满足什么 | 公开材料没说明什么 |
|---|---|---|---|
| **Create：找一种候选** | 描述曲风、情绪、乐器等；可在时间线安置自己的歌词，并指定速度、调性等音乐特征 | 本来没有音频需要原样保留，但成品既要符合条件又要有音乐上的完整和变化；“给了 BPM”与“稳定识别到指定 BPM”分开 | 参数只是界面可设，还是模型准确服从？歌词逐字或逐拍对齐程度、样本数与通过分布没有报告 |
| **Extend：从已有信号向右推** | 输入已有/生成的片段，给一个可能的继续方向 | 接缝听起来自然是一项；节拍相位、动机、和声、配器或空间听感能否保留是另一项；续写不能仅靠永远复制前一拍高分 | 输入前缀是否比特级不变，接受的起始节拍/长度，多长后仍遵从、出错能否重试，都没有出现在首发协议中 |
| **Edit：在指定地方动** | 可整体改变风格，也可选局部改动、补空、混接或做过渡；文本或预设是操作入口 | 局部改动须在目标区域生效，在未选区域减少附带变化；补空有左右两个边界，过渡可能需要保留两边不同的节奏与质感 | 不是公开了采样级掩码承诺；不同模式究竟重生成整片还是仅重写片段，边缘混合宽度以及生成失败规则未知 |

实际查看了[四月首图](https://lh3.googleusercontent.com/gkg7zbKwyWano1XocLJ_bDuhWwcqOg5oh6fjEe55v-EraMsZ7RM6goNO2qxbXpzruTAoPmfGgQj-wIiT4TGwyaUdkdyY3JlEpNHR8ojgTMRUqKBDv9U=w1440-h810-n-nu)：紫色波形、时间线刻度和 Create 光标是概念化的示意，不是波形对照实验。[十月多轨截图](https://lh3.googleusercontent.com/otfaldHsOzIe3YZYbnTgqhSfJFWRFpe0yQqvaou4XM2_4vmpzbcjHppFKF9mV2n5V6qcjvqycTK2FMxe7UCzpOtfPon7YDtIi5aLWLzdg5mVn7LFLg=w1440)能看到多条分轨式区域、时间轴与选区，正文明确叫它**新版界面设计**，也不能从截图读出任何编辑成功率。再独立读了[四月发布页](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)的媒体标签：三个功能各有一个有实际媒体源的短界面动画；每个还带一个无源回退标签。不要数成六次运行，更不能与随后四张音乐人样例卡相加当样本。

给一个不用模型的算例：100 BPM、4/4 的自写器乐，一拍 0.6 秒，一小节 2.4 秒。续写即使也被检测为 100 BPM，若第一强拍整体偏移半拍，接缝仍会听成错位，**速度一样不等于节拍对齐**。再把问题换成「只替换中间小节的高音动机」：生成音即便接拍，也可能改变低音或掩盖两侧你想留的尾音。整体风格转换则不同，保留的应该是你任务指定的不变量，比如原先的结构，并非原波形完全不动。约束由场景决定；图中可选一段不等于模型在每个层面都满足 “只改这段”。

## 3｜作者选出的听得到的例子，与可计分的证据有什么差别？

[四月发布案例区](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)的观察单位是**四张署名的音乐人案例卡**：Isabella Kensington、The Range、Adrie、Sidecar Tommy，另有一则总览短片。两份反馈明确谈到 Extend 用来探索下一步；Adrie 说的是节奏、声音与构思的探索以及人仍然要参与；Sidecar Tommy 描述把旋律变换后的主意带回自己的数字音频工作站（DAW）继续加工。最后这个例子支持的是**输出能作为跨工具的创作素材**，并不意味着 Sandbox 自动做成了最终编曲，也没实测节省了多少时间。这里不把「制作人说可以更快」改写成计时实验。同一个案例的媒体与文字证词也不是两份独立样本。

样例区没有公布选片前总共生成多少候选、作者选了哪些版本、改动和后期怎么分配、失败作品或参考组。四张卡分母即公开展示单位，不是参与者总体、完整素材清单或独立重复次数。即便只想评「接得自然」，在混音过的成品里听不到接缝，也区分不了模型续写本身、音乐人筛选以及 DAW 后处理这三层。本次只核对公开标题、界面和归因，不把营销听例当盲评，也不对任何音频下听感裁决。

### 有真实打分，但被测的是哪一端？

- **同名 Lyria 2 确实进入过外部器乐榜。** [Artificial Analysis 首次发布](https://www.linkedin.com/posts/artificial-analysis_announcing-the-artificial-analysis-music-activity-7356323958901673985-8P2p)及[作者标明 2025-07-30 的同步帖](https://huggingface.co/posts/georgewritescode/746650146528510)把它放在当时六个器乐条目中的第 **3**；公告的「超过 5,000 票」是发布时总体规模，不能分摊成 Lyria 2 的票数。2026-12-14 取得的 [AA-Music-Instrumental v1.1 快照](https://artificialanalysis.ai/music/leaderboard/instrumental?tab=leaderboard)则为 **18／19、918±20 Elo、表列 Samples 2,734**。原发公告表述是社区选票；[v1.1 方法](https://artificialanalysis.ai/methodology/music)明确只纳入经过验证的评审的同提示盲比，另列 2026 年 10 月统计修订。不能用名次之差来量化 Lyria 2 退化：对手池、采样及统计口径都未固定，也不能把 Samples 当作 2,734 名独立评委或由它反解通过率。
- **制品规格并不直接受评。** 盲比统一响度目标、把听评制品重编码为 44.1 kHz MP3；评审每首至少听 10 秒才可投票，非要求听完整首。比较的是在同提示和各端可用设置下的器乐偏好，不验证 48 kHz 原始音频保真，更不测字幕、续写接缝、局部之外是否变化或原有 DAW 工作流。由端点榜单也不能锁定 2025 年试用版 Sandbox 后端的内部配置。
- **官方后续有基线，但没有补齐四月证据。** [Lyria 3](https://deepmind.google/models/model-cards/lyria-3/#evaluation) 和 [Lyria 3.5](https://deepmind.google/models/model-cards/lyria-3-5/#evaluation) 模型卡都说把 Lyria 2 纳入后续人评与自动评估的比较集合、按下游描述评估保真等；卡片用定性措辞报告新代音频保真更好。这两处公开评估段没有给 Lyria 2 的参评总样本、可回算的对照音轨、置信区间或按 Sandbox 三操作拆出的分数。两份卡文字相近，不能当成彼此独立复现，更不能从新代的歌词改进推出 2025 年时间线歌词的准确率。

独立对文档还发现同一云端名有两个时长口径。[产品规格](https://docs.cloud.google.com/gemini/platform/models/lyria/lyria-002)将 **GA 的 `lyria-002`** 版本日期标为 **2025-10-27**，最大音频片段 **32.8 秒**、每提示最多 4 段、48 kHz；[接口参考的响应段](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/lyria-music-generation)说每份 **30 秒**、48 kHz WAV、纯器乐。这两处相差 **2.8 秒**，一个是写明的最大值，一个是响应描述，不把差值认作音频等待、裁剪或 2025 年 Sandbox 时长。更早文本生成入口已存在与 10 月 GA 版本日期也不矛盾。相反，四月 Sandbox 界面允许安置自有歌词；这个端点的纯器乐评测显然不能检验它。

四月原文对 Lyria 2 和 RealTime 的输出作了 SynthID 水印声明。它是**产物可标识性**这一项与创作能力不同的承诺，既不是局部编辑分数，也不能从文章推断不同平台、转交或重混之后的检测覆盖。水印和创作授权是两件事；本次没有检测任何音频。

## 4｜RealTime 不是速度旋钮特别快的 Edit

[实时研究原文](https://arxiv.org/html/2508.04651v3#S1)对「实时」立了三个条件：持续产出快过播放、在线因果生成、改变控制后尽快听得见。若等 $L$ 秒拿到 $T$ 秒音频，作者的吞吐定义 $r=T/L$；开始播放后的**控制到可听效果**延迟记作 $D$。快得足以填播放缓冲不使 $D$ 消失，首段等多久、何时出现目标、播放是否中断也需要分别报。[2024 MusicFX DJ 发布](https://deepmind.google/blog/new-generative-ai-tools-open-the-doors-of-music-creation/)的 48 kHz 立体声是音频规格，60 秒是当时可分享的音频长度；都不是控制反馈时延或 Sandbox 的上限。

**为什么能连续，却仍会丢掉想留的细节？** [《Live Music Models》v3 §2 和附录 D](https://arxiv.org/html/2508.04651v3#S2)的开权重 Magenta RealTime 将波形压成离散声学标记；每次跟着前五段 **10 秒**的音频上下文以及当时的风格表示生成下一段 **2 秒**，再解码播放。过去用较粗的标记，降低处理成本但删减了一些细节；并非把整首历史一直塞给网络。实时模型可持续维护局部节奏和伴随关系，不代表会记得更早的主题或能把同一段精确召回。把两个风格滑杆各调一半表示**条件向量的相对权重**，不是两条独立声轨各一半的音量；目标变更和历史延续同时影响后面的输出，所以变换既可能更顺，也可能保留非预期内容。论文 H100、T5 Large 配置报告 $r=1.8$；按同一平均吞吐理解，生成 2 秒音频对应约 **1.11 秒计算**。这是量纲换算，不是实测每块耗时、网络缓冲或 $D$。作者[附录 B](https://arxiv.org/html/2508.04651v3#A2)仍明确提示风格输入可能在 **2 秒或更久**后才影响音频，十秒历史也不保证自动长程结构。

**同属一套研究，但别抄错列。** [Table 2／3](https://arxiv.org/html/2508.04651v3#A4)里的 Magenta RT 有 MusicCoCa、16 层音频量化表示、开放权重；商业 API 模型 Lyria RT 是 MuLan、64 层音频量化表示并有细节补预测及进一步音乐描述控制。节奏/调性/密度/明亮度来自论文中分别定义的估计读出（节拍估计、音高类别、音符起始或谱特征等）。这比笼统叫某种风格可解释，但**输出服从程度仍要测**。同一附录论文讨论的发声成分控制，不等于每个产品端都能导出独立轨或做到完全隔离。也没有依据用这套实时代码结构补写首发 Lyria 2 的 Sandbox 编辑内部。

[附录 E](https://arxiv.org/html/2508.04651v3#A5)还有一个单独的**研究原型**对照：拿自有器乐输入作为流的条件，free 模式保住当时听到的时序，代价是尚未到来的输入不能留在末段；looper 模式使用上一轮循环的输入填入对应的上下文，维持了完整条件但有固定循环、节奏和晚一轮的约束。两者都不是单纯把原片段叠放或逐音符照抄；原文仅报不一的试用反应。它与 Sandbox 的三种剪辑功能、与是否开放于某个当前 API，是三个问题。[API 弃用表](https://aistudio.google.com/docs/deprecations#lyria-preview-models)另列 `lyria-realtime-exp` 计划于 **2026-12-15** 在 Gemini API／AI Studio 下线且不自动转发；这条记录只绑定那个公开入口，不证明其他产品过去或现在用的就是同一版本。本次没有调用服务验证。

## 5｜原始论文里的受控结果：有量化对照，不是 Sandbox 接缝验证

### A. 固定一段文本：音质分布接近不等于全指标领先

[Table 1（v3；PDF 第 5 页）](https://arxiv.org/pdf/2508.04651v3#page=5)在 Song Describer Dataset 上用固定文本生成 **47 秒器乐**，不在中途调滑杆。两组旧模型数字取自被引研究而非在 Sandbox 同机复测。三个指标不问同一件事：

| 模型 | OpenL3 嵌入的分布距离 ↓ | PaSST 相关的 KL 散度 ↓ | CLAP 文音匹配 ↑ |
|---|---:|---:|---:|
| Magenta RealTime | **72.14** | **0.47** | 0.35 |
| Stable Audio Open | 96.51 | 0.55 | **0.41** |
| MusicGen-stereo-large | 190.47 | 0.52 | 0.31 |

从表可重算：比 Stable Audio Open 的分布距离低 **24.37**（相对于 96.51 约低 **25.25%**），而文本匹配是 **0.35 对 0.41**，差 **−0.06**。分布距离问生成总体在表示空间里是否更贴近参考，不是在问某一首的主旋律是否更好；CLAP 是文本关系的代理，也不是听者有多少比例满意。论文结果支持「这里的两个分布指标更好」，不支持“音质和提示都赢”“提升 25.25% 的好听度”，或粒度完全不同的“局部续写更好”。[原表](https://arxiv.org/html/2508.04651v3#S3.T1)报告的输出采样率也各不相同，不能按排位推出某个采样率本身导致了偏好；表内未给逐首盲评分或差异置信区间。

### B. 在 60 秒里改风格：核回附录 128 对，而不是 128 首成功

实际查看了[Fig. 2（PDF 第 6 页）](https://arxiv.org/pdf/2508.04651v3#page=6)。它有两个面板：左侧把音频嵌入分别与固定的起点 A、终点 B 作余弦比较，A 的线由高走低，B 由低走高，中段换位；右侧拿音频与**当时所给的混合条件**比，曲线不是水平的，中段有下探。两面板阴影都是**跨案例的标准差**，不是均值的置信区间或可听变化的瞬间。设置为 **60 秒、6 个每个 10 秒的阶梯条件**，在表征空间按比例从 A 推到 B。论文作者把初始风格的残留解释为上下文带来的连续性；展示的代理变化本身**不是移除历史的反事实对照**，也不是某次真实演出中单击控制到改音的时延。

由附录原表复点，[v1 附录 F](https://arxiv.org/html/2508.04651v1#A6)和 [v3 附录 G](https://arxiv.org/html/2508.04651v3#A7)均由 **51＋13 行、每行两条方向性配对**组成，共 **128 条**；配对字符串没有重复，两版顺序一致。按端点名称共 **120** 种不同标签，只找到一组互逆（Fiddle 与 Surf Rock），不能把这一套视为平衡的双向对照。Fig. 2 比的是有预设阶梯的选定风格词组，反映能不能**往目标语义移动**；并未针对 Preserve 区域打分，也未测一个小节应接哪一拍。给模型的 MusicCoCa 条件和取相似度的表示空间相连，代理成功需与独立盲听或明确的音乐结构指标对读。这 128 是**方向性提示对**，不是 128 位制作人，不是 128 次已满足编辑要求的合格品。

### C. 看人怎样操作：v3 多了用户研究，但界面是 MusicFX DJ

[arXiv 版本记录](https://arxiv.org/abs/2508.04651)是 2025-08-06 v1、08-08 v2、11-05 v3；v1 已有固定提示表和转场曲线，v3 的 [附录 F](https://arxiv.org/html/2508.04651v3#A6)新增了五位音乐爱好者的探索与访谈。[Fig. 8（PDF 第 20 页）](https://arxiv.org/pdf/2508.04651v3#page=20)的屏幕有提示词、滑杆、键速/调性相关控件，观察的是 Lyria RT 在 **MusicFX DJ** 的效果。正文说现场先看导览、约 **20 分钟一边操作一边解释**、然后访谈，总约半小时；F.2 给的开场词说「约 15 分钟」，任务段则写 20 分钟。记录为方案描述，不推算五人共多少有效操作时长。它与四月四位音乐人的样例没有合并的分母。

作者既记到持续有音乐可回应能让参与者更容易换思路，也记到喜欢的旋律或质感突然消失、增加提示会把其他要素一起带走。它是探索式、同一界面、无等时长离线组的访谈，没有一组系统地完成“只改指定时间片且保留其余”的任务。因此结果能解释**偶然发现为什么有用、同一变化为什么可能妨碍精确编辑**，不能量化效率增益，也不能从体验报告判定四月 Sandbox 的模型差异。

## 6｜一个能判别「好听」与「改对了」的测试该长什么样？

下列是证据缺口对应的**测试设计**，不是本次跑出的模型结果。材料只需评估者自己写的器乐谱和录音；不需要任何真实人物声音、既有商业作品或面向真实艺人的仿制。

1. **先按任务写下“变什么，不变什么”。** Create 只给音乐特征，检查能否听辨目标及是否有独立创作价值；Extend 用同一已知前缀，分开记第一次强拍误差、调性/和声走向和后续是否有发展。Edit 给同一段里可核的指定区域、加一个明示要保留的动机；片内盲评是否发生编辑，片外另对比相位对齐后的节拍、响度、音高和动机。若目标恰好是跨边界过渡，应当允许边缘有变化，提前声明哪些部分不应动，不能用生硬拼接换来“片外零误差”。
2. **把模型候选与人的挑选分开。** 同一创作者交叉比较，盲听者看不见方法和版本。可比较固定候选数的首次结果与同限时下选出的最佳候选，并报告第几个才得到可用结果；留失败和放弃，不把挑过的成功片段混进一次调用的分母。工作流对照要明确「同一 DAW 做传统续写/剪接」和「Sandbox 产候选再回 DAW」的总时间边界，而不只是服务器合成时间。后者即使服务器较快，筛选或修接的时间也可能抵消。
3. **同时报告两层保留。** 若 $A$ 是片内改动达到目标、$B$ 是片外保留达标，则实用的局部编辑成功分母是全部编辑任务，主通过率为 $P(A\cap B)$，同时另报 $P(A)$ 和 $P(B\mid A)$。只报“保留区几乎不动”，原样返回即可过关；只报“新风格很明显”，整段重生成也会虚高。真实制品还要匹配版本、音频导出设置与人或模型改动归属。要验证 RealTime，再用相同条件范围和可听读出另测有无断流、变化延迟的中位数与尾部、迟到的控制和未响应的比例；不借离线响度或偏好为它作答。

### 可独立引用的证据卡

| 卡 | 能引用的陈述 | 原始锚点及边界 |
|---|---|---|
| **界面能力** | 4 月试验公告分别支持创建、续写、局部/整体编辑三个入口 | [发布正文与短界面动画](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)；有操作概念，无精确条件服从率。三段操作动画与四张音乐人卡不是有分母的对照 |
| **保留与编辑** | 有合作案例把变换后的构思带回 DAW；其继续制作仍有人介入 | [四月 Sidecar Tommy 卡](https://deepmind.google/blog/music-ai-sandbox-now-with-new-features-and-broader-access/)；不归因为自动生成完整作品，也不计算节省的时间 |
| **相同端点的规格** | GA 的 Lyria 2 云端一次文本生成与 Sandbox 时间线不同；32.8 秒最大值与 30 秒响应描述是两个口径 | [Cloud 模型规格](https://docs.cloud.google.com/gemini/platform/models/lyria/lyria-002)、[接口响应规格](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/lyria-music-generation)；不能当成 Sandbox 最长时长或在实时模型上复用 |
| **可计分的器乐表现** | 固定 47 秒时 Magenta RT 在两项分布距离上优于表列模型，CLAP 不领跑；AA 则对 Lyria 2 成品作盲偏好比较 | [Table 1](https://arxiv.org/html/2508.04651v3#S3.T1)、[AA 方法](https://artificialanalysis.ai/methodology/music)，两个不同模型/协议，均没有编辑锚点或原样保留区域 |
| **实时控制的证据** | 风格条件 128 个方向性配对在 60 秒内沿代理移动；五人研究描述连续探索与精确控制的冲突 | [Fig. 2 与附录 G](https://arxiv.org/html/2508.04651v3#A7)、[附录 F](https://arxiv.org/html/2508.04651v3#A6)；前者是 Magenta，后者是 Lyria RT 的 MusicFX DJ，均不是 Sandbox 局部剪接验证 |

按 PaperMods 0.5.6 Understand / Audit / Cards 完成：通读首发与两期的产品来源，核看原界面静态图、后续论文的原 Table 1、Fig. 2 和 Fig. 8 及适用附录，并从作者配对表复点。缺失的是 2025 年试用版本每一操作的实际后端配置、全部候选与失败的抽样方式、成功准则、原始前后片段的授权评测集、可重建的同条件分数及延迟分布。公开规格、作者示例和外部旁证分别记录到各自层级；本次未收听任何片段、未下载音频或调用生成服务。
