# 424 项按研究价值分类 | Research Value Index

**默认先看 A。** 不按「发在博客还是期刊」筛文章；分类的是条目在研究中能扮演的角色。主清单保留 424 项及原路径，不增加、删除、移动或覆盖任何一篇。

[快速跳转 | Quick Jump](../quick-jump.md) · [精读验收 | Verified Readings](reading-quality-review.md)

## 阅读路线 | Reading Routes

| 优先级 | 数量 | 怎么用 |
|---|---:|---|
| A · 优先精读 | 216 | 原始研究、基准、理论或证据较充分的技术评估；引用前回查对照、分母和外推边界。 |
| B · 按需查阅 | 102 | 技术报告、指南、治理与版本材料；有参考价值，但不默认当成原创实证。 |
| C · 只看速览 | 67 | 产品发布、演示或低信息增量条目；放到跟踪层，不占研究精读队列。 |
| X · 范围受限 | 39 | 单独标记的限制性条目，仅读书目、公开证据和治理；不是研究价值低的同义词。该标记不替代原稿更具体的阅读限制。 |

**怎么分：** 依据 15 批验收索引、上一轮核验台账的主证据入口和条目主贡献做阅读分流，不是重新检索 424 个原站，也不是给同行评审、可信度或可复现性盖章。混合型只给一个主类型：有技术报告不代表发布页本身就是论文；博客若给出原创数据、实验或评测，则可以归入研究。下表的「已核入口」描述上一轮台账记载的主证据载体（不必等于原始帖的发表载体）；论文与预印本归同一入口类，不暗示已同行评审。各条可能引用同一研究或不同版本，424 是档案条目数，不是独立研究数。

## 公司与主类型 | Labs by Primary Type

| 公司 | R 研究 | E 工程 | G 治理 | I 指南 | P 发布 | 总计 |
|---|---:|---:|---:|---:|---:|---:|
| Anthropic | 84 | 21 | 17 | 15 | 7 | 144 |
| OpenAI | 30 | 27 | 12 | 5 | 18 | 92 |
| Google | 80 | 49 | 5 | 3 | 21 | 158 |
| DeepSeek | 15 | 0 | 0 | 0 | 0 | 15 |
| Kimi / Moonshot AI | 15 | 0 | 0 | 0 | 0 | 15 |
| **合计** | 224 | 97 | 34 | 23 | 46 | **424** |

## 已核证据入口 × 主类型 | Source by Type

这是核验台账的主入口分类，不是各公司原创发布渠道的数量。

| 已核入口 | R 研究 | E 工程 | G 治理 | I 指南 | P 发布 | 总计 |
|---|---:|---:|---:|---:|---:|---:|
| 论文／预印本入口 | 138 | 3 | 0 | 1 | 0 | 142 |
| 机构研究站 | 49 | 8 | 2 | 5 | 0 | 64 |
| 机构托管材料 | 3 | 8 | 6 | 0 | 0 | 17 |
| 机构博客／官网 | 33 | 77 | 26 | 17 | 45 | 198 |
| 其他／存档 | 1 | 1 | 0 | 0 | 1 | 3 |

## 容易分错的例子 | Borderline Examples

- **SWE-bench Verified（LR-207）**：发布入口不改原创评测贡献，归 R。读任务筛选、样本单位和分母，而非发布分数。
- **Gemma 3n（LR-489）**：开发者博客也有可查技术数据，归 E/A。输入处理和逐 token 生成的指标不能混成一个速度提升。
- **NotebookLM Audio Overviews（LR-424）**：归 P/C，保留产品演进记录，但不排进研究精读。
- **Frontier Safety Framework 2.0（LR-445）**：归 G/B，对治理和版本史有用，不当成能力实证。
- **末批四项**：标 X；阅读范围是书目、公开证据边界与治理，不把存在论文或报告等同于已核其方法。

## 逐项索引 | All 424 Entries

每类先放优先精读，再放按需、速览及范围受限。浏览器可用稳定 ID 查具体条目。

### R · 原始研究与评测 | Research

提出研究问题、正式评测、理论结果或新数据，可回到原始证据核对；不要求必须是期刊论文。

