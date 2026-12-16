# 阅读与检索 | Research Navigator

**知道篇名或术语？** 打开 [LoogSeek-Research-Navigator.html](LoogSeek-Research-Navigator.html)，点 GitHub 的 **Download raw file** 下载，再用浏览器打开。本地搜索不联网，不依赖插件；打开正文或原始资料时才需要联网。

- 同时查 **424 条公司档案和 61 篇原理精读**。可以搜中文、英文、术语、`LR-489` 或 `J02`。
- 公司、级别、主类型筛选可以叠加。R 研究、E 工程、G 治理、I 指南、P 发布；和 A/B/C/X 阅读优先级或核查范围分开。
- 默认结果通往原稿。只对标题明确的章节提供 **证据章节**、**结论章节**或**边界章节** 直跳，不用自动生成的结论替代原稿。范围受限条目只显示原稿入口。
- 可查标题、编号、主题、已提取的证据标题和少量人工核过的检索词，不能搜全文。无结果时先去掉筛选，或者用 GitHub 仓库搜索。

## 从一个词跳到具体证据 | Try a section

| 试着搜索 | 第一跳 | 到这里看什么 |
| --- | --- | --- |
| `tau2-bench`、`tau²-bench` 或 `双控制` | [B10 · τ²-Bench](../llm-principles/round-02/04-benchmarks-agents.md#b10τ-bench答得像完成了不等于世界变对了) | 助手和用户都能改状态时，怎么区分对话和任务结果？原版 `tau-bench` 另到 [H02](../llm-principles/round-08/h02-tau-bench.md)。 |
| `816.4` 或 `S24 prefill` | [LR-489 §5.1](../tech-blog-archive/lab-reports/google/2025-06-26-gemma-3n-developer-guide.md#51-有条件的实测同机同一测试窗口里prefill-和-decode-确实不同) | 同机从 CPU 换到 GPU，输入吞吐大幅上升，为什么生成速度没跟着涨？ |
| `1.91B` 或 `E2B 参数口径` | [LR-489 §2.1](../tech-blog-archive/lab-reports/google/2025-06-26-gemma-3n-developer-guide.md#21-直接读原图算回-544b) | 纯文本路径里哪些参数常驻、哪些走缓存、哪些不用加载？ |

后两行是**同一份档案的两处证据**，不增加资料总数。搜数字可直达相应章节，点“原始资料”对照官方表格或原图；搜 `LR-489` 则先打开完整档案，并列出两处证据。

## 还不知道该读哪篇 | Browse by problem

| 症状 / Symptom | 直达 / Jump |
| --- | --- |
| 文件里有证据，模型却没收到 | [证据交付](../llm-principles/round-12/README.md#证据) |
| 找到数字，却用错口径或规则 | [规则匹配](../llm-principles/round-12/README.md#规则) |
| 来源和数字对，计算或择优有误 | [计算诊断](../llm-principles/round-12/README.md#计算) |
| 看到了按钮，却没有写到目标对象 | [操作与状态](../llm-principles/round-12/README.md#操作) |
| 保存超时，不知道该不该重试 | [故障恢复](../llm-principles/round-12/README.md#恢复) |
| 文件在，但不确定任务做完了 | [交付验收](../llm-principles/round-12/README.md#验收) |
| 回复快了，按时办成的反而少 | [端到端延迟](../llm-principles/round-12/README.md#延迟) |

[按主题找原理精读](../llm-principles/round-12/README.md#索引) · [按公司和年份看档案](../tech-blog-archive/quick-jump.md#labs) · [按稳定 ID 查分类](../tech-blog-archive/tracking/research-value-index.md) · [回到首页](../README.md)

## 索引维护 | Rebuild

在仓库根目录执行 `python reader/build.py`。数据来自研究价值总表和第 12 轮索引，不维护第三份书单。生成前应确保源稿和索引内容与当前 Git 提交一致；HTML 中的正文链接固定到生成时的提交。数量改变时，更新脚本中的明确计数，并核对两套索引。

[sections.json](sections.json) 只补别名和人工核对的章节。新增定位时，填入已有编号、原稿完整小标题、检索词、结论、条件，以及同一小节内引用的原始资料链接。不要为 X 类条目添加证据。检索词按完整别名匹配，保留小数点，区分 `tau` 和 `tau²`。同一个别名不得指向两处。

生成后执行 `python reader/check-search.py`，用本机 Chrome、Chromium 或 Edge 在 1280 和 390 像素宽度检查实际页面。也可将浏览器可执行文件路径作为首个参数。检查不访问外部链接；变动章节时另核 GitHub 实际标题锚点和原始资料。
