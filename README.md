# LoogSeek

从一项技术主张，追到它的原理、对照和证据。这里有 **424 条公司档案**和 **61 项 LLM 原理精读**。同一研究可能有两份解读；另有 10 组前沿观察，单独计数。

**[查题名与编号](catalog/README.md)** · [按问题学原理](llm-principles/README.md#questions) · [按公司与年份找文章](tech-blog-archive/quick-jump.md#labs) · [查来源和验收](maintain/README.md)

打开总索引，按 **Ctrl+F / ⌘F** 搜 `C01`、`LR-489`、`FL-06` 或中英文题名。点标题读稿，点公司档案编号查分类和验收批次。无需下载阅读器。

## 从你想做的事开始 | Start here

| 手头的线索 | 从这里走 |
| --- | --- |
| 想弄懂一个机制，还不知道该读哪篇 | [原理地图](llm-principles/README.md) · [61 项逐篇目录](catalog/README.md#principles) |
| 代理答错了、点错了，或超时后不知是否写入 | [按七种症状定位](llm-principles/README.md#diagnose) · [用两份财报逐步排查](llm-principles/round-12/README.md) |
| 想对照两份解读，判断证据是否独立 | [同源：DeepSeek-R1 的训练与评测](reader/compare.md) · [跨来源：长文找证据](reader/compare.md#long-context) |
| 只想看研究和工程，不想翻产品发布 | [按内容类型选](tech-blog-archive/quick-jump.md#types) · [跨公司追一个问题](tech-blog-archive/quick-jump.md#trails) |
| 想找下一批值得跟踪的工作 | [前沿实验室观察站](frontier-labs/README.md) · [按团队查](frontier-labs/README.md#teams) |

### 试读一条线：算得少，就能更早交付吗？

1. [C01 · FlashAttention](llm-principles/readings/03-inference-systems.md#flashattention桌上只放得下一页怎样算对加权平均)：先分清减少数据搬运和减少计算。
2. [LR-489 · Gemma 3n §5.1](tech-blog-archive/lab-reports/google/2025-06-26-gemma-3n-developer-guide.md#51-有条件的实测同机同一测试窗口里prefill-和-decode-确实不同)：同一台手机，为什么读输入快了，逐字生成却没快？
3. [FL-06 · Qwen4-Max](frontier-labs/README.md#fl-06)：单价也变了，费用下降能归给模型吗？
4. [回到任务：延迟怎么算](llm-principles/round-12/README.md#延迟)：从收到请求计到结果写入并核验。这四处看的是不同指标，不能串成一次实验。

## 公司档案 | Tech Blog Archive

[档案首页](tech-blog-archive/README.md) · [功能目录](tech-blog-archive/quick-jump.md) · [424 条逐篇目录](catalog/README.md#archive)

[Anthropic](tech-blog-archive/lab-reports/anthropic/README.md) · [OpenAI](tech-blog-archive/lab-reports/openai/README.md) · [Google](tech-blog-archive/lab-reports/google/README.md) · [DeepSeek](tech-blog-archive/lab-reports/deepseek/README.md) · [Kimi / Moonshot AI](tech-blog-archive/lab-reports/kimi/README.md)

[A · 精读](tech-blog-archive/by-priority/a-deep-read.md) · [B · 查阅](tech-blog-archive/by-priority/b-reference.md) · [C · 速览](tech-blog-archive/by-priority/c-skim.md) · [X · 范围受限](tech-blog-archive/by-priority/x-limited.md)。A/B/C 表示阅读优先级，与研究、工程等类型分开；X 标明核查范围，不代表价值低。

## 查来源或维护 | Verify and maintain

- **核对一篇**：[按编号查分类和批次](tech-blog-archive/by-priority/by-type.md) · [精读验收记录](tech-blog-archive/tracking/reading-quality-review.md) · [来源核查台账](tech-blog-archive/tracking/README.md)
- **查收录口径**：[研究价值总表](tech-blog-archive/tracking/research-value-index.md) · [覆盖范围](maintain/README.md#coverage) · [档案维护约定](tech-blog-archive/CONTRIBUTING.md)
- **维护仓库**：[历史记录](maintain/README.md#history) · [重建与检查](maintain/README.md#checks)

## 离线检索 | Reader

[默认阅读器与使用说明](reader/README.md)支持按公司、年份、级别和类型组合筛选，适合查术语与部分证据章节，不是全文搜索。[试读新版地图](reader/map.md)是可选入口。
