# OpenAI 增量跟踪｜2026-11-24 至 2026-12-12（UTC）

> ID：MK-20261213-NT-007 · 版本：v1.0 · 创建：2026-12-13 · 更新：2026-12-13
> 状态：新窗口索引；清单不计为精读。

- LR-277 · [How much water and electricity does AI use?（一次查询的水电账是怎么算出来的？）](../05-lab-reports/openai/2026-12-09-inference-water-and-energy-use.md)
- LR-278 · [Introducing GPT‑6.3 Astra（多花一倍推理成本，能买到什么？）](../05-lab-reports/openai/2026-12-11-gpt-6-3-astra.md)

> 基线：旧总索引截至 2026-11-23，124 条。以下不重排旧编号。核查于 2026-12-12 UTC；12 日当天尚可能有晚发或补录。
>
> 入口：[OpenAI RSS](https://openai.com/news/rss.xml) · [新闻页](https://openai.com/news/) · [研究索引](https://openai.com/research/index/) · [研究概览](https://openai.com/research/)。RSS 这次返回 1,459 条；按 pubDate 转 UTC、去查询串、片段及尾斜杠后，窗口内有 34 个唯一链接，未与旧索引中的 URL 匹配。13 条位于客户故事、1 条位于政策目录，本轮不纳入技术博客。其余 20 条 /index/ 分列如下。研究索引另有 [12-11 官方系统卡](https://deploymentsafety.openai.com/gpt-6-3-astra)，与发布文关联，保留独立入口，不作为第二次模型发布。研究概览中的另一标题指向同一篇发布文。水电博客与配套报告按一项计。
>
> **本批分工：2 篇精读，4 篇初筛后值得续读，14 篇仅作范围记录；另有 1 份系统卡。** “未见”仅指这次 RSS 和索引快照，没有遍历开发者站、帮助中心、全部专题子站及会议论文。11-25 至 11-29、12-06 至 12-07、12-12 的 RSS 未见新增，不代表全站未发布。新闻列表首屏只到 12-05，单看首屏会漏掉系外行星、对齐评测等条目。

### 20 篇主站记录及取舍

| 日期 | 原文 | 本批状态与下一步 |
|---|---|---|
| 11-24 | [Searching for distant planets with Astra](https://openai.com/index/searching-for-distant-planets-with-astra/) | 续读。约十万颗恒星的搜索中，两条周期信号得到独立检出；复现同一信号不等于证实行星。 |
| 11-24 | [GPT-6 models demonstrate intrinsic protein-design capabilities](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/) | 仅登记研究题名。 |
| 11-30 | [People must remain in control of the future](https://openai.com/index/people-must-remain-in-control-of-the-future/) | 立场文，暂不展开。 |
| 12-01 | [OpenAI and AWS expand partnership at re:Invent](https://openai.com/index/openai-aws-reinvent-2026/) | 合作公告。 |
| 12-02 | [Bringing dots to more people in ChatGPT](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) | 产品扩围，暂存。 |
| 12-02 | [Joint statement on transition to post-quantum cryptography](https://openai.com/index/joint-statement-post-quantum-cryptography/) | 联合声明，仅存元数据。 |
| 12-02 | [Salesforce partnership](https://openai.com/index/expanding-our-salesforce-partnership/) | 合作公告。 |
| 12-02 | [The demand for frontier intelligence](https://openai.com/index/the-demand-for-frontier-intelligence/) | 续读。4 月 20 日至 11 月 22 日，样本内每周每活跃企业用户的前沿模型请求量增至 3.5 倍，全部模型为 1.4 倍。应复核活跃用户构成，不应把使用量增长当生产率改善。 |
| 12-03 | [How we measure alignment](https://openai.com/index/how-we-measure-alignment/) | 续读。静态测试、部署观察、主动寻找失败各自的分母不同。找到一次失败不能推算线上发生率。 |
| 12-04 | [Expanding AI access for California’s public servants](https://openai.com/index/expanding-ai-access-california-government/) | 公共部门应用。 |
| 12-05 | [Joint statement from OpenAI and Anthropic](https://openai.com/index/joint-statement-recent-advances-cryptography/) | 与 12-02 不同的声明；跨公司合并时只计同一事件一次。 |
| 12-08 | [Millennium expands access](https://openai.com/index/millennium-expands-openai-access/) | 合作公告。 |
| 12-08 | [Scaling a coordinated response to critical vulnerabilities](https://openai.com/index/vulnerability-response-with-ai/) | 仅存元数据。 |
| 12-09 | [How much water and electricity does AI use?](https://openai.com/index/how-much-water-and-electricity-does-ai-use/) | 精读。虽然归在 Global Affairs，另附 18 页方法报告。 |
| 12-09 | [How Mazda and OpenAI are rethinking automotive design with Astra](https://openai.com/index/mazda-openai-automotive-design-astra/) | 优先续读。局部压差指标改善 12.8%、整车仿真阻力降 9.3%、用 400 辆训练的代理模型平均阻力预测误差 0.95%，三项分母不同，均不能直接等同道路实测。 |
| 12-09 | [OpenAI and Moonshot](https://openai.com/index/violence-interventions-in-chatgpt/) | 治理类，仅存元数据。 |
| 12-10 | [Reconstructing molecular structures with AI](https://openai.com/index/reconstructing-molecular-structures-with-ai/) | 仅登记研究题名。 |
| 12-10 | [Honoring human rights defenders](https://openai.com/index/honoring-human-rights-defenders/) | 公共事务。 |
| 12-10 | [Investing in San Francisco](https://openai.com/index/investing-in-san-francisco-housing/) | 公共事务。 |
| 12-11 | [Introducing GPT‑6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 精读。主榜、五档图、独立标注的 AA 图与持续模式分开记录。 |
