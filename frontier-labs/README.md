# 前沿实验室观察站 | Frontier Labs

[首页](../README.md) / [全库目录](../catalog/README.md) / 前沿观察 · [核查与维护](../maintain/README.md)

**首轮核查：2026-12-15 · 9 个团队 · 10 组一手材料。** 本目录独立于已有五家实验室档案与复核队列。这是原文选读和横向分析，未复现实验。同一研究的论文与博客合并计数。

[另见：LLM 原理与领域地图](../llm-principles/README.md)

本轮最值得追的问题：**模型把计算花在了哪里，最后能不能稳定地把事做完？** 如果只读两篇，先看 ByteDance 的表 4，再看 Meta 的五次重复评测：一个解释成本，一个检查一致性。

<a name="teams"></a>

**按团队和编号找原文 | Source finder** · 点编号读下方短评，点题名看一手材料。这 10 组是观察线索，不计入 485 个阅读编号。Qwen 有两组，其中 Qwen-SVG 的论文和博客合算一组。

[架构](#fl-01) · [训练与部署](#fl-04) · [交付与评测](#fl-07) · [优先待核](#next) · [跨库对读](#compare)

| 编号与团队 | 原始材料 | 读到哪里，还缺什么 |
|---|---|---|
| [FL-01](#fl-01) · Z.ai | [GLM-5.4](https://z.ai/blog/glm-5.4?lang=en) | 等参数对照，待补等算力对照 |
| [FL-02](#fl-02) · Ai2 | [Olmo 预训练](https://allenai.org/blog/google-cloud-neurips) | 初评，待看后训练结果 |
| [FL-03](#fl-03) · ByteDance Seed 等 | [ConceptMoE · 表 4、图 3](https://arxiv.org/pdf/2610.14074#page=8) | 固定调度下的算量，不是用时 |
| [FL-04](#fl-04) · MiniMax | [Forge V2.0](https://www.minimax.io/blog/forge-v2) | 输出词元，另计工具调用 |
| [FL-05](#fl-05) · NVIDIA | [NIM](https://developer.nvidia.com/blog/how-nvidia-nim-tuning-delivers-2x-throughput-for-open-models/) | 每卡吞吐，需对齐并发和延迟 |
| [FL-06](#fl-06) · Qwen | [Qwen4-Max · Work360](https://qwen.ai/blog?id=qwen4-max) | 任务费用，需拆分单价和用量 |
| [FL-07](#fl-07) · Meta Superintelligence Labs | [PSIVal](https://research.meta.ai/blog/psival) | 五次重复，区分偶尔与稳定成功 |
| [FL-08](#fl-08) · Qwen | [Qwen-SVG · §3–4](https://arxiv.org/html/2612.15631v1) · [博客](https://qwen.ai/blog?id=qwen-svg) | 同一研究，待比同等质量下的成本 |
| [FL-09](#fl-09) · Mistral | [Voxtral Transcribe 3](https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/) | 语种交集，需核对错误率口径 |
| [FL-10](#fl-10) · xAI | [Grok Voice Transcribe 2.0](https://x.ai/news/grok-voice-transcribe-2) | 内部短指令集，不与上一项比较排名 |

## 架构：同一批参数能不能多想一步？

<a name="fl-01"></a>

- **FL-01 · Z.ai｜[GLM-5.4 循环 Transformer](https://z.ai/blog/glm-5.4?lang=en) · 11-23。** 同一段 28 层网络走两遍，共用权重；第二遍接着加工前一遍的隐藏状态。参数不成倍增加不等于不多算。文章等参数的 30B 实验里，循环版训练计算量多约 10%，还需要等算力对照。

<a name="fl-02"></a>

- **FL-02 · Ai2｜[下一代 Olmo 预训练记录](https://allenai.org/blog/google-cloud-neurips) · 12-10。** 总参数 72.6B，每词元激活 4.1B。团队发现按整篇文章挑专家会在文首看到结尾，随后改为只用已出现内容。因果约束要覆盖路由器，不只覆盖注意力。发布时后训练仍在进行，预训练初评不是最终模型结果。

<a name="fl-03"></a>

- **FL-03 · ByteDance Seed 等｜[Multi-Ratio ConceptMoE，表 4 与图 3](https://arxiv.org/pdf/2610.14074#page=8) · 10-08。** 同一模型支持多档压缩，避免切换独立模型时重处理约 288 万个历史词元。在 CodeChat 固定调度下，总计算量估算为 5.0895→1.0999 PFLOPs（约少 78.4%）。这是特定调度的算量，不是节省同等比例的端到端时间。

## 训练与部署：少输出、跑得快、花钱少，不是同一件事

<a name="fl-04"></a>

- **FL-04 · MiniMax｜[Forge V2.0](https://www.minimax.io/blog/forge-v2) · 12-04。** 仅罚思考过长，模型会把长思考拆成更多工具调用；团队改为同时约束思考长度和调用轮次，报告在 DeepSWE v1.1 中通过率提高，输出词元约为原先的 80%。还要算工具等待和调用费。

<a name="fl-05"></a>

- **FL-05 · NVIDIA｜[NIM 推理调优](https://developer.nvidia.com/blog/how-nvidia-nim-tuning-delivers-2x-throughput-for-open-models/) · 12-04。** 标题「2 倍」是个别配置，37 个模型、58 种模型与 GPU 组合的每卡输出吞吐几何平均为默认引擎的 1.39 倍。调优版选满足平均词元间隔和首词元延迟门槛的最高并发，基线以同并发测量。这不是每条请求都加速。

<a name="fl-06"></a>

- **FL-06 · Qwen｜[Qwen4-Max 任务成本](https://qwen.ai/blog?id=qwen4-max) · 11-16。** 团队称 Work360 的 Xhigh、High 两档相对 Qwen3.8-Max 少用约 24%、35% 词元，平均每任务费用从 4.43 降到 1.67 美元。同期 API 单价也下降，尤其是缓存输入；要估架构贡献，须固定价格并分别计输入缓存和输出。

## 交付：展示一次成功后，还得测什么？

<a name="fl-07"></a>

- **FL-07 · Meta Superintelligence Labs｜[PSIVal 长周期个人智能体评测](https://research.meta.ai/blog/psival) · 12-11。** 37 个模拟场景，每个试 5 次。Muse Wonder Full（max）随机一次通过率 27.6%；至少成功一次的场景有 51.4%；五次都成仅 5.4%（2 个场景）。不要把各场景的最佳演示当成真实用户的稳定成功率。

<a name="fl-08"></a>

- **FL-08 · Qwen｜[Qwen-SVG，§3–4](https://arxiv.org/html/2612.15631v1) · [团队博客](https://qwen.ai/blog?id=qwen-svg) · 12-09。** 让模型生成渲染画面、动作和声音的代码文档。声音可以表成重叠片段的量化变换系数，再由渲染器合成。九类任务展示的是同类表达形式的可行性；替代专用模型前，还要比等质量下的序列长度、渲染耗时和同步误差。

<a name="fl-09"></a>

- **FL-09 · Mistral｜[Voxtral Transcribe 3 技术拆解](https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/) · 12-01。** 支持 53 种语言；主图取七款模型共同支持的 45 种，用字符或词的错误率衡量不同语种。还要区分是否预先告知语种。

<a name="fl-10"></a>

- **FL-10 · xAI｜[Grok Voice Transcribe 2.0](https://x.ai/news/grok-voice-transcribe-2) · 09-18。** 19 种语言的内部短指令集上，作者报告词错误率从上代 20.6% 降到 6.8%。短指令适合检查上下文不足时的识别，但不能和上一条的 FLEURS 宏平均直接排名。

[回到团队索引](#teams)

<a name="next"></a>

## 下一轮优先看什么？

1. Olmo 的完整报告：把预训练和后训练分开看。GLM 优先找等训练算量的消融，PSIVal 优先找可公开复核的类似长任务。
2. 检查各团队的官方博客、作者报告、模型卡与评测协议。只收新方法、新证据或实质性修订，转载和上架不重复计数。
3. 台账字段：编号、日期与版本、原文及图表、任务与基线、预算与单位、反例或限制、下一条待证问题。优先看「总费用 ÷ 成功任务数」；失败的尝试也计费，零成功不报单位成功成本。

优先回查：[Olmo 后训练](#fl-02) · [GLM 等算力对照](#fl-01) · [PSIVal 长任务复核](#fl-07)

<a name="compare"></a>

**跨库对读 | Compare** · 以下只对照测量方法，不能把不同任务的分数排在一起。

- [FL-03 · 节省的计算量](#fl-03) → [C10 · SGLang §6](../llm-principles/round-03/c10-sglang.md)：命中更多前缀，为什么加速反而更小？
- [FL-05 · 每卡吞吐](#fl-05) → [LR-489 · Gemma 3n §5.1](../tech-blog-archive/lab-reports/google/2025-06-26-gemma-3n-developer-guide.md#51-有条件的实测同机同一测试窗口里prefill-和-decode-确实不同)：输入处理变快，逐词生成也变快了吗？
- [FL-07 · PSIVal](#fl-07) → [H02 · τ-bench §7](../llm-principles/round-08/h02-tau-bench.md)：把同一任务的尝试分组后，「至少成功一次」与「每次都成功」相差多少？

[回到团队索引](#teams) · [按公司查档案](../tech-blog-archive/quick-jump.md#labs) · [全库目录](../catalog/README.md)
