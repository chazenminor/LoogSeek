# Gemini 3 Flash：快、便宜、少用 token 是三条不同的证据

> ID: MK-20261213-LR-538 | Version: v1.0 | Created: 2026-12-13


> 原索引：Google #164 · 2025-12-17 · [官方原文](https://blog.google/products-and-platforms/products/gemini/gemini-3-flash/)
> 阅读范围：官方发布页、[12 月模型卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Flash-Model-Card.pdf) 及 [2026-03-03 Flash-Lite 发布文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-flash-lite/)。金额仅为文章当日文本价格，不是当前报价。

## “三倍快”与“少用 30%”不能直接相乘

发布文称相较 2.5 Pro，3 Flash 在所引 Artificial Analysis 评测中速度约为三倍；另称最高思考档在典型流量中平均少用约 30% token。一项来自基准速度，另一项来自典型流量的用量，工作负载未必相同。没有逐任务输入、生成长度和等待时间，无法由此断定每项工作四倍多地加快。

作者还给出 GPQA Diamond 90.4%、无工具 HLE 33.7%。与 11 月 3 Pro 发布时的 91.9%、37.5% 相比，差距是 1.5 和 3.8 个百分点。点估计显示取舍随任务而变，不是所有低时延模式均能保持同一质量。

## 成本的分母必须包括返工

3 Flash 当时公布每百万文本输入 $0.50、输出 $3，音频输入另计。次年 3.1 Flash-Lite 预览文为每百万输入 $0.25、输出 $1.50。在假设输入 10 万、输出 1 万文本 token 且无额外费用时，两者分别为 $0.08 和 $0.04。这是用相同用量演算，实际模型产生的输出长度和重试次数可以不同。

Flash-Lite 另称相较 **2.5 Flash**，首个回答 token 的速度提升 2.5 倍、输出速度提高 45%。比较对象不是前一段的 2.5 Pro，也不是 3 Flash。短交互往往更受首字等待影响，长文生成还受持续吞吐影响，因此不能把两个速度数字视为同一个加速比。

## 怎样选比较单位？

先固定同一批任务和通过标准，分别记录首字等待、整项时长、总输入输出及人工复核。用总费用除以最终通过件数，才会把失败重试的消耗记在正确的分母上。模型卡附属于同一版本，不计作第二组独立实验。
