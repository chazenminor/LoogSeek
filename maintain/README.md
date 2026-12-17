# 核查与维护 | Verify & maintain

[首页](../README.md) / [全库目录](../catalog/README.md) / 核查与维护

[查一条证据](#coverage) · [按批次核对](#batches) · [追溯旧记录](#history) · [维护与验证](#checks)

<a name="coverage"></a>

## 我手里有一个编号 | Trace a record

| 编号 | 怎么查 |
|---|---|
| [LR-… 公司档案](../tech-blog-archive/by-priority/by-type.md) | 在页内查 `LR-489`，点标题读原稿，点批号查验收；原始来源和版本以正文为准。[研究价值总表](../tech-blog-archive/tracking/research-value-index.md)解释为何这样分类。 |
| [A01、B10 等原理编号](../catalog/README.md#principles) | 按编号打开正文或合读小节。对照 [R12 原理索引](../llm-principles/round-12/README.md#索引) 看研究回答了什么；[初版书单](../llm-principles/reading-list.md)只列最初 35 项。 |
| [FL-01 至 FL-10 观察组](../frontier-labs/README.md#teams) | 按团队选原始资料，对照[下一轮待核问题](../frontier-labs/README.md#next)。9 个团队、10 组线索，不计入公司验收批次或 485 个阅读编号。 |

**例：Gemma 3n 的 816.4 是什么？** 从 [LR-489 条目](../tech-blog-archive/by-priority/by-type.md#lr-489) 打开[原稿 §5.1](../tech-blog-archive/lab-reports/google/2025-06-26-gemma-3n-developer-guide.md#51-有条件的实测同机同一测试窗口里prefill-和-decode-确实不同)，核对设备、输入长度和单位。[LiteRT-LM v0.7.0 表](https://github.com/google-ai-edge/LiteRT-LM/tree/v0.7.0#supported-models-and-performance)中，S24 Ultra 的 GPU 跑 E2B，输入处理为 816.4 tok/s，逐词生成为 15.6 tok/s。[第 09 批](../tech-blog-archive/tracking/reading-quality-batch-09.md)能证明该稿在复核清单内，不能替代原始测量。

**为什么读到两篇相似的文章？** [同源与合读示例](../reader/compare.md)区分同一研究的不同解读、不同编号共用一节。424 条公司档案和 61 项原理精读按阅读编号计数，不是 485 项独立研究。

<a name="batches"></a>

## 哪一批复核了哪家公司？ | Revision batches

[验收标准和结项记录](../tech-blog-archive/tracking/reading-quality-review.md) · [按编号反查批次](../tech-blog-archive/by-priority/by-type.md) · [查阅读范围](../tech-blog-archive/quick-jump.md#levels)

点批次号看当批记录。数字是各公司的档案条数，· 表示 0。前 14 批各 30 条，尾批 4 条，共 424 条；复核不等于全文精读或独立复现。

| 批次 | Anthropic | OpenAI | Google | DeepSeek | Kimi |
|---|---:|---:|---:|---:|---:|
| [01](../tech-blog-archive/tracking/reading-quality-batch-01.md) | 4 | 6 | 7 | 6 | 7 |
| [02](../tech-blog-archive/tracking/reading-quality-batch-02.md) | 5 | 10 | 4 | 6 | 5 |
| [03](../tech-blog-archive/tracking/reading-quality-batch-03.md) | 7 | 9 | 8 | 3 | 3 |
| [04](../tech-blog-archive/tracking/reading-quality-batch-04.md) | 13 | 9 | 8 | · | · |
| [05](../tech-blog-archive/tracking/reading-quality-batch-05.md) | 10 | 10 | 10 | · | · |
| [06](../tech-blog-archive/tracking/reading-quality-batch-06.md) | 10 | 8 | 12 | · | · |
| [07](../tech-blog-archive/tracking/reading-quality-batch-07.md) | 10 | 10 | 10 | · | · |
| [08](../tech-blog-archive/tracking/reading-quality-batch-08.md) | 2 | 4 | 24 | · | · |
| [09](../tech-blog-archive/tracking/reading-quality-batch-09.md) | 7 | 8 | 15 | · | · |
| [10](../tech-blog-archive/tracking/reading-quality-batch-10.md) | · | 1 | 29 | · | · |
| [11](../tech-blog-archive/tracking/reading-quality-batch-11.md) | 7 | 2 | 21 | · | · |
| [12](../tech-blog-archive/tracking/reading-quality-batch-12.md) | 20 | 5 | 5 | · | · |
| [13](../tech-blog-archive/tracking/reading-quality-batch-13.md) | 27 | 3 | · | · | · |
| [14](../tech-blog-archive/tracking/reading-quality-batch-14.md) | 18 | 7 | 5 | · | · |
| [15](../tech-blog-archive/tracking/reading-quality-batch-15.md) | 4 | · | · | · | · |
| 合计 | 144 | 92 | 158 | 15 | 15 |

第 15 批的 4 条仅核对书目、披露、测量局限和治理。全库 [X 类清单](../tech-blog-archive/by-priority/x-limited.md)共 39 条，不能只看尾批。A/B/C 表示阅读优先级，X 表示核查范围，和主类型 R/E/G/I/P 分开看。

[回到编号查询](#coverage) · [公司档案](../tech-blog-archive/README.md)

<a name="history"></a>

## 为什么找不到某份原文？ | Coverage & history

先在[来源核查台账](../tech-blog-archive/tracking/README.md)查收录、归并、仅有索引、缺少原件或排除的原因。以下旧索引记录当时看到的材料，不能作为今天的总数。

| 公司 | 核查过程 | 当时的索引 |
|---|---|---|
| Anthropic | [覆盖记录](../tech-blog-archive/tracking/README.md#anthropic) · [系统卡](../tech-blog-archive/tracking/2026-12-13-anthropic-system-cards-audit.md) | [历史索引](../tech-blog-archive/lab-reports/anthropic/index-2024-03-2026-11.md) |
| OpenAI | [覆盖记录](../tech-blog-archive/tracking/README.md#openai) · [末轮处置](../tech-blog-archive/tracking/2026-12-13-openai-historical-final-audit.md) | [历史索引](../tech-blog-archive/lab-reports/openai/index-2024-03-2026-11.md) |
| Google | [覆盖记录](../tech-blog-archive/tracking/README.md#google) · [增量处置](../tech-blog-archive/tracking/2026-12-13-google-recent-final-audit.md) | [历史索引](../tech-blog-archive/lab-reports/google/index-2024-03-2026-11.md) |
| DeepSeek、Kimi | [DeepSeek 现行目录](../tech-blog-archive/lab-reports/deepseek/README.md) · [Kimi 现行目录](../tech-blog-archive/lab-reports/kimi/README.md) | [最初 30 项](../tech-blog-archive/tracking/deepseek-kimi-reading-batch-01.md) |

[三家公司结案](../tech-blog-archive/tracking/2026-12-13-lab-tracking-closeout.md)的 394 条与 DeepSeek、Kimi 各 15 条构成五家档案。早期入库与上方 15 批复核是不同阶段，同一编号不重复累加。

遇到旧目录名，查[旧命名规则](../tech-blog-archive/project-history/legacy-naming-rules.md)和[早期 Muse 工作流](../tech-blog-archive/project-history/github-multi-muse.md)。新增内容按[现行维护约定](../tech-blog-archive/CONTRIBUTING.md)处理。

<a name="checks"></a>

## 新增或修订后检查什么？ | Maintenance

1. **来源和版本。** 按[精读方法](../tech-blog-archive/methodology/2026-11-23-close-reading-tool.md)与[复核流程](../tech-blog-archive/methodology/paper-reading-workflow.md)确认是不是同一研究。保留原稿路径与完整稳定编号，注明实际读到的版本、图表和未证实部分。
2. **目录与链接。** 核对[公司与年份](../tech-blog-archive/quick-jump.md#labs)、[分级和主类型](../tech-blog-archive/quick-jump.md#types)、[全库编号目录](../catalog/README.md)。编号相同的入口应回到同一原稿；只知道月份就不要补成某一天。
3. **生成与回查。** 在仓库根目录依次检查全库目录和公司分级。只做检查时，跳过前两条写入命令。不要手改生成页。

   ```sh
   python -B catalog/build.py --write
   python -B tech-blog-archive/by-priority/build.py --write
   python -B catalog/build.py --check
   python -B tech-blog-archive/by-priority/build.py
   ```

   阅读器按已提交的内容快照生成，依[阅读器维护说明](../reader/README.md)先核对默认版，再核对地图试读版。构建摘要不是原文版本。

4. **实际点一次。** 从[首页](../README.md)分别用 `LR-489`、`B10`、`FL-08` 走到公司原稿、原理小节、观察材料。核对目的地、返回路径与各自的计数范围。

[返回顶部的编号查询](#coverage) · [全库目录](../catalog/README.md) · [首页](../README.md)
