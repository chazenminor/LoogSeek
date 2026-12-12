# Anthropic 系统卡旧索引核对表｜17 行，不等于 17 份 PDF

> 2026-11-23 为[旧索引](https://github.com/chazenminor/LoogSeek/blob/e606391eb4b959c24bb5b9c9cd8605dee82ff232/muse-knowledge/05-lab-reports/anthropic/index-2024-03-2026-11.md)截点。对照 [Anthropic 系统卡目录](https://www.anthropic.com/system-cards) 与 [模型发布目录](https://www.anthropic.com/news/models)。表中日期指配套发布或卡片落款；不能从月份推断 PDF 具体上传日。

原来 17 行中，#100、#115、#134 各对应两份文件，拆开后共 **20 个卡入口**。其中 18 个核到了官方 PDF 的可读文本，含官方存档版本；2 个只确认了发布稿和卡片入口。18 个中，3 个有足以单独成稿的方法增量，另外 15 个只作版本核对。**没有把“打开 PDF”计作通读或独立研究。** 不同网址指向同一版本家族时只记一次。

## 逐行去向

“版本”只表示核对了封面、摘要、目录或相关修订，不声称卡中不存在其他增量。“专题”表示另有一篇指定章节的技术稿。入口未读时不借用同系列其他卡片的数字。

| 原行 | 配套发布或卡片日期 | 官方文件与阅读层次 | 归并与判断 |
|---|---|---|---|
| #5 | [2024-03-04](https://www.anthropic.com/news/claude-3-family)；[03-13](https://www.anthropic.com/news/claude-3-haiku) | [Claude 3 家族卡，版本](https://assets.claude.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627.pdf) | 对应 #1、#3。官方存档版涵盖 Opus、Sonnet、Haiku；与目录当前链接文件标识不同，未判为逐字相同。不是三份实验 |
| #19 | [2024-06-21](https://www.anthropic.com/news/claude-3-5-sonnet) | [3.5 Sonnet，版本](https://assets.claude.com/fed9cc193a14b84131812372d8d5857f8f304c52.pdf) | 对应 #17，标题明示是 Claude 3 卡的补遗；与 10 月改版分开 |
| #32 | [2024-10-22](https://www.anthropic.com/news/3-5-models-and-computer-use) | [3.5 Haiku 与升级版 Sonnet，版本](https://assets.claude.com/c7822cdc35ad788ec87e14b3a9d45010f1f86c38.pdf) | 对应 #28、#29。第 1 页区分两版 Sonnet 知识截止均为 2024 年 4 月，Haiku 为 7 月。同名不能替代版本号 |
| #48 | [2025-02-24](https://www.anthropic.com/news/claude-3-7-sonnet) | [3.7 Sonnet，版本](https://assets.claude.com/9ff93dfa8f445c932415d335c88852ef47f1201e.pdf) | 对应 #45，模型卡不另算 Claude Code 的产品评估 |
| #69 | [2025-05-22](https://www.anthropic.com/news/claude-4) | [Opus 4 与 Sonnet 4，版本](https://assets.claude.com/07b2a3f9902ee19fe39a36ca638e5ae987bc64dd.pdf) | 对应 #66，双型号共一卡。比较时按表格中的模型拆列，不虚增文件数 |
| #77 | [2025-08-05](https://www.anthropic.com/news/claude-opus-4-1) | [Opus 4.1，版本](https://assets.claude.com/9fa30625273bafdf5af82c93719d7ca606485a16.pdf) | 明示为补遗。9 月 15 日更改致谢，不是新模型 |
| #80 | [2025-09-29](https://www.anthropic.com/news/claude-sonnet-4-5) | [Sonnet 4.5，版本](https://www-cdn.anthropic.com/963373e433e489a87a10c823c52a0a013e9172dd/Claude%20Sonnet%204.5%20System%20Card.pdf) | 官方 CDN 文本含 10 月 10 日及 12 月 3 日修改记录，修订并入同一张卡 |
| #81 | [2025-10-15](https://www.anthropic.com/news/claude-haiku-4-5) | [Haiku 4.5，专题](https://assets.claude.com/7aad69bf12627d42234e01ee7c36305dc2f6a970.pdf#page=6) | [窗口余量与代理停止行为](../05-lab-reports/anthropic/2025-10-15-haiku-4-5-context-budget.md)：第 6 页提供训练干预信息，发布分数不能替代消融 |
| #88 | [2025-11-24](https://www.anthropic.com/news/claude-opus-4-5) | [Opus 4.5，专题](https://www-cdn.anthropic.com/bf10f64990cfda0ba858290be7b8cc6317685f47.pdf#page=2) | [重新划分与换图](../05-lab-reports/anthropic/2025-11-24-opus-4-5-arc-splits.md)：第 2、28 页说明训练池和评测集，不是第二次训练 |
| #100 | [2026-02-05 Opus](https://www.anthropic.com/news/claude-opus-4-6)；[02-17 Sonnet](https://www.anthropic.com/news/claude-sonnet-4-6) | [Opus 4.6，版本](https://assets.claude.com/14e4fb01875d2a69f646fa5e574dea2b1c0ff7b5.pdf)；[Sonnet 4.6，专题](https://assets.claude.com/bbd8ef16d70b7a1665f14f306ee88b53f686aa75.pdf#page=2) | 两份。Opus 版有 2 月 6 日命名修订，非原 #101 专项报告。[Sonnet 的搜索成绩勘误](../05-lab-reports/anthropic/2026-02-17-sonnet-4-6-browsecomp-revisions.md)限 3 月 6 日版本 |
| #115 | 2026-04-07 预览卡；[04-16 Opus](https://www.anthropic.com/news/claude-opus-4-7) | [Mythos Preview，版本](https://assets.claude.com/8b8380204f74670be75e81c820ca8dda846ab289.pdf)；[Opus 4.7，版本](https://assets.claude.com/037f06850df7fbe871e206dad004c3db5fd50340.pdf) | 两份。预览卡日期按封面，不用正式版的 6 月发布日期，不并成同一型号 |
| #119 | [2026-06-09](https://www.anthropic.com/news/claude-fable-5-mythos-5) | [Fable 5 与 Mythos 5，版本](https://assets.claude.com/d00db56fa754a1b115b6dd7cb2e3c342ee809620.pdf) | 旧标题漏列 Mythos 5。摘要明确为同一基础模型两种配置，不是两次独立复验 |
| #121 | [2026-06-30](https://www.anthropic.com/news/claude-sonnet-5) | [Sonnet 5，版本](https://assets.claude.com/d9bb04416ffe1352af84721476c1fa9994c07fde.pdf) | 核对封面及摘要。同日还有 Fable 的另一项发布，不据日期合并 |
| #126 | [2026-07-24](https://www.anthropic.com/news/claude-opus-5) | [Opus 5，版本](https://assets.claude.com/c5fbac3f0b1280a933ebd26d3cb8bb9f5bdeaf48.pdf) | 核对封面及摘要；不与 9 月 5.5 配置混用 |
| #134 | [2026-09-22 Opus](https://www.anthropic.com/claude-opus-5-5)；[09-28 Sonnet](https://www.anthropic.com/claude-sonnet-5-5) | [Opus 5.5，版本](https://assets.claude.com/fc1b44717c85dc068bc6ba5024219938094694bd.pdf)；[Sonnet 5.5，仅入口](https://www.anthropic.com/claude-sonnet-5-5-system-card) | 两份，单行只有 Opus 卡核到正文。Sonnet 官方发布页列卡链接，未取得可核验的同版官方 PDF |
| #135 | [2026-10-07](https://www.anthropic.com/claude-haiku-5-5) | [Haiku 5.5，仅入口](https://www.anthropic.com/claude-haiku-5-5-system-card) | 官网公告与系统卡入口相符；未取得可核验的官方 PDF 正文，不沿用 4.5 的训练细节 |
| #143 | [2026-11-09](https://www.anthropic.com/claude-fable-and-mythos-5-2) | [Fable 5.2 与 Mythos 5.2，版本](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf) | 一份双配置卡，摘要注明同一基础模型。#154 是特定研究案例，不是这张卡的独立验证 |

## 两个旧表以外的目录差异

按发布日期同样落在旧时间窗内，官方目录还列有 [Opus 4.8，2026-05-28，核到卡片落款与修订页](https://assets.claude.com/0f0c97ad20d8005706296bd92aa1c27c6b2f4f61.pdf) 和 [Fable / Mythos 5.1，2026-09-15，核到发布页](https://www.anthropic.com/claude-fable-and-mythos-5-1)及其[卡入口](https://www.anthropic.com/claude-fable-5-1-mythos-5-1-system-card)。第二份未取到官方 PDF 正文。两者都不在上述 17 行中，也不纳入 18/20 或三篇稿件的分母。旧表是否另有相关发布笔记与“缺一行系统卡”是两个问题。

**引用规则：** 优先用带版本标识的官方文件地址和章节。只核过标题、日期、摘要的项目可用于索引，不支持新的性能或机制判断。旧发布稿与系统卡使用相同测试时，只保留一次实验记录。
