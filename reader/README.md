# 阅读与检索 | Research Navigator

**知道篇名或术语？** 打开 [LoogSeek-Research-Navigator.html](LoogSeek-Research-Navigator.html)，点 GitHub 的 **Download raw file** 下载，再用浏览器打开。本地搜索不联网，不依赖插件；打开正文或原始资料时才需要联网。

**可选试读**：[GitHub 阅读地图](map.md) · [下载新版单文件](LoogSeek-D2-Preview.html)（Download raw file）。可以从六问、七种症状和原始图表反查。上方默认版不变。

- 同时查 **424 条公司档案和 61 篇原理精读**。可以搜中文、英文、术语、`LR-489` 或 `J02`。
- 公司、档案年份、级别、主类型筛选可以叠加。R 研究、E 工程、G 治理、I 指南、P 发布；和 A/B/C/X 阅读优先级或核查范围分开。
- 默认结果通往原稿。只对标题明确的章节提供 **证据章节**、**结论章节**或**边界章节** 直跳，不用自动生成的结论替代原稿。范围受限条目只显示原稿入口。
- 可查标题、编号、主题、已提取的证据标题和少量人工核过的检索词，不能搜全文。无结果时先去掉筛选，或者用 GitHub 仓库搜索。

## 什么时候该把两篇一起读 | Compare

不下载也能直接打开[对读指南](compare.md)。在本地阅读器里试这三种查法：

- `DeepSeek-R1`：两篇解读共用同一版报告。先看评测怎样判分，再看两段训练前后各变了多少。搜 `LR-560` 或 `B03` 仍只返回那一篇。
- `长文找证据`：从两份公司档案走到四项长文评测，最后用财报例题查证据在哪里丢失。想多看同主题条目，改搜 `长上下文`。
- `A05`：和 `A02` 共用一个小节，但各有篇名与编号。共用章节不代表同一项研究。

跨库对读时请先清空筛选。每个结果按阅读编号计一次。**对读说明**解释为什么一起读，**章节入口**定位到原稿标题，**人工证据卡**另列条件和原始资料。三者不互换。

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

在仓库根目录执行 `python -B reader/build.py`，同时生成 [GitHub 对读指南](compare.md) 和本地 HTML。两份产物都不要手改。[crosswalk.json](crosswalk.json) 只维护同源解读、共用小节和专题路线。公司目录与价值总表由既有分级脚本核对，原理由初版书单和 R12 索引核对。关系使用完整 ID；同源对读还要核对两篇原稿是否都引用指定版本，以及对应小节中是否真有列出的页码链接。

- **内容快照**是最近一次修改公司档案、原理库或观察站的提交。原稿和索引未提交时构建会停止。HTML 中的仓内链接锁定该版本，GitHub 对读页使用同一版本目录内的相对链接。
- **构建摘要**是阅读器构建脚本、关系表、人工定位、界面模板和搜索逻辑的 SHA-256。它不是内容提交号，也不是发布提交号。只更新界面再提交，重新构建不会追着新提交反复改链接。
- `python -B reader/build.py --manifest` 只向标准输出写 UTF-8 JSON，列出内容快照的跟踪文件及角色、阅读条目、落点、对读关系与覆盖数。观察组、验收批次和构建工具不计入阅读总数。不要把导出清单当成另一份可编辑书单。
- `python -B reader/build.py --check` 只核对两份产物是否与当前输入一致。内容增减时复核各项计数和测试样例。

[sections.json](sections.json) 只补别名和人工核对的章节。新增定位时，填入已有编号、原稿完整小标题、检索词、结论、条件，以及同一小节内引用的原始资料链接。不要为 X 类条目添加证据。检索词按完整别名匹配，保留小数点，区分 `tau` 和 `tau²`。同一个别名不得指向两处。

生成后执行 `python reader/check-search.py`，用本机 Chrome、Chromium 或 Edge 在 1280 和 390 像素宽度检查实际页面。也可将浏览器可执行文件路径作为首个参数。检查还会从本地 Git 读取内容快照，对比直接查询 B10 与通过 R12 二次跳转的目标。检查不访问外部链接；变动章节时另核 GitHub 实际标题锚点和原始资料。

## 地图试读版 | Preview

试读版和默认版使用相同编号。切往原理会暂存公司条件，主动切回公司可恢复；“全部资料”保留输入，“清空”重置查询、筛选和返回记录。进入地图或对读后可用“返回刚才的位置”，关闭文件后不会保存记录。禁用脚本时仍可读内嵌目录、对读和手核卡，不提供本地动态检索。离线文件不会自动更新。

- 先按上节生成并验证默认版。再运行 `python -B reader/navigation.py`，从默认版的只读清单生成地图与试读版 HTML。二者都不要手改。[导航设置](navigation.json) 只维护六问引导、组键与菜单。R12 的组内成员、标题、顺序和目标若有变化，先逐项复核，再更新组摘要。
- `python -B reader/navigation.py --check` 同时检查两版生成物；`--manifest` 只导出清单，保留默认版摘要、内容快照和文件清单，另列试读版摘要与覆盖。新增导航不计为阅读条目。
- `python -B reader/check-navigation.py` 检查旧链接、检索、浏览器返回、窄屏和无脚本阅读。需要完整版本历史和本机 Chromium 系浏览器。程序检查不能代替真人试用，试读版未取代首页。
