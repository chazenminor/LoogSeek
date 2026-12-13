# Introducing the Realtime API / “能打断”的语音助手到底改变了什么？

> ID: MK-20261213-LR-288 | Version: v2.0 | Created: 2026-12-13
>
> 历史索引 #17 · OpenAI · 2024-10-01 发布 · 2026-12-13 核读（北京时间）  
> [原文与四次更新](https://openai.com/index/introducing-the-realtime-api/) · [DevDay 2024](https://openai.com/devday/2024/) · [首发日参考客户端](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/README.md) · [首发日演示控制台](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/README.md)  
> 材料性质：开发者产品公测公告及配套工程样例。正文给出了接口能力、当时报价和伙伴案例，没有同任务端到端性能试验。以下把发布方陈述、可逐行检查的行为、条件推算和待验证命题分开。

你让助手查周二下午的课。它正在说“周二还有两个班，第一个在……”，你插话：“等等，我说的是周三。”它马上闭嘴。你接着问：“那刚才第二个呢？”

这里有两种很不同的失败。它可能记得自己**生成过**第二个班，于是误以为你也已听过详细介绍；也可能嘴上改成周三，屏幕上列出的仍是周二的结果。反过来，即使它只记住了恰好播到的那个字，也并不自动知道你刚才改的是日期、保留的是时段。

**Realtime 改变的是应用在一句话尚未讲完时可以做什么。** 开发者可以持续收发声音，用新的发言中止旧回答，把尚未播出的尾段从对话中裁掉，再接着处理下一轮。但服务器生成到哪里、设备播到哪里、双方确认了什么、外部系统做过什么，是四份可能不同的记录。一次成功的打断，需要让它们重新对齐。

**快速跳转**　[01 首发](#launch) · [02 三种架构](#paths) · [03 录音分块](#capture) · [04 打断事件链](#events) · [05 播放位置](#offset) · [06 分钟价](#prices) · [07 两轮账本](#billing) · [08 延迟和人类基线](#latency) · [09 两条影片](#demos) · [10 动作与责任](#actions) · [11 后续版本](#versions) · [12 怎样验证](#tests) · [13 复核卡](#cards)

<a id="launch"></a>

## 01｜先把首页的四层时间拆开

站在 2024 年 10 月 1 日读这篇稿，首先会遇到一个时态问题。开头把 Realtime 与 Chat Completions 的音频能力并列介绍，下一段却说后者还要再等。要判断哪天真能用，得把[开头和可用性段落](https://openai.com/index/introducing-the-realtime-api/#availability-and-pricing)与[API 变更记录的 October, 2024 条目](https://developers.openai.com/api/docs/changelog)对读。

| 当时的问题 | 能确认的事实 | 边界 |
|---|---|---|
| 哪一项从当天开始开放？ | 面向付费开发者逐步开放 Realtime 公测，使用持久 WebSocket；正文称模型为 `gpt-4o-realtime-preview` | “开始开放”不保证每个账户当天已用上；不是正式版 |
| 另一个接口呢？ | `gpt-4o-audio-preview` 的 Chat Completions 音频输入输出在 **10 月 17 日**才被标为已发布。变更记录称底层模型与 Realtime 相同 | 不同接口可以使用同一底层模型，不能因此假定流式交互、上下文管理或时延相同 |
| 有几个声音？ | 发布正文说有 6 种预设音色；10 月 30 日的更新另说新增 5 种 | 这是两次公告的口径，不是对首日账户逐个核验的清单，不能直接推算某时点可选 11 种 |
| 能承载多少对话？ | 文末给 Tier 5 约 100 个同时会话，Tier 1–4 更低 | 单位是并发会话，不是每秒请求数、每分钟词元数或每台机器的吞吐量 |

首日有两个容易错过的细节。第一，[参考代码的连接默认值](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/api.js#L54-L59)明确写有日期后缀 `gpt-4o-realtime-preview-2024-10-01`。这是定位历史模型的好办法，比拿后来会移动的别名反查规格可靠。第二，[客户端类型注释](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L34-L43)只列 `alloy`、`shimmer`、`echo` 三个名字；[更新配置的实现](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L485-L509)却只是给字段赋值，没有按三项白名单验证。这足以提醒我们别把注释当服务端可用性测试，也不足以反驳正文的六种说法。首日各账户实际能成功调用几种，仍未决。

[Getting started](https://openai.com/index/introducing-the-realtime-api/#getting-started) 说的是未来几天内的 Playground、当时的文档及参考客户端。[What’s next](https://openai.com/index/introducing-the-realtime-api/#whats-next) 里，更多视觉模态、提高限额、Python 与 Node.js 官方 SDK 支持、提示缓存和小模型都属于计划。尤其是缓存：[同日另一篇公告](https://openai.com/index/api-prompt-caching/)列出了若干受支持的模型，而 Realtime 自己的文章仍将它放在未来。不能把普通 GPT-4o 的优惠自动套给当日的实时会话。

<a id="paths"></a>

## 02｜为什么少接两个模型，仍然可能不像在交谈？

[How it works](https://openai.com/index/introducing-the-realtime-api/#how-it-works) 先谈声音信息，再谈等待时间，最后才谈打断和函数调用。把这几种变化都归为“模型更快”，会丢掉文章最有意思的设计取舍。

| 路径 | 应用必须交接什么 | 解决的瓶颈 | 不能据此断言 |
|---|---|---|---|
| 识别 → 文本推理 → 合成 | 典型做法是先让 Whisper 一类模型听写，再把文字交给语言模型，最后合成语音 | 中间文本可查看、可改，组件可替换 | 不是所有串联方案都必须等到整句话结束；各段也能流式执行 |
| Chat Completions 音频 | 把音频或文字作为请求，取回音频、文字或两者 | 把跨模型编排从应用侧移走 | 原文仍称这种交互慢于人类谈话；没有给按相同起止点测出的差值 |
| 首发 Realtime | 同一连接里持续收发音频及控制消息，并可调用外部函数 | 应用能在旧输出还没播完时接收新输入、改变输出进程 | 一次接入不等于一个网络包、一次模型响应或只结一次账 |

**表征问题。** 假设两段声音的文字都被规整成“周三”，一段是在怀疑，另一段是在纠正。记声音为 $x$，听写结果为 $T(x)$。若上下文相同且 $T(x_1)=T(x_2)$，只读这份文字的后续模型看到相同输入，就不能根据已丢失的声学线索系统性地区分两者。把声音交给同一模型保留了利用差别的机会。它有没有用、用得对不对，是另一个实验问题。能传递语调标记或声学特征的串联系统，也不满足这个反例的前提。

**时间问题。** 识别、推理、合成若必须逐段等完，串行等待会累积。改成边听边处理、边生成边播，部分工作可以在对方说话时完成。传输能重叠，不保证系统知道该何时开口。把一句里的犹豫当句尾，就会得到更快却更爱抢话的助手。

**状态问题。** 现在的[官方会话示意图](https://developers.openai.com/api/docs/guides/realtime-conversations#realtime-speech-to-speech-sessions)恰好画了另一个改口例子：[原图](https://openaidevs.retool.com/api/file/11fe71d2-611e-4a26-a587-881719a90e56)左边是输入缓冲，中间是按条目排列的对话，右边是已结束与进行中的两次响应。图中用户问 Washington 的时间，助手按首都作答，用户再说指的是州。第二条助手消息部分着色，示意内容还在形成。图里没有横向时间刻度，也没有扬声器回执。它能解释为什么需要管理条目，却不能证明用户在首句的哪一刻打断，甚至不能证明发生过语音重叠。

回看[2024 年 5 月的 GPT-4o 介绍](https://openai.com/index/hello-gpt-4o/)，作者确实主张跨文本、视觉和音频训练一个端到端网络。这个模型层主张与十月接口层主张相容，但“一个模型”不排斥客户端为字幕另开识别。十月控制台[明确请求 `whisper-1` 输入转写](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/pages/ConsolePage.tsx#L368-L379)；参考客户端[默认并不开启](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L197-L215)，还[处理转写先于条目创建到达的情况](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/conversation.js#L103-L120)。看到文字记录，不能反推语音模型一定先等这份文字再作答。

<a id="capture"></a>

## 03｜第一处复算：插话已经开始，服务器什么时候才有机会听见？

要检验“自动处理打断”，先别看服务器。一个反直觉的限制发生在声音离开浏览器之前。

这里固定 GitHub 提交记录标为 10 月 1 日的两个版本：[Reference Client，50e43b9](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/README.md#L1-L12) 和 [Realtime Console，977a1d6](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/README.md#L48-L64)。[控制台入口](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/pages/ConsolePage.tsx#L13-L15)引用的是仓库内附的客户端，不是今天安装的包。逐字节比对后，内附的 `client.js` 与 `conversation.js` 和前一仓库的相应文件各自相同。下面可以交替按两边的行号追踪，**不能当成两个团队独立复现**。

### 8192 是样本数，还是字节数？

[控制台 README 第 275–287 行](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/README.md#L275-L287)把默认回调块写成 8192 个样本。若按每秒 24,000 个样本直算，就会以为攒满一块要约 341 毫秒。按实际数据流走一遍，结果只有一半。

| 追踪位置 | 决定单位的动作 |
|---|---|
| [控制台初始化](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/pages/ConsolePage.tsx#L74-L79)及[自动模式录音](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/pages/ConsolePage.tsx#L254-L265) | 录音器和播放器都显式设为 24,000 Hz；回调取单声道 `data.mono`，没传第二个分块参数 |
| [输入音频处理器](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/worklets/audio_processor.js#L79-L90)、[发出音频块](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/worklets/audio_processor.js#L145-L156) | 把每个浮点样本写成一个 16 位整数，单声道缓冲每个采样时刻占 **2 字节** |
| [录音器默认参数](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/wav_recorder.js#L428-L451)及[回调条件](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/wav_recorder.js#L334-L357) | 默认阈值确为 8192，比较量却是 `mono.byteLength`；达到或超过就交出整块并清空累积缓冲 |
| [合并缓冲](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/wav_packer.js#L38-L44)与[客户端追加输入](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L576-L587) | 合并时按字节相加；之后才为发送而编码。阈值不数编码后的字符，更不数模型词元 |

**读者复算。** 对这份实现的单声道 PCM16，恰好到阈值是 $8192/2=4096$ 个样本，对应 $4096/24000\approx0.17067$ 秒的音频。如果每个底层小块恰好有 128 个样本，那是 32 个小块。这里的 128 是举例的输入粒度，结论 4096 则直接来自字节比较。

这 **170.7 毫秒是音频长度**。在连续匀速输入、刚好凑整且忽略调度时，插话靠近块尾，第一段包含插话的音频很快就能发走；插话刚过块首，则要等近一整块。只有额外假设起点在块内均匀，平均剩余等待才约 85.3 毫秒。这不是实测平均数。[录音开始时](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/worklets/audio_processor.js#L173-L202)还可能略过起始的全零样本，跨阈值时可能整块多交，手动模式[暂停时会提交余量](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/wav_recorder.js#L413-L425)。因此不能拿 170.7 当端到端下限，更不能当所有 WebSocket 客户端的固定开销。

这个例子揭示了一个可检验的差别：如果插话时刻相对发送分块的位置能改变停声速度，而模型和服务器配置没变，那么仅对比模型推理时间就解释不了体验。

<a id="events"></a>

## 04｜服务器说“检测到发言”，距离扬声器安静还有几步？

### 先分清谁在划分一句话

[控制台的手动和自动分支](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/pages/ConsolePage.tsx#L227-L267)让同一个模型有两种交谈方式。按住说话时，应用先尝试打断本地播放，取得有效轨道才通知客户端取消；松开时暂停录音，再创建响应。参考客户端在[手动模式有非空输入时](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L589-L603)，先提交输入缓冲，再要求生成回答。换成语音活动检测（VAD）后，控制台持续发送录音块，让服务端判断发言边界。

首发代码的一个陷阱是[同一屏上的两组初值](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L197-L221)。默认会话里 `turn_detection` 为空；另一个名为 `defaultServerVadConfig` 的对象写有 0.5 的阈值、300 毫秒的前置保留和 200 毫秒的静音时长。控制台切换自动模式时只传类型 `server_vad`，[更新函数](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L505-L510)直接赋值。仅凭这个对象，不能说这次连接必然使用了这三个数。

即便静音时长真设为 200 毫秒，它也关系到“何时认为说**完**了”，不是“有人开始插话多久后停**播**”。前置保留则是取回起点前一段声音，避免吃掉开头，并非强制让下一轮多等 300 毫秒。今天[语音检测文档](https://developers.openai.com/api/docs/guides/realtime-vad)还区分按静音切段与按语义估计是否说完，并能分别控制自动响应和打断。这些是理解问题的后续参照，不能倒填进 2024 年的客户端。

### 沿一条自动模式路径逐跳核对

设助手的一条语音消息编号为 A。已收到的音频比已播出的多。此时用户再次开口。

| 位置与对象 | 首日样例的实际行为 | 事件尚未证明什么 |
|---|---|---|
| ① 服务器 → 客户端库 | [底层按事件名分发](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/api.js#L171-L180)。库收到 `input_audio_buffer.speech_started` 后，[触发内部事件 `conversation.interrupted`](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L318-L328) | 前缀 `server.` 属于库的分发命名；后者不是扬声器发来的确认。该分支甚至不先检查有没有助手正在说话 |
| ② 客户端库 → 页面 | [页面监听器](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/pages/ConsolePage.tsx#L469-L480)调用播放器 `interrupt()`；正常收到音频增量时以消息 `item.id` 作播放轨道标识 | 开始了一次异步请求，不等于已有一条有效的待裁剪轨道；检测到声音也不等于用户有意改口 |
| ③ 页面 → 播放器 | [播放器](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/wav_stream_player.js#L129-L157)若没有流直接返回空，否则向音频处理线程询问轨道和偏移，并记下要中止的轨道；[后来的同轨道数据](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/wav_stream_player.js#L103-L121)会被忽略 | 这里拿的是应用内部计数，不是硬件回环测量，更不是听者确认 |
| ④ 播放器 → 客户端库 | 有轨道才走 [`cancelResponse(id, sampleCount)`](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L613-L641)。对有效助手音频，先发 `response.cancel`，再按消息 ID、音频内容序号和截止毫秒发 `conversation.item.truncate` | 取消生成与裁剪历史是两条消息。这个库函数若直接以无 ID 形式调用，只发取消；页面在无轨道分支则连这个函数也不调 |
| ⑤ 服务端回告 → 本地对话 | [库注册裁剪回告](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L330-L349)，[对话对象](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/conversation.js#L77-L89)收到 `conversation.item.truncated` 后切短本地 `formatted.audio`，并把 `formatted.transcript` 清空 | 不是返回逐字对齐的已播字幕，不是擦除所有原始字段，也不是撤销一个外部动作 |

第①步最容易被误统计。因为它由检测到发言直接触发，一次正常轮替也可能产生名为“被打断”的内部通知。若把它的次数直接当成打断成功数，连“旧语音当时在不在播”这个必要条件都没有检查。

### 服务端已经答完时，取消还能解决问题吗？

假设服务器早已生成完三秒钟的语音，客户端只放了不到一秒。这时没有正在运行的旧生成可取消，但本地仍可能再说两秒。反过来，只关扬声器而不修整历史，模型下一轮可能沿用那两秒里才出现的内容。**生成还在继续时，要停生成；有声音积压时，要清播放队列；对话里有用户没听到的内容时，要裁剪历史。** 三者处理的不是同一种状态。

[现在的官方中断说明](https://developers.openai.com/api/docs/guides/realtime-conversations#interruption-and-truncation)把责任写得更直接：在 VAD 确实中断活跃响应时，后端取消它，并通过状态为 `cancelled` 的 `response.done` 报告；WebSocket 应用不应等这份回告才停播或发裁剪。WebRTC 与 SIP 的服务端则管理输出缓冲并自动处理未播放部分。后端掌握缓冲进度仍不等于知道人听懂了什么。今天文档用 `response.output_audio.delta`，首日样例用 `response.audio.delta`，两版不能拼成一段首发时的网络实录。

<a id="offset"></a>

## 05｜第二处复算：浏览器输出了 800 毫秒，为什么可能只回报 794？

[首日 README](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/README.md#L258-L272)把调用者提供的样本数解释为听者已经听到的量。这个语义目标合理，但怎样得到这个数？有一处细节，甚至不必讨论蓝牙耳机延迟就能看出两者未必相等。

**以下是沿固定代码构造的条件反例，不是实测故障。** 假定全新播放流，只写同一条有效的轨道 A；事先已送入足够多的数据，处理过程中没有空队列、换轨或重采样。每次向输出通道完整写出 128 个样本；恰好在第 150 块之后、下一块之前处理打断消息。用控制台指定的 24 kHz，而不是播放器类在未传参时的 44.1 kHz。

1. [输出处理器第 7–11 行](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/worklets/stream_processor.js#L7-L11)建第一个 128 样本缓冲时，轨道号是 `null`。[第 45–58 行](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/worklets/stream_processor.js#L45-L58)在块满后先把当前对象入队，才给**下一块**写上轨道号 A。因此首块含有 A 的音频，却没有 A 的标识。
2. [第 61–79 行](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/worklets/stream_processor.js#L61-L79)把块写到输出通道，但只有轨道号非空才增加该轨道的计数。150 块共 $150\times128=19{,}200$ 个样本，即 800 毫秒；A 名下只有 $149\times128=19{,}072$ 个样本。
3. [第 23–37 行](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/worklets/stream_processor.js#L23-L37)按正在写入的轨道查询计数，回传偏移，再标记中断。此例的写入轨道仍是 A。下一次处理输出时走停止分支，随后[播放器接到停止通知才断开节点](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/wav_stream_player.js#L76-L93)。
4. [客户端换算](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L629-L640)采用[每秒 24,000 样本](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/conversation.js#L17-L20)，截止位置向下取整为 $\lfloor19{,}072\times1000/24{,}000\rfloor=794$ 毫秒。若服务器按此值回告，[本地格式化音频](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/conversation.js#L77-L89)保留前 $794\times24=19{,}056$ 个样本。

因此，输出通道与本地裁剪位置在此构造中相差 **144 个样本，即 6 毫秒**。其中 128 来自首块的轨道归属，16 来自整毫秒取整。仅取整本身造成的损失不到一毫秒。若每一块都有正确标识，同样的 150 块恰好会报 800 毫秒。

这不是“Realtime 打断需要 6 毫秒”，也不是说所有客户端恒少记 6 毫秒。我们只证明，在这个公开样例的特定初态下，连输出通道写入量和按轨道上报的位置都能不同；从缓冲计数到声卡出声、中间设备播放，再到听者听清并接受一个事实，还要跨越其他边界。将来换了播放器，即使偏移完全准确，用户在说话时恰好盖住了助手最后一个词，双方理解仍可能不同。

<a id="prices"></a>

## 06｜第三处复算：为什么说一分钟，比听一分钟贵四倍？

[首发价格段](https://openai.com/index/introducing-the-realtime-api/#availability-and-pricing)提供两套单位。按每百万词元（token）计，文字输入、输出分别是 5、20 美元，音频输入、输出分别是 100、200 美元。按音频时长粗估，用户输入约每分钟 0.06 美元，助手输出约每分钟 0.24 美元。原文预告另一音频接口同价。**这里的分钟指相应方向的音频长度，不是墙上时钟走过的通话分钟。**

用两组价格反推，能查出不同方向的时间分辨率：

| 原始方向 | 按报价倒算的音频词元数/分钟 | 平均词元数/秒 | 每个词元约对应 |
|---|---:|---:|---:|
| 用户新说入的一分钟 | 0.06 × 1,000,000 ÷ 100 = 600 | 10 | 100 ms |
| 助手新生成的一分钟 | 0.24 × 1,000,000 ÷ 200 = 1,200 | 20 | 50 ms |

输出每个音频词元贵两倍，同样时长又大约有两倍的词元，因此每分钟大约贵四倍。[后续费用指南的对话模型段](https://developers.openai.com/api/docs/guides/voice-latency-cost?voice-api=realtime#per-response-costs)也分别给用户消息和助手消息 100 与 50 毫秒的换算，并提醒特殊词元会引起小幅差异。**消息角色**决定这条近似的时间密度，**当前响应里算输入还是输出**决定价格。前一轮助手的音频若保留为下一轮输入，不能因为改按输入计费就把其词元数重新砍半。

把输入、输出的文字量记作 $T_i,T_o$，音频量记作 $A_i,A_o$，均为实际词元数。只按首发公测未折扣单价，一次响应的这四项成本，以美元计：

$$
C=\frac{5T_i+20T_o+100A_i+200A_o}{10^6}.
$$

只求**新产生音频**的粗略费用时，若 $u$ 为用户计入的语音秒数，$a$ 为本轮助手生成的语音秒数，则约为 $0.001u+0.004a$ 美元。例如：

| 构造的片段 | 仅新音频约合美元 | 为什么不是账单 |
|---|---:|---|
| 一分钟内用户说 20 秒、助手说 30 秒，另有 10 秒静音且未计入 | 0.140 | 暂不计文字、历史重用、转写等 |
| 一分钟内双方各说 30 秒 | 0.150 | 同样的一分钟，发言分配不同，费用就不同 |
| 输入、输出各 60 秒 | 0.300 | 合计两分钟的方向音频；两边是否重叠、墙钟经过多久，不能从这个数读出 |

今天的指南说，VAD 通常筛掉空输入，手工加入对话的空音频则另当别论；启用[输入转写](https://developers.openai.com/api/docs/guides/voice-latency-cost?voice-api=realtime#input-transcription-costs)还要另看转写模型和用量。不能把“保持连接”当作连续两路满负荷发言，亦不能假设打断后只为耳朵听见的部分付费。举例说，已生成三秒但只播了 0.8 秒，按首发输出音频报价，两者相差的 2.2 秒约值 0.0088 美元。**这是两个时长口径的差值**，不是查到一笔扣款，更不是裁剪退款规则。要结账，仍须看到相应响应的用量记录。

<a id="billing"></a>

## 07｜一段没再说过的声音，为什么下一轮又成了输入？

下列三件材料都出自[后续官方费用指南](https://developers.openai.com/api/docs/guides/voice-latency-cost?voice-api=realtime#realtime-api-costs)，不属于首发公告的原始实验，也不是同一个会话的连续截图。它们能检验上面的计算方法，不能重建某位开发者当年的真实账单。

### 7.1 两轮示意图：文字说 64，图上却是 65

打开[两轮对话原图](https://cdn.openai.com/API/docs/images/realtime-costs-turns.png)。左栏第一轮，右栏第二轮；白色大框内是本轮输入，框外绿色块是新生成的输出。读这张图的关键是找到**左边框外的绿色块如何进入右边框内**。下表按图上的分项重建，最后一列把图中用量按首发无缓存单价重新计算，供检查分母。

| 响应 | 文字输入 | 音频输入 | 输入合计 | 文字输出 | 音频输出 | 按首发价估算，美元 |
|---|---:|---:|---:|---:|---:|---:|
| 第一轮 | 100 | 20 | 120 | 10 | 20 | 0.006700 |
| 第二轮 | 100 + 10 = 110 | 20 + 20 + 25 = 65 | 175 | 35 | 30 | 0.013750 |

第一轮的输入费用为 0.002500，输出为 0.004200。第二轮输入费用为 0.007050，其中只有 0.002500 是新来的 25 个用户音频词元，另外 0.004550 来自已有内容；第二轮新输出为 0.006700。两轮合计 **0.020450 美元**。没有把旧回答再收一遍输出价；只是图中保留了它，下一次读取按输入计算。

紧贴这张图的正文把第二轮输入写成 110 个文字、**64 个音频**。110 + 64 = 174，不能同时满足图顶的 175 和图内三个音频块的和。图内分项与图顶相互吻合，所以这里按 65 计算。若改按正文，按首发价计算会少 0.000100 美元。这个差异只定位到**文图不一致**，没有证据说明结算系统少算一个词元，也不能把它解释成“正好有一个被缓存”。

### 7.2 另一份用量样例：这次的 64 是已缓存文字

同节给出的 `response.done` 示例里，输入是 119 文字 + 13 音频 = 132；输出是 30 文字 + 91 音频 = 121；合计 253。缓存明细里的 64 已经包含在 119 个文字输入中，缓存音频数为零。不能再加一次 64，也不能拿它去解释上图的音频数。

若用 10 月 30 日的缓存文字价 2.50 美元/百万，其他项沿用首发单价，可重算为：

$$
\frac{(119-64)\times5+64\times2.5+13\times100+30\times20+91\times200}{10^6}
=0.020535\ \text{USD}.
$$

不打折则是 0.020695 美元。这个例子中接近一半的输入词元命中缓存，整笔却只省约 0.77%，因为 91 个输出音频词元单独就值 0.018200 美元。**命中率不等于账单降幅**。这只是一份示例数据按历史价格重估，也不说明当时如此短的提示实际符合缓存条件。

### 7.3 Playground 截图：显示层和事件层未必用同一种加法

在同页[Playground 用量原图](https://cdn.openai.com/API/docs/images/realtime-playground-tokens.png)中，上行显示 2,908，下行 578。展开上行，音频两行是 64 和缓存 192，文字两行是 924 和缓存 1,728。四项相加 $64+192+924+1{,}728=2{,}908$。若把每个模态的首行当成已经含缓存的总数，缓存量会比总量还大。这张截图需要把四项相加才能对上总数，上一段的事件数据却要把缓存当子集。截图没有把 578 的输出模态展开，单凭这张图不能精确结算。

### 7.4 从两轮推广，为什么不能按平均每分钟直接乘时长？

设每轮都把固定指令 $s$、新用户内容 $u$ 以及此前所有回答送入模型；每次回答长度 $a$。此处三个量都以词元计，不再以秒计。假定没有丢弃、摘要、替换或窗口上限，每轮一次响应。第 $j$ 次的输入是 $s+ju+(j-1)a$。因此 $n$ 次累计：

$$
N_{\mathrm{in}}=ns+\frac{n(n+1)}{2}u+\frac{n(n-1)}{2}a.
$$

旧输出进入后续输入，才出现最后一项。上式是全保留假设下的输入**数量**，不是账单必然二次增长的定律。实际还要按模态、缓存是否命中和各自单价分组。一次函数调用也可能让一次人类问答对应多次响应。

这里有两个不同的“裁剪”。[上下文超长时的裁剪](https://developers.openai.com/api/docs/guides/voice-latency-cost?voice-api=realtime#truncation)从旧历史腾空间；[打断后的裁剪](https://developers.openai.com/api/docs/guides/realtime-conversations#interruption-and-truncation)去掉刚才没播完的尾巴。前者为容量，后者为共同语境。改变历史可能减少可复用的前缀，但后续指南只承诺尽力命中，无法从裁掉几秒倒推节省或损失多少缓存费。

<a id="latency"></a>

## 08｜320 毫秒是谁的成绩？“相当于人类”又比较了什么？

十月原文说低延迟，**没有报告这套公开 WebSocket 样例的端到端平均数、P95 或一条配对差值**。常被拿来补空的是早五个月的[《Hello GPT-4o》](https://openai.com/index/hello-gpt-4o/)。那篇给 GPT-4o 回应音频输入的最低值 232 毫秒、平均值 320 毫秒，也给旧 ChatGPT Voice Mode 搭配 GPT-3.5、GPT-4 时的平均延迟 2.8 秒、5.4 秒。模型、产品、测试链路与十月公测客户端不自动相同。不能把 5.4 秒除以 0.32 秒写成“这次 API 提速约 17 倍”，也不能把最低值当作多数用户能得到的时间。

五月稿“人类反应时间”的链接值得打开。它指向 [Stivers 等，PNAS 2009，图 1–2 及 Data and Methods](https://www.pnas.org/doi/10.1073/pnas.0903616106)。研究从十种语言、101 场自然交谈取材，比较的是功能上可按“是或否”回答的问题。**问题结束到回应启动**的时间差可以为负，因为双方会重叠说话；点头等手势也能构成回应的开始。研究用 10 毫秒步长标注，舍入到 100 毫秒。图 1 横轴是带符号的轮替间隔，纵轴是相应轮替占比；总体众数 0、中位数 +100 毫秒。图 2 比较各语种的均值，误差线是正负一个标准差；全数据均值 +208 毫秒。

这不是从“人听完最后一个音”到“人讲出有用答案”的统一语音计时器。一个人可以在问题结束前开始点头，语音应用可以先说“嗯”再等查询结果。把 320 与 208 相减得 112 毫秒，在算术上没错，却不能称为机器比人多花的思考时间。还有一层选择：不是每个自然问题都有可标注的回应，不能把整批原始问题数当成有效时间差的分母。

若要把延迟写成可复查的工程结果，至少分别报以下四种间隔。兼有服务端日志和本地日志时，必须校准时钟，或在同一端取差；[首日客户端事件记录](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L251-L268)在本地分发事件时记录时间，不能直接当成服务器内部生成的时间。

| 问题 | 起点 → 终点 | 防止哪个误读 |
|---|---|---|
| 它接话快吗？ | 用户实际话尾 → 设备首次输出新回答的可听声音 | 第一包可能还要排队；若抢话，保留负间隔 |
| 它交付答案快吗？ | 同一话尾 → 设备首次播到足以判断答案的内容 | “我帮你看看”不等于报出课程时间 |
| 它让出话筒快吗？ | 用户明确插话的声学起点 → 设备最后一个旧回答声音 | `speech_started` 之前的上行与识别等待，和之后的设备余音都要算 |
| 它改对了多快？ | 用户完成纠正 → 任务结果首次符合新旧约束，并在观察窗内不再被旧结果覆盖 | 没改对的案例要单列；不能只在成功者里算一个漂亮的均值 |

<a id="demos"></a>

## 09｜两段客户影片展示了两种不同的证据

[原文的合作伙伴段落](https://openai.com/index/introducing-the-realtime-api/#powering-customer-support-agents-language-learning-assistants-and-more)明确说这是在少数伙伴中边开发边收集反馈。正文没有定量性能图表，橙色封面没有时间轴或采样标尺，不能当频谱分析。真正可追索的是两条嵌入影片；[DevDay 页面](https://openai.com/devday/2024/)也把它们列为开发者故事，不能重复算作另外两次验证。

### Speak：准确讲解一个音，不等于识别出了某个人读错的音

[Speak 影片](https://player.vimeo.com/video/1014803163?h=e73738c5cd)长约 2 分 08 秒。核对了播放器的 120 幅预览画面和上传者提供的 28 条英文字幕。以下是字幕时间，不是端点检测日志。

- **00:01–00:18、00:25–00:33。** 联合创始人兼 CTO Andrew Hsu 回顾早期技术离设想还有多远。这是开发者对可行性的判断，尚未指定可量化的课堂目标。
- **00:39–01:11。** 他一面强调接口和示例降低入门门槛，一面说自己的产品有相当多定制集成。两句话不矛盾：接通声音与设计一堂好课，是两项工作。
- **01:14–01:35。** 角色扮演被介绍为基于该接口的新功能。主张是能利用纯转写以外的信息，适合追问语音证据的独立贡献。
- **01:38.490–01:47.250。** 手机演示段，字幕出现西语 `baño` 的 ñ 发音提示、英语类比和再试请求。可确认的是影片呈现了针对这个词的教学反馈；字幕没有给出足以复核学习者原发音偏差的音素标注。

为什么这还不是“模型听出了错误”的强证据？把该词交给一个只读文字的西语教师，也可能得到同样的常见难点提示。更有辨别力的对照是让**目标词、文字转写和题目相同**，只让实际发音分别正确、错在 ñ、错在另一个音。看反馈是否跟随错处改变，同时统计正确发音反被纠正的比例。即使诊断准确，能不能迁移到没练过的词，还要延迟复测。这两项结果原文均未给出。

### Healthify：界面变了，背后是哪条链路变了？

[Healthify 影片](https://player.vimeo.com/video/1014799468?h=ae110f3d29)约 2 分 11 秒。本次能核对的是播放器提供的 120 幅顺序预览画面和部分画面内嵌字幕。播放器列有英语字幕轨，但这次读取该轨返回 404，播放器也未能连续载入；没有据此补写访谈原话。下述编号从 1 开始，从左至右逐行数，便于复核画面顺序，无意把预览图当逐帧计时证据。

| 预览位置 | 可以看见的内容 | 不能从画面确认的事 |
|---|---|---|
| 约第 52–56 幅 | Playground 的函数区域、添加函数的界面和定义窗口 | 不能据此判断稍后演示具体调用了哪个函数，或其结果是否来自实时外部数据 |
| 约第 75–89 幅 | 镜头转向桌上的手机，出现波形、询问用餐选择的内嵌字幕和列表卡片 | 卡片出现不等于知道后端查询何时完成，界面变化也不是音频回执 |
| 约第 90–103 幅 | 说话者补充快到下午一点、即将离开 Mission Bay、想找附近选择，要求别的主意；镜头回到手机 | 有补充条件的迹象，不足以证明当时旧声音尚未播完，或所有旧建议都被正确替换 |

文章另说 AI 教练 Ria 的服务在需要时有真人营养师参与。这描述的是服务组织方式。影片中的一次建议变化不是一次有记录的人工接手，更不能据此计算正确转介率或用户健康结果。两条影片都没提供原始双轨时钟、全部尝试次数和失败片段；本次没有按音轨听评发音或声学延迟。

<a id="actions"></a>

## 10｜说到一半能撤回，已经做过的事呢？

[原文举的例子](https://openai.com/index/introducing-the-realtime-api/#how-it-works)横跨查询资料与代为下单。两者都能用函数调用表达，但“返回一条记录”和“改变一条记录”对打断的要求不同。

看[参考客户端的工具分支](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L291-L316)：库取出函数参数，交给应用注册的处理器；处理器完成后，把相应调用编号和结果作为新条目写回，再发起响应。[触发位置](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L354-L361)是输出条目完成的回调。对照前面的音频裁剪代码，那里只有助手消息的标识、内容序号和截止时间。**它没有拿这些参数通知外部应用把任务恢复到先前状态。** 这只能判定所读的样例路径，不是说任何应用都做不到撤回。

回到选课例子，可以把事故复原得更具体：

| 事件顺序（构造） | 应该核对的事实 |
|---|---|
| 第一次按周二查询；用户听到一半改成周三 | 已经说出口的周二不是应该从所有记录里抹掉的词。要保留它被纠正的关系 |
| 周三的查询先返回；周二的查询晚到 | 若只按到达顺序刷新列表，最后显示的可能又是周二。此时音频中断与语音理解完全可以都成功 |
| 若在改口前已完成登记，而不只是查询 | 原登记是否仍有效，要看独立的业务记录。仅凭助手说“已改好”不能认定成功 |

原文在[接入部分](https://openai.com/index/introducing-the-realtime-api/#getting-started)点出 LiveKit、Agora 的回声消除、重连、声音隔离等组件，以及 Twilio 的电话接入。这个安排也说明，声音链路有大量工作位于应用或通信服务一侧。麦克风收回的助手声音是否被误当作用户开口，与模型能否听懂“周三”是两种问题。单独写一句“支持 WebSocket”，回答不了前者。

[安全与隐私段](https://openai.com/index/introducing-the-realtime-api/#safety-and-privacy)说明了与当时 Advanced Voice Mode 的模型和评估关系、上线前测试，以及滥用审查安排。作者另称，除语境已显而易见的场合，应让人知道正在与 AI 对话；没有明确许可，不会把服务输入输出用于训练。这些声明不等于零留存、不经过其他服务商，或每次外部操作都已正确获得同意。原文也未提供误触发率或人工接管成功率。这里仅核读声明的适用范围，没有执行测试。

<a id="versions"></a>

## 11｜同一篇网页为什么能抄出三套正确但不兼容的价格？

以下均为**历史**口径。音频单价按美元/百万相应词元列示。若要核对一次历史调用，至少要同时知道模型快照、当时生效的价目、用量中的输入输出和缓存细分。只拿页面最上面的发布日期不够。

| 时间与来源 | 对象 | 音频输入 / 输出 | 已缓存音频输入 | 发生了什么 |
|---|---|---:|---:|---|
| [2024-10-01](https://openai.com/index/introducing-the-realtime-api/#availability-and-pricing) | GPT-4o Realtime 公测 | 100 / 200 | 未列实时优惠 | 当时的主报价；文字为 5 / 20 |
| [2024-10-30 更新](https://openai.com/index/introducing-the-realtime-api/) | 同一公测的缓存补充 | 更新未另改普通价 | 20 | 已缓存**文字**输入 2.50；同时宣布新增声音 |
| [2024-12-17](https://openai.com/index/o1-and-new-tools-for-developers/#improvements-to-the-realtime-api) | `gpt-4o-realtime-preview-2024-12-17` | 40 / 80 | 2.50 | 另加 WebRTC。普通音频较十月降 60%，缓存音频相对 20 降 87.5% |
| [同日新增小模型](https://openai.com/index/o1-and-new-tools-for-developers/#new-gpt-4o-and-gpt-4o-mini-realtime-snapshots-at-lower-cost) | `gpt-4o-mini-realtime-preview-2024-12-17` | 10 / 20 | 0.30 | 文字 0.60 / 2.40，缓存文字 0.30；这是另一个模型 |
| [2025-08-28 正式可用](https://openai.com/index/introducing-gpt-realtime/#pricing-and-availability) | 新 `gpt-realtime` | 32 / 64 | 0.40 | 文中普通音频降 20% 的比较对象是 40 / 80，不是首日 100 / 200 |

两道常见错题就在表里。第一，2.50 先是已缓存**文字**输入的单价，后来又是某个快照的已缓存**音频**输入价。第二，12 月文中 mini 是“原来的十分之一”，基准是先前 100 / 200；与同日大模型 40 / 80 比，它是四分之一。若把 2025 年 8 月普通音频直接与首发相比，数值降幅是 68%，但这个跨度跨了模型和时期，不能说同一模型的推理成本由此降低了 68%。

并发、模型和协议也有各自的时间线。[2025 年 2 月 3 日的注记](https://openai.com/index/introducing-the-realtime-api/)取消的是同时会话数量限制，不是宣布任何请求量都无限制。8 月 28 日是接口正式可用并发布新模型，不是旧公测端点永远保留的承诺。

[官方退役表](https://developers.openai.com/api/docs/deprecations)还分开列了下列日期。这里取的是**关闭日期**，不是发出通知的日期。

| 退役对象 | 通知日 | 关闭日 |
|---|---|---|
| 首发固定快照 `gpt-4o-realtime-preview-2024-10-01` | 2025-06-10 | 2025-10-10 |
| `gpt-4o-realtime-preview` 别名及另列的 2024-12-17、2025-06-03 大模型快照 | 2025-09-15 | 2026-05-07 |
| 以 `OpenAI-Beta: realtime=v1` 标识的公测接口 | 2025-09-15 | 2026-05-12 |

[变更记录](https://developers.openai.com/api/docs/changelog)也明确记载公测接口的移除。因此，首日代码适合研究当时的交互规则，不宜直接作为现在可运行的接入说明。这三行也没有说正式版 Realtime 在上述日期一起关闭。

<a id="tests"></a>

## 12｜要验证“更自然”，哪几个对照最有用？

下面是由缺失证据推出来的评测设计，不是 OpenAI 报告的实验。核心问题不是接上音频后听起来像不像人，而是：**在多早开始回答、多快让出发言、少打断别人、改口后办对事这几项之间，有没有更好的取舍？**

### 12.1 先用三个对照分开归因

| 欲检验的解释 | 有判别力的比较 | 什么结果会改变结论 |
|---|---|---|
| 省时来自声音直接交给模型 | 先比较整句串联与可增量处理的串联，尽量固定组件；再与直接语音方案相比，统一端点策略、设备、音量和网络条件 | 如果增量串联已消除大部分额外等待，调度是重要解释。若模型、提示和声音同时换了，剩余差异只能算系统差异 |
| 非文字信息让理解更好 | 让同一文字对应不同重音或发音，在纯转写、转写附声学标记、直接语音三路比较；盲评者事先标出应区分的含义 | 若只有真正改变声音时判断才跟着变化，才支持用了声音。若文字加少量标记已经等效，就不能断言只有端到端模型能做到 |
| 自动打断改善轮替 | 把说话中间的短停顿、附和、明确改口、朗读完再更正分开；保留按键划界作为参考，按同等误打断水平比较停声延迟 | 若中断更快却把更多“嗯”当成抢话，不能只凭更低平均值宣布总体体验更好 |

特别要增加两类很容易被普通测试漏掉的样本：**生成已结束而本地仍在播**，以及**旧查询的结果在新查询之后才到**。它们分别检验输出队列和应用状态，不能用一段普通问答的正确率替代。

### 12.2 用正确的分母回答“打断成功了吗？”

以一条有确定改口意图的场景为例，事先规定观察窗口和可接受的停声时限。独立标出旧声音是否仍在播、用户是否确实要求接管，以及最终应该保留的条件。按照这些标签而不是服务端事件来选分母。

- **应让出发言的样本**：在旧声音播放时发生的全部明确插话。报告限时内停声的比例，另列漏检、未停、停后旧声音重新出现。延迟分位数若只来自测得到终点的事件，同时报这批事件占全部插话的比例。
- **不应让出的样本**：预先标明只是附和、呼吸或仍在思考的片段。报告被错误截断的比例。若对照系统没有旧声音可中断，另列提前答完的情况，不塞进停声成功分母。
- **任务改正的样本**：所有实际改口的任务。查验最终日期是否为周三、是否保留“下午”、旧结果是否回写。查询与真正改变记录的任务分开统计。
- **完整成功**：在相同的一组明确插话上，直接数同时满足限时停声、下一轮不假设听过未播内容、任务最终正确的事件。不要把三项边际成功率相乘，慢网络和长回答可能让它们一起失败。

还有一个负对照：**如果用户不插话，旧语音本来何时结束？** 假设相同的预生成回答只剩 40 毫秒，而限时停声标准是 100 毫秒，即使系统完全没有反应，它也会被判成功。可以对同一段旧输出做有、无插话的配对比较，把自然结束和真正提前停声分开；还要按插话时剩余的播放长度分层。若一个系统更爱说短句，能被打断的机会本身就少，只比可打断子集会偏向不同难度的场景。

固定输入的配对重放适合找原因，但没有模拟人听到抢话后改变说法。自然交互还需另行观察，并按说话人或会话成组估计不确定性，避免把同一个人的十次插话当十个独立个体。将任务级成功率与总成本一起报，才看得出更早开口是在节省时间，还是制造更多需撤回、重答和重算的内容。

<a id="cards"></a>

## 13｜复核卡：哪些结论可以带到下一篇？

| 可引用的判断 | 证据身份与最短复核路径 | 不能带走的推论 |
|---|---|---|
| 发送前就有时间粒度 | **代码推算**：[README 说法](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/README.md#L275-L287) → [单声道字节比较](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/wav_recorder.js#L338-L353) → [每样本两字节](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/worklets/audio_processor.js#L81-L89)。在 24 kHz 的此路径上，8192 字节对应约 170.7 ms | 不是服务器延迟，不是所有语音客户端的默认值 |
| 裁剪位置是需要测准的量 | **条件反例**：[输出线程首块和计数](https://github.com/openai/openai-realtime-console/blob/977a1d658efee57c36cc7344a58eda4f060d640c/src/lib/wavtools/lib/worklets/stream_processor.js#L7-L79) → [客户端毫秒取整](https://github.com/openai/openai-realtime-api-beta/blob/50e43b95754998f43e66966b21197ad8e3b60b9e/lib/client.js#L634-L640)。特定初态下 800 ms 渲染量可得到 794 ms 裁剪请求 | 不是测得 6 ms 响应时间，也不是服务端模型错误的证据 |
| 费用至少有三种时间尺度 | **公告与图上复算**：[方向分钟价](https://openai.com/index/introducing-the-realtime-api/#availability-and-pricing)算新增声音，[两轮图](https://cdn.openai.com/API/docs/images/realtime-costs-turns.png)算保留历史，[事件样例](https://developers.openai.com/api/docs/guides/voice-latency-cost?voice-api=realtime#per-response-costs)算输入内的缓存部分 | 通话时长、生成时长和已播时长不能互换；图中 65 与邻文 64 的差异仍限于示例 |
| “像人”必须带上任务和计时定义 | **跨来源口径核查**：[五月发布](https://openai.com/index/hello-gpt-4o/)与[它引用的人类研究](https://www.pnas.org/doi/10.1073/pnas.0903616106)的对象和终点不同；两条伙伴影片只给可行性线索 | 无法从这里得出十月公测的 P95、与人类差几毫秒、学习收益或改口成功率 |

### 资料边界与版本指纹

- **已核读**：发布页正文与四条追加说明、同期 DevDay 和接口变更记录、两个首发日代码快照的相关数据流、后续计费与会话文档的原图及样例、影片的公开预览和上述可得字幕。今天保留的发布页已经更新过，不是声称持有 2024 年 10 月 1 日当天逐字节存档。
- **未获得**：当时服务端实现、逐账户音色清单、可对齐的全链路音频与事件日志、伙伴完整试次和业务结果、Healthify 完整字幕。材料不足以判断这些指标的实际水平。所有分块、偏移和费用算例均为静态核读或条件重算，没有连接模型跑会话。
- **复核时固定版本**：代码链接均指向文章采用的提交。按下载原始字节计算，控制台 `wav_recorder.js` 的 SHA-256 为 `e157779c5f10b23c6a56e89f8ed027a195dc52dd0699ea1d8b47d2c39170442c`；`worklets/stream_processor.js` 为 `9eb003313534cccb30f34b1be1143d8b985551b28af36f78914b0fb2294ba160`；两轮计费图为 `f29575b3df31701a4a7c6c22c87fec5531e1071c4d62d09b117afed6688a2a55`。这有助于分辨后续改版，不是独立实验验证。

回到开头的“那刚才第二个呢？”如果助手确实没来得及介绍第二个班，最好的接话或许是：“刚才第二个还没说到。你想听原来周二的第二个，还是改查周三下午？”这才是这篇公测稿值得继续研究的地方：系统不仅要允许人插话，还要知道，哪些话虽然自己已经说完了，在双方的谈话里却还没有发生。
