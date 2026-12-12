# Gemini 3：同日公布的 Pro 和 Deep Think 分数，哪些可以直接比较？

> ID: MK-20261213-LR-534 | Version: v1.0 | Created: 2026-12-13


> 原索引：Google #155 · 2025-11-18 · [官方原文](https://blog.google/products-and-platforms/products/gemini/gemini-3/)
> 阅读范围：发布页推理与多模态段、[Pro 模型卡](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf)（#159）的版本说明；专项框架报告归 #138。成绩按发布时点冻结。

## 榜单上最容易看错的是条件列

| 项目 | 3 Pro | 3 Deep Think | 可以保留的比较 |
|---|---:|---:|---|
| Humanity’s Last Exam | 37.5% | 41.0% | 两端均标无工具，相差 3.5 个百分点 |
| GPQA Diamond | 91.9% | 93.8% | 同名评测相差 1.9 个百分点，缺少逐题配对 |
| ARC-AGI-2 | 此处不补值 | 45.1% | 发布文在该处明确注明使用代码执行 |

两项成绩差异不是对推理模式的严格因果估计。无外部工具不代表总推理时间、内部采样数和候选选择预算相等。GPQA 接近上限，较小的百分点差仍可能对应较大的剩余错误比例变化，但没有样本配对时无法认定改变稳定。

## 同一发布页还混合了四种单位

作者同时给出 Pro 的 LMArena 1501 Elo、MMMU-Pro 81%、Video-MMMU 87.6% 和 SimpleQA Verified 72.1%。Elo 依赖对手与偏好配对，另三项是不同数据与判分规则的测试。平均它们没有意义。视频任务的分数也不直接说明长文档事实性，后者需要按专门任务另做核验。

## 为什么不能用当前模型卡覆盖历史发布稿？

官方目录的对应行标 2025 年 11 月 18 日，而所链 PDF 在说明页写明模型发布于 2025 年 11 月、最后更新为 2026 年 5 月。同一网址可以指向后续修订件。若要引用首发时可用能力，应回到首发文；引用卡片时另注明版本，不能声称今天读到的每段说明当时就存在。后续 [Deep Think 更新](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-deep-think/) 也应独立记录，不能反向覆盖本表。