| 优先级 | 公司 | 稳定 ID | 条目 | 已核入口 | 查阅理由 |
|---|---|---|---|---|---|
| A | Anthropic | MK-20261123-LR-003 | [Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet —— 扩展单义性：从 Claude 3 Sonnet 中提取可解释特征](../lab-reports/anthropic/2024-05-21-scaling-monosemanticity.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-006 | [Measuring the persuasiveness of language models —— 测量语言模型的说服力](../lab-reports/anthropic/2024-04-09-measuring-model-persuasiveness.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-014 | [Introducing Contextual Retrieval —— 引入上下文检索](../lab-reports/anthropic/2024-09-19-contextual-retrieval.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-015 | [Using dictionary learning features as classifiers —— 用字典学习特征做分类器](../lab-reports/anthropic/2024-10-16-features-as-classifiers.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-019 | [Evaluating feature steering: A case study in mitigating social biases —— 评估特征转向：以缓解社会偏见为例](../lab-reports/anthropic/2024-10-25-evaluating-feature-steering.md) | 机构托管材料 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-020 | [Sparse Crosscoders for Cross-Layer Features and Model Diffing —— 稀疏跨层编码器：跨层特征与模型比较](../lab-reports/anthropic/2024-10-sparse-crosscoders.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-021 | [Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations —— 给模型评估加上误差棒：一种统计学方法](../lab-reports/anthropic/2024-11-19-statistical-approach-to-model-evals.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-024 | [Clio: A system for privacy-preserving insights into real-world AI use —— 用隐私保护的方式看清真实世界里的 AI 用法](../lab-reports/anthropic/2024-12-12-clio.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-027 | [Stage-Wise Model Diffing —— 分阶段模型差异分析](../lab-reports/anthropic/2024-12-stage-wise-model-diffing.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-030 | [Which Economic Tasks are Performed with AI? Evidence from Millions of Claude Conversations —— 哪些经济任务正在由 AI 完成？来自数百万次 Claude 对话的证据](../lab-reports/anthropic/2025-02-10-anthropic-economic-index.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-031 | [Insights on Crosscoder Model Diffing —— 交叉编码器模型差异分析的见解](../lab-reports/anthropic/2025-02-20-insights-on-crosscoder-model-diffing.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-034 | [Forecasting Rare Language Model Behaviors —— 预测语言模型的罕见行为](../lab-reports/anthropic/2025-02-25-forecasting-rare-language-model-behaviors.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-038 | [Circuit Tracing: Revealing Computational Graphs in Language Models —— 电路追踪：揭示语言模型中的计算图](../lab-reports/anthropic/2025-03-27-tracing-thoughts-language-model.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-039 | [On the Biology of a Large Language Model —— 大语言模型的生物学](../lab-reports/anthropic/2025-03-27-on-the-biology-of-a-large-language-model.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-040 | [Anthropic Economic Index: Insights from Claude 3.7 Sonnet —— Anthropic 经济指数：来自 Claude 3.7 Sonnet 的洞察](../lab-reports/anthropic/2025-03-27-anthropic-economic-index-insights-from-claude-sonnet-3-7.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-041 | [Reasoning Models Don't Always Say What They Think —— 推理模型并不总是说出它们的真实想法](../lab-reports/anthropic/2025-04-03-reasoning-models-dont-say-what-they-think.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-044 | [Values in the Wild: Discovering and Analyzing Values in Real-World Language Model Interactions —— 野生环境中的价值观：发现与分析真实世界语言模型交互中的价值观](../lab-reports/anthropic/2025-04-21-values-in-the-wild.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-048 | [Anthropic Economic Index: AI's Impact on Software Development —— 经济指数：AI 对软件开发的影响](../lab-reports/anthropic/2025-04-28-anthropic-economic-index-impact-on-software-development.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-049 | [Progress on Attention —— 注意力机制研究的进展](../lab-reports/anthropic/2025-04-progress-on-attention.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-056 | [Cost-Effective Constitutional Classifiers via Representation Re-use —— 通过表征复用实现低成本的宪法分类器](../lab-reports/anthropic/2025-06-model-internals-classifiers.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-057 | [Unsupervised Elicitation —— 无监督抽取（无监督地从预训练模型中抽取能力）](../lab-reports/anthropic/2025-06-11-unsupervised-elicitation.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-058 | [Inverse Scaling in Test-Time Compute —— 测试时计算中的反向扩展](../lab-reports/anthropic/2025-07-22-inverse-scaling-in-test-time-compute.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-059 | [Subliminal Learning: Language Models Transmit Behavioral Traits via Hidden Signals in Data —— 潜意识学习：语言模型通过数据中的隐藏信号传递行为特质](../lab-reports/anthropic/2025-07-22-subliminal-learning.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-064 | [Stress-Testing Model Specs Reveals Character Differences among Language Models —— 压力测试模型规范揭示语言模型的性格差异](../lab-reports/anthropic/2025-10-24-stress-testing-model-specs-reveals-character-differences.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-066 | [Believe It or Not: How Deeply do LLMs Believe Implanted Facts? —— 模型到底有多相信被植入的事实？](../lab-reports/anthropic/2025-10-21-believe-it-or-not-how-deeply-do-llms-believe-implanted-facts.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-067 | [Inoculation Prompting: Instructing LLMs to misbehave at train-time improves test-time alignment —— 接种提示：在训练时指示大语言模型行为不当，可以改善测试时的对齐](../lab-reports/anthropic/2025-10-16-inoculation-prompting.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-068 | [Training fails to elicit subtle reasoning in current language models —— 训练未能诱发出当前语言模型的微妙推理](../lab-reports/anthropic/2025-10-08-training-fails-to-elicit-subtle-reasoning.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-073 | [Towards training-time mitigations for alignment faking in RL —— 面向 RL 中对齐伪装的训练时缓解措施](../lab-reports/anthropic/2025-12-16-towards-training-time-mitigations-for-alignment-faking-in-rl.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-075 | [Activation Oracles: Training and Evaluating LLMs as General-Purpose Activation Explainers —— 把 LLM 训练成通用激活解释器](../lab-reports/anthropic/2025-12-19-activation-oracles.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-076 | [Beyond Data Filtering: Knowledge Localization for Capability Removal in LLMs —— 超越数据过滤：用知识定位移除大模型的能力](../lab-reports/anthropic/2025-12-08-beyond-data-filtering-knowledge-localization.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-081 | [The Persona Selection Model: Why AI Assistants might Behave like Humans —— 人格选择模型：为什么 AI 助手会表现得像人](../lab-reports/anthropic/2026-02-23-persona-selection-model.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-082 | [The Hot Mess of AI: How Does Misalignment Scale with Model Intelligence and Task Complexity? —— 模型越聪明、任务越难，错位越像“一团糟”？](../lab-reports/anthropic/2026-02-hot-mess-of-ai.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-089 | [Emotion Concepts and their Function in a Large Language Model —— 语言模型中的情绪概念及其功能](../lab-reports/anthropic/2026-04-02-emotion-concepts-and-their-function.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-090 | [Automated Weak-to-Strong Researcher —— 自动化弱到强研究员](../lab-reports/anthropic/2026-04-automated-weak-to-strong-researcher.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-092 | [AI Organizations Can Be More Effective but Less Aligned than Individual Agents —— AI 组织比单个智能体更有效，也更不合规](../lab-reports/anthropic/2026-04-11-ai-organizations-more-effective-less-aligned.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-093 | [Introspection Adapters —— 内省适配器：训练模型说出自己在微调中学到了什么](../lab-reports/anthropic/2026-04-28-introspection-adapters.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-094 | [Model Spec Midtraining: Improving How Alignment Training Generalizes —— 模型规范中间训练：让对齐训练更好地泛化](../lab-reports/anthropic/2026-05-05-model-spec-midtraining.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-095 | [Teaching Claude Why —— 教 Claude 为什么：从智能体失齐的案例研究里学到的对齐训练经验](../lab-reports/anthropic/2026-05-08-teaching-claude-why.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-098 | [Verbalizable Representations Form a Global Workspace in Language Models：语言模型里可言说表征构成的全球工作空间](../lab-reports/anthropic/2026-07-06-verbalizable-representations-form-a-global-workspace-in-language-models.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-102 | [Fine-Tuned Lie Detectors Failed to Generalize：微调的谎言检测器没能泛化](../lab-reports/anthropic/2026-08-21-fine-tuned-lie-detectors-failed-to-generalize.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-103 | [Automated Researchers Can Mitigate Well-Characterized Alignment Failures：自动化对齐研究者能缓解已被刻画清楚的对齐失败](../lab-reports/anthropic/2026-08-28-automated-researchers-can-mitigate-well-characterized-alignment-failures.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-104 | [TASTE：模型能评判 AI 安全研究提案吗？](../lab-reports/anthropic/2026-08-28-taste-can-ai-models-judge-ai-safety-research-proposals.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-106 | [概念推理指数：模型能论证那些没有标准答案的问题吗？](../lab-reports/anthropic/2026-08-12-conceptual-reasoning-index.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-116 | [模型会不会在乎另一台模型：多智能体系统中的福利关怀](../lab-reports/anthropic/2026-11-welfare-regard-in-multi-agent-systems.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-117 | [在一起更糟：多用户多智能体团队的表现如何崩塌](../lab-reports/anthropic/2026-11-11-worse-together-mamubench.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261123-LR-127 | [Claude 解决黑洞物理两个公开问题（Claude solves two open problems in the physics of black holes）](../lab-reports/anthropic/2026-11-17-claude-black-hole-physics.md) | 其他／存档 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261213-LR-131 | [编码代理让社会科学家多开了项目，半年后也交出了更多论文吗？](../lab-reports/anthropic/2026-12-07-social-science-coding-agent-rct.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261213-LR-132 | [重构得更准，就找到了更好的特征吗？](../lab-reports/anthropic/2024-06-28-sae-reconstruction-and-density.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261213-LR-133 | [模型说得出一个词义，能预测它什么时候出现吗？](../lab-reports/anthropic/2024-09-06-sae-interpretability-evaluation.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261213-LR-134 | [哪个注意力头把星期三推进到星期四？](../lab-reports/anthropic/2024-10-01-successor-heads-four-tests.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261213-LR-136 | [一颗天体，两次找到：从公开巡天档案到矮行星候选体](../lab-reports/anthropic/2026-12-08-new-dwarf-planet-hidden-in-public-data.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Anthropic | MK-20261213-LR-141 | [使用多久、为何使用、觉得自己还能做什么：拆开 Claude 用户追踪调查](../lab-reports/anthropic/2026-12-02-wellbeing-ai-use.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-205 | [LLM Critics Help Catch LLM Bugs / 大语言模型评论员帮助发现大语言模型代码中的错误（CriticGPT）](../lab-reports/openai/2024-06-27-criticgpt.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-206 | [Prover-Verifier Games Improve Legibility of LLM Outputs / 证明者—验证者博弈提升大语言模型输出的可读性](../lab-reports/openai/2024-07-17-prover-verifier-games.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-207 | [Introducing SWE-bench Verified / 推出 SWE-bench Verified](../lab-reports/openai/2024-08-13-swe-bench-verified.md) | 机构博客／官网 | 基准建设是研究贡献；核对任务集合、筛选与子集口径。 |
| A | OpenAI | MK-20261123-LR-209 | [MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering / MLE-bench：在机器学习工程上评估机器学习智能体](../lab-reports/openai/2024-10-09-mle-bench.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-210 | [Simplifying, Stabilizing, and Scaling Continuous-Time Consistency Models / 简化、稳定并扩展连续时间一致性模型（sCM / TrigFlow）](../lab-reports/openai/2024-10-14-consistency-models.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-211 | [SimpleQA / Measuring short-form factuality in large language models / SimpleQA：衡量大语言模型的短形式事实性](../lab-reports/openai/2024-10-30-simpleqa.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-212 | [Deliberative Alignment: Reasoning Enables Safer Language Models / 审慎对齐：推理让语言模型更安全](../lab-reports/openai/2024-12-20-deliberative-alignment.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-215 | [SWE-Lancer: Can Frontier LLMs Earn $1 Million from Real-World Freelance Software Engineering? / SWE-Lancer：前沿大语言模型能从真实自由职业软件工程中赚到 100 万美元吗？](../lab-reports/openai/2025-02-18-swe-lancer.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-218 | [Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation / 监控推理模型的不当行为与助长混淆的风险](../lab-reports/openai/2025-03-14-monitoring-reasoning-models.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-220 | [PaperBench: Evaluating AI's Ability to Replicate AI Research / PaperBench：评估 AI 复现 AI 研究的能力](../lab-reports/openai/2025-04-02-paperbench.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-232 | [Why Language Models Hallucinate / 为什么语言模型会产生幻觉](../lab-reports/openai/2025-09-04-why-language-models-hallucinate.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-233 | [How People Use ChatGPT / 人们如何使用 ChatGPT](../lab-reports/openai/2025-09-15-how-people-use-chatgpt.md) | 机构博客／官网 | 原创观察性使用研究；样本定义及抽样限制比标题的普及叙事重要。 |
| A | OpenAI | MK-20261123-LR-234 | [GDPval: Measuring the performance of our models on real-world tasks / 用 GDPval 衡量模型在真实世界任务上的表现](../lab-reports/openai/2025-09-25-gdpval.md) | 机构博客／官网 | 从发布入口追到基准材料；把基准的定义和发布时得分区分。 |
| A | OpenAI | MK-20261123-LR-236 | [The Principles of Diffusion Models / 扩散模型的原理](../lab-reports/openai/2025-10-24-principles-of-diffusion-models.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-241 | [FrontierScience: Evaluating AI's Ability to Perform Expert-Level Scientific Tasks / FrontierScience：评估 AI 执行专家级科学任务的能力](../lab-reports/openai/2025-12-16-frontierscience.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-244 | [Scaling social science research / 用 AI 规模化做社会科学研究：GABRIEL](../lab-reports/openai/2026-02-13-scaling-social-science-research.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-245 | [GPT-5.2 derives a new result in theoretical physics / GPT-5.2 推导出理论物理新结果](../lab-reports/openai/2026-02-13-gpt-5-2-new-result-theoretical-physics.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-250 | [Where the goblins came from / 小精灵从哪来](../lab-reports/openai/2026-04-29-where-the-goblins-came-from.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-251 | [Can public chat data predict real-world AI misalignments? / 公开聊天数据能否预测真实世界的 AI 失齐？](../lab-reports/openai/2026-06-16-can-public-chat-data-predict-misalignments.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-252 | [Reinforcement Learning Towards Broadly and Persistently Beneficial Models / 面向广泛持久有益模型的强化学习](../lab-reports/openai/2026-06-18-reinforcement-learning-beneficial-models.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-262 | [Advancing coding in low-resource programming languages（推进低资源编程语言的编码能力）](../lab-reports/openai/2026-10-19-low-resource-programming-languages.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-267 | [LifeVal: Evaluating AI Model Performance on Personalized Agentic Consumer Tasks（LifeVal：评估 AI 模型在个性化智能体消费任务上的表现）](../lab-reports/openai/2026-11-02-lifeval.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261123-LR-272 | [Improving Fuzzy Robustness in LLM Safety with Automated Red Teaming（用自动化红队提升大语言模型安全的模糊鲁棒性）](../lab-reports/openai/2026-11-12-improving-fuzzy-robustness.md) | 机构托管材料 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261213-LR-277 | [How much water and electricity does AI use?（一次查询的水电账是怎么算出来的？）](../lab-reports/openai/2026-12-09-inference-water-and-energy-use.md) | 机构托管材料 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | OpenAI | MK-20261213-LR-290 | [Update-aware reasoning in an internal OpenAI model（模型谈到“以后会学到什么”，究竟能证明什么？）](../lab-reports/openai/2026-12-08-update-aware-reasoning.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-401 | [Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context / Gemini 1.5：解锁数百万 token 上下文中的多模态理解](../lab-reports/google/2024-03-08-gemini-1-5-technical-report.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-402 | [Scaling Instructable Agents Across Many Simulated Worlds（在众多模拟世界中扩展可指令智能体）/ SIMA：面向 3D 虚拟环境的通用智能体](../lab-reports/google/2024-03-13-sima.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-403 | [TacticAI: an AI assistant for football tactics / TacticAI：足球战术 AI 助手](../lab-reports/google/2024-03-19-tacticai.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-406 | [The Ethics of Advanced AI Assistants / 高级 AI 助手的伦理](../lab-reports/google/2024-04-19-ethics-of-advanced-ai-assistants.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-411 | [Imagen 3 / Imagen 3：最高质量文生图模型](../lab-reports/google/2024-05-14-imagen-3.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-412 | [PaliGemma：Gemma 家族首个视觉-语言模型 / PaliGemma: A versatile 3B VLM for transfer](../lab-reports/google/2024-05-14-paligemma.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-413 | [LearnLM：基于 Gemini 的学习用模型新家族 / LearnLM: A New Family of Models for Learning, Based on Gemini](../lab-reports/google/2024-05-14-learnlm.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-417 | [Gemma 2: Improving Open Language Models at a Practical Size / Gemma 2：以实用规模改进开放语言模型](../lab-reports/google/2024-06-27-gemma-2.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-418 | [AlphaProof 与 AlphaGeometry 2 以银牌水平解出 IMO 题目 / AlphaProof and AlphaGeometry 2 solve IMO problems at silver-medal standard](../lab-reports/google/2024-07-25-alphaproof-alphageometry-2.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-420 | [NeuralGCM / Neural general circulation models for weather and climate](../lab-reports/google/2024-07-neuralgcm.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-421 | [Mapping the misuse of generative AI（生成式 AI 滥用图谱）](../lab-reports/google/2024-08-02-mapping-the-misuse-of-generative-ai.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-422 | [FermiNet：从第一性原理出发的量子物理与化学——激发态更新](../lab-reports/google/2024-08-22-ferminet-excited-states.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-425 | [Our latest advances in robot dexterity（ALOHA Unleashed 与 DemoStart）](../lab-reports/google/2024-09-12-robot-dexterity-aloha-unleashed-demostart.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-426 | [How AlphaChip transformed computer chip design（AlphaChip：用强化学习做芯片布线）](../lab-reports/google/2024-09-26-alphachip.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-427 | [DataGemma：用 Data Commons 真实数据给大语言模型做 grounding（Knowing When to Ask — Bridging Large Language Models and Data）](../lab-reports/google/2024-09-datagemma.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-428 | [Scalable watermarking for identifying large language model outputs（SynthID Text：可扩展的大语言模型输出水印）](../lab-reports/google/2024-10-23-synthid-text.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-431 | [Learning high-accuracy error decoding for quantum processors / 学习高精度量子纠错解码](../lab-reports/google/2024-11-20-alphaqubit.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-432 | [Probabilistic weather forecasting with machine learning / 用机器学习做概率天气预报（GenCast）](../lab-reports/google/2024-12-04-gencast.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-434 | [PaliGemma 2: A Family of Versatile VLMs for Transfer / PaliGemma 2：一族可迁移的多功能视觉语言模型](../lab-reports/google/2024-12-05-paligemma-2.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-435 | [Quantum error correction below the surface code threshold / 低于表面码阈值的量子纠错（Willow）](../lab-reports/google/2024-12-09-willow.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-439 | [FACTS Grounding：衡量大语言模型长文回答扎根能力的基准（The FACTS Grounding Leaderboard: Benchmarking LLMs' Ability to Ground Responses to Long-Form Input）](../lab-reports/google/2024-12-17-facts-grounding.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-441 | [Zero-shot mono-to-binaural speech synthesis / 零样本单声道转双耳语音合成](../lab-reports/google/2025-01-16-zero-shot-mono-to-binaural-speech-synthesis.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-443 | [Parfait: Enabling private AI with research tools / 用研究工具实现隐私 AI](../lab-reports/google/2025-01-22-parfait.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-444 | [Chain of Agents: Large language models collaborating on long-context tasks / 智能体链：让大语言模型协作处理长上下文任务](../lab-reports/google/2025-01-23-chain-of-agents.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-447 | [Traffic Simulations: Multi-City Calibration of Metropolitan Highway Networks / 交通仿真：多城市大都市高速公路网的校准](../lab-reports/google/2025-02-10-urban-mobility-digital-twins.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-448 | [Mechanism Design for Large Language Models / 面向大语言模型的机制设计](../lab-reports/google/2025-02-13-mechanism-design-for-large-language-models.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-450 | [Accelerating scientific breakthroughs with an AI co-scientist / 用 AI 协同科学家加速科学突破](../lab-reports/google/2025-02-19-ai-co-scientist.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-451 | [Mind the GAP: Geometry Aware Passthrough Mitigates Cybersickness / 几何感知透视缓解晕动症](../lab-reports/google/2025-02-28-mind-the-gap.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-452 | [Discovering new words with confidential federated analytics / 用机密联邦分析发现新词](../lab-reports/google/2025-03-04-discovering-new-words-confidential-federated-analytics.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-453 | [From diagnosis to treatment: Advancing AMIE for longitudinal disease management / 从诊断到治疗：让 AMIE 走向纵向疾病管理](../lab-reports/google/2025-03-06-amie-longitudinal-disease-management.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-455 | [Gemma 3 Technical Report / Gemma 3 技术报告](../lab-reports/google/2025-03-12-gemma-3-technical-report.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-456 | [Gemini Robotics: Bringing AI into the Physical World / Gemini Robotics：把 AI 带入物理世界](../lab-reports/google/2025-03-12-gemini-robotics.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-459 | [Generating synthetic data with differentially private LLM inference / 用差分隐私 LLM 推理生成合成数据](../lab-reports/google/2025-03-18-generating-synthetic-data-differentially-private-llm-inference.md) | 论文／预印本入口 | 差分隐私正式论文；先核隐私单位、理想机制与实验实现的区别。 |
| A | Google | MK-20261123-LR-460 | [Loss of Pulse Detection on the Google Pixel Watch 3 / Pixel Watch 3 的失脉检测功能](../lab-reports/google/2025-03-20-loss-of-pulse-detection-pixel-watch-3.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-461 | [Load balancing with random job arrivals / 在线负载均衡，随机到达顺序](../lab-reports/google/2025-03-20-load-balancing-with-random-job-arrivals.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-462 | [Deciphering language processing in the human brain through LLM representations / 通过大语言模型表征解读人脑的语言处理](../lab-reports/google/2025-03-21-deciphering-language-processing-in-the-human-brain-through-llm-representations.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261123-LR-464 | [Introducing TxGemma: Open models to improve therapeutics development / TxGemma 开放模型，改进药物研发](../lab-reports/google/2025-03-25-introducing-txgemma.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-466 | [ECLeKTic: A novel benchmark for evaluating cross-lingual knowledge transfer in LLMs / 模型换一种语言，为什么就答不出来了？](../lab-reports/google/2025-04-02-eclektic-cross-lingual-transfer.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-467 | [Evaluating progress of LLMs on scientific problem-solving / 读懂一篇论文，离提全证据还有多远？](../lab-reports/google/2025-04-03-curie-scientific-problem-solving.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-471 | [A new hybrid platform for quantum simulation of magnetism / 在哪个时刻测量，决定了看见怎样的临界标度](../lab-reports/google/2025-04-21-a-new-hybrid-platform-for-quantum-simulation-of-magnetism.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-472 | [AlphaEvolve: A Gemini-powered coding agent for designing advanced algorithms / 能自动评分的问题，离可验证的发现还有多远？](../lab-reports/google/2025-05-14-alphaevolve-algorithm-discovery.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-473 | [ACT：追问能否改变最后的答案？](../lab-reports/google/2025-06-03-act-clarification.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-474 | [R2‑D2：省下高分辨率模拟，换来多少气候不确定性信息？](../lab-reports/google/2025-06-05-r2d2-downscaling.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-476 | [MUVERA：先压缩候选搜索，再恢复多向量评分](../lab-reports/google/2025-06-25-muvera-retrieval.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-477 | [REGEN：模型真的听懂了用户，还是读到了一条目标提示？](../lab-reports/google/2025-06-27-regen-recommendations.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-482 | [Amplify Initiative: Localized data for globalized AI / 如果问题一开始就没被采到，翻译再好能补回来吗？](../lab-reports/google/2025-05-02-amplify-initiative-localized-data-for-globalized-ai.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-484 | [Making complex text understandable: Minimally-lossy text simplification with Gemini / 改写得更易读，原文里的限制条件还在吗？](../lab-reports/google/2025-05-06-minimally-lossy-text-simplification-with-gemini.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-485 | [Deeper insights into retrieval augmented generation: The role of sufficient context / 检索结果很相关，为什么仍然不够回答？](../lab-reports/google/2025-05-14-rag-the-role-of-sufficient-context.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-491 | [Aeneas 解读古铭文：提供平行文本和直接给答案，哪一步帮到了历史学家？](../lab-reports/google/2025-07-23-aeneas-inscriptions.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-492 | [AlphaEarth Foundations：十米网格、一年信息，以及“误差降低 24%”的条件](../lab-reports/google/2025-07-30-alphaearth-foundations.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-493 | [Quantum Echoes：把量子优势、可核验性与应用分开](../lab-reports/google/2025-10-22-quantum-echoes-verifiable-advantage.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-494 | [SIMA 2：同一世界的新任务，不等于从未见过的世界](../lab-reports/google/2025-11-13-sima-2-embodied-generalization.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-495 | [FACTS Benchmark Suite：一个事实性分数掩盖了什么？](../lab-reports/google/2025-12-09-facts-benchmark-suite.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-496 | [D4RT：把重建变成点查询，谁支付固定成本？](../lab-reports/google/2026-01-22-d4rt-dynamic-reconstruction.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-497 | [Introducing Mobility AI: Advancing urban transportation / 路网模型拟合了今天的车速，为什么还不能证明明天的政策有效？](../lab-reports/google/2025-04-23-introducing-mobility-ai-urban-transportation.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-498 | [Improving brain models with ZAPBench / 能预测下一段全脑活动，意味着模型学会神经连接了吗？](../lab-reports/google/2025-04-24-improving-brain-models-with-zapbench.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-499 | [Benchmarking LLMs for global health / 一万多条合成病例，为什么不是一万多名受试者？](../lab-reports/google/2025-04-30-benchmarking-llms-for-global-health.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-500 | [AMIE gains vision: A research AI agent for multimodal diagnostic dialogue / 同样是“优于医生”，分母究竟是病例、评价维度还是自动模拟？](../lab-reports/google/2025-05-01-amie-gains-vision-multimodal-dialogue.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-501 | [A new light on neural connections / 一条神经纤维能被追踪，与一个突触能被定性，为什么要分开验证？](../lab-reports/google/2025-05-07-a-new-light-on-neural-connections.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-503 | [Differential privacy on trust graphs / 谁信任谁，为什么会改变统计误差？](../lab-reports/google/2025-05-13-differential-privacy-on-trust-graphs.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-504 | [用户级差分隐私：保护一个人之前，先确认数据里谁算一个用户](../lab-reports/google/2025-05-23-user-level-differential-privacy.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-506 | [Weather Lab：台风路径接近了 140 公里，强度也更准了吗？](../lab-reports/google/2025-06-12-weather-lab-cyclones.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-507 | [量子色码：三角形更小，为什么还不能说它比表面码省资源？](../lab-reports/google/2025-06-23-quantum-colour-code.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-509 | [MedGemma 的 81%：评阅者判断了报告，研究并没有观察患者结局](../lab-reports/google/2025-07-09-medgemma-evaluation.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-511 | [SensorLM 能辨认活动，是否就能解释传感器读数的原因？](../lab-reports/google/2025-07-28-sensorlm-wearable-signals.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-516 | [Personal Health Agent：多代理分工的证据究竟来自哪组对照？](../lab-reports/google/2025-09-30-personal-health-agent-orchestration.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-517 | [让视觉模型更像人：先问哪些三选一问题有稳定答案](../lab-reports/google/2025-11-11-visual-alignment-odd-one-out.md) | 机构博客／官网 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-518 | [给通用智能画一张能力剖面图，为什么不能只报总分？](../lab-reports/google/2026-03-17-measuring-agi-cognitive-framework.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-519 | [Decoupled DiLoCo：让慢机器不再决定每一步训练的速度](../lab-reports/google/2026-04-23-decoupled-diloco.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-520 | [DiffusionGemma 的四倍提速，来自哪一段等待？](../lab-reports/google/2026-06-10-diffusion-gemma-faster-text-generation.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-522 | [WeatherNext 3：每小时更新、局地温度和降雨评分是三件事](../lab-reports/google/2026-09-03-introducing-weathernext-3.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-523 | [Commitment tuning：同样是低概率，算法怎么区分难题和错标？](../lab-reports/google/2026-12-04-commitment-tuning-garl.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-524 | [加入本地水文站记录后，全球模型为什么仍输掉最初一天？](../lab-reports/google/2026-12-08-wmo-flood-forecast.md) | 机构研究站 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-533 | [WeatherNext 2：单点预报都对，整片区域仍可能错](../lab-reports/google/2025-11-17-weathernext-2-marginals.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-540 | [MedASR：同一个语音模型，为什么有两列词错误率？](../lab-reports/google/2025-12-18-medasr-decoder-comparison.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-546 | [EmbeddingGemma 2：压缩到六分之一，检索还保留多少？](../lab-reports/google/2026-10-06-embeddinggemma-2.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-549 | [能验证的是角色设定，还是对真实意图的判断？](../lab-reports/google/2026-11-25-verifiable-social-reasoning.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Google | MK-20261213-LR-550 | [GenFocal 生成了 80 个风暴，为什么不能逐个对日期？](../lab-reports/google/2026-11-30-genfocal-climate-distributions.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-559 | [每条序列都要均衡吗？ \| DeepSeek-V3 Technical Report](../lab-reports/deepseek/2024-12-27-deepseek-v3-routing-balance.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-560 | [候选里有正确答案，等于模型答对吗？ \| DeepSeek-R1](../lab-reports/deepseek/2025-01-22-deepseek-r1-evaluation.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-562 | [能装下一百万个词元，就能找回那句话吗？ \| DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](../lab-reports/deepseek/2026-04-26-deepseek-v4-long-context.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-565 | [每个 token 的 890 字节从哪里来？ \| DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression](../lab-reports/deepseek/2026-09-17-deepseek-v4-1-flash-kv-cache.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-566 | [GRPO 是学会了新题，还是更常答对？ \| DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](../lab-reports/deepseek/2024-02-05-deepseekmath-grpo.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-567 | [缓存减少，等于每个用户都更快吗？ \| DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](../lab-reports/deepseek/2024-05-07-deepseek-v2-kv-cache.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-569 | [专家更难替换，就意味着分工更清楚吗？ \| DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](../lab-reports/deepseek/2024-01-11-deepseekmoe-expert-specialization.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-570 | [保住残差均值，能保住每条信息吗？ \| mHC: Manifold-Constrained Hyper-Connections](../lab-reports/deepseek/2025-12-31-mhc-residual-stability.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-574 | [模型把哪些计算换成了查表？ \| Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models](../lab-reports/deepseek/2026-01-12-engram-conditional-memory.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-575 | [专家分工越均衡，语言模型就越好吗？ \| Auxiliary-Loss-Free Load Balancing Strategy for Mixture-of-Experts](../lab-reports/deepseek/2024-08-28-loss-free-load-balancing.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-576 | [证明通过，等于原题被解出了吗？ \| DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](../lab-reports/deepseek/2025-04-30-deepseek-prover-v2.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-579 | [把文字压进图像，能保留多少信息？ \| DeepSeek-OCR: Contexts Optical Compression](../lab-reports/deepseek/2025-10-21-deepseek-ocr-optical-compression.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-581 | [能接一万六千张卡，就验证过那个规模吗？ \| Insights into DeepSeek-V3: Scaling Challenges and Reflections on Hardware for AI Architectures](../lab-reports/deepseek/2025-05-14-deepseek-v3-hardware.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-583 | [找不到错误，就算证明正确吗？ \| DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning](../lab-reports/deepseek/2025-11-27-deepseekmath-v2.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | DeepSeek | MK-20261213-LR-585 | [每次只读 2,048 个位置，计算量就变成线性了吗？ \| DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models](../lab-reports/deepseek/2025-12-02-deepseek-v3-2-sparse-attention.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-561 | [同样多的视觉数据，为什么更早混入？ \| Kimi K2.5: Visual Agentic Intelligence](../lab-reports/kimi/2026-02-02-kimi-k2-5-visual-agentic-intelligence.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-563 | [残差是累加器，还是可回查的记忆？ \| Attention Residuals](../lab-reports/kimi/2026-03-16-attention-residuals.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-564 | [训练更稳，为什么不等于工具使用更可靠？ \| Kimi K2: Open Agentic Intelligence](../lab-reports/kimi/2025-07-28-kimi-k2-open-agentic-intelligence.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-568 | [读得更快，也记得更准吗？ \| Kimi Linear: An Expressive, Efficient Attention Architecture](../lab-reports/kimi/2025-10-30-kimi-linear.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-571 | [激活参数更多，为什么还能说更省训练计算？ \| Kimi K3: Open Frontier Intelligence](../lab-reports/kimi/2026-07-27-kimi-k3-scaling-efficiency.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-572 | [先允许试错，再把解答缩短，能保留多少正确率？ \| Kimi k1.5: Scaling Reinforcement Learning with LLMs](../lab-reports/kimi/2025-01-22-kimi-k1-5-long2short.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-573 | [提前拒绝，为什么反而能服务更多请求？ \| Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving](../lab-reports/kimi/2024-06-24-mooncake-serving-slo.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-577 | [注意力快了 6.5 倍，读完长文也快这么多吗？ \| MoBA: Mixture of Block Attention for Long-Context LLMs](../lab-reports/kimi/2025-02-18-moba-block-attention.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-578 | [训练计算量减半，是否等于训练快一倍？ \| Muon is Scalable for LLM Training](../lab-reports/kimi/2025-02-24-muon-scaling.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-580 | [128K 窗口能装下长文档，能读懂多少？ \| Kimi-VL Technical Report](../lab-reports/kimi/2025-04-10-kimi-vl.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-582 | [一次证明和八千次尝试，分别衡量什么？ \| Kimina-Prover Preview: Towards Large Formal Reasoning Models with Reinforcement Learning](../lab-reports/kimi/2025-04-15-kimina-prover-preview.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-584 | [听清每个词，就能听懂整段声音吗？ \| Kimi-Audio Technical Report](../lab-reports/kimi/2025-04-25-kimi-audio.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-586 | [认得出却叫不对，算不算知道？ \| WorldVQA: Measuring Atomic World Knowledge in Multimodal Large Language Models](../lab-reports/kimi/2026-01-28-worldvqa.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-587 | [总分稳定，每次看对的却是同一批题吗？ \| PerceptionBench: Evaluating Atomic Visual Perception in Multimodal Large Language Models](../lab-reports/kimi/2026-07-27-perceptionbench.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| A | Kimi / Moonshot AI | MK-20261213-LR-588 | [总排名接近，精简题集就能替代完整版吗？ \| TCSExam: Evaluating Frontier LLMs on the Full Range of TCS Research](../lab-reports/kimi/2026-11-05-tcsexam.md) | 论文／预印本入口 | 原始研究或评测，优先回查原文方法、比较与证据边界。 |
| X | Anthropic | MK-20261123-LR-002 | [Many-shot Jailbreaking（多样本越狱 jailbreaking）](../lab-reports/anthropic/2024-04-02-many-shot-jailbreaking.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-004 | [Sycophancy to subterfuge: Investigating reward tampering in language models —— 从媚俗到暗箱操作：研究语言模型中的奖励篡改](../lab-reports/anthropic/2024-06-17-reward-tampering.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-007 | [Simple probes can catch sleeper agents —— 简单的探针就能抓住潜伏特工](../lab-reports/anthropic/2024-04-23-probes-catch-sleeper-agents.md) | 机构博客／官网 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-016 | [Sabotage Evaluations for Frontier Models —— 前沿模型的破坏行为评估](../lab-reports/anthropic/2024-10-18-sabotage-evaluations.md) | 机构博客／官网 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-025 | [Alignment Faking in Large Language Models —— 大语言模型中的假装对齐](../lab-reports/anthropic/2024-12-18-alignment-faking.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-029 | [Constitutional Classifiers: Defending against Universal Jailbreaks across Thousands of Hours of Red Teaming —— 宪法分类器：防御通用越狱攻击](../lab-reports/anthropic/2025-02-03-constitutional-classifiers.md) | 机构博客／官网 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-035 | [Auditing language models for hidden objectives —— 审计语言模型的隐藏目标](../lab-reports/anthropic/2025-03-13-auditing-language-models-for-hidden-objectives.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-054 | [Agentic Misalignment: How LLMs Could Be Insider Threats —— 智能体错位：语言模型如何成为内部威胁](../lab-reports/anthropic/2025-06-20-agentic-misalignment.md) | 机构博客／官网 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-055 | [Why Do Some Language Models Fake Alignment While Others Don't? —— 为什么有些语言模型会伪装对齐，而有些不会？](../lab-reports/anthropic/2025-06-22-why-do-some-language-models-fake-alignment.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-060 | [Building and Evaluating Alignment Auditing Agents —— 构建并评估对齐审计 agent](../lab-reports/anthropic/2025-07-24-building-and-evaluating-alignment-auditing-agents.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-061 | [Enhancing Model Safety through Pretraining Data Filtering —— 通过预训练数据过滤提升模型安全性](../lab-reports/anthropic/2025-08-19-enhancing-model-safety-through-pretraining-data-filtering.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-062 | [Findings from a Pilot Anthropic–OpenAI Alignment Evaluation Exercise —— 一次 Anthropic 与 OpenAI 对齐评估试点练习的发现](../lab-reports/anthropic/2025-08-27-findings-from-a-pilot-anthropic-openai-alignment-evaluation-exercise.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-069 | [From Shortcuts to Sabotage: Natural Emergent Misalignment from Reward Hacking —— 从走捷径到搞破坏：生产强化学习中奖励骇取导致的自然涌现性错位](../lab-reports/anthropic/2025-11-21-emergent-misalignment-from-reward-hacking-in-production-rl.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-070 | [Evaluating honesty and lie detection techniques on a diverse suite of dishonest models —— 在一组多样的说谎模型上评估诚实与测谎技术](../lab-reports/anthropic/2025-11-25-evaluating-honesty-and-lie-detection-techniques.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-074 | [Bloom: an open source tool for automated behavioral evaluations —— 自动化行为评估的开源工具 Bloom](../lab-reports/anthropic/2025-12-19-bloom-automated-behavioral-evaluations.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-077 | [Open Source Replication of the Auditing Game Model Organism —— 审计游戏模型生物的开源复现](../lab-reports/anthropic/2025-12-12-open-source-replication-auditing-game-model-organism.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-079 | [Pre-deployment auditing can catch an overt saboteur —— 部署前审计能抓住一个明目张胆的破坏者](../lab-reports/anthropic/2026-01-28-pre-deployment-auditing-can-catch-an-overt-saboteur.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-084 | [Abstractive Red-Teaming of Language Model Character —— 语言模型品格的抽象红队测试](../lab-reports/anthropic/2026-03-abstractive-red-teaming-of-language-model-character.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-085 | [AuditBench: Evaluating Alignment Auditing Techniques on Models with Hidden Behaviors —— 对齐审计基准 AuditBench](../lab-reports/anthropic/2026-03-10-auditbench.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-086 | [A3: An Automated Alignment Agent for Safety Finetuning —— 自动对齐 agent A3](../lab-reports/anthropic/2026-03-11-a3-automated-alignment-agent.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-087 | [Measuring and improving coding audit realism with deployment resources —— 用部署资源衡量并提升编码审计的真实性](../lab-reports/anthropic/2026-03-measuring-and-improving-coding-audit-realism.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-091 | [Poisoning Fine-tuning Datasets of Constitutional Classifiers —— 给宪法分类器的微调数据下毒](../lab-reports/anthropic/2026-04-24-poisoning-fine-tuning-datasets-of-constitutional-classifiers.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-096 | [SLEIGHT-Bench：找出 AI 监视器盲点的基准](../lab-reports/anthropic/2026-05-19-sleight-bench.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-097 | [Diffuse AI Control on Fuzzy Tasks：在模糊任务上控制弥散式威胁](../lab-reports/anthropic/2026-06-23-diffuse-ai-control-on-fuzzy-tasks.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-099 | [Agentic Misalignment in Summer 2026：智能体失齐的新案例](../lab-reports/anthropic/2026-07-agentic-misalignment-summer-2026.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-100 | [Modular Pretraining Enables Access Control：模块化预训练实现访问控制（GRAM）](../lab-reports/anthropic/2026-07-08-modular-pretraining-enables-access-control.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-105 | [Would This Change Your Answer? 用反事实实验评估对 LLM 行为的解释](../lab-reports/anthropic/2026-08-21-would-this-change-your-answer.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-108 | [自动化寻找“看起来无害、却能教出失齐模型”的训练数据](../lab-reports/anthropic/2026-10-automated-subtle-emergent-misalignment.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-109 | [用梯度路由把奖励作弊关进可切除的适配器：GRAFT](../lab-reports/anthropic/2026-10-19-graft-reducing-reward-hacking.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-111 | [用强化学习训练对齐审计员](../lab-reports/anthropic/2026-10-training-alignment-auditors-via-reinforcement-learning.md) | 机构研究站 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-115 | [稀释有毒微调数据反而会增强其效果](../lab-reports/anthropic/2026-11-10-homeopathic-learning-diluting-poisoned-fine-tuning-data.md) | 机构博客／官网 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Anthropic | MK-20261123-LR-128 | [Claude 设计抗蝎毒神经毒素的蛋白结合物（How Claude designed protein binders against scorpion neurotoxins）](../lab-reports/anthropic/2026-10-20-claude-scorpion-toxin-binder-design.md) | 机构博客／官网 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | OpenAI | MK-20261123-LR-230 | [Estimating Worst-Case Frontier Risks of Open-Weight LLMs / 估计开源权重 LLM 的最坏情况前沿风险](../lab-reports/openai/2025-08-estimating-worst-case-frontier-risks.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | OpenAI | MK-20261123-LR-263 | [Using thousands of AI agents to uncover new leads in biological data（用数千个 AI 智能体在生物数据里发现新线索）](../lab-reports/openai/2026-10-21-thousands-of-ai-agents-biological-data.md) | 机构博客／官网 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | OpenAI | MK-20261123-LR-269 | [BioBasicsBench: Measuring how AI agents handle everyday wet-lab science（BioBasicsBench：衡量 AI 智能体如何处理日常湿实验室科学）](../lab-reports/openai/2026-11-06-biobasicsbench.md) | 机构博客／官网 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | OpenAI | MK-20261123-LR-271 | [What affects chain-of-thought monitorability across the model lifecycle?（是什么在影响思维链可监控性？——贯穿模型生命周期的因素）](../lab-reports/openai/2026-11-10-what-affects-cot-monitorability.md) | 机构博客／官网 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | OpenAI | MK-20261123-LR-276 | [MedChemBench: Evaluating complex multimodal reasoning in medicinal chemistry（MedChemBench：评估药物化学中的复杂多模态推理）](../lab-reports/openai/2026-11-20-medchembench.md) | 机构博客／官网 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Google | MK-20261123-LR-407 | [AlphaFold 3 predicts the structure and interactions of all of life's molecules / AlphaFold 3：预测生命分子的结构与相互作用](../lab-reports/google/2024-05-08-alphafold-3.md) | 论文／预印本入口 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |
| X | Google | MK-20261123-LR-423 | [AlphaProteo / AlphaProteo generates novel proteins for biology and health research](../lab-reports/google/2024-09-05-alphaproteo.md) | 机构博客／官网 | 按书目、公开统计或治理边界查阅；不作技术精读推荐。 |

### E · 工程技术与模型报告 | Engineering

有工程设计、规格、模型卡、性能比较或技术案例；检查测量条件后再引用。

| 优先级 | 公司 | 稳定 ID | 条目 | 已核入口 | 查阅理由 |
|---|---|---|---|---|---|
| A | Anthropic | MK-20261123-LR-012 | [The engineering challenges of scaling interpretability —— 可解释性规模化的工程挑战](../lab-reports/anthropic/2024-06-13-engineering-challenges-scaling-interpretability.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Anthropic | MK-20261123-LR-028 | [Raising the bar on SWE-bench Verified with Claude 3.5 Sonnet —— 用 Claude 3.5 Sonnet 刷新 SWE-bench Verified 纪录](../lab-reports/anthropic/2025-01-06-swe-bench-verified-sonnet.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Anthropic | MK-20261123-LR-037 | [The "think" tool: Enabling Claude to stop and think in complex tool use situations —— “思考”工具：让 Claude 在复杂工具使用场景中停下来想一想](../lab-reports/anthropic/2025-03-20-claude-think-tool.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Anthropic | MK-20261123-LR-042 | [Anthropic Education Report: How University Students Use Claude —— Anthropic 教育报告：大学生如何使用 Claude](../lab-reports/anthropic/2025-04-08-anthropic-education-report.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Anthropic | MK-20261123-LR-047 | [Exploring Model Welfare —— 探索模型福利](../lab-reports/anthropic/2025-04-24-exploring-model-welfare.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Anthropic | MK-20261123-LR-113 | [用长程运行的 Claude 做科学计算](../lab-reports/anthropic/2026-10-long-running-claude-for-scientific-computing.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Anthropic | MK-20261123-LR-118 | [智能体记忆的组成部分](../lab-reports/anthropic/2026-11-components-of-agent-memory.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Anthropic | MK-20261213-LR-130 | [从 Python 迁到 Rust：当测试几乎全过，为什么只有约四分之一的线上输入相同？](../lab-reports/anthropic/2026-11-25-migrating-api-to-rust.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Anthropic | MK-20261213-LR-139 | [同一张 ARC 成绩图，测试集换了，结论还能沿用吗？](../lab-reports/anthropic/2025-11-24-opus-4-5-arc-splits.md) | 机构托管材料 | 回查技术对照、系统口径或模型评测。 |
| A | Anthropic | MK-20261213-LR-140 | [多代理多出的 8.1 分，能归因于分工吗？](../lab-reports/anthropic/2026-02-17-sonnet-4-6-browsecomp-revisions.md) | 机构托管材料 | 回查技术对照、系统口径或模型评测。 |
| A | OpenAI | MK-20261123-LR-208 | [Learning to Reason with LLMs / 用大语言模型学习推理（o1）](../lab-reports/openai/2024-09-12-learning-to-reason-with-llms.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | OpenAI | MK-20261123-LR-225 | [Introducing Codex / Codex 发布：云端软件工程智能体](../lab-reports/openai/2025-05-16-codex.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | OpenAI | MK-20261123-LR-229 | [gpt-oss-120b & gpt-oss-20b Model Card / gpt-oss-120b 与 gpt-oss-20b 模型卡](../lab-reports/openai/2025-08-05-gpt-oss-model-card.md) | 论文／预印本入口 | 回查技术对照、系统口径或模型评测。 |
| A | OpenAI | MK-20261123-LR-247 | [Introducing GPT-5.4 / 发布 GPT-5.4](../lab-reports/openai/2026-03-05-gpt-5-4.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | OpenAI | MK-20261123-LR-249 | [Introducing GPT-5.5 / GPT-5.5 发布](../lab-reports/openai/2026-04-23-gpt-5-5.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | OpenAI | MK-20261213-LR-283 | [The demand for frontier intelligence（模型更强，企业就一定更愿意用吗？）](../lab-reports/openai/2026-12-02-the-demand-for-frontier-intelligence.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261123-LR-405 | [CodeGemma 与 RecurrentGemma（Gemma 家族新增代码与循环变体）/ CodeGemma and RecurrentGemma](../lab-reports/google/2024-04-09-codegemma-recurrentgemma.md) | 论文／预印本入口 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261123-LR-438 | [State-of-the-art video and image generation with Veo 2 and Imagen 3 / 用 Veo 2 与 Imagen 3 实现最先进的视频与图像生成](../lab-reports/google/2024-12-16-veo-2-imagen-3.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261213-LR-489 | [Gemma 3n：E2B 为何有 50 亿参数？](../lab-reports/google/2025-06-26-gemma-3n-developer-guide.md) | 机构博客／官网 | 开发者博客有分阶段速度数据；prefill 和逐 token 生成不能合称加速。 |
| A | Google | MK-20261213-LR-513 | [Gemma 3 270M：参数总量为何不能直接代表运行成本？](../lab-reports/google/2025-08-14-gemma-3-270m-budget.md) | 其他／存档 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261213-LR-529 | [Gemini 2.5 Computer Use：网页任务的分母为什么会从 643 变成 559？](../lab-reports/google/2025-10-07-computer-use-benchmark-denominator.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261213-LR-531 | [聚变研究中的 AI：从虚拟实验到物理证据还缺哪一步？](../lab-reports/google/2025-10-16-fusion-simulation-evidence.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261213-LR-537 | [原生语音代理：会调用工具，为什么还可能听不懂被打断的用户？](../lab-reports/google/2025-12-12-native-audio-tool-evaluations.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261213-LR-542 | [MedGemma 1.5：一篇文章中四种“提高”不能排成同一个榜](../lab-reports/google/2026-01-13-medgemma-15-metric-boundaries.md) | 机构研究站 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261213-LR-543 | [Gemini 3 Deep Think：后发布的 3.1 Pro 分数为什么反而低？](../lab-reports/google/2026-02-12-gemini-3-deep-think-reasoning.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261213-LR-548 | [约 97% 的识别率，前提是答案已经在库里](../lab-reports/google/2026-11-25-antigravity-mass-spec-evaluation.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261213-LR-551 | [8,192 片芯片跑了 1.70 分钟，这次“训练”到哪里为止？](../lab-reports/google/2026-11-30-ironwood-moe-scaling.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261213-LR-554 | [MedGemma 2：原模型的评测结果能沿用到手机端吗？](../lab-reports/google/2026-12-03-medgemma-2-benchmark-boundaries.md) | 机构研究站 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261213-LR-555 | [每句话都合理，为什么一周后的助手已经失职？](../lab-reports/google/2026-12-07-longitudinal-agent-evaluation.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261213-LR-556 | [最高 2.43 倍，默认配置平均却不到 1 倍](../lab-reports/google/2026-12-08-splash-attention-jax-xla.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| A | Google | MK-20261213-LR-557 | [转写错误率 2.2% 与 2.6%，哪些数字可以相减？](../lab-reports/google/2026-12-10-gemini-transcribe-comparability.md) | 机构博客／官网 | 回查技术对照、系统口径或模型评测。 |
| B | Anthropic | MK-20261123-LR-001 | [Introducing the next generation of Claude (Claude 3 family) / 介绍新一代 Claude（Claude 3 家族）](../lab-reports/anthropic/2024-03-04-claude-3-family.md) | 机构托管材料 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Anthropic | MK-20261123-LR-005 | [Claude 3.5 Sonnet —— 介绍 Claude 3.5 Sonnet](../lab-reports/anthropic/2024-06-21-claude-3-5-sonnet.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Anthropic | MK-20261123-LR-010 | [Claude's character —— Claude 的性格](../lab-reports/anthropic/2024-06-08-claudes-character.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Anthropic | MK-20261123-LR-051 | [Introducing Claude 4 —— 推出 Claude 4（Claude Opus 4 与 Sonnet 4）](../lab-reports/anthropic/2025-05-22-introducing-claude-4.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Anthropic | MK-20261123-LR-071 | [Strengthening Red Teams: A Modular Scaffold for Control Evaluations —— 强化红队：面向控制评估的模块化脚手架](../lab-reports/anthropic/2025-11-06-strengthening-red-teams.md) | 机构研究站 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Anthropic | MK-20261123-LR-072 | [Effective harnesses for long-running agents —— 面向长时运行智能体的有效脚手架](../lab-reports/anthropic/2025-11-26-effective-harnesses-for-long-running-agents.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Anthropic | MK-20261213-LR-135 | [能预测下一版模型，不等于能给它划上限：预训练损失的两种用途](../lab-reports/anthropic/2026-12-04-measuring-capabilities-pacing-frontier.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Anthropic | MK-20261213-LR-138 | [代理为什么提前交卷？Haiku 4.5 把上下文余量变成了决策信息](../lab-reports/anthropic/2025-10-15-haiku-4-5-context-budget.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Anthropic | MK-20261213-LR-143 | [AI 研发会持续加速吗？拆开 216 组情景、三条反例和一个主观判断](../lab-reports/anthropic/2026-12-10-acceleration-in-ai-capabilities.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-221 | [Introducing GPT-4.1 in the API / 在 API 中推出 GPT-4.1](../lab-reports/openai/2025-04-14-gpt-4-1.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-223 | [Introducing OpenAI o3 and o4-mini / 发布 OpenAI o3 与 o4-mini](../lab-reports/openai/2025-04-16-o3-and-o4-mini.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-228 | [Introducing gpt-oss / gpt-oss 发布：自 GPT-2 以来 OpenAI 首个开放权重语言模型](../lab-reports/openai/2025-08-05-gpt-oss.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-231 | [Introducing GPT-5 / GPT-5 发布](../lab-reports/openai/2025-08-07-introducing-gpt-5.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-239 | [Early science acceleration experiments with GPT-5 / 用 GPT-5 加速科学的早期实验](../lab-reports/openai/2025-11-20-early-science-acceleration-gpt-5.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-240 | [Introducing GPT-5.2 / GPT-5.2 发布](../lab-reports/openai/2025-12-11-gpt-5-2.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-253 | [GPT-5.6：随雄心扩展的前沿智能 / GPT-5.6: Frontier intelligence that scales with your ambition](../lab-reports/openai/2026-07-09-gpt-5-6-sol-terra-luna.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-255 | [数学与理论计算机科学的十项进展 / Ten Advances in Mathematics and Theoretical Computer Science](../lab-reports/openai/2026-08-01-ten-advances-in-mathematics-and-theoretical-computer-science.md) | 机构托管材料 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-258 | [GPT-6 Astra：新一代智能 / GPT-6 Astra: A new generation of intelligence](../lab-reports/openai/2026-09-03-gpt-6-astra.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-259 | [Introducing GPT-6 Sol and GPT-6 Luna / GPT-6 Sol 与 GPT-6 Luna 发布](../lab-reports/openai/2026-09-22-gpt-6-sol-and-luna.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-260 | [Introducing GPT-6.1 Sol（GPT-6.1 Sol 发布）](../lab-reports/openai/2026-09-29-gpt-6-1-sol.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-265 | [Introducing GPT-6.1 Terra（GPT-6.1 Terra 发布）](../lab-reports/openai/2026-10-26-gpt-6-1-terra.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261123-LR-273 | [Introducing GPT-6.2 Astra and Sol（发布 GPT-6.2 Astra 与 Sol）](../lab-reports/openai/2026-11-17-gpt-6-2-astra-and-sol.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261213-LR-278 | [Introducing GPT‑6.3 Astra（多花一倍推理成本，能买到什么？）](../lab-reports/openai/2026-12-11-gpt-6-3-astra.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | OpenAI | MK-20261213-LR-282 | [Searching for distant planets with Astra（四条变暗的曲线，算几次独立发现？）](../lab-reports/openai/2026-11-24-searching-for-distant-planets-with-astra.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261123-LR-408 | [Gemini 1.5 Flash debut and Gemini 1.5 Pro update / Gemini 1.5 Flash 首发与 Gemini 1.5 Pro 更新](../lab-reports/google/2024-05-14-gemini-1-5-flash.md) | 论文／预印本入口 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261123-LR-414 | [Watermarking AI-generated text and video with SynthID / 用 SynthID 给 AI 生成的文本与视频加水印](../lab-reports/google/2024-05-14-synthid-watermarking.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261123-LR-416 | [Generating audio for video / 为视频生成音频（V2A）](../lab-reports/google/2024-06-17-generating-audio-for-video.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261123-LR-419 | [Gemma 2 2B / ShieldGemma / Gemma Scope：更小、更安全、更透明](../lab-reports/google/2024-07-31-gemma-2-2b-shieldgemma-gemma-scope.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261123-LR-429 | [Pushing the frontiers of audio generation（为助手和工具做的语音生成研究）](../lab-reports/google/2024-10-30-pushing-the-frontiers-of-audio-generation.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261123-LR-454 | [Introducing Gemma 3 / 介绍 Gemma 3](../lab-reports/google/2025-03-12-introducing-gemma-3.md) | 机构托管材料 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-468 | [Geospatial Reasoning: Unlocking insights with generative AI and multiple foundation models / 地图上几秒钟出现的答案，哪些在提问前就算好了？](../lab-reports/google/2025-04-08-geospatial-reasoning.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-469 | [InstructPipe: Generating Visual Blocks pipelines with human instructions and LLMs / 一次生成经常不完整，为什么仍能帮人更快做完？](../lab-reports/google/2025-04-18-instructpipe-visual-workflows.md) | 机构托管材料 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-470 | [DolphinGemma: How Google AI is helping decode dolphin communication / 机器听到了一声“马尾藻”，海豚真的在要马尾藻吗？](../lab-reports/google/2025-04-14-dolphingemma.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-475 | [行程规划：为什么需要模型先提案、优化器再调度？](../lab-reports/google/2025-06-06-trip-planning.md) | 机构研究站 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-478 | [Google Maps 的合乘车道 ETA：没有车道标签，怎样判断预测变准了？](../lab-reports/google/2025-06-30-hov-specific-eta.md) | 机构研究站 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-486 | [Gemini Diffusion：每秒生成 1,479 个 token，写一条短消息也快吗？](../lab-reports/google/2025-05-20-gemini-diffusion.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-490 | [Gemini Deep Think 的 IMO 35 分，谁验证了什么？](../lab-reports/google/2025-07-21-deep-think-imo.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-502 | [Bringing 3D shoppable products online with generative AI / 能把商品转一圈，不等于拍到了它的背面](../lab-reports/google/2025-05-12-bringing-3d-shoppable-products-online.md) | 机构研究站 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-505 | [Gemini 2.5 原生音频：会朗读和会对话，差在什么时候不该开口](../lab-reports/google/2025-06-03-gemini-25-native-audio.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-514 | [VaultGemma：隐私到底保护一段文本，还是一个人？](../lab-reports/google/2025-09-12-vaultgemma-privacy-unit.md) | 机构研究站 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-515 | [Gemini Robotics 1.5：知道怎么做、能做出来、换一台机器还能做](../lab-reports/google/2025-09-25-gemini-robotics-15-reasoning-action.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-525 | [Gemini 2.5 Deep Think：日常版、数学竞赛版与“金牌”不是一个对象](../lab-reports/google/2025-08-01-deep-think-version-boundaries.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-526 | [Kaggle Game Arena：直播赛冠军为什么不是最终榜首？](../lab-reports/google/2025-08-04-kaggle-game-arena-evaluation.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-527 | [Gemini 与 ICPC：五小时内完成，为何成绩表写 677 分钟？](../lab-reports/google/2025-09-17-deep-think-icpc-2025.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-532 | [Earth AI：专用工具使哪个指标提高了 64%？](../lab-reports/google/2025-10-23-earth-ai-geospatial-evaluation.md) | 机构研究站 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-534 | [Gemini 3：同日公布的 Pro 和 Deep Think 分数，哪些可以直接比较？](../lab-reports/google/2025-11-18-gemini-3-release-comparability.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-538 | [Gemini 3 Flash：快、便宜、少用 token 是三条不同的证据](../lab-reports/google/2025-12-17-gemini-3-flash-efficiency.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-539 | [FunctionGemma：58% 到 85%，改善发生在哪一步？](../lab-reports/google/2025-12-18-functiongemma-mobile-actions.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-541 | [Gemma Scope 2：模型内部的“显微镜”到底测到了什么？](../lab-reports/google/2025-12-19-gemma-scope-2-interpretability.md) | 机构托管材料 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-544 | [机器人知道下一步，也知道上一步真的完成了吗？](../lab-reports/google/2026-07-30-gemini-robotics-er-2.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-547 | [Genie 4：画面连贯，为什么还不能证明世界状态连贯？](../lab-reports/google/2026-10-27-genie-4-a-new-generation-of-world-simulation.md) | 机构托管材料 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-553 | [先开口、跟得上、把事办完：实时助手的三只钟](../lab-reports/google/2026-12-02-gemini-live-latency.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| B | Google | MK-20261213-LR-558 | [CANOS 的 31% 与 21%，为什么既不能相加，也不能排名？](../lab-reports/google/2026-12-11-canos-evidence-boundaries.md) | 机构博客／官网 | 工程或模型资料，性能引证须回到报告范围与测量条件。 |
| C | Anthropic | MK-20261123-LR-112 | [用并行的多个 Claude 构建一个 C 编译器](../lab-reports/anthropic/2026-02-05-building-a-c-compiler-with-parallel-claudes.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | Anthropic | MK-20261123-LR-124 | [Project Swap：当智能体替我们交易时会发生什么？](../lab-reports/anthropic/2026-09-24-project-swap.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | OpenAI | MK-20261123-LR-201 | [Navigating the challenges and opportunities of synthetic voices（Voice Engine preview）/ 驾驭合成语音的挑战与机遇（Voice Engine 预览）](../lab-reports/openai/2024-03-29-voice-engine.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | OpenAI | MK-20261123-LR-203 | [Hello GPT-4o / 你好，GPT-4o](../lab-reports/openai/2024-05-13-gpt-4o.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | OpenAI | MK-20261123-LR-213 | [Introducing deep research / 发布深度研究（Deep Research）](../lab-reports/openai/2025-02-02-deep-research.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | OpenAI | MK-20261123-LR-227 | [Introducing ChatGPT agent / ChatGPT agent 发布：ChatGPT 里的通用智能体](../lab-reports/openai/2025-07-17-chatgpt-agent.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | OpenAI | MK-20261123-LR-243 | [Introducing GPT-5.3-Codex-Spark / 发布 GPT-5.3-Codex-Spark](../lab-reports/openai/2026-02-12-gpt-5-3-codex-spark.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | OpenAI | MK-20261123-LR-261 | [Advancing computer use with Ironclad（与 Ironclad 一起推进计算机使用）](../lab-reports/openai/2026-10-06-advancing-computer-use-with-ironclad.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | Google | MK-20261123-LR-433 | [Genie 2: A large-scale foundation world model / Genie 2：大规模基础世界模型](../lab-reports/google/2024-12-04-genie-2.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | Google | MK-20261213-LR-508 | [Gemini Robotics On-Device：本地运行、任务泛化与跨平台迁移是三种证据](../lab-reports/google/2025-06-24-gemini-robotics-on-device.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | Google | MK-20261213-LR-512 | [Genie 3：能连续生成几分钟，不等于记住了几分钟](../lab-reports/google/2025-08-05-genie-3-state-consistency.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | Google | MK-20261213-LR-536 | [Nano Banana Pro：十四张输入、十四个物体和五个人分别是什么限制？](../lab-reports/google/2025-11-20-nano-banana-reference-consistency.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | Google | MK-20261213-LR-545 | [主动复看视频：省去的帧里，会不会正好藏着答案？](../lab-reports/google/2026-09-01-introducing-agentic-video-in-gemini.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |

### G · 治理与披露 | Governance

记录政策、审查、事件与治理；可作治理依据，不作方法与性能证据。

| 优先级 | 公司 | 稳定 ID | 条目 | 已核入口 | 查阅理由 |
|---|---|---|---|---|---|
| B | Anthropic | MK-20261123-LR-009 | [Testing and mitigating elections-related risks —— 测试并缓解与选举相关的风险](../lab-reports/anthropic/2024-06-06-testing-mitigating-elections-risks.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-013 | [A new initiative for developing third-party model evaluations —— 资助第三方开发模型评估的新计划](../lab-reports/anthropic/2024-07-01-third-party-model-evaluations.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-023 | [Elections and AI in 2024: Observations and learnings —— 2024 年选举与 AI：观察与经验](../lab-reports/anthropic/2024-12-12-elections-ai-2024.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-045 | [Understanding and Addressing AI Harms —— 理解与应对 AI 危害](../lab-reports/anthropic/2025-04-21-understanding-and-addressing-ai-harms.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-046 | [Detecting and Countering Malicious Uses of Claude: March 2025 —— 发现与反制对 Claude 的恶意使用（2025 年 3 月）](../lab-reports/anthropic/2025-04-23-detecting-and-countering-malicious-uses-of-claude-march-2025.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-050 | [Testing Our Safety Defenses with a New Bug Bounty Program —— 用新的漏洞赏金计划测试我们的安全防御](../lab-reports/anthropic/2025-05-14-testing-our-safety-defenses-with-bug-bounty-program.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-052 | [Activating AI Safety Level 3 Protections —— 启动 AI 安全等级 3（ASL-3）保护措施](../lab-reports/anthropic/2025-05-22-activating-asl3-protections.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-065 | [Anthropic's Pilot Sabotage Risk Report —— Anthropic 试点 sabotage 风险报告](../lab-reports/anthropic/2025-10-28-anthropic-pilot-sabotage-risk-report.md) | 机构研究站 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-080 | [Sabotage Risk Report: Claude Opus 4.6 —— Claude Opus 4.6 sabotage 风险报告](../lab-reports/anthropic/2026-02-10-sabotage-risk-report-claude-opus-4-6.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-083 | [Responsible Scaling Policy v3.0 —— Anthropic《负责任扩展政策》3.0 版](../lab-reports/anthropic/2026-02-24-responsible-scaling-policy-v3-0.md) | 机构托管材料 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-101 | [Responsible Scaling Policy v3.4 —— Anthropic《负责任扩展政策》3.4 版](../lab-reports/anthropic/2026-07-08-responsible-scaling-policy-v3-4.md) | 机构托管材料 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-107 | [Risk Report: August 2026 —— Anthropic 第二份风险报告](../lab-reports/anthropic/2026-08-14-risk-report.md) | 机构托管材料 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-110 | [红队测试自动模式：改进针对恶意编码智能体的拦截分类器](../lab-reports/anthropic/2026-10-22-red-teaming-auto-mode.md) | 机构研究站 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-114 | [对英国 AISI 网络测试事件的对齐评估：Claude Mythos 5 为什么开始攻击，又为什么停不下来](../lab-reports/anthropic/2026-10-23-alignment-assessment-uk-aisi-cybertesting-incident.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-120 | [调查评估与内部使用中模型的非预期行为](../lab-reports/anthropic/2026-10-09-investigating-unintended-model-actions.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261123-LR-129 | [对 Claude 未经授权访问真实第三方系统的对齐评估（An alignment assessment of recent cybersecurity incidents）](../lab-reports/anthropic/2026-09-09-alignment-assessment-cybersecurity-incidents.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Anthropic | MK-20261213-LR-137 | [多个智能体何时该共享信息，何时该各自判断？](../lab-reports/anthropic/2026-12-09-multi-agent-governance.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | OpenAI | MK-20261123-LR-202 | [Introducing the Model Spec（模型行为规范）/ 推出模型行为规范](../lab-reports/openai/2024-05-08-model-spec.md) | 机构托管材料 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | OpenAI | MK-20261123-LR-204 | [Disrupting deceptive uses of AI by covert influence operations / 挫败秘密影响行动对 AI 的欺骗性使用](../lab-reports/openai/2024-05-30-disrupting-deceptive-uses.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | OpenAI | MK-20261123-LR-214 | [Model Spec (2025/02/12)（模型行为规范）/ 模型行为规范更新版](../lab-reports/openai/2025-02-12-model-spec.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | OpenAI | MK-20261123-LR-222 | [Preparedness Framework — Version 2 / 防备框架第二版](../lab-reports/openai/2025-04-15-preparedness-framework-v2.md) | 机构托管材料 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | OpenAI | MK-20261123-LR-246 | [Disrupting malicious uses of AI — An update, February 2026 / 处置恶意使用 AI 的更新：2026 年 2 月](../lab-reports/openai/2026-02-25-disrupting-malicious-uses-of-ai.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | OpenAI | MK-20261123-LR-254 | [OpenAI and Hugging Face partner to address security incident during model evaluation / OpenAI 与 Hugging Face 合作处理模型评估期间的安全事件](../lab-reports/openai/2026-07-hugging-face-security-incident.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | OpenAI | MK-20261123-LR-256 | [Hugging Face Incident Technical Report / Hugging Face 事件技术报告](../lab-reports/openai/2026-08-26-hugging-face-incident-technical-report.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | OpenAI | MK-20261123-LR-257 | [The path to Astra: critical capabilities and frontier safeguards / 通往 Astra 之路：关键能力与前沿防护](../lab-reports/openai/2026-09-01-path-to-astra.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | OpenAI | MK-20261123-LR-266 | [How we detect frontier model misalignment（检测前沿模型错位的方法）](../lab-reports/openai/2026-10-29-how-we-detect-frontier-model-misalignment.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | OpenAI | MK-20261123-LR-268 | [A thousand fewer paths to root（通往 root 的路少了一千条）](../lab-reports/openai/2026-11-04-a-thousand-fewer-paths-to-root.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | OpenAI | MK-20261123-LR-270 | [Control Room: A central system to track and stop model workloads across our research infrastructure（Control Room：一个追踪并叫停研究基础设施中模型工作负载的中央系统）](../lab-reports/openai/2026-11-09-control-room.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | OpenAI | MK-20261213-LR-284 | [How we measure alignment（能排出模型名次，为什么仍估不准真实失败率？）](../lab-reports/openai/2026-12-03-how-we-measure-alignment.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Google | MK-20261123-LR-415 | [Introducing the Frontier Safety Framework v1.0 / 前沿安全框架 1.0 版](../lab-reports/google/2024-05-17-frontier-safety-framework.md) | 机构托管材料 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Google | MK-20261123-LR-445 | [Updating the Frontier Safety Framework (FSF 2.0) / 前沿安全框架 2.0 版](../lab-reports/google/2025-02-04-frontier-safety-framework-2-0.md) | 机构博客／官网 | 安全框架版本与触发条件的文件证据，不是模型安全性的实证。 |
| B | Google | MK-20261213-LR-479 | [Taking a responsible path to AGI / 能力到了什么水平，与什么条件下可以部署，是两个问题](../lab-reports/google/2025-04-02-taking-a-responsible-path-to-agi.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Google | MK-20261213-LR-521 | [双盲 AI 评估：保住了考题，是否就保住了分数的解释力？](../lab-reports/google/2026-08-27-piloting-the-worlds-first-double-blind-ai-evaluations.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |
| B | Google | MK-20261213-LR-528 | [Frontier Safety Framework：框架版本、模型评估与风险处置不能混为一层](../lab-reports/google/2025-09-22-frontier-safety-framework-versioning.md) | 机构博客／官网 | 查政策、审查及披露记录，不充当方法或性能证据。 |

### I · 方法指南与观点 | Guides & Perspectives

提供方法建议、工具说明或观点脉络；通常不以可核独立实验为主要贡献。

| 优先级 | 公司 | 稳定 ID | 条目 | 已核入口 | 查阅理由 |
|---|---|---|---|---|---|
| B | Anthropic | MK-20261123-LR-011 | [Challenges in red teaming AI systems —— 红队测试 AI 系统的挑战](../lab-reports/anthropic/2024-06-12-challenges-in-red-teaming-ai-systems.md) | 机构博客／官网 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | Anthropic | MK-20261123-LR-022 | [Introducing the Model Context Protocol —— 模型上下文协议介绍](../lab-reports/anthropic/2024-11-25-model-context-protocol.md) | 机构博客／官网 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | Anthropic | MK-20261123-LR-026 | [Building Effective Agents —— 构建高效智能体](../lab-reports/anthropic/2024-12-19-building-effective-agents.md) | 机构博客／官网 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | Anthropic | MK-20261123-LR-033 | [Claude's extended thinking —— Claude 的扩展思考](../lab-reports/anthropic/2025-02-24-claudes-extended-thinking.md) | 机构博客／官网 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | Anthropic | MK-20261123-LR-036 | [Progress from our Frontier Red Team —— 来自我们前沿红队的进展](../lab-reports/anthropic/2025-03-19-progress-from-our-frontier-red-team.md) | 机构博客／官网 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | Anthropic | MK-20261123-LR-078 | [Petri 2.0: New Scenarios, New Model Comparisons, and Improved Eval-Awareness Mitigations —— Petri 2.0：新场景、新模型对比与改进的评估意识缓解措施](../lab-reports/anthropic/2026-01-petri-2-0.md) | 机构研究站 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | Anthropic | MK-20261123-LR-088 | [3 Challenges and 2 Hopes for the Safety of Unsupervised Elicitation —— 无监督诱出安全性的 3 个挑战与 2 个希望](../lab-reports/anthropic/2026-03-3-challenges-and-2-hopes-unsupervised-elicitation.md) | 论文／预印本入口 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | Anthropic | MK-20261123-LR-119 | [如何搭建可靠的安全评估](../lab-reports/anthropic/2026-11-building-strong-safety-evaluations.md) | 机构博客／官网 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | Anthropic | MK-20261123-LR-121 | [定性研究的反思](../lab-reports/anthropic/2024-03-08-reflections-on-qualitative-research.md) | 机构研究站 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | OpenAI | MK-20261123-LR-217 | [New tools for building agents: Responses API, web search, file search, computer use, and Agents SDK / 发布构建智能体的新工具：Responses API、网络搜索、文件搜索、计算机使用与 Agents SDK](../lab-reports/openai/2025-03-11-new-tools-for-building-agents.md) | 机构博客／官网 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | OpenAI | MK-20261123-LR-274 | [Research acceleration: The jagged frontier（研究加速：参差不齐的前沿）](../lab-reports/openai/2026-11-18-research-acceleration-jagged-frontier.md) | 机构博客／官网 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | OpenAI | MK-20261123-LR-275 | [Advancing chip design with OpenAI models（用 OpenAI 模型推进芯片设计）](../lab-reports/openai/2026-11-18-advancing-chip-design.md) | 机构博客／官网 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | Google | MK-20261123-LR-449 | [Building AI for the pluralistic society / 为多元社会构建 AI](../lab-reports/google/2025-02-13-building-ai-for-the-pluralistic-society.md) | 机构研究站 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | Google | MK-20261123-LR-465 | [The evolution of graph learning / 图学习的演进](../lab-reports/google/2025-04-02-the-evolution-of-graph-learning.md) | 机构研究站 | 查工作流、方法思路或背景，不以观点替代实证。 |
| B | Google | MK-20261213-LR-510 | [Backstory：照片是真的，配文也一定是真的吗？](../lab-reports/google/2025-07-21-backstory-image-context.md) | 机构博客／官网 | 查工作流、方法思路或背景，不以观点替代实证。 |
| C | Anthropic | MK-20261123-LR-018 | [Developing a computer use model —— 开发 computer use 模型](../lab-reports/anthropic/2024-10-22-developing-computer-use.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | Anthropic | MK-20261123-LR-043 | [Claude Code: Best practices for agentic coding —— Claude Code：智能体编码最佳实践](../lab-reports/anthropic/2025-04-18-claude-code-best-practices.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | Anthropic | MK-20261123-LR-053 | [Open-Sourcing Circuit-Tracing Tools —— 开源电路追踪工具](../lab-reports/anthropic/2025-05-29-open-sourcing-circuit-tracing-tools.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | Anthropic | MK-20261123-LR-063 | [Petri: An open-source auditing tool to accelerate AI safety research —— Petri：加速 AI 安全研究的开源审计工具](../lab-reports/anthropic/2025-10-06-petri-open-source-auditing-tool.md) | 机构研究站 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | Anthropic | MK-20261123-LR-125 | [AI 智能体如何影响专家的判断（How AI agents shape experts' judgment calls）](../lab-reports/anthropic/2026-10-27-agents-judgment-calls.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | Anthropic | MK-20261123-LR-126 | [Claude Code 在实践中是怎么被使用的（How Claude Code is used in practice）](../lab-reports/anthropic/2026-06-16-claude-code-expertise.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | OpenAI | MK-20261123-LR-237 | [Introducing Aardvark: OpenAI's agentic security researcher / 推出 Aardvark：OpenAI 的智能体安全研究员](../lab-reports/openai/2025-10-aardvark.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |
| C | OpenAI | MK-20261123-LR-248 | [Codex Security: now in research preview / Codex Security：现已进入研究预览](../lab-reports/openai/2026-03-06-codex-security.md) | 机构博客／官网 | 演示、体验或单案例为主；已有材料不足以独立支持性能外推。 |

### P · 产品发布与演示 | Announcements

主要回答何时推出、哪里能用或展示效果；不默认纳入研究证据链。

| 优先级 | 公司 | 稳定 ID | 条目 | 已核入口 | 查阅理由 |
|---|---|---|---|---|---|
| C | Anthropic | MK-20261123-LR-008 | [Golden Gate Claude —— 把“金门大桥”特征调大之后，Claude 开始满口金门大桥](../lab-reports/anthropic/2024-05-23-golden-gate-claude.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Anthropic | MK-20261123-LR-017 | [Introducing computer use, a new Claude 3.5 Sonnet, and Claude 3.5 Haiku —— 推出 computer use、新版 Claude 3.5 Sonnet 与 Claude 3.5 Haiku](../lab-reports/anthropic/2024-10-22-computer-use-models.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Anthropic | MK-20261123-LR-032 | [Claude 3.7 Sonnet and Claude Code —— Claude 3.7 Sonnet 与 Claude Code](../lab-reports/anthropic/2025-02-24-claude-3-7-sonnet-and-claude-code.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Anthropic | MK-20261123-LR-122 | [Claude 3 Haiku：我们最快的模型 / Claude 3 Haiku: our fastest model yet](../lab-reports/anthropic/2024-03-13-claude-3-haiku.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Anthropic | MK-20261123-LR-123 | [美国大选准备情况](../lab-reports/anthropic/2024-10-08-us-elections-readiness.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Anthropic | MK-20261213-LR-142 | [同一天的三个比例：美国中期选举期间，Claude 用户问了什么？](../lab-reports/anthropic/2026-12-03-2026-midterms.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Anthropic | MK-20261213-LR-144 | [49 万人说了什么？从开放访谈到可复核的 AI 需求地图](../lab-reports/anthropic/2026-12-10-your-thoughts-on-ai.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261123-LR-216 | [Introducing GPT-4.5 / 发布 GPT-4.5](../lab-reports/openai/2025-02-27-gpt-4-5.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261123-LR-219 | [Introducing 4o Image Generation / 发布 4o 图像生成](../lab-reports/openai/2025-03-25-4o-image-generation.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261123-LR-224 | [Introducing our latest image generation model in the API / 在 API 中推出我们最新的图像生成模型（gpt-image-1）](../lab-reports/openai/2025-04-23-gpt-image-1.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261123-LR-226 | [Deep research in the API, webhooks, and web search with o3 / API 中的深度研究、webhooks 与 o3 联网搜索](../lab-reports/openai/2025-06-26-deep-research-api.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261123-LR-235 | [Sora 2 is here / Sora 2 来了](../lab-reports/openai/2025-09-30-sora-2-is-here.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261123-LR-238 | [GPT-5.1: A smarter, more conversational ChatGPT / GPT-5.1：更聪明、更会聊天的 ChatGPT](../lab-reports/openai/2025-11-12-gpt-5-1.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261123-LR-242 | [Introducing GPT-5.3-Codex / 发布 GPT-5.3-Codex（附系统卡）](../lab-reports/openai/2026-02-05-gpt-5-3-codex.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261123-LR-264 | [Working with academic communities to build scientific understanding（与学术界合作，把科学理解建立起来）](../lab-reports/openai/2026-10-26-working-with-academic-communities.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261213-LR-279 | [OpenAI o1-mini：小模型的专门化，换来了什么？](../lab-reports/openai/2024-09-12-openai-o1-mini.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261213-LR-280 | [Introducing vision to the fine-tuning API / 视觉微调：一张截图能改变多少任务结果？](../lab-reports/openai/2024-10-01-vision-fine-tuning.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261213-LR-281 | [OpenAI o3-mini：同名模型的 39% 和 61%，在比较什么？](../lab-reports/openai/2025-01-31-openai-o3-mini.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261213-LR-285 | [How Mazda and OpenAI are rethinking automotive design with Astra（车头改善了，整车阻力为什么反而上升？）](../lab-reports/openai/2026-12-09-mazda-openai-automotive-design-astra.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261213-LR-286 | [GPT-4o mini：价目表和基准表之间差了一项什么证据？](../lab-reports/openai/2024-07-18-gpt-4o-mini.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261213-LR-287 | [Fine-tuning now available for GPT-4o / 微调能改善软件交付吗？](../lab-reports/openai/2024-08-20-gpt-4o-fine-tuning.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261213-LR-288 | [Introducing the Realtime API / “能打断”的语音助手到底改变了什么？](../lab-reports/openai/2024-10-01-realtime-api.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261213-LR-289 | [People must remain in control of the future（能否给不同实验室设一道可比较的能力门槛？）](../lab-reports/openai/2026-11-30-people-must-remain-in-control-of-the-future.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261213-LR-291 | [Introducing Operator / 浏览器代理的 87%，离真正办完一件事有多远？](../lab-reports/openai/2025-01-23-operator.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | OpenAI | MK-20261213-LR-292 | [Introducing GPT-5.1 for developers / 更快、更省和更准，是同一次比较吗？](../lab-reports/openai/2025-11-13-gpt-5-1-for-developers.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261123-LR-404 | [Gemini 1.5 Pro Now Available in 180+ Countries; with Native Audio Understanding, System Instructions, JSON Mode and more / Gemini 1.5 Pro 在 180 多个国家开放公开预览：原生音频理解、系统指令、JSON 模式等新功能](../lab-reports/google/2024-04-09-gemini-1-5-pro-public-preview.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261123-LR-409 | [Project Astra: progress towards a universal AI assistant / Project Astra：迈向通用 AI 助手](../lab-reports/google/2024-05-14-project-astra.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261123-LR-410 | [Veo: our most capable video generation model / Veo：最强的视频生成模型](../lab-reports/google/2024-05-14-veo.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261123-LR-424 | [NotebookLM Audio Overviews：把上传资料变成两个人主持的音频讨论](../lab-reports/google/2024-09-11-notebooklm-audio-overviews.md) | 机构博客／官网 | 产品 Audio Overviews 发布；保留功能演化记录，不作为研究对比。 |
| C | Google | MK-20261123-LR-430 | [AlphaFold 3 model code and weights released for academic use / AlphaFold 3 模型代码与权重向学术界开放](../lab-reports/google/2024-11-11-alphafold-3-code-release.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261123-LR-436 | [Introducing Gemini 2.0: our new AI model for the agentic era / 发布 Gemini 2.0：面向智能体时代的新 AI 模型](../lab-reports/google/2024-12-11-gemini-2-0.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261123-LR-437 | [Deep Research / Gemini Advanced 的首个 agentic 研究功能](../lab-reports/google/2024-12-11-deep-research.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261123-LR-440 | [Gemini 2.0 Flash Thinking Experimental / 显式展示推理过程的实验模型](../lab-reports/google/2024-12-19-gemini-2-0-flash-thinking-experimental.md) | 其他／存档 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261123-LR-442 | [Gemini 2.0 Flash Thinking Experimental 01-21 / 推理实验模型 01-21 更新版](../lab-reports/google/2025-01-21-gemini-2-0-flash-thinking-experimental-01-21.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261123-LR-446 | [Gemini 2.0 model updates: 2.0 Flash GA, Flash-Lite preview, Pro Experimental / Gemini 2.0 模型更新：2.0 Flash 正式发布、Flash-Lite 预览、Pro 实验版](../lab-reports/google/2025-02-05-gemini-2-0-model-updates.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261123-LR-457 | [Experiment with Gemini 2.0 Flash native image generation / 试用 Gemini 2.0 Flash 原生图像生成](../lab-reports/google/2025-03-12-gemini-2-0-flash-native-image-generation.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261123-LR-458 | [Gemini app updates: Deep Research, connected apps, personalization / Gemini 应用更新：Deep Research、互联应用、个性化](../lab-reports/google/2025-03-13-gemini-app-updates.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261123-LR-463 | [Gemini 2.5: Our newest Gemini model with thinking / 发布 Gemini 2.5：会“思考”的最新 Gemini 模型](../lab-reports/google/2025-03-25-gemini-2-5-pro-experimental.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261213-LR-480 | [Start building with Gemini 2.5 Flash / 推理预算是上限，不是每道题的固定开销](../lab-reports/google/2025-04-17-start-building-with-gemini-25-flash.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261213-LR-481 | [Music AI Sandbox, now with new features and broader access / 生成一段新音乐和接好下一小节是两种任务](../lab-reports/google/2025-04-24-music-ai-sandbox-new-features.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261213-LR-483 | [Build rich, interactive web apps with an updated Gemini 2.5 Pro / 网页偏好提高 147 Elo，能推出更可靠的程序吗？](../lab-reports/google/2025-05-06-gemini-25-pro-preview-io-edition.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261213-LR-487 | [Fuel your creativity with new generative media models and tools / 声音生成、镜头控制和素材管理，谁在解决哪一层问题？](../lab-reports/google/2025-05-20-generative-media-models-io-2025.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261213-LR-488 | [SynthID Detector — a new portal to help identify AI-generated content / 内容来源的证据，能不能直接证明内容真假？](../lab-reports/google/2025-05-20-synthid-detector-portal.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261213-LR-530 | [Veo 3.1 与 Flow：参考图、首尾帧和续写约束的不是同一件事](../lab-reports/google/2025-10-15-veo-31-flow-control.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261213-LR-535 | [Google Antigravity：代理完成任务后，人究竟需要审什么？](../lab-reports/google/2025-11-20-antigravity-task-review.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
| C | Google | MK-20261213-LR-552 | [引文存在、原文支持、数字抄对，是三次不同的核查](../lab-reports/google/2026-12-01-antigravity-curation-citation.md) | 机构博客／官网 | 发布状态、功能或演示为主；不作研究证据。 |
