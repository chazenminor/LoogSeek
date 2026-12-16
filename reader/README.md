# 阅读与检索 | Research Navigator

**知道篇名或术语？** 打开 [LoogSeek-Research-Navigator.html](LoogSeek-Research-Navigator.html)，点 GitHub 的 **Download raw file** 下载，再用浏览器打开。本地搜索不联网，不依赖插件；点正文链接时才访问 GitHub。

- 同时查 **424 条公司档案和 61 篇原理精读**。可以搜中文、英文、术语、`LR-489` 或 `J02`。
- 公司、级别、主类型筛选可以叠加。R 研究、E 工程、G 治理、I 指南、P 发布；和 A/B/C/X 阅读优先级或核查范围分开。
- 默认结果通往原稿。只对标题明确的章节提供 **证据章节**、**结论章节**或**边界章节** 直跳，不用自动生成的结论替代原稿。范围受限条目只显示原稿入口。
- 搜索覆盖标题、编号、主题及已提取的证据标题；不是全文搜索。无结果时先去掉筛选，或者用 GitHub 仓库搜索。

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
