# 功能目录 | Quick Jump

[LoogSeek 首页 / Home](../README.md) · [全库目录 / Catalog](../catalog/README.md) · [公司档案 / Archive](README.md) · [研究价值总表 / Full index](tracking/research-value-index.md)

[选级别 / Priorities](#levels) · [公司与年份 / Labs](#labs) · [选类型 / Types](#types) · [专题对读 / Trails](#trails) · [查证据 / Verify](#verify)

**找一篇。** 在[逐项索引](by-priority/by-type.md)用 `Ctrl+F` 查篇名或编号。比如 [LR-489](by-priority/by-type.md#lr-489)：点标题读 Gemma 3n，点批号核对返工验收。要跨公司、跨原理组合筛选，可用[阅读器](../reader/README.md)。

**找一组。** 例如 Google 2025：[当年全部](lab-reports/google/README.md#2025) → [其中 A 级](by-priority/a-deep-read.md#google-2025) → [其中工程与模型](by-priority/by-type.md#e-a-google-2025)。年份取自公司目录，不从编号猜日期。

## 按阅读任务选级别 | Reading priorities

级别回答「先读什么」，主类型回答「这是什么」。A/B/C 是阅读优先级；X 单列核查边界。它们都不代表同行评审或复现结论。

<!-- priority-navigation:begin -->

<a name="levels"></a>

| 阅读任务 / Task | 项数 | 适用范围 / Scope |
|---|---:|---|
| [A · 优先精读 / Deep reads](by-priority/a-deep-read.md) | 216 | 找研究问题、原始数据、对照与评测。引用前核对样本、指标和适用条件。 |
| [B · 按需查阅 / Reference](by-priority/b-reference.md) | 102 | 查技术规格、工程取舍、方法指南和政策版本。先确认适用的版本或场景。 |
| [C · 只看速览 / Skim](by-priority/c-skim.md) | 67 | 追踪产品变化、示例和演示。能演示一项功能，不代表已证明普遍有效。 |
| [X · 范围受限 / Limited scope](by-priority/x-limited.md) | 39 | 只查书目、公开统计或治理边界。X 表示核查范围，不是低价值或全文技术精读。 |

### 按公司选级别 | Priority by lab

点数字直接到该公司的分级清单。「—」表示这家公司暂时没有该级条目。

| 公司 / Lab | A 精读 | B 查阅 | C 速览 | X 受限 | 合计 |
|---|---:|---:|---:|---:|---:|
| Anthropic | [62](by-priority/a-deep-read.md#anthropic) | [35](by-priority/b-reference.md#anthropic) | [15](by-priority/c-skim.md#anthropic) | [32](by-priority/x-limited.md#anthropic) | 144 |
| OpenAI | [31](by-priority/a-deep-read.md#openai) | [30](by-priority/b-reference.md#openai) | [26](by-priority/c-skim.md#openai) | [5](by-priority/x-limited.md#openai) | 92 |
| Google | [93](by-priority/a-deep-read.md#google) | [37](by-priority/b-reference.md#google) | [26](by-priority/c-skim.md#google) | [2](by-priority/x-limited.md#google) | 158 |
| DeepSeek | [15](by-priority/a-deep-read.md#deepseek) | — | — | — | 15 |
| Kimi | [15](by-priority/a-deep-read.md#kimi) | — | — | — | 15 |
| **合计** | 216 | 102 | 67 | 39 | **424** |

<a name="labs"></a>

## 按公司和年份查原档 | Lab timelines

年份栏的数字是当年所有级别的条目数。只看某一级的某一年，请先点上面的级别，再选年份。

| 公司全目录 / All reports | 2026 | 2025 | 2024 |
|---|---:|---:|---:|
| [Anthropic](lab-reports/anthropic/README.md) | [59](lab-reports/anthropic/README.md#2026) | [52](lab-reports/anthropic/README.md#2025) | [33](lab-reports/anthropic/README.md#2024) |
| [OpenAI](lab-reports/openai/README.md) | [43](lab-reports/openai/README.md#2026) | [32](lab-reports/openai/README.md#2025) | [17](lab-reports/openai/README.md#2024) |
| [Google](lab-reports/google/README.md) | [25](lab-reports/google/README.md#2026) | [93](lab-reports/google/README.md#2025) | [40](lab-reports/google/README.md#2024) |
| [DeepSeek](lab-reports/deepseek/README.md) | [3](lab-reports/deepseek/README.md#2026) | [7](lab-reports/deepseek/README.md#2025) | [5](lab-reports/deepseek/README.md#2024) |
| [Kimi / Moonshot AI](lab-reports/kimi/README.md) | [6](lab-reports/kimi/README.md#2026) | [8](lab-reports/kimi/README.md#2025) | [1](lab-reports/kimi/README.md#2024) |

<a name="types"></a>

## 按主类型找材料 | Browse by type

点类型看各公司的年份分布，点数字直接看该级档案。每项附原档、已核入口类别和返工验收批次。

| 主类型 / Type | A 精读 | B 查阅 | C 速览 | X 受限 | 合计 |
|---|---:|---:|---:|---:|
| [R · 研究与评测](by-priority/by-type.md#type-r) | [185](by-priority/by-type.md#type-r-a) | — | — | [39](by-priority/by-type.md#type-r-x) | 224 |
| [E · 工程与模型](by-priority/by-type.md#type-e) | [31](by-priority/by-type.md#type-e-a) | [53](by-priority/by-type.md#type-e-b) | [13](by-priority/by-type.md#type-e-c) | — | 97 |
| [G · 治理与披露](by-priority/by-type.md#type-g) | — | [34](by-priority/by-type.md#type-g-b) | — | — | 34 |
| [I · 指南与观点](by-priority/by-type.md#type-i) | — | [15](by-priority/by-type.md#type-i-b) | [8](by-priority/by-type.md#type-i-c) | — | 23 |
| [P · 产品与演示](by-priority/by-type.md#type-p) | — | — | [46](by-priority/by-type.md#type-p-c) | — | 46 |

同是研究与评测，X 只查书目与治理边界；要找技术证据，请先看 A。

<!-- priority-navigation:end -->

<a name="trails"></a>

## 沿研究问题读 | Research trails

每条路线从已有档案中选两三篇。沿箭头读完，再用最后一栏的问题核对自己的判断。

| 想弄清什么 / Question | 顺序 / Read in order | 读完检查 / Check |
|---|---|---|
| 长文处理：算得少就能记得准吗？ | [MoBA](lab-reports/kimi/2025-02-18-moba-block-attention.md) → [DeepSeek-V4](lab-reports/deepseek/2026-04-26-deepseek-v4-long-context.md) | 区分注意力开销、整段处理时间和远处信息的找回率。 |
| 推理服务：缓存省了，谁等得更短？ | [DeepSeek-V2](lab-reports/deepseek/2024-05-07-deepseek-v2-kv-cache.md) → [Mooncake](lab-reports/kimi/2024-06-24-mooncake-serving-slo.md) → [Gemma 3n](lab-reports/google/2025-06-26-gemma-3n-developer-guide.md) | 分开看内存、服务吞吐、首段输入处理与逐词元生成。 |
| 编程评测：同名基准能直接比吗？ | [SWE-bench Verified](lab-reports/openai/2024-08-13-swe-bench-verified.md) → [Claude 3.5 Sonnet](lab-reports/anthropic/2025-01-06-swe-bench-verified-sonnet.md) → [Codex](lab-reports/openai/2025-05-16-codex.md) | 先核题集、有效任务数，再看重试次数和判分规则。 |
| 天气预测：一个指标改善，其他指标呢？ | [Weather Lab](lab-reports/google/2025-06-12-weather-lab-cyclones.md) → [WeatherNext 2](lab-reports/google/2025-11-17-weathernext-2-marginals.md) | 路径与强度、单点与整片区域，分别需要什么证据？ |

**需要先补原理？** [LLM 地图 / Principles](../llm-principles/README.md) → [精读书单 / Syllabus](../llm-principles/reading-list.md) → [按问题进阶 / Round 2](../llm-principles/round-02/README.md)。

**想看跨团队和背景资料？** [前沿实验室 / Frontier Labs](../frontier-labs/README.md) · [AutoResearch 与 RSI 实验循环 / Research Loops](background/autoresearch-rsi-experimental-loop.md)。这些专题不计入上面的档案总数。

<a name="verify"></a>

## 复核与维护 | Verify and maintain

| 我要做什么 / Task | 去哪里 / Entry |
|---|---|
| 查单篇的主入口与验收批次 | [逐项索引 / Types and verification](by-priority/by-type.md)查标题或完整 ID，点批号看原验收记录；[研究价值总表](tracking/research-value-index.md)另列查阅理由。 |
| 判断某条结论能不能引用 | 回到对应原档核对来源、版本和证据边界；[精读质量与验收批次 / Review batches](tracking/reading-quality-review.md)只说明验收范围。 |
| 追查归并、排除或原件不足 | [来源核查台账 / Coverage ledger](tracking/README.md) · [早期整理结案 / Earlier closeout](tracking/2026-12-13-lab-tracking-closeout.md) |
| 补一篇精读或复核现有稿 | [精读方法 / Method](methodology/2026-11-23-close-reading-tool.md) · [并行精读流程 / Workflow](methodology/paper-reading-workflow.md) · [维护约定 / Archive guide](CONTRIBUTING.md) |

**索引维护 / Index maintenance**：级别、主类型和入口类别取自[研究价值总表](tracking/research-value-index.md)，日期取自公司目录，验收取自[复核批次](tracking/reading-quality-review.md)。在仓库根目录运行 `python tech-blog-archive/by-priority/build.py` 检查；加 `--write` 重建本页统计、四个分级清单和逐项索引。请勿直接编辑派生清单。
