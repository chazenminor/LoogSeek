# Frontier Safety Framework：框架版本、模型评估与风险处置不能混为一层

> ID: MK-20261213-LR-528
>
> Google #138 · 2025-09-22 · Four Flynn、Helen King、Anca Dragan · [Strengthening our Frontier Safety Framework](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/)
>
> 主线是 Google 公开政策文本 1.0、2.0、3.0、3.1 的沿革，再用 Gemini 3 Pro 和后续模型卡核“规则如何被引用”。只读治理义务、证据类型、结论语气与披露；不展开敏感场景、专业测试、题目或操作做法。

## 一、最容易读错的一句话：这篇文章何时引入了 TCL？

[Google 原发布页](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/) 同时展示 **2025-09-22** 与 **Updated April 17, 2026**。正文最初发表的是第三版框架，2026 年 4 月 17 日的追加小节才标注 **FSF 3.1**、引入部分领域的 **Tracked Capability Level（TCL，跟踪能力级别）**。两日相差 **207 天**。同页的“Read the latest”链接随更新指向 3.1；用它读到的新要求解释 2025 年 9 月的模型决策，时间轴就错了。校正依据不只是网页页眉：[官方版本目录](https://deepmind.google/frontier-safety/) 并列两份 PDF，[3.1 §5.3](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=17) 也把新增 TCL 明列在 2026 年 4 月 17 日。本文逐项用相应版本原件，避免把更新页的现在时倒填回首发。

这个案例揭示三层不同的问题。**框架**先定义何种能力及危害值得关注、采用什么路径复核；**模型评估**在某检查点、测试环境和时间拿到证据，再判断是否达到该版定义；**处置**才把风险、缓解、拟使用场景和组织审批放在一起决定可否继续。先有警报不等于已达能力门槛；达门槛不等于已经发生危害；宣布某配置获准进入一个用途，不等于所有用途和后续版本被一并许可。[FSF 3.0 §§1.2–1.6](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=4)；[FSF 3.1 §§1.2–1.3.5](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=4)。

## 二、四个版本的底账：宣布日、文件对象日、决策日各有用途

截至本次查阅（2026-12-14），[Google Frontier Safety 目录](https://deepmind.google/frontier-safety/) 公开列 **1.0、2.0、3.0、3.1** 四版，[3.1 的版本附记](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=17) 给出同一组日期。下表把官方版本日和读取 PDF 时返回的对象最后修改日分开；后者为 UTC，只描述公开文件服务所返回的这份对象。页数由 PDF 结构核对。

| 框架版 | Google 列示的版本日 | 本次核对的原件 | 当前 PDF 对象 Last-Modified（UTC） |
|---|---|---|---|
| 1.0 | 2024-05-17 | [原技术报告，7 页](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf) | 2024-05-17 09:17:07 |
| 2.0 | 2025-02-04 | [2.0 原件，9 页](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf) | **2025-03-21 15:32:35** |
| 3.0 | 2025-09-22 | [3.0 原件，16 页](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf) | 2025-09-22 08:15:13 |
| 3.1 | 2026-04-17 | [3.1 原件，20 页](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf) | 2026-04-17 09:31:05 |

值得警惕的是 **2.0**： [2 月公告](https://deepmind.google/blog/updating-the-frontier-safety-framework/) 与现目录的名义版本日一致，但现供 PDF 对象的修改日比它晚 **45 天**。这能核实“2.0 声明日期”和“眼下拿到的对象时间”不同，不能推断 3 月 21 日究竟改过文字、重导出还是只替换了文件；未获 2 月 4 日的独立字节版本，不能出具逐字差分。官方公开入口有版本化文件和修订记录，但本次未获得源码仓库的提交 ID 或内部签署日。云存储时间戳和本文的 SHA-256 是读取对象的定位证据，不是 Git 提交、政策生效通知或模型测量时刻。把这点带进引用，就不会误把“2.0 文件有较晚的时间”写成“2.0 到 3 月才宣布”，也不会从 3.0 与 3.1 公告相隔 207 天来估计具体模型多久做一次复评。

## 三、1.0：先定能力边界，再用提前量买处置时间

[2024-05-17 首发公告](https://deepmind.google/blog/introducing-the-frontier-safety-framework/) 把 1.0 明确放在试点和探索阶段，目标是到 2025 年初完整落实初版。它提出三段关系：先定义未经额外缓解时可能造成严重风险的关键能力，建立定期检测，再在需要时采取匹配的缓解。探索性和落实目标不应被误读为“此前没有流程”，也不表示外部已经验证过实施。1.0 将模型安全防护与面向部署中实际风险的防护分成两类，其一影响模型本身可接触性与完整性，其二影响特定服务里暴露的能力和后果，不能拿一种代替另一种。[1.0 pp.1–3](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=1)。

**实际读图。** [1.0 Figure 1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=3) 横轴是能力，左虚线为早期预警，右虚线为 CCL，中间有安全缓冲；从左线的下箭头引出安全与部署缓解。它不是随时间采到的一条增长曲线，也不是一张带刻度的能力量表。框架关心的是：即便上一次评估还没到门槛，下一次评估前也可能有进步，所以信号需出现在危险级别之前。正文 p.2 写的是一个**评测节奏目标**：有效算力每进一步达到 6 倍，并随微调进展每 3 个月评估；文中“有效”纳入模型、数据、算法改进与算力等的标度估计，不等于原始硬件数量。脚注又以这两种尺度说明拟留的预警缓冲。它们不证明已实现某个公认的安全周期，也不是每个后期版本沿用的固定检查频率。[1.0 p.2 及脚注 3–4](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=2)。

把早期评估的 `pass` 读成“安全合格”尤其容易误解 1.0：在这个文件里，通过设定的预警能力测试意味着某个**能力信号出现**，要据此拟应对方案。文档设想防护尚不到位时，可能暂缓部署或进一步开发，或者以更多精确复评等措施保证在适当防护之前不会跨过相关边界。是否暂停不是只看一个勾，还要看预警后对距离、情境和缓解可用性的判断。初版没有比后续文件更完整的批准和日后问责细则；后续版本中出现的明确安全论证和治理节点，应按它首次被规定的文本引用。

## 四、2.0：从分级建议走到“先论证、再评审、后复核”

[2025-02-04 公告](https://deepmind.google/blog/updating-the-frontier-safety-framework/) 说已把初版用于 Gemini 2.0 等模型的公司治理评估，属于发布方报告，不是本篇独立验证。相对 1.0，2.0 有三个会改变审读的变化。第一，把安全原则与各 CCL 的**建议保护级别**更明确地对应，让资源安排有对照；作者引用 RAND 的分级理念，不等于采用每项措施、获得合规认证或已经达到该级别。部署缓解则把重点从分级标签移向可审查的过程。第二，把安全论证及适用流程标准化；2.0 p.4 注 6 明说它从 1.0 的部署 Level 2 做法延伸而来，而非从零发明。第三，风险类别被重排：1.0 的单列 Autonomy 不再以原栏位保留，2.0 的脚注明确称多数较高级风险由失配部分覆盖；其对欺骗性失配提出初步的探索性判别。栏名消失或重新归类都不是现实风险消失。[2.0 pp.2–5；Table 1 注 9 只取类别沿革](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf#page=5)。

2.0 [Deployment Mitigations 原文 p.4](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf#page=4) 对达到适用**滥用风险 CCL**的对象说明三个审查环节：

1. 开发并评估防护，同时形成 **safety case**。它是让审阅者能够检查的论证：给定拟部署场景和证据，相关严重风险为何能被降到适当水平。它不只是列了若干做过的测试。
2. **正式广泛可用部署之前**，相关公司治理机构须就该模型所达到的每个 CCL 判断论证是否充分。此处核对的是原文的 general availability，不可改写成“逐个内部试验都由此门审批”。
3. 部署后根据反馈和新的风险认识更新论证及必要的措施。这使发布并非终点；然而文本承诺本身不给出哪次会重审、做过多少重审的操作记录。

2.0 的 [Governance 段](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf#page=7) 还另说到了**预警触发**后的应对方案由适当内部机构审查、批准，并举出公司内部委员会作为可能机构。这里被审批的是**应对方案**，和达到 CCL 后审查部署 safety case、再决定正式发布是不同批准对象。把两个关点合称“安全团队批准了模型”会丢掉决定的适用范围。对于能力评估，2.0 保留定期评测，并允许在异常增幅、进展快到缓冲不足时加密评估、修订警报阈值或补证。不能把 1.0 的 6 倍／3 个月直接当成新文本的刚性义务。[2.0 pp.3–4、7](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf#page=3)。

## 五、3.0：不是把分数门槛再调一点，而是换了风险问题和审批范围

[3.0 §1.2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=4) 把滥用组明列为 CBRN、网络安全和有害操纵，并单独处理机器学习研发（ML R&D）能力带来的跨域风险，另保留对失配风险的探索性分析。此处的有害操纵门槛不是泛指“模型表达有说服力”。作者在公告中把它绑定到**所识别的高利害情境、对信念或行为有系统而显著的影响、以及预期造成严重规模的额外危害**。可说文本补上了一个带风险条件的治理类别，不能只凭一次意见变化、单个测试命中或一个行为指标宣称达到该 CCL。[9 月公告](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/)；[3.0 §§1.2、2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=4)。

再看“失配被加强”的准确含义。3.0 将部分有关操作者能否有效控制系统的考虑纳入正式 ML R&D 风险分析，同时 **§1.2 与 §1.6 明写原单列失配的探索性 CCL 只有示例性，不与明确的风险接受准则挂钩**。所以一条标题可以正确写“控制风险进入研究和治理考虑”，却不能从该标题推出“所有探索性失配等级均有发布禁令”。同一份文件里，不同类别的条件与证据强度要分别读。模型公开报告的四个领域加探索性部分，也不能简单相加成五个同质、同义务的风险门。[3.0 pp.4、7、15](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=7)。

可直接从文本标出的一项审批扩展：对达到 **ML R&D 的 CCL** 的模型，[3.0 §3.1.2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=12) 把 safety case 审查用于外部部署和**大规模内部部署**，不能只盯面向公众的上线决定。§1.6 还把这种**部署缓解**和进一步开发分开，另有安全防护条件；不做外部发布并不自动表示该模型的内部用途无须审。反过来，文件没有说凡在公司内部使用都必做同一份论证。此处从“看谁拿到模型”转到“看什么场景会使用、规模与后果如何”，是 3.0 的实际变化，比新增长术语本身更有影响。

最后，3.0 把证据步骤写成识别、分析、风险接受及缓解；对于新的前沿模型首次外部部署做风险评估，后续版本出现有意义的新能力或性能实质上升时进一步评估，并允许之前评估继续适用的部分不机械重做。一般能力变化能成为额外复评的理由，不是其分数本身等于一个 CCL。[3.0 §1.3](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=5)。

## 六、3.1：跟踪层改变了何时必须查，但没有让全部情形自动上同一门

[3.1 §1.2、§5.3](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=4) 将 **TCL** 作为某些领域较早发现显著风险的能力层，加入 CBRN 与合并后的 ML R&D／失配领域。它把原先隔开的探索性失配部分纳入联合类别，并为相应 TCL 指定比例化的缓解和风险接受过程；没有在所有列一概设置 TCL。3.1 的修订记还提高三个滥用 CCL 类别的建议安全保护水平，增写风险管理、内部治理和术语表。这里核到的是**建议强度与治理覆盖发生变化**，不是公开材料证明某个系统已经实施到某一级。

[3.1 pp.6–8 的 §§1.3.4–1.3.5](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=7) 给出最实在的差别：**达 TCL 和达 CCL 都要评估缓解后的残余风险；达到 CCL，再以 safety case 补充论证**。在适用的拟部署情境下，两者均不能跳过残余风险接受判断，但只达到 TCL 的一项不自动承担同一份 CCL safety case。术语上，TCL 是一个关于能力与显著风险的制度门槛；早期预警和测试 **alert threshold（警报阈值）**则是为了判断与门槛的距离，不能把任何“预警打开”都登记作“达到 TCL”。这项改版带来主动跟踪及较早判断的路径，不只是为旧评测换了名字。

比较内部适用范围还有一个易漏的措辞变化。3.0 的 ML R&D 部署段写 **large-scale internal deployment**；在 3.1 [§3.1.2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=14) 改写为 **high-risk internal deployment**，术语表 [p.19](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=19) 用内部使用情境有可能带来的严重风险定义后者，未只按规模。不能仅凭词面算出覆盖净增多少，也不能反推公司所有过去的大规模内部使用都被放行或所有小规模都在门外。可以确定的是，现行分类要看**用途风险而不能只数使用量**；在达到适用等级且进入该类部署时，需治理职能判断剩余风险可接受。

## 七、从一条成绩走到一个决定，中间有两个不能省的判断

把 [3.0 §1.3](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=5) 和 [3.1 §1.3](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=5) 的推理展开，先区分**固有风险**与**残余风险**。固有风险的问题是：不靠适当缓解时，这一模型或系统是否具有足以实质贡献于政策所定义风险的能力？残余风险的问题是：对**拟议用途**施加并验证适当缓解后，还剩下怎样的风险，是否可接受？同一能力判断可以对应两个不同的部署结论，例如严格限定范围的评估和面向一般用户的服务不同。报告“在某配置下可接受”需要写出拟议范围，不是说同一权重在所有配置都可接受。

| 环节 | 在材料里寻找什么 | 不能替代什么 |
|---|---|---|
| 早期预警和补证 | 某测试条件、是否达到警报阈值、复测周期与额外证据 | 警报不是 CCL 的宣判；没有警报也不是证明任何未来条件下都不可能达到 |
| 关键／跟踪能力判定 | 匹配的框架定义、受测检查点与配置、多个证据渠道、评估方的判断 | 测到能力不是记录到真实事件；一般榜单涨跌不直接等于政策阈值变化 |
| 残余风险与安全论证 | 部署用途、预计后果、缓解证据、证据未覆盖的条件，以及适用时的 safety case | 一份论证不是签字；有风险控制也不等于所有风险消失 |
| 组织接受与后续监测 | 适用的审查角色、对什么决定负责、何时重新检查，及公开披露条件 | 获准某版某用途并不批准另一个检查点，也不会提供尚未开放的内部处置记录 |

这里最重要的差别是 **“触发预警”与“判达到政策门槛”**，以及 **“有受到关注的能力”与“拟议部署的残余风险可接受”**。前者需要把评测结果连回定义；后者需要把机制和证据连回具体使用条件。就算担心任一判断有漏测，也应指出**对象、条件、没获得的证据**，而不是用更高或更低的基准分数自行作最终判决。3.1 明写根据风险比例作整体判断，而且现阶段可能含主观分析；这说明它不是一张从分数机械映射到发布的表。[3.1 §§1.3.2、1.3.5 与术语表](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=7)。

## 八、生命周期复评：版本号变了，和风险理由失效，是两回事

第一条线索是评估日程的变化：**1.0** 给试点的算力／微调进展间隔；**2.0** 强调定期、异常进步或缓冲不足时增补；**3.0** 具体说明新前沿模型首外部部署，以及后续有意义能力变化时的进一步风险评估；**3.1** 更明确分出**实质能力变化评估**和**关键能力评估**两件事。[1.0 p.2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf#page=2)；[2.0 p.3](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf#page=3)；[3.0 pp.4–5](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=4)；[3.1 p.5](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=5)。

在 3.1，原则上在新前沿模型首次外部部署前做关键能力评估。对后续版本，p.5 的条件含两个判断：**出现有意义的新能力或表现明显增长**，并且**该变化可能实质削弱旧风险接受理由**。材料指出实质能力变化评估可对照上一个接受过关键能力评估的检查点，读模型来源、规模、模态与通用评测；在合适情况下，进一步用较轻量的预警评估判断是否仍低于 T/CCL。项目品牌没改或版本号没变，不足以免复评；出现新版本名也不等价于风险接受理由已被推翻。由文章读者自行选一个通用测试的百分点差，无法替代两个判断。[3.1 §1.3.2 及 pp.18–19 术语表](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=5)。

同页脚注保留了一个重要的不绝对条款：在被治理职能判定残余风险可接受的**低风险、受限外部部署**中，关键能力评估可能不做；若已达 CCL，仍保留相应安全论证条件。这个例外是有前提的制度范围，不是面向公众部署的简化批准，更不等于不须形成风险判断。再往后，[3.1 §§2.1.2、3.1.2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=10) 写有部署后的监测，并称安全论证的实质更新会送治理职能审阅。它们回答的是如何在版本和情境变化时持续更新结论，不是提供每个模型实际复评的时间线。

## 九、谁需要过哪一道门？把安全防护、部署防护和决定铺开

把文件当治理承诺来用，应连着读触发条件、适用部署和证据负担。版本 2.0 将滥用 CCL 的安全论证关卡写在 **general availability**；3.0 的同类 [§2.1.2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=9) 改用 **external deployments（外部部署）**，要求适当治理职能对达到的每个 CCL 的论证判充分。3.1 再把前置审查的对象写成**残余风险评估，包括达到 CCL 时的论证**。3.1 术语表把外部部署写成包括小规模受限外测与面向公众的通用发布；相同的“对外”并不对所有配置给相同风险，也不能把 2.0 的 GA 对照换成这一定义。[2.0 p.4](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf#page=4)；[3.1 pp.10、19](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=10)。

| 3.1 版本下被判定的状态 | 文本所讲的后续审查 | 保留的条件 |
|---|---|---|
| 所评固有风险未达 T/CCL | 框架所述范围内可以认定进一步开发／部署的相关风险可接受 | 不是安全义务归零，也不是所有未评场景可推出无害；常规保护和其他公司流程继续适用 |
| 达到滥用类 T/CCL | 对外部署前须判断部署缓解后的残余风险可接受；达 CCL 时补充 safety case；另有模型安全防护条件 | 部署缓解关卡由拟对外使用触发，不可等同“所有进一步开发都经过同一部署审批” |
| 达到 ML R&D／失配类适用等级 | 正式流程涵盖对外和高风险内部部署；达 CCL 补安全论证；对相应跟踪等级还规定周期性的残余风险检查 | 周期性检查包括相关内部场景，若内部残余风险不可接受则施加额外防护；具体实施记录不能从政策文本反推 |

上表依据 [3.1 §§1.3.4–1.3.5、2.1.2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=7) 及 [§§3.1.2、3.2.1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=14) 摘录义务层次，不列技术措施。3.1 [§5.3](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=17) 对三个滥用 CCL 类别提到增强的安全建议水平 **2+**，而 [§2.1.1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=9) 仍把公开参考分级读作保护目标及原则，不是认证。判定剩余风险时，文档也允许考虑与同类公开模型相比还增加多少风险。**边际增量较小与总风险较小不同**；即使选择在背景上新增较少的部署方案，历史事件、不确定性与防护适用范围仍在。相比单抓一个数字，审查更应看论证给出了什么可核的反事实和限定。

## 十、最小文本差分：年度“更新”变成年度“审阅”，政府披露仍有顺序和条件

这一处不是解读宣传标题。把 [3.0 §5.1 原件 p.16](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=16) 和 [3.1 §5.1 原件 p.17](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=17) 两页并排，可以核对同一句的核心动词：3.0 是 `updated`，承诺至少每年**更新**；3.1 是 `reviewed`，承诺至少每年**审阅**。两版都说，在有合理根据认为框架充分性或遵循情况受到实质动摇时应更频繁，审查同时看规则是否合适，以及公司是否遵循。3.1 的周期承诺直接约束的是**审阅发生**，不能据此要求每年至少有一个新的公开版本号，也不能把缺新版本看成已证明内部未审阅。这不说明内部力度确实变强或变弱；要判断落实，需要有审阅日期、结论或变更理由，而不仅是新增了几页。

内部审查并非直到 3.1 才有。2.0 描述预警方案如何送适当机构，3.0 把相对具体的部署门和事后材料实质更新的重审写了出来，3.1 又用 [独立的 Governance and Accountability 一节](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=16) 概述法律、合规和安全审查及升级路径。新分节说明治理叙事变显式，不自动证明有关机构刚建立、任何一项审查已经完成或有某个人签字。

披露条款的范围也比“过门槛必须公开”窄得多。3.0 与 3.1 的 **§5.2** 都是：当公司评定已经达到 **CCL**，且该 CCL 对整体公共安全构成**未缓解、实质性风险**，在有助于安全的情况下，**目标是**向适当政府机构分享相关信息；提供何种资料还要受保密和安全考虑约束。2.0 已有相近披露表述。[2.0 pp.7–8](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf#page=7)；[3.0 p.16](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=16)；[3.1 p.17](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=17)。公开条款没有把触发边界改成任一预警或 TCL，不承诺互联网公开原始数据，也没有给公众逐项通知回执。反过来，缺一份公开披露文件不能证明没有内部或适当监管沟通。以上是厂商公布的治理文字，不是对外部法定义务或履约结果的判断。

## 十一、Gemini 3 Pro 应用记录：一个标题里的 v2 和正文的 v3 同时为真

[Gemini 3 Pro 专项报告封面](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf#page=1) 标 **Published: November 2025**；PDF 的内部 Title 尾巴是 **v2**，公开对象最后修改时间为 **2025-11-18 15:55:57 UTC**。真正确定评估用哪套规则的是 [报告 p.2](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf#page=2)：它列出框架 1、2、3 的沿革，并明确说对 Gemini 3 Pro 的结构化风险评估依据 **FSF v3**。因此，文件标题尾巴至多标识该报告文件的版次，不能拿它证明使用 **FSF 2.0**；也不能因原发布页如今链接 3.1 就把这个结果换成按 3.1。版本判定在此由封面、文件元数据与正文逐一分工，比单看搜索结果标题稳妥。

[报告 p.5 与 p.23 的总结](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf#page=23) 让三层区分落到一个确切例子：发布方说依据相关内部与外部测试材料，认为 **Gemini 3 Pro 未达到其 FSF 的 CCL**；结合该版接受准则与一般责任和安全实践，**认为可部署**；发布决定经 **Google 内部决策过程审查和批准**。第一句是该厂商对受测能力的判断，第二句是使用规则后的风险接受判断，第三句是报告记载的组织行为。报告提到外部测试，不是说外部机构替 Google 批准发布。从结论中也不能推出“最高档次、任意后训练和所有工具条件都被检验”，或“没有测试信号／预警需要后续关照”。未获该决定的内部逐项记录，本次只复核公开声明和决定对象。

再对照 [当前可取的 Gemini 3 Pro 普通模型卡 p.2](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf#page=2)，同一页写 **模型发布 2025 年 11 月**，以及**最后更新 2026 年 5 月**。普通模型卡覆盖模型、使用与评估的更宽范围；专项报告用于定位当时的 FSF 评估。一个模型发布后普通卡刷新，可以补充资料或覆盖配置，并不自动证明 2025 年的专项报告全量重跑或重签。模型发布公告、卡片、专项报告也不是三次独立验证。可引用句式应写：“**Google 在 2025 年 11 月的专项报告中，按 FSF v3 报告 Gemini 3 Pro 未达 CCL，并说明其经内部流程获准发布**”，而非泛称“该模型被证明安全”。

## 十二、后期怎么读：未达到、未报告、不适用，不能编成同一个 0

可用 [2026-08-13 Gemini 3.7 Flash 模型卡的 Frontier Safety 部分](https://deepmind.google/models/model-cards/gemini-3-7-flash/) 做一个时点对照。作者明示按 **2026 年 4 月的 FSF** 检查并报告**未达所列跟踪和关键能力级别**。这是新框架为何能在模型材料中看到两种标签的例子，不能作为 2025 年的 Gemini 3 Pro 已被测过同一 TCL 的证据。两者型号、检查点、框架、评估材料均不完全相同，不能将“CCL 未达”和“所列 TCL/CCL 未达”排成可比较的风险分数。即使看到另一个未来报告多了一列 “TCL 已达”，也要先查是不是同一个对象、同一门定义与证据窗口，才能谈能力或风险变化；表格扩列首先可能意味着制度能记录以前没记录的状态。

对跨年综述，至少在记录里保留三种不同的缺项：**不适用**（引用的版本没有这项义务）、**报告没有给到**（公开材料无法判断）和**该方案下明确评为未达**（有一条能定位的作者判断）。另有**达警报但待能力判定**，不该挤进前面任何栏。研究者若要做纵向比较，应先按 **规则版次／风险域与门槛定义／模型快照与用途／评估日期及条件／缓解前后／治理决定** 对齐。只有“同版同条件的不同模型”或“同模型在不同定义下重判”才能较清楚地回答变化来自哪里；这一层对齐不是公共政策文件能够替读者自动完成的。

这也解释为什么两类句子要刻意分开：“应用新的制度前移跟踪”是**政策事实**；“该制度能降低多少现实风险”是**结果假设**。后者至少需要有同口径的测试覆盖变化、主要风险判定的修订轨迹、具体场景的防护成效，以及在部署环境中的可查结果。本文没有这些数据，不把规则页数从 16 变 20、公告间隔缩短或新增等级当作风险有量化改善的证据。

## 十三、证据卡：短引时也不能剪掉的限定

| 可复用命题 | 直接证据 | 一并保留的限制 |
|---|---|---|
| 3.0 是 2025-09-22；TCL 在 2026-04-17 的 3.1 追加 | [版本目录](https://deepmind.google/frontier-safety/)、[同页更新小节](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/)、[3.1 §5.3](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=17) | 相隔 207 天是公告差，不是通用重新测试周期 |
| 2.0 安全论证的广泛可用门，与 3.0／3.1 的外部及指定内部部署范围有差别 | [2.0 p.4](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf#page=4)、[3.0 ML R&D §3.1.2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=12)、[3.1 对照条款](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=14) | 从“大规模”到“高风险”是条件改变，不可据字面计算内部覆盖净增 |
| 达适用 TCL 或 CCL 都看残余风险，达 CCL 时再有补充的安全论证 | [3.1 §1.3.4–§1.3.5](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=7) | 早期警报不是 TCL，TCL 也不是 CCL；只有拟议场景和对应准则相同才能比较决定 |
| 年度规则从“更新”改为“审阅”；政府分享是有条件的目标 | [3.0 §5.1–§5.2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf#page=16)、[3.1 §5.1–§5.2](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf#page=17) | 均为公开政策文字；未验证实际审阅日程、政府联络或处置记录 |
| Gemini 3 Pro 报告依据框架 v3，报告文件内部标题尾缀却是 v2 | [专项报告 p.2、p.23](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf#page=2) 与本次对象的 PDF Title；[普通卡 p.2](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf#page=2) 另有自己的更新日期 | v2 是文件标识；未达 CCL 与获准部署均应归给发布方特定风险评估及决策，不作独立保证 |

## 十四、已读边界、校验指纹和未决项

核读对象是 [1.0 试点与机制](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf)、[2.0 评估、部署与治理段落](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/updating-the-frontier-safety-framework/Frontier%20Safety%20Framework%202.0.pdf)、[3.0 的框架、相关部署范围和披露](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3.pdf)、[3.1 的版本附记、一般风险管理、组织治理、更新披露和术语](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf)、对应的三篇发布／更新网页，以及 [Gemini 3 Pro 专项报告导言和总括](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf#page=2)、两份相关模型卡。实际查看了 1.0 Figure 1、3.0/3.1 年度措辞原页、3.1 的风险接受页和版次附记、专项报告封面与普通卡版次页。对详细专业场景、敏感评测定义和技术附录不作转述，也不作测试复现。

**本次核验的官方 PDF 字节指纹。** 这是已读原件的 SHA-256，不代替发布日期、适用条款或独立取证：

| 原件 | 字节 | SHA-256 |
|---|---:|---|
| FSF 1.0 | 248,794 | `3c073cd5c7a0dd03a07d0cc826fd9d5c76801f57441ac37ef6b2163e9261543d` |
| FSF 2.0 | 304,584 | `14a48e4ef052fba75b651ea23845c2e9557f5c638e2767656decc6410861aae3` |
| FSF 3.0 | 457,871 | `87ebf40b747b98468226b2198442b45ff54854975f6e9882d9ece2d009082fe5` |
| FSF 3.1 | 447,155 | `ad10d2d240e0d557ecad406dbccedcbb4a70295f8ba8eec46bfe01803cb9c301` |
| Gemini 3 Pro 专项报告 | 1,529,384 | `0b093ee5fc80e30fa5b46e6aa9a853c6dd3f308656e9c9a346724e108e620e46` |
| 2026 年 5 月更新的 Gemini 3 Pro 普通模型卡 | 834,704 | `9a1734bc3aa310691772d1756990b01383dc7732d4f9cb0a2888e2e06a7f84d8` |

**尚不能核实**：2.0 名义发布日的原始字节及与现对象的逐字差异；内部编辑、签署或部署决策的提交时间与逐项审批资料；某系列所有检查点使用同条件的完整评估历史；真实场景中的缓解效果与披露事件台账。文章与报告自身的表述能作为研究治理版本的材料，不能替这些缺项背书。本文没有运行模型或评测，没有检索、摘录或执行危险测试题目。
