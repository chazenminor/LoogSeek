# OpenAI 历史索引：第三轮补读与待证项核查

2026-12-13（北京时间）｜历史收录截止 2026-11-23｜本轮仅处理第二轮列作“建议独立阅读”的 5 项及待证 #82，不重开并读或安全保留项。

**五项均已形成正式稿。** 按三轮稿件合并计算，旧索引 124 项中，76 份原有稿 + 8 份补读稿 = 84 份正式精读稿；另有 3 条短注、23 项并读、10 项事件记录、1 项待证、3 项安全保留。分类不等于阅读全文。这里不改原仓库、不分配新 LR 编号。

## 五份正式稿与各自能订正的一句话

| 旧索引 | 本批稿件 | 最值得保留的核查 |
|---|---|---|
| #8 | [GPT-4o mini](../05-lab-reports/openai/2024-07-18-gpt-4o-mini.md) | 对照取多个来源的可用最高成绩，不能说实验条件完全相同。 |
| #12 | [GPT-4o 微调](../05-lab-reports/openai/2024-08-20-gpt-4o-fine-tuning.md) | 19.27% 与 30.08% 属于 SWE-bench Full；43.8% 属于 Verified。 |
| #17 | [Realtime API](../05-lab-reports/openai/2024-10-01-realtime-api.md) | 区分音频打断和任务意图更新。首发、追加音频接口和正式可用不是同一天。 |
| #29 | [Operator](../05-lab-reports/openai/2025-01-23-operator.md) | 与旧稿 #39 共享三项基准成绩，不能重复算；附页补出 WebVoyager 移除 35 个失效任务、自动判分及跨期限制。 |
| #75 | [GPT-5.1 开发者版](../05-lab-reports/openai/2025-11-13-gpt-5-1-for-developers.md) | 76.3% 是原 JSON 补丁环境下的高档结果，不能归于同文新发布的自由格式工具。 |

## #82：找到转述出处，尚不能确认原文

**处置：保留原编号，标记为“仅有二手题录，未纳入证据”。** 不以其他同名系统卡替代，不补猜测链接，不把发布日期和页数写成已证实事实。

1. 按完整英文标题及日期查找，可追到 [Comparative AI 的卡片目录](https://comparativeai.org/companies/openai/model-card/)以及[同站的评估汇编](https://comparativeai.org/companies/openai/red-team-disclosures/)。前者将 *GPT-5.1 Deep Research* 列为 2026-01-22、约 48 页，后者提到同年 1 月。它们属于同一站点，不能视为两份独立的一级证据。
2. 在 OpenAI 官网、官方 PDF 来源和 Deployment Safety Hub 以标题、日期及模型名变体复查。[官方 Deep Research 卡](https://deploymentsafety.openai.com/deep-research)标注 2025-02-25；[GPT-5.1 的通用附录](https://openai.com/index/gpt-5-system-card-addendum-gpt-5-1/)标注 2025-11-12。两者的版本或主题均不匹配。
3. [Deep research 介绍页](https://openai.com/index/introducing-deep-research/)有 2026-02-10 的产品更新，记载了来源选择和使用流程变化。它不能为 1 月 22 日的一份独立系统卡作证。

重新纳入条件：找到带有匹配标题、版本和日期的官方正文、官方 PDF，或可追溯至官方发布页的历史快照。未找到不表示从未发布。

## 第二轮分类更新

本轮处理的 45 项历史子集累计：正式稿 8 项（#8、#12、#15、#17、#18、#29、#31、#75），独立优先队列清空。其余 37 项沿用第二轮处置：并读 23、事件 10、待证 1、安全保留 3。原 48 个跳过项中的 #9、#25、#43 属于第一轮短注，未纳入这 45 项的分母。
