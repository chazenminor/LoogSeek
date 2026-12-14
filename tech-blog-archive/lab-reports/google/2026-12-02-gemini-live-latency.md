# 先开口、跟得上、把事办完：实时助手的三只钟

> ID: MK-20261213-LR-553
>
> Google · Gemini Audio · 2026-12-02 · Bo Li、Evan Crew 代表 Gemini Audio 团队发布  
> [Introducing Gemini 4 Live and Gemini 4 Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) · [对话评测报告](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-model-evaluation.pdf) · [同传评测报告](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf) · [模型卡](https://deepmind.google/models/model-cards/gemini-4-audio/)

你问语音助手：“周日下午的读书会改到几点了？帮我把提醒也改掉。”它立刻说“我查一下”。过一会儿，它说出正确时间，又过了一会儿，你才看见提醒已更新。把其中任何两个时刻合在一起，都会错过这次发布最值得研究的问题：**让人更早听见声音，究竟争取到了什么时间？**

有两处证据比标题更有意思。其一，Google 的原图把 **0.39 秒和 79.6% 都标为 Gemini 4 Live 的 High 档**。但前者来自英语口述推理题，后者来自模拟客服任务；档位相同，不代表我们知道答对一次客服请求要等多久。其二，Gemini 4 Live Translate 比上一代**早 1.37 秒开始翻译，对应词的平均滞后却增加 0.81 秒**。这两组实验把“快”拆开了。[首音图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/A2A_Gemini_4_Live__benchmark__AA.height-605.format-webp.webp) · [任务图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/A2A_Gemini_4_Live__benchmark__Ta.height-605.format-webp.webp) · [同传原表](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-4-live-translate__benchma.height-605.format-webp.webp)

## 一、把一次请求画成三只钟

第一只钟在助手开始回应时停。第二只钟跟着信息走：对于问题，什么时候第一次听到了足以正确行动的内容；对于连续翻译，说话人已经讲到哪里，听者刚听懂哪里；对于画面中的新变化，模型有没有等到证据出现，又赶在这条信息过期之前提醒。第三只钟看要办的事什么时候**确实办对**。如果提醒根本没改，第三只钟就不该因为语音结束而停。

这是一种读法，不是说 Google 对同一批请求装了三个计时器。它实际公布的是几种彼此分开的观测：

| 读数 | 发出信号的事件 | 它没有直接回答的事 |
|---|---|---|
| Live 的 TTFA（Time to First Audio） | 音频输出的首个 token 产生 | 人耳何时听见首个有用词、这个词对不对 |
| Big Bench Audio 正确率 | 裁判按题目和参考答案判断回答 | 正确答案第一次出现在哪个时刻 |
| τ-Voice 2.0 通过率 | 一场模拟服务结束后核验任务 | 每个成功任务耗时、现实系统是否履约 |
| Live Translate 的 Start Offset | 输入开始说话到译声开始 | 后面的关键内容能否一直跟上 |
| 同传的 S2S YAAL | 源词末尾与对应译词起点之间的平均时差，按报告定义 | 最后一句何时译完、难词延迟的上尾 |
| 主动视频的 IA-QTF1、PAUC | 应答窗口内的内容、时机及相应计分规则 | 任一时刻发声必定有用、某台设备的毫秒延迟 |

前两项和第三项由 [Artificial Analysis（AA）的不同基准](https://artificialanalysis.ai/methodology/speech-to-speech-benchmarking)提供口径；翻译是 Google 在五个系统上做的自动评测；视频则是 Google 测本家 API，引用其他团队已有的分数。**三类数字的对照强度不同**，不能拼成一次横跨语音、工具、同传和视觉的统一受试者研究。

## 二、为什么更会想的模型也可以更早说话

发布稿先提出一个交互困境：简单问题答得快，复杂问题常要查信息；若每次等推理和查询结束才开口，用户听到的是沉默。如果只是把沉默换成反复的客套话，又没有真正推进对话。作者给出的办法是把**报进展**和**求结果**放在可重叠的时间里。理解这点，要读[开发者的模式对照](https://ai.google.dev/gemini-api/docs/live-api/thinking)，不能只看速度榜。

- 默认或 `MINIMAL` 是快速模式。简单来回通常只有一次回答，`turnComplete: true` 可用于判断这一轮结束并回到空闲。
- `LOW / MEDIUM / HIGH` 会在后台推理，可以在处理异步查询时先说进度。一项请求能产生几段话。此时 `turnComplete: true` 只说明这段话结束，交互仍可能处于 `IN_PROGRESS`；还要看 `interaction_status` 何时回到 `IDLE`。[同一模型的两个工作模式](https://ai.google.dev/gemini-api/docs/models/gemini-4-live)对工具等待方式也有不同约束。

回到读书会：说完“我查一下”时，第一次发声和第一段话的结束都已发生，系统仍可能不知道新时间。即使回到了空闲，也可能以“没找到活动”收场。**语音片段结束、系统停止处理、目标状态正确，是三个需要不同证据的事件。** 这个区别不是对界面体验的猜测，前两者在官方协议里就被分开了，最后一个要靠任务核验。

一个简单的读者模型：必要信息最早在第 $r$ 秒返回，先行提示在第 $a$ 秒开始、持续 $d$ 秒。若提示与查询并行，但同一声道不能把两段话叠着播，且不撤回提示，那么结果播报最早要等到 $\max(r,a+d)$。提前提示可以缩短冷场，却不一定改变 $r$；假如提示比查询还长，听到答案甚至可能更晚。这里的并行与排队假设是用来解释为何要分别测量，不是对 Google 内部调度器的还原。

[模型卡](https://deepmind.google/models/model-cards/gemini-4-audio/)把 Live 和 Live Translate 作为 Gemini 4 Audio 下的两个能力分支，说明其主要基于 Gemini 3 Pro，扩展了 Gemini 4 Hydrogen 的能力。卡片没有把首音增益拆成端点判断、网络、推理、音频生成各占多少。模式文档支持“允许重叠”，不能据此宣布“重叠解释了全部提速”，更不能反推用了几个模型或每个模型的参数量。

## 三、0.39 秒的分母里，谁在问问题？

[Live 报告 PDF 第 2 页](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-model-evaluation.pdf#page=2)概述为生产检查点、默认采样设置、单次生成（pass@1）。报告提到听评和盲评，但其方法段主要把对话评测指向 AA，不能据此想象有一群真人手持手机，每次提问后按秒表。这一页说的“默认采样设置”也不等于图里的思考选项未设置。

### 题目和裁判

[AA 的 Big Bench Audio 数据卡](https://huggingface.co/datasets/ArtificialAnalysis/big_bench_audio)列出 1,000 个英语合成音频题，四类各 250：判断论证是否有效、判断路径是否回到起点、按类别计数、推断真假关系。原题来自 Big Bench Hard，末尾另加要求作答的短句，缓解合成语音吞掉最后一个词的问题。声音随机取自 23 个合成配置，以美英口音为主；数据预览给出的题长约 4.49 至 60.3 秒。那是**输入音频时长**，绝不能当成 0.39 秒这个统计量的取值范围。

这组选题有个优点：答案大多可以明确判定。它也有局限：一次性给出的完整问题，不需要像真人那样决定“我想改到周三……不对，是周四”中间的停顿能否接话。按 [AA 方法页 Speech Reasoning 与版本记录](https://artificialanalysis.ai/methodology/speech-to-speech-benchmarking)，答案匹配器拿到问题、参考答案和候选回答，判对或错。v1.1 起明确把不作答也计入千题分母；2026 年 5 月起的 v1.2 调整判分，尤其照顾先讨论错误选项、再作出正确结论的长回答。**末尾答对可以得分，不保证此前说过的话都正确。**

### 计时终点清楚，起点没有细到足够复现

AA 的 [Speed 定义](https://artificialanalysis.ai/methodology/speech-to-speech-benchmarking)是该题集上生成首个音频 token 所需秒数的**平均值**。榜单另有一项以 40 道固定题测每输入小时成本；那 40 道不能借来做 TTFA 的分母。千题是题库大小；没有逐项计时日志，仍不能断言缺失首音、超时、连接失败的计时样本恰好也是 1,000 条。

需要区分四个边界：用户实际停声、服务判定该换人说话、首个音频 token 产生、扬声器真正发出可辨声音。公开定义没交代从音频流最后一帧、手动结束信号还是自动端点起表，也没有逐项拆出上行、缓存、首包到达与设备播放。不能替它补成“用户停声到耳朵听见正确答案”。[API 文档](https://ai.google.dev/gemini-api/docs/live-api/capabilities)允许配置语音活动检测（VAD）的灵敏度和静音时长，说明这些条件值得报告，不代表知道 AA 用了哪个值。

还差分布。**构造例，不是实测**：100 题都等 0.39 秒，与 90 题等 0.20 秒、10 题等 2.10 秒，均值同为 0.39；按顺序统计量定义，后者 P95 是 2.10 秒，前者只有 0.39。两者即使最终答案一样好，用户对“有时它是不是卡住了”的判断也可能不同。报告没有给出 TTFA 的中位数、P95、P99 或有效样本的超时率。

## 四、首音柱图和推理散点图，要配对读，也要分开读

[博文第一张柱图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/A2A_Gemini_4_Live__benchmark__AA.height-605.format-webp.webp)与 [Live 报告 PDF 第 3 页](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-model-evaluation.pdf#page=3)显示 16 根柱，纵轴是秒，越低越好。和发布稿正文里笼统的“上一代”相比，横轴下的型号解决了两个棘手问题。

| 图中比较对象 | 平均首音 / 秒 | 与 4 Live High 的比较，按显示值复算 |
|---|---:|---|
| Gemini 3.8 Live | 1.18 | 节省 0.79 秒，下降 66.95%，旧/新约 3.03 |
| Gemini 3.8 Live Extended Thinking，High | 1.35 | 节省 0.96 秒，下降 71.11%，旧/新约 3.46 |
| Gemini 4 Live，High | 0.39 | 两组比较中的同一个点 |
| Raon SpeechChat | 0.04 | 图内还有更早出声的系统 |
| Deepslate Opal | 0.44 | 仅比 0.39 多 0.05 秒，没有方差或配对数据 |

**档位。** 这根 0.39 的柱明确写着 High。[开发者型号概览](https://ai.google.dev/gemini-api/docs/models/gemini-4-live)又把相对 3.8 Live 的三倍以上提速写在快速默认模式下。可以分别引用这两条证据，不能把 0.39 重标成默认档，也不能用它证明默认与 High 没有差别。所缺的是同一环境下 Gemini 4 各档的成对数字。

**精度。** 1.18/0.39 支持“约三倍”。若两值都四舍五入到百分之一秒，可能的比值会逼近 1.175/0.395 ≈ 2.975 和 1.185/0.385 ≈ 3.078 两端。作者或有更高精度原数，单凭这两根柱不能锁死“严格超过三倍”。换成 1.35 的基线则对这个舍入问题更稳，但那是另一款旧型号。

### 散点上的“前沿”究竟画在哪里

[第二张图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Gemini-audio-a2a-benchmark-light.height-605.format-webp.webp)横轴向左更快，纵轴向上为口述推理更准。图中注明不展示开放权重模型，实际有 12 个点，不是上一图全部 16 个。它没有逐点标纵坐标，不能从图上引用精确到小数点后一位的作者成绩。

我把 [PDF 第 4 页下图](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-model-evaluation.pdf#page=4)按长边 3,600 像素渲染为 2,782 × 3,600，以左上为原点。纵轴顶、底约为 $y=2198,2952$，分别对应 100 和 55。按 $55+45(2952-y)/754$ 读数，4 Live High 的蓝点中心约 $(932,2223)$，落在 **98% 至 99%**；3.8 普通版约 $(1868,2335)$，约 92%；扩展思考版约 $(2069,2234)$，约 98%。后者与新点只隔约 11 像素，按比例约 0.7 个百分点。像素定位、轴端与设计排版都有误差；这是**量图**，没有恢复原始对错表。

旧版从约 92% 到约 98% 的差别，提示我们必须先决定拿哪个旧版作对照。新旧都取较强推理配置时，这张图的主要信息落在横轴：首音短了很多。纵向还有 Eleven v1 Max 和 Phonic 1 略高的点，但它们更慢。于是新点可以位于帕累托前沿，即在所示候选中找不到既不更慢、又不更差、且至少一项严格更好的点，**并不要求两轴都拿第一**。反过来，图中蓝色虚线还连到 Opal 与 2.5 Flash，这两点均比 4 Live High 慢且低。若拿它当完整的非支配边界，方向就读反了。

## 五、79.6% 是怎样的“办完了”？

[第三张图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/A2A_Gemini_4_Live__benchmark__Ta.height-605.format-webp.webp)的纵轴是 **τ-Voice V2 Accuracy**。在 [Live 报告第 4 页上半部](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-model-evaluation.pdf#page=4)，页内小标题写着 Speech Index，但图内仍然是这项 Accuracy；不要误当成 AA 综合指数。其旧版柱明确写的是 **3.8 Live Extended Thinking High**，并非上一节拿来算 3.03 倍的普通版。统一成图上的高思考对照，才可以把“1.35 → 0.39 秒”和“65.1% → 79.6%”并列；仍然是**两项测试**。

### 一次任务的核验比一次回答严格在哪里

[AA 的 τ-Voice 2.0 协议](https://artificialanalysis.ai/methodology/speech-to-speech-benchmarking)让语音系统扮演客服。模拟来电者使用低推理档 GPT-5.5 和 ElevenLabs eleven_v3 的两种设计声音之一；被测系统需要在全双工对话中弄清需求、使用给定工具、遵守服务规则。只有最终数据库或环境状态与正确状态相符才具备通过条件，部分任务再核动作，或由模型裁判核对对来电者说了什么。这里可核的是**模拟环境中的结果**。若只说“已改好”却没有真的改，终态检查能发现问题；若中间说错又补救成功，单看通过率未必知道。

AA 只取英语，航空、零售、电信各 50 项。每通上限 2,400 秒，即 40 分钟，**是截止条件，不是平均处理时长**。基础设施故障排除后重跑；若模拟用户被判违背任务要求，也可丢弃并重跑，后者最多三次。共同提示、工具与政策下仍有例外：对 GPT-Live-1，AA 说明采用 Sierra 的特殊默认条件，包括来电者的实时生成和额外的后台委派说明。因此跨厂商成绩更接近各系统在指定接入方式下的表现，不能视为把同一声学模型单独替换掉的实验。

[Sierra 的 v2.0.0 发布说明](https://github.com/sierra-research/tau2-bench/releases/tag/v2.0.0)和[冻结任务说明](https://raw.githubusercontent.com/sierra-research/tau2-bench/v2.0.0/README.md)还有另一层容易混淆的数。原框架支持六种语言，三域各 50，跑满一次为 900；AA 的英语切片是 150。旧版英语框架是 50、114、114，共 278 项。新版连部分任务、来电模拟器和判分规则也变了。**三次英语试验不是三个语言，更不是把 900 项全跑了三遍。**

### 由图上的小数反查计分粒度

记 $x_{rdi}$ 为第 $r$ 次试验、第 $d$ 个领域、第 $i$ 项是否通过。按 AA 说明，先在域内算单次尝试的通过率，再平均三个域，最后平均三轮。有效单元都齐全且采用二元计分时，

$$
S=\frac{1}{3}\sum_{r=1}^{3}\frac{1}{3}\sum_{d=1}^{3}
\frac{1}{50}\sum_{i=1}^{50}x_{rdi}
=\frac{\sum x_{rdi}}{450}.
$$

同一题三次只过一次，贡献是三分之一，不是“抽三次只要有一次成功”。所以 pass@1 与重复估计三次本身不矛盾。450 是设计上的**任务 × 试验格数**，不是 450 个独立顾客，也不是包含无效重试在内的拨号总数。

下表同时给出[发布图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/A2A_Gemini_4_Live__benchmark__Ta.height-605.format-webp.webp)和[AA 公开榜单](https://artificialanalysis.ai/speech-to-speech)在本次核读时的分版本数据。等效格数是读者按这一规则反推的相容整数，不是获得了原始通话记录。

| 图中模型 | Google 图 / % | 图值与几次通过相容（若满 450 格） | AA 页面 v2 分项 / % |
|---|---:|---:|---:|
| Phonic 1.1 High | 87.1 | 392 | 87.1 |
| Phonic 1 High | 85.6 | 385 | 85.6 |
| GPT-Live-1 Astra Medium | 80.4 | 362 | 80.4 |
| Gemini 4 Live High | 79.6 | 358 | 79.3 |
| GPT-Live-1 Sol Low | 74.7 | 336 | 74.7 |
| Grok Voice 3.0 | 66.9 | 301 | 66.9 |
| Gemini 3.8 Live Extended Thinking High | 65.1 | 293 | 65.1 |

新款按发布图列第四。较旧高思考档**高 14.5 个百分点**，相对原通过率增加约 22.3%；若分母改为旧失败率，失败率从 34.9% 降到 20.4%，相对少约 41.5%。这三句话只描述一组变化。用反推格数算净多 65 格，65/450 约为 14.44 个百分点，与直接相减的 14.5 略有出入，原因是各柱先分别舍入。没有任务级配对结果，无法知道有多少此前失败的题稳定解决了，也不知道有没有旧题倒退。

**同一个 79.6%，能有多不一样的可靠性？** 仍按满格、358 次通过来算。若没有任何题三次全过，150 题每题至多过两次，合计最多 300 次，因此至少 58 题必须三次全过。另一端，三次全过的题至多有 119 题，因为 120 × 3 已超过 358。两个极端都能构造：58 题全过、92 题各过两次；或者 119 题全过、1 题过一次、另外 30 题全败。只凭这一根柱，三次都办对的题占比可以从 **38.7% 到 79.3%**。这是总格数的逻辑界，不是置信区间；直接把通过率立方还要额外假设每题同难度、各次独立。

## 六、为什么查 AA 又看见 75.0%、79.3% 和 0.41 秒？

这是最需要保留原始版本的地方。以下取 **2026-12-14** 可读的 [AA Speech to Speech 榜单](https://artificialanalysis.ai/speech-to-speech)。同一公开网页既有摘要表，也带有图表用的分版本汇总；不要把网页上第一个叫 Agentic Performance 的数抄成 v2。

1. **75.0% 有明确的旧版对应。** 摘要表在 4 Live High 行显示 75.0%，3.8 扩展版为 68.6%。展开公开网页数据，`tauVoiceV1.score` 分别是 0.74982456 和 0.68639376，恰好舍入为这两个数。`tauVoiceV2` 是另外一组。方法页的版本史说 12 月起综合指数 v2.1 改用 τ-Voice 2.0；它没有授权把摘要表各列不加核对地重命名。查到的是两处数值对应关系，不推断网页为何如此显示。
2. **79.3% 是能从新版三域复算的数。** 见下表。AA 有 v2 数值的 24 个汇总项，其 `numTrials` 均为 3，逐项用 `score × 450` 检查，均在浮点误差内为整数。图中其余六个比较项按 v2 能对上，4 Live 这一个相差约一格。Google 图的 79.6% 可与 358/450 相容，页面的 79.333…% 对应 357/450；**同一个未经变化的分数仅靠正常舍入不能同时产生这两个值**。不能反向指定是某一题重判、换了一轮，还是换了模型。
3. **速度也有快照差异。** 取同页 `timeToFirstAudioSeconds`，新 High 是 0.406101 秒，普通旧版 1.177189，扩展旧版 1.349312。两个比值为 **2.90 和 3.32**。因此，首音大幅缩短的方向稳健，但拿滚动榜单复述“比普通版严格快三倍以上”会遇到反例。同页 `bbaScore` 为 97.9%、91.7%、97.7%，它们是榜单快照，不是上节原图的精确数据标签。[AA 的 FAQ](https://artificialanalysis.ai/speech-to-speech)说明榜单持续更新；没有发布日原始批次编号和日志，不能把差别归因于模型退化。

对“仍在前沿”也可以换个方式核验。此次公开页面数据中，同时存在首音与口述推理得分的配置记录有 39 条。我不按页面默认选项筛模型，保留开放权重条目。只有 Raon SpeechChat（约 0.044 秒、57.5%）比 4 Live High 更早开口，它的推理得分更低。这一步在**后来这个候选集**中仍支持 4 Live High 未被支配；不代表重现了发布图的每一个坐标。

| AA 的 `tauVoiceV2.byDomain` | 3.8 Extended High | 4 Live High | 净增等效格数 |
|---|---:|---:|---:|
| 航空 | 62.67% ≈ 94/150 | 80.67% ≈ 121/150 | +27 |
| 零售 | 50.00% = 75/150 | 72.67% ≈ 109/150 | +34 |
| 电信 | 82.67% ≈ 124/150 | 84.67% ≈ 127/150 | +3 |
| 等权合计 | 293/450 | 357/450 | +64 |

这次复算比盯着 0.3 个百分点的差别更有用：**零售和航空合占净增的 61/64，电信只有 3/64。** 若部署只面向电信，直接拿总分预期约 14 个点的收益就会失准。差异可能涉及任务难度和旧版起点，不能据这三格均值断言哪一种内部能力增强了。

榜单还有 `tauVoiceV2.meanAudioDurationSeconds`：同一旧、新高思考配置约 **335.02 与 324.28 秒**，只相差约 3.2%。这是该字段的平均音频时长，未见成功任务的完成时间分布、说话双方与静音的具体计入方式。快速失败也能缩短平均时长，较难任务成功反而可能多说几轮。不能把它当成“履约提速 3.2%”，更不能把跨题集的 0.39 秒当成分子去除这个时长。

## 七、换成同传，连计时起点都变了

聊天时，用户还没把问题说完就抢答，通常不值得表扬。同传时，若坚持等整场讲话结束再译，不论译得多准都失去了现场用途。于是第二个产品 **Gemini 4 Live Translate** 不再以“一轮问题结束”组织评测。[官方翻译文档](https://ai.google.dev/gemini-api/docs/live-api/live-translate)把它列为专门的音频翻译系统，不以多工具任务为目标。它的前代是 3.5 Live Translate，不是 3.8 Live。

[同传报告 PDF 第 2 页](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf#page=2)给出的实验设计是：Google 在内部实现公开基准，使用 Gemini Live API 的输出，与自家旧代和另三款实时翻译系统比较。每系统 1,500 个片段，来自三个来源。这不是 1,500 名双语受试者，也不是按 5 × 1,500 就有 7,500 份独立内容。即使所有系统完全配对，增加系统数也不会增加独立源材料。

| 材料 | 源方说明能确认的构成 | 为什么会影响“跟得上” |
|---|---|---|
| [FLORAS 数据卡](https://huggingface.co/datasets/espnet/floras/blob/main/README.md) | 多语言长音频，源自网络视频和字幕；翻译任务为其他语言到英语，并非每条都有翻译标注。测试集有人工过滤或修订，训练与开发集不同 | 有自然停顿和不同源语言；对齐质量及使用哪个划分直接影响参考可靠性 |
| [ACL 60/60](https://aclanthology.org/2023.iwslt-1.2/) | ACL 2022 技术报告，针对未切分录音、专业术语和多语言翻译 | 同一技术词可以跨句才消歧，按预切短句测和整段连续测的难点不同 |
| [MCIF](https://arxiv.org/abs/2507.19634) | 有人工标注的科学演讲，多任务、不同长度、四种语言，包含翻译 | 原基准还涉及问答、总结等，取其中语音片段评翻译不代表测了全部任务或模态 |

逐个展开文档列出的 **12 个有方向的语言对**：英语译向阿拉伯语、捷克语、印地语、日语、韩语、葡萄牙语；中文、法语、德语、印度尼西亚语、俄语、西班牙语译向英语。每个方向都有英语，中文→英语在内，英语→中文不在内，更无中文→日语。产品可用的 70 多种语言与这次出现在表里的 13 种语言，分别回答可选范围和已展示的测试覆盖。

1,500/12 = 125 只是平均可分配数。报告没有给每个方向、语料库和片段长度的交叉分布、讲话者数、每人贡献多少段、是否同一段音频有多个目标译种，也未列明同一段在各产品间是否有失败剔除或重试。发布正文特别提到英译印地语的语序难点，这在覆盖表内，但没有单列该方向的分数和误差。不能把总体 +0.10 写成英印这一个方向的增益。

一个关键混杂来自材料本身：有的库主要测译入英语，另一些库侧重技术演讲。如果不同方向的文本难度、语速和停顿跟语料来源一起变化，单凭总平均分就无法分离“词序重排更难”和“这组源语音更难”。即便拿到了分语种结果，也应先看方向与材料是否交叉。

## 八、同一段话可以起得早，关键意思却到得迟

[同传报告第 3 页的 Streaming Latency](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf#page=3)比“初始等待”和“持续落后”具体得多。令 $s_0$ 为输入流首次出现语音的时刻，$u_0$ 为译出流首次出现语音的时刻。起步指标是

$$
O=u_0-s_0.
$$

这里两端都由语音活动检测找**发声起点**，不是从说完第一句才计，也不是从内部生成第一个 token 截止。它没有验证第一声是否已经传达必须知道的信息。0.39 与 1.83 虽然都用秒，起止事件和产品都不同，拿它们相除没有明确意义。

对持续滞后，报告用 S2S ASR-StreamYAAL，解释为对齐源词与对应译词，测前者结束至后者开始的平均时间。按这段文字，可将**一对匹配事件**记作

$$
\ell_{ij}=u^{\mathrm{start}}_j-s^{\mathrm{end}}_i .
$$

若全是一对一匹配且等权，平均就是所有 $\ell_{ij}$ 之和除以匹配数。这是帮助读者理解边界的简化式，并不是声称拿到了内部计分代码。一个词对应短语、否定词在目标语中后置、词被漏掉或重复时，哪些配对算有效？若一段有 100 个词，另一段只有 10 个，按段等权与按词等权答案也不同。报告未给出完整对齐、分段、尾词、无匹配项和跨语言汇总规则。

这里尤其不能把所有名字里带 YAAL 的方法直接替换。Polák 等人的 [Interspeech 2026 论文，第 3 节](https://www.isca-archive.org/interspeech_2026/polak26_interspeech.pdf)讨论的是同时语音转**文本**的 YAAL 与长流重切分，短式对输入结束前生成的词设截点。Google 给出的则是语音到语音的一种实现及上述端点描述。前者说明为什么分段和尾词值得审计，不足以证明后者采用了同一截点、同一时间戳取得方式或同一算法版本。

**一个不需要假设内部架构的例子。** 源句在第 0 秒开始，读到“周五”时第 4 秒结束。系统甲在第 1 秒先译“会议”，到第 10 秒才开始译“周五”；系统乙在第 2 秒才开口，却在第 7 秒已译出“周五”。甲起步早 1 秒，这个词却落后 6 秒，对方只落后 3 秒。提前说出可预测的开头，并没有解除必须等日期出现的约束。若甲完全漏译日期，再只对齐译出的词，甚至可能得到一个虚假的速度优势。这是需要核查漏译处理的理由，不是指控此次评测漏算。

再反过来，两个系统逐词滞后都是平均 4 秒，一个始终为 4，另一个从 1、3、5 变到 7 秒，后者才呈现越译越落后。**汇总均值不识别时间趋势。** 因此不能把 YAAL 减去 Start Offset 说成“每段积压了几秒”，也不能从 4.81 秒直接预测十分钟后的落后量。

## 九、把同传六行数字放回两张前沿图

下表按系统重排 [Google 同传原始六项表](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-4-live-translate__benchma.height-605.format-webp.webp)，数值与 [同传报告第 3 页](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf#page=3)对照。左四列质量代理越高越好，右两列时间越低越好。

| 系统 | AutoMQM | UTMOSv2 | 原声相似 | 相邻一致 | 起步 / 秒 | 逐词滞后 / 秒 |
|---|---:|---:|---:|---:|---:|---:|
| Gemini 4 Live Translate | 0.64 | 3.08 | 0.24 | 0.70 | 1.83 | 4.81 |
| Gemini 3.5 Live Translate | 0.54 | 2.93 | 0.20 | 0.70 | 3.20 | 4.00 |
| Qwen 3.8 LiveTranslate | 0.66 | 3.23 | 0.03 | 0.70 | 3.41 | 6.96 |
| GPT-Live-1 | 0.63 | 2.88 | 0.06 | 0.58 | 6.23 | 7.24 |
| GPT-Realtime-Translate | 0.53 | 2.72 | 0.12 | 0.49 | 2.72 | 4.43 |

### 逐行解释，比“翻译更自然”更有用

**译意。** S2S AutoMQM 是基于错误识别和分类的自动质量分，范围 0 到 1。0.54 → 0.64 增加 0.10 个分值单位，不表示多译对了 10% 的句子，也不保证人名、数字或否定词错误更少。Qwen 的 0.66 最高，4 Live Translate 次之。没有逐段得分、置信区间和人工盲核，不能据 0.02 差判定有稳定的听者偏好或统计等效。

**声音。** UTMOSv2 是 1 至 5 的自动自然度估计，3.08 高于旧版 2.93，低于 Qwen 的 3.23，不能把它写成一批真人给出的平均意见分。WavLM 两项均在 −1 至 1：Similarity 比输出与原说话者，Consistency 比相邻输出块的平均相似度。新款前者从 0.20 到 0.24，在五者中最高；后者 0.70 与旧款和 Qwen 按显示精度并列。一个稳定但不像原说话者的声音可以“相邻一致”很高。反过来，相邻各块差异始终小，也可能在很多块后逐渐偏离开头。两项都不是词义核验。

**速度。** 起步从 3.20 减到 1.83，缩短 1.37 秒即 **42.81%**，剩下 57.19%，没有整整减半。逐词滞后从 4.00 **增至** 4.81，多 0.81 秒即 **20.25%**。后者在五个系统中只排第三；旧款与 GPT-Realtime-Translate 都较低。六项相对旧款是四优、一项显示持平、一项退步，而不是所有延迟指标同时改善。

### 两张图共享纵轴，换横轴就换了结论

按表逐对检查：若另一个点时间不更长、译意分不更低，且至少一项更好，则当前点被支配。只对这两项、这五个点、所给精度作判断。

- [起步时间 × 质量](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/S2ST_Gemini_4_Live_Translate__be.height-605.format-webp_UJlOLxM.webp)：前沿只有 **Gemini 4 与 Qwen**。前者起步最快，后者质量分更高。若旧款想作为速度优先的选择，在这张图上没有理由胜过新款。
- [逐词滞后 × 质量](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/S2ST_Gemini_4_Live_Translate__be.height-605.format-webp_JzeprUL.webp)：前沿变成 **Gemini 3.5、Gemini 4、Qwen**。在这个意义上，旧款又回来了。GPT-Realtime-Translate 的 4.43 秒、0.53 同时逊于旧款的 4.00 秒、0.54；GPT-Live-1 的 7.24 秒、0.63 同时逊于新款的 4.81 秒、0.64。这两张图并非两批独立验证，而是同一表的两次投影。[原报告并排图](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf#page=4)

可以做一个更尖锐的**偏好敏感性分析**。只比较新旧、暂不计质量，假设用户给起步等待的权重为 $w$，给平均词滞后的权重为 $1-w$，两者线性加权。新减旧为 $-1.37w+0.81(1-w)$，当 $w>0.81/2.18\approx37.2\%$ 才是新款在这个自定代价中获胜。这个临界值不是用户调查，也不是实际总耗时，两项还有时间重合；它只是证明，**连谁更快，都取决于你在为何种等待付代价**。

## 十、第三种实验：如果第一声太早，反而该扣分

原文后半把 Live 扩展到主动视频。想象在远程手工课上，学生说“等示范者把纸展开，再告诉我有几道折痕”。助手现在就能说“好”，却必须等纸展开才有资格报数。这比单看 TTFA 更接近“什么时候第一次说对”。

[OmniInteract 原文表 2、图 3](https://arxiv.org/pdf/2605.26485v1#page=5)基于 250 段视频标出 **1,430 个回答机会**。210 段贡献单问单答的 638 个即时、184 个主动、240 个嵌套窗口，共 1,062；40 段贡献一问多答的 368 个窗口。另有 147 + 45 = 192 个中断标记，已包含在上述划分内，不能再额外加成 1,622。单问组包括 150 段中文生活场景和 60 段英文数学问题；多答组是在既有任务录像前加入合成语音指令。它们不是 250 位实时参与者。

[原协议 §4.1](https://arxiv.org/pdf/2605.26485v1#page=7)将录制材料按时间顺序在线回放，模型看不到未来帧与标注。每个机会有观察起点、能够正确回答的最早时刻 $t_a$、截止时刻 $t_e$。在 $t_a$ 前，适当的确认可得有限分，抢先编造答案会被罚；在有效窗口中，关键内容最初出现的片段时间 $t_*$ 才决定及时性折扣。按[附录 A.2，式 4 至 6](https://arxiv.org/pdf/2605.26485v1#page=12)，若语义分为 $q$，核心分为

$$
s_{\text{core}}=q\max\left(0,1-\frac{t_*-t_a}{t_e-t_a}\right).
$$

同样迟两秒，若有效窗口有十秒，保留 80% 的语义分；若窗口只有四秒，保留一半。早期确认分与核心分相加后封顶为 1，作为软真阳性。非中断窗口没有有效核心答案要记漏答，光说“好”不能免掉；中断窗口不强求完成，另查越界发言。全局分按 $2TP/(2TP+FP+FN)$ 汇总，不等于各类 F1 的简单平均，更不是“几条视频答对了”。

**独立复算。** [附录表 A.2](https://arxiv.org/pdf/2605.26485v1#page=13)中 MiniCPM-o 4.5 各类的 FP 合计 326+62+72+70 = 530，全局是 539，因为还纳入未归到任何窗口的输出。用全局软 TP=369.94、FP=539、FN=732，得 0.36794；同法用 AURA 的 382.30、666、678 得 0.36261，用 Qwen3.5-Omni Flash Realtime 的 314.64、522、799 得 0.32266。三项分别舍入为 0.368、0.363、0.323，正是 [Google 图的三个外部对照](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/A2A_Gemini_4_Live__benchmark__Om.width-1200.format-webp.webp)。

图上 4 Live High 是 **0.620**，比最高的外部对照高 0.252。Google 说对自家生产 API 按原协议和官方计分流程测试，其他数来自原论文；[Live 报告第 5 页](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-model-evaluation.pdf#page=5)没给 4 Live 的分项 TP/FP/FN。原论文测到的 Gemini 是 2.5，不是 4。可以核对三个外部柱子，却不能反推出 4 的提升究竟来自更少的误打断、更多正确答案，还是更早送达关键信息。

## 十一、第二张视频图的 49.8 分，不能读作 49.8% 命中

[ProactiveVideoQA 发布图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/A2A_Gemini_4_Live__benchmark__Pr.width-1200.format-webp.webp)标的是 PAUC@0.5。评测的问题变成：**在一条回答有用的整段时间里，听者已经掌握了多少正确内容？** 不再只盯着第一条包含关键信息的回复。

### 一幅图的面积怎么来

[原论文 §3、图 3](https://arxiv.org/pdf/2507.09313v2#page=4)在每一个标注回复窗口内，按模型已说出的累计内容给出 0、1、2 三档质量分。将它当成阶梯函数，回答前的初值为 0.5，分母是窗口长度乘以 2。按[公开计分脚本第 116 至 151 行](https://github.com/yellow-binary-tree/ProactiveVideoQA/blob/b3936da5e965314bde9c71ba456c00a011cbd1ed/pauc/judge_llm_scores_openai.py#L116-L151)，整段没有回复可以拿 0.5/2 = 0.25，换算为百分制是 25。答错很早且不纠正，可能不如沉默。

参数 $\omega$ 把距窗口起点的每个应答时刻压成原来的 $1-\omega$ 倍，给最终质量更多权重；**0.5 是时间权重参数，不是 0.5 秒的响应门槛**。若窗口长 10 秒，只有一次完全正确的回答，原本第 8 秒说出，取 $\omega=0.5$ 后按第 4 秒计，得 $(4\times0.5+6\times2)/20=0.70$。若第 2 秒就说出，得 $(1\times0.5+9\times2)/20=0.925$。同样每次都答对，PAUC 不同。

还可反查[论文图 4 的中间示例](https://arxiv.org/pdf/2507.09313v2#page=5)。按图中画出的零起始台阶，311 至 360 秒，调整后 319.5 秒升到 1，327.5 秒升到 2。两段非零面积应为 $(327.5-319.5)+2(360-327.5)=73$，即 73/98 ≈ 0.745。图中却给 89/98 ≈ 0.91，第二段使用了 319.5，重复计入一段。若直接拿图里两次跳变并按脚本默认初值 0.5，起始面积还要另加 $8.5\times0.5$，也不会得到 89。这里仅指出**原论文插图与台阶运算不合**；没有 Google 的逐轮预测和评分记录，不能说其 49.8 也用了这个图示算法。

### 覆盖率、排名与还没对齐的条件

[Google 报告第 2、6 页](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-model-evaluation.pdf#page=6)说明只取 WEB、EGO；其他部分因合规限制省略，文本问题合成为语音，送入生产 API。[原论文表 1](https://arxiv.org/pdf/2507.09313v2#page=6)可验证：

- 两组回复轮数为 1,328 + 1,575 = 2,903；全表另有 500 和 107 轮。2,903/3,510 = **82.71%**。
- 按视频数却是 (500+326)/1,377 ≈ **60.0%**，按问题样例数是 826/1,427 ≈ **57.9%**。82.7% 指**标注回复轮**。连选中两组的平均回复窗口也分别约 5.51 和 29.20 秒，绝不能把它们视为同一秒数门槛下的答题准确率。

图内 4 Live High 为 49.8，[TML-Interaction-Small 原报告](https://thinkingmachines.ai/blog/interaction-models/)为 33.5，[Higgs Realtime Duplex 原报告](https://www.boson.ai/blog/higgs-realtime-duplex)为 31.9。TML 说明问题先合成音频，留出两秒，视频静音，有字幕则嵌入画面，按轮计分。Google 只说明输入做法相近；未确认三家严格使用同一组视频、原声处理、等待时长、字幕、裁判版本及时间戳规则。另两项是引用，不是 Google 在同一次实验中重跑。

也不必因为删过部分就自动否定差距。**条件性下界**：若 49.8 是这 2,903 轮的等轮权平均，补回其余 607 轮且全部计零，按同一规则的全表仍有 $49.8\times2903/3510\approx41.2$ 分。若两个外部数是同协议全表分，这一种漏集效应单独还不足以抹掉领先。这个推论依赖等轮权及其余协议一致，不能替代缺失的同条件实测，41.2 也不是作者发布的另一个结果。

## 十二、从榜单回到耳机：谁真的坐在另一端？

最容易漏掉的对照，是用**该闭嘴时能否不说话**检查首音的意义。AA 另有基于 Full Duplex Bench v1 和 v1.5 子集的 [Conversational Dynamics](https://artificialanalysis.ai/methodology/speech-to-speech-benchmarking)，测停顿、换人、打断和附和。它不在发布稿的三张对话图里，以下是同一次 [AA 榜单](https://artificialanalysis.ai/speech-to-speech)核读时的 `fdbScoresDetail`，作为独立指标补看，不是对发布的实验追加同批样本。

| 配置 | 对方停顿时不抢话 | 合适时接话 | 被打断后正确处理 | 对方只是附和时继续 | 四项均值 |
|---|---:|---:|---:|---:|---:|
| 3.8 Live | 97.81% | 98.32% | 97.50% | 90.82% | 96.11% |
| 3.8 Extended High | 97.81% | 98.32% | 91.00% | 80.61% | 91.94% |
| 4 Live High | 97.08% | 100.00% | 95.50% | 89.80% | 95.59% |

4 Live 的四项未舍入值简单平均为 95.594%，与榜单 95.6% 对得上。它相对旧扩展版上升约 3.66 个百分点，**相对旧普通版反而低约 0.52 个百分点**。同一新模型可以既更早发声、又没有在所有对话习惯上超过旧版。缺少每一项的有效题数、配对关系和不确定性，不能宣称 0.52 个点的差异稳定；也不能把接话子集的 100% 当成从不打断真人。

[AA 的 Speech Agent Arena 方法](https://artificialanalysis.ai/methodology/speech-to-speech-benchmarking)才引入真人参与者：一轮给一个场景，参与者分别与两个隐藏系统对话，最后必须二选一。35 个场景中 15 个需要工具，20 个不需要。偏好分另算；任务成功率查符合条件的最终工具调用，分母是成功加模型失败，排除参与者偏离与不可核验项。[摘要表](https://artificialanalysis.ai/speech-to-speech)中 4 Live High 的 **90.7%** 属于这项任务成功率。它不是 79.6% 的人工复现，更不是“90.7% 的人觉得它比之前快”。发表偏好结果所要求的至少 100 次出场和置信区间半宽门槛，也不是这款模型的独立受试者人数。此处没有取得按模型拆分的唯一人数、设备与地域构成。

### 发布渠道不是测试硬件

[发布稿后半](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)说明了更多预设声音、回声处理、实时视觉辅助，以及 Gemini 应用、Search Live、Antigravity、Translate、Meet 和眼镜等落地方向。Aira 仍是与人工服务并行的原型测试；桌面环境中某些动作仍要点击确认。产品演示、合作方陈述和 2,000 多种声音的可选规模，都没有提供跨手机、蓝牙耳机、免提扬声器、眼镜、会议链路的延迟分布。特别是“减少回声造成的重复翻译”，上述六项里没有一项直接给出自我重译次数、设备距离条件或音量变化下的对照。

**窗口也有三种。** [会话管理文档](https://ai.google.dev/gemini-api/docs/live-api/session-management)描述普通 Live 在不压缩上下文时的音频会话约 15 分钟、音视频约 2 分钟，单条对话 WebSocket 连接约 10 分钟；续接和上下文压缩会改变能维持多久。专用 [Live Translate 型号页](https://ai.google.dev/gemini-api/docs/models/gemini-4-live-translate)列出最长 60 分钟会话、客户端无输入 120 秒超时。它们分别是上下文、连接和会话约束，不能拿来判定 AA 的 40 分钟任务上限实际跑到了哪里，也不能视为做过一小时连续翻译稳定性实验。

另有一处版本边界：[模型卡](https://deepmind.google/models/model-cards/gemini-4-audio/)和[产品页](https://deepmind.google/models/gemini-audio/live-dialogue/)把 Live Translate 也列为输入约 128K、输出约 64K token；上面的专用 API 型号页则列 16,384 和 32,768。没有找到两组数字如何映射的解释，可能对应不同层次的限制。评价当次延迟不需要挑一组硬套，做长会话容量判断时应另核目标接口的具体版本。模型卡还明示可能偶发缓慢或超时，均值不构成服务保证。

## 十三、如果只允许补一张表，我会要“到时办对”的曲线

把开头的读书会需求改写成一个能判定的事件：到第 $t$ 秒，助手有没有告诉我经核实的正确时间，提醒记录是否也已经改对？若只问前半句，最关心的是信息时间；若明确授权改提醒，最终状态就不能省。

**为什么不能用现有数字拼？** 先做一个比现实更有利的假设：同样 100 个请求上，80 个很快开口，80 个最终成功。二者可以完全重合，也可以只有 60 个重合，因为交集最少为 $80+80-100$。即使重合的 80 个全部最后都成功，也不知道它们是不是拖了五分钟才成功。手里的真实数据还更弱：0.39 是时间均值，不是按时比例；79.6% 又来自另一批任务。二者既不能相乘，也不能从中求出“半秒内给出正确结果的概率”。

下面是读者建议的补测设计，不是已执行的实验。对同一组获准的合成日程任务，固定起点为用户说完**最后一个改变任务要求的词**，把接下来每个时间戳放在同一条时轴上：

| 记什么 | 有效事件 | 为什么值得单列 |
|---|---|---|
| 首音 | 同时记录服务侧首音与客户端实际播出 | 分开服务时间与传输、解码、播放等待 |
| 第一个有效答复 | 听者第一次取得正确且未被后续撤回的关键信息 | “好的”和未核实的猜测不能抢先得分 |
| 目标完成 | 权威状态与最终要求一致，并收到正确的完成说明 | 防止“说对了但没办”和“办对了却说错”混在一起 |
| 失败或中断 | 记录无输出、超时、错误状态、用户纠正、无需再答及无效试验 | 先定义纳入条件，不因没有可用延迟而删掉失败 |

对有明确终态的 $N$ 个合格请求，预先规定第一次完整、正确且最终未被推翻的完成时间为 $T_i$，到观察截止仍未完成的在该窗口内不记成功。报告

$$
F(t)=\frac{\#\{i:\text{任务 }i\text{ 核验通过且 }T_i\le t\}}{N}.
$$

例如读出 2 秒、10 秒和截止时刻的值；同时列首音、首个有效答复的 P50/P95、未出声比例、最终失败率。只给成功样本的耗时会奖励提前放弃难题的系统。若按总体计到截止只有 80% 成功，那么“95% 请求都成功所需时间”在该窗口里根本没观察到，不能拿成功者内部的 P95 代替。

真正能区分机制的对照是让同一模型和同一任务面对相同的预设查询等待，分别允许与不允许先行口头更新，再与不同思考档位对比。若只有首音曲线前移，而正确答复和 $F(t)$ 不动，收益主要是减少沉默；若正确内容也更早到，才有证据说明信息等待缩短；若截止时曲线更高，再谈解决率改善。需要同时报告用户改口、静音停顿和设备条件，避免把更激进的接话阈值算成模型推理加速。

对同传则不应强加“任务完成”的单一终点。更有解释力的是同一段材料的**关键意思到达曲线**：按语言方向和原始录音分组，列首段、中段、末段的词滞后分位数，再单列日期、数量、否定词的正确传达率、漏译和尾句译完时间。分段出自同一演讲时，统计不确定性宜按录音或说话者成组处理，不能把成千上万的词当成独立听者。起步更早、词滞后更高，可能来自更谨慎的语序等待、译文长度或对齐误差；有了这张表才有条件区分。

## 十四、哪些话可以带走，哪些仍需原始记录

**可以引用的对话结论。** 在 Google 2026 年 12 月的[发布快照](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-model-evaluation.pdf#page=3)中，高思考档的平均首音为 0.39 秒；相对 3.8 扩展高思考档，首音缩短约 71%，[另一项英语模拟任务](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/A2A_Gemini_4_Live__benchmark__Ta.height-605.format-webp.webp)的通过率从 65.1% 升至 79.6%。这是同一档名下两项表现改善，没有联合测得正确答复延迟。AA 滚动榜的独立复算支持方向，不完全重现数字。

**可以引用的同传结论。** 在[五系统自动评测](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf#page=3)中，4 Live Translate 起步最快，翻译质量分第二；与旧代相比，起步与译意分改善的同时，平均词滞后增加。若主要需求是跟住长报告的数字和结论，我会先要持续滞后和漏译的分组记录，而不是用最早出声选型。

**可以引用的主动交互结论。** [OmniInteract](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/A2A_Gemini_4_Live__benchmark__Om.width-1200.format-webp.webp)和 [ProactiveVideoQA](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/A2A_Gemini_4_Live__benchmark__Pr.width-1200.format-webp.webp)比首音计时更接近“在合适的时候给有用内容”。两个已展示的分数都高于各自图中的对照；前者缺本家评分明细，后者只测特定子集且跨团队协议未完全对齐。不能推成设备上的实时提醒可靠率。

**复核入口与范围。** 逐段核读了[原发布](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/)、[模型卡](https://deepmind.google/models/model-cards/gemini-4-audio/)、两份评测报告及发布中的八幅定量图；以上 PDF 页码含封面。对 [AA 方法及版本史](https://artificialanalysis.ai/methodology/speech-to-speech-benchmarking)、[滚动榜单](https://artificialanalysis.ai/speech-to-speech)、Sierra v2 的冻结任务说明、两项视频基准的计分式和公开汇总、三种翻译材料的源方说明作定向核读。查滚动榜时按模型全名定位，分开看 `bbaScore`、`timeToFirstAudioSeconds`、`tauVoiceV1`、`tauVoiceV2.byDomain` 和 `fdbScoresDetail`，保留查阅日期；网页列名和图表数据不一定同步。两份主评测 PDF 的文件指纹如下，供辨别后续是否换版：

- [Gemini 4 Live，6 页](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-model-evaluation.pdf) · SHA-256：`77f892ee97ffe09e9a317b06753841e48d8255f62569752e44250179ddc04e0c`
- [Gemini 4 Live Translate，5 页](https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf) · SHA-256：`2d9289acc91ffcbbb1ab7a617147d3c2fa0b77f5b0288359c84fc9bffec01d75`

未取得逐请求计时、逐任务判分、分语言对输出、对齐日志和设备端记录。没有拨打电话、运行模型、采集或合成声音，也没有把演示当作听者研究。本文复算的是公开图表、页面分项与明示计分规则，不是一次独立跑分。
