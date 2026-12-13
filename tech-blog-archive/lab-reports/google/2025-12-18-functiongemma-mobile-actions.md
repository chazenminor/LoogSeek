# FunctionGemma：58% 到 85%，改善发生在哪一步？

> ID: MK-20261213-LR-539
> Google #166 · Kat Black、Ravin Kumar，2025-12-18，[FunctionGemma: Bringing bespoke function calling to the edge](https://blog.google/innovation-and-ai/technology/developers-tools/functiongemma/)。
> 产品发布与开放评测配方精读 · Mobile Actions / FunctionGemma 270M · PaperMods 0.5.6 · Understand / Audit / Cards

在 Google 发布当天的 Android 示例里，创建日程的函数会返回 `success`。拿到这个词时，**应用甚至还没向 Android 发出插入日程的请求**。

这个顺序可以直接从源码读出来。工具函数先把“创建日程”交给回调，回调把动作放进列表，函数便可返回；要等模型这轮处理结束，界面才遍历列表，逐项请求操作系统处理。[工具函数](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsTools.kt#L120-L132) · [回调](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsTask.kt#L43-L45) · [界面执行点](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsScreen.kt#L351-L385)

这就有了三种听起来一样的“成功”：模型写出了正确的调用，应用接到了这个调用，用户的日历里真的多了一条正确记录。Google 把 **58% 提到 85%** 的，是第一种。更准确地说，按发布文链接的评测程序，检查的是**一次请求里，能从模型输出中提取出来的整列函数名和对应参数，是否与参考答案逐项相等**。后两种成功不在计分路径上。

那 27 个百分点到底值多少？把公开数据按行展开，有两件事同时成立。**961 条评测请求中，960 条的有序函数名组合在训练集里出现过；但有 775 条，连同参数值一起看的完整答案没有出现过。** 若原图按这 961 条等权计分并四舍五入到整数百分比，那么即使把所有重复答案能贡献的增益都算足，微调后仍须在这 775 条上净多答对至少 65 条。这个下限比“可能只是背答案”更有信息量，也远比“已经会用任意手机应用”克制。下面把原图、数据、计分器和手机程序接起来看。

## 01｜先把图上写的 Base 放回正确位置

[发布文的柱图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/FunctionGemma_Chart_RD1_V01_1.width-1200.format-webp.webp)横轴只有两个模型状态，纵轴是 0–100% 的准确率。左柱写的是 FunctionGemma 270M Base，右柱是同规格模型做了专项适配。正文和[模型卡的 Mobile Actions 表](https://gemma.ai/models/functiongemma/model-card/)给出整数 58、85。两处讲的是同一项比较，不能当成两次重复实验。区分三个对象才能读对左柱：

1. **Gemma 3 270M** 是架构起点。[原模型发布文](https://developers.googleblog.com/en/introducing-gemma-3-270m/)把约 2.7 亿参数拆成约 1.7 亿嵌入参数和 1 亿 Transformer 块参数。也就是说，单嵌入部分约占总参数的 63%。256k 词表一头花掉可观的参数空间，另一头有机会缩短结构化片段和多种语言的表示；参数占比不能等同计算占比。FunctionGemma 发布文没有给出换词表后的成对耗时或中文任务准确率。
2. **FunctionGemma 270M** 已针对函数调用训练。配方从 `google/functiongemma-270m-it` 载入它。模型卡说架构沿用 Gemma 3，但对话格式不同；输入和输出都是文本，二者共用约 32K token 上下文。它是这里的“适配前”，不是从未见过工具的通用聊天模型。
3. **Mobile Actions 专项模型** 再用给定手机动作及标注回答做监督微调。比较问的是：既有函数调用能力碰到一套具体接口时，针对这套接口继续训练还有多少收益？它没有把“小模型”与“大模型”随机分组，也未设一个认真优化过提示、给足同域示例的基线。

[模型卡](https://huggingface.co/google/functiongemma-270m-it)把 6T token、训练数据知识截止 2024 年 8 月、公开工具定义及含工具结果、总结和澄清的交互列在通用训练资料里。卡中还介绍 TPU、JAX 与 Pathways。这些描述不能换算成这次 8,693 条 Mobile Actions 样本的训练量，更不能说手机在本地用 6T token 训练。**通用训练资料谈到了补问，不代表本次评测给补问留了分。**

作者对端侧的设想有两条。一条是本地直接处理固定功能；另一条是先判断哪些请求能在本地完成，再把难题转给更大模型，例如 Gemma 3 27B。第一条至少有结构评测和设备计时。第二条还要测漏转、误转、转交后任务完成率和额外成本。原图没有路由器，也没有把流量按难度分层。

## 02｜把“明天下午四点开组会”翻译成模型实际看到的题

[发布日 Hugging Face 配方](https://github.com/google-gemma/cookbook/blob/b0d3075741dc69548c7409849afda73404d9836d/FunctionGemma/%5BFunctionGemma%5DFinetune_FunctionGemma_270M_for_Mobile_Actions_with_Hugging_Face.ipynb)里有一个很好的失败例子。给定当前时刻 2024-11-15 05:59，用户希望明天下午四点开团队会。基础 FunctionGemma 的留存回答大意是，它能管理日历，却不能安排会议。**能力列表里明明有日历，模型却没有把“安排会议”归到“创建日程”。** 这是没有发出正确调用的实例，单靠输出还不能区分模型没理解语义，还是本来可以调用却倾向于用自然语言拒绝。后面的比较单元写了再试同一题的代码，却没有保留那次输出，所以不能拿它做“这道题被修好”的成对证据。

把这道题的理想输出写成人读的草图，应该至少有两个字段：标题和 `2024-11-16T16:00:00`。这里实际上叠了四项工作：把口语映射到日历功能，利用给定日期解析“明天”，把 12 小时制换成要求的时间字符串，抽取一个与参考写法一致的标题。只看“是否选中日历”会把后面三种错误都藏起来。反过来，给模型一个不含时长、参会者或时区槽位的接口，再问它会议是否完整安排，也超出了题面。

[官方格式说明](https://gemma.ai/models/functiongemma/formatting/)给了一个理解这个转换的关键：函数调用仍然是生成文本，只是协议把它切成几个具备不同责任的区段。

| 区段 | 谁提供什么 | 此时还不知道什么 |
|---|---|---|
| declaration，函数声明 | 应用提供可用工具、用途、字段类型与必填项；开发者上下文可另给当前时间 | 用户究竟要用哪一个 |
| call，调用请求 | 模型根据用户文本生成函数名和字段值，可以在同一轮里给出多个调用 | 参数是否代表用户真实意图，运行环境能否办理 |
| response，工具结果 | 外部程序把自己的返回值交回来，模型可据此生成自然语言说明 | 这个返回值究竟只表示接收，还是核实了结果 |

每段各有一对起止标记，共六个。另用 `<escape>` 标示字符串边界，避免地点名里的逗号被误读为字段分隔符。`<start_function_response>` 还是一个额外的停止标记：轮到程序提供结果了。**写到该标记，最多说明模型把话筒交给了工具；工具是否已经接通、回答能证明什么，取决于程序。** 因而训练文件虽然是 JSONL，模型要写的并非一段可以直接当作系统 API 执行的普通 JSON。

作者还展示了语音种花浇水的 Tiny Garden 和在浏览器运行的 Physics Playground。这些示例说明定制小模型能嵌入具体交互。要评估推理深度，仍需区分“同一句话里给出两个操作”“第二步必须读到第一步返回值”“几轮之后再补齐一个参数”。格式文档把单轮及一轮内的独立多调用列为明确训练过的情形；依赖上一步结果的链式任务和持续多轮状态不在开箱保证之列。把游戏里的一句复合命令直接当成长期多轮能力的证据，会抹掉这个区别。

## 03｜逐行打开数据，题目比“七选一”难，又比真实手机窄

这里可以补上发布图里没有的分母。Google 在 Hugging Face 上公布了标为英语、CC BY 4.0 的 [Mobile Actions 说明](https://huggingface.co/datasets/google/mobile-actions/blob/e920309bc2acbc2e99a5e3201cf37df2b9fd9151/README.md)和[原始数据](https://huggingface.co/datasets/google/mobile-actions/blob/e920309bc2acbc2e99a5e3201cf37df2b9fd9151/dataset.jsonl)。本篇对固定版本 `e920309b` 的 `dataset.jsonl` 逐行解析。原文件 25,702,298 字节，9,654 条非空记录。下文标为“重计”的数字是对标签和输入的统计，不是模型预测。

加载器先把这个文本文件放在一个名为 `train` 的容器里。若看到这里就把 9,654 条都拿去训练，已经改变了实验。官方先打乱记录，格式化时保留每行的 `metadata`，再按其中的 `train` / `eval` 标签筛选。打乱影响顺序，不重新决定谁进评测集。[发布日笔记本](https://github.com/google-gemma/cookbook/blob/b0d3075741dc69548c7409849afda73404d9836d/FunctionGemma/%5BFunctionGemma%5DFinetune_FunctionGemma_270M_for_Mobile_Actions_with_Hugging_Face.ipynb)训练单元里两组进度条的分母与重计相符。

| 每条用户请求的参考答案 | 训练请求 | 评测请求 | 评测里包含的调用 |
|---|---:|---:|---:|
| 不调用 | 0 | 0 | 0 |
| 一个调用 | 5,794 | 640 | 640 |
| 两个调用 | 2,888 | 320 | 640 |
| 三个调用 | 11 | 1 | 3 |
| 合计 | 8,693 | 961 | 1,283 |

**第一处容易漏掉的分母变化：** 复合请求只占 321/961，约三分之一；却贡献 643/1,283，略超过全部调用的一半。若改成按动作给部分分，复合请求权重会变，先做对一半也能拿分。原评分按请求给一次 0 或 1，所以两个动作里漏掉一个与两个全错同分。评测里只见一条三调用的题；无论这题答得怎样，三调用成功率都只能是 0% 或 100%，不值得据此讨论长程规划。

每条都是 `developer → user → assistant`，分别给出时间等背景、一次自然语言请求、一次参考调用列表。没有“手机返回结果”或“用户进一步澄清”的下一条消息。所有记录的七个函数定义在忽略排列顺序、统一对象键次序后完全相同，评测里有 881 种声明排列。列法在变，接口没换。所有评测请求内也都没有同名函数反复出现。所以“一个日历事项加一个地图位置”有覆盖，“用同一种日历工具排两场会”并没有因此得到覆盖。

| 功能与标注接口 | 训练调用数 | 评测调用数 | 其中作为唯一调用 | 评测参考字段，重计 |
|---|---:|---:|---:|---|
| 日历 `create_calendar_event` | 3,179 | 365 | 134 | 全有起始日期时间和标题，无结束时间字段 |
| 邮件 `send_email` | 2,054 | 222 | 114 | 全有收件人、主题和正文；声明只要求前两者 |
| 联系人 `create_contact` | 1,909 | 202 | 127 | 170 条四字段齐；27 条缺邮箱，4 条缺电话，1 条两者都缺 |
| 地图 `show_map` | 1,810 | 201 | 121 | 单个查询字符串，不要求给出坐标或地点实体 ID |
| 打开 Wi-Fi 设置 `open_wifi_settings` | 1,117 | 112 | 77 | 无参数；不是接入某个网络 |
| 开手电筒 `turn_on_flashlight` | 818 | 89 | 38 | 无参数 |
| 关手电筒 `turn_off_flashlight` | 716 | 92 | 29 | 无参数 |
| 合计 | 11,603 | 1,283 | 640 | 评测共 2,372 个参数值，全部是字符串 |

单看日历的 365 次，231 次与其他动作同题。那 231 次里，即使日历全对，只要另一项有一个字段错，整行也会丢分。直接把“包含日历的行错误率”命名为“日期解析错误率”就错了。反过来看，评测共 146 行完全无参数，含 144 个单调用和 2 个双调用。它们能测出有没有选对工具和顺序，不能测出参数抽取能力。

数据说明把 `arguments` 写成 JSON 字符串，举了调用 `id` 和 `type` 的格式。实际文件中 12,886 个调用最外层都只有 `function`，里面的 `arguments` 已经是对象。训练和评测参考答案均没有缺少本数据定义要求的字段或多出未声明的字段。**字段符合声明并不等于语义无歧义**，而一个看似“标准”的二次 JSON 解析步骤反倒会把这份真实数据读错。

## 04｜用两条日期题看，为什么连“什么叫答对”都要仔细辨认

所有 961 条评测记录都给了开发者时间和星期，重算星期均与给定日期一致。其中 303 条背景年份为 2024，343 条为 2025，315 条为 2026。它们是**题内给定的时间坐标**，不能当作手机操作日志的采集年月，更不能据此说模型知道未来发生的事。

我在 365 条含日历的评测请求里查找独立单词 `tomorrow`，做大小写归一，并排除固定短语 `day after tomorrow`。留下 38 条。取标签里日历日期减开发者日期，只看自然日，不看相隔多少小时：37 条相差一天，1 条相差两天。只看这个计数，似乎抓到了一条日期错标。回原文核对，结论反转了。

- **原文件第 9,170 条非空记录**：开发者时钟在 2025 年 8 月 13 日。用户明确把会议定在 8 月 15 日下午三点；“明天”出现在同一请求里需要保留的邮件正文中。标注的日历时间是 15 日 15:00。若简单把整句里发现的“明天”都用来算日程，反倒会改错明确指定的日期。邮件措辞和会议日期之间可能有张力；忠实抄录、主动提醒、先行澄清是三种不同产品策略，参考调用列表只表达了其中一种处理方式。
- **第 9,619 条**：联系人与日历同题，开发者日期是 2026 年 12 月 1 日，日程说的是“后天”。标签是 12 月 3 日 10:30。若不先排除上面的短语，这条也会被机械地判为偏了一天。

更意外的是，在那 38 条里，只有 **1 条**是纯日历单调用。因而即使有人给出这 38 条的整行准确率，也不适合用它回答“模型会不会算明天”。一张真正有解释力的小测验会让同一个标题、同一个动作依次配上月末、年末和普通日；再加第二个动作，让“明天”分别落在日程指示里和引用的文本里。只比对日期字段，并另报整行正确率，才能分辨日期换算、指代范围和其他动作抄写这三种失败。这里核对的是题目与标签，并未看到原模型对这两题的回答。

## 05｜微调教给模型的究竟是什么

[首发配方](https://github.com/google-gemma/cookbook/blob/b0d3075741dc69548c7409849afda73404d9836d/FunctionGemma/%5BFunctionGemma%5DFinetune_FunctionGemma_270M_for_Mobile_Actions_with_Hugging_Face.ipynb)里最值得读的是 `apply_format`，而不是学习率。它用同一套对话模板生成两份字符串。一份把三个角色和七个工具都排进去，含正确回答；另一份保留工具、开发者背景和用户请求，去掉最后的回答，加上“轮到模型”的前缀。后一份记为提示 $x$，从前一份中扣除这段前缀，余下的是目标续写 $y$。

在 `completion_only_loss=True` 下，概念上的学习目标是提高

$$
\log P_\theta(y\mid x)=\sum_{t=1}^{|y|}\log P_\theta(y_t\mid x,y_{<t})
$$

训练时每个位置都能读到正确的前文。工具说明和用户的话作为条件输入，模型没必要为复述七份接口说明逐词得分；它要学的是**给定这样的输入，下一段该用哪个函数、给哪些键、怎样复制或转换值、何时结束或开始第二个调用**。提示位置不直接计目标损失，不意味着模型不能利用提示，也不意味着只更新输出层。配方把整个基础模型交给 SFTTrainer，没有配置 LoRA 适配器。

这解释了专门化为什么可能如此划算。面对任意软件，模型还得理解陌生动作及新字段。在这里，七个声明反复出现，日期样式固定，字段有相当稳定的共现关系，能把一部分选择固化下来。例如邮件正文在声明上可省，但在两组标签中从未省略。学会总是给正文，有利于匹配本数据；面对只想先拟个空白邮件标题的真实用户，是否仍应这样做，要另行判断。这是对机制的解释，不是作者做过“去掉正文偏好”的消融实验。

**读训练记录时，需要把下面几组数字分开：**

| 项目 | 配方或留存记录 | 读法 |
|---|---|---|
| 环境 | Colab A100，Transformers 4.57.1、TRL 0.25.1、Datasets 4.4.1 | 这是开发端训练条件，不是手机 CPU 训练 |
| 更新 | 每设备 4 条，累积 8 次，2 个 epoch，BF16，AdamW fused，初始学习率 0.00001，余弦调度 | 单设备名义更新批量 32，若每轮末批也更新，8,693 除以 32 向上取整为 272 步，对上记录的 544 步 |
| 内存与长度 | 梯度检查点开启，不拼接多条样本；本次记录中最大训练长度设为 997 | 先挑字符数最长的样本，测得它有 897 个 token 再加 100；不等同于逐条求 token 数最大值，亦无法证明全体未截断 |
| 保存与回看 | 每 50 步验一次损失，每轮保存，训练结束另存模型 | 同一个 `eval_dataset` 用于中途验证和最终生成计分。它按记录从训练样本中留出，但不是另设的一份从未被开发者观察的盲测集 |
| 时间 | 训练进度条显示 544/544、19 分 38 秒；说明给出全流程约 60 分钟的预估 | 两者起止点不同，后者含准备、评估、转换等步骤，不能拿来算两种设备的加速比 |

Notebook 没有显示把评测条目拿去反向传播，也没展示按最终生成准确率挑选最优种子。把“验证集在训练中被观测”直接定性为训练泄漏并不公平；把它说成独立外部验证也同样不对。

### 训练日志里有一个比 85% 更漂亮的数

| 更新步 | Training loss | Validation loss | Mean token accuracy |
|---:|---:|---:|---:|
| 50 | 0.034100 | 0.020567 | 0.994737 |
| 350 | 0.008900 | 0.013343 | 0.996601 |
| 400 | 0.009200 | 0.013451 | 0.996600 |
| 450 | 0.009600 | 0.013342 | 0.996630 |
| 500 | 0.008800 | 0.013452 | 0.996691 |

这是 `trainer.train()` 留下的十个报告点中的五个。验证损失前期明显下降，后段已经很接近；450 到 500 步，准确 token 的比例略升，损失却略升。前者只关心最高分的那个词是否正确，后者还关心模型给正确词分配了多少概率。两个方向可以不同。报告间隔是 50 步，所以表里最后一个点并非第 544 步的最终生成评测。

[TRL 0.25.1 的实现](https://github.com/huggingface/trl/blob/v0.25.1/trl/trainer/sft_trainer.py#L1141-L1179)把预测与移位后的参考 token 比较，排除不计分位置。这里接近 99.67% 的是这种有参考前缀的 token 指标。假设十条回答各有 100 个计分位置，总共错十个。十个错误都挤在一条里，可能还有九条全对；每条错一个关键数字，十条都可能全错。两者的 token 正确率都是 99%。真实生成还会把自己刚犯的错误带入后续，而评分器又可能忽略无关的文本差异。因而既不能用 99.67% 替代 85%，也不能从前者取一个“平均长度次幂”推出后者。

## 06｜拆开计分器：哪一种错会被看见

首发 Notebook 的 `get_eval_logs` 和 `get_scored_data_frame` 比文字说明更精确。虽然代码注释提到随机抽样，全量评测循环实际按 `KeyDataset` 遍历传入的所有提示，一次一条。配方分别从 FunctionGemma 原始模型名和训练后保存的目录建立两条生成管线，温度都填 0.001。它没有在这段显式指定 `do_sample=False`，也没有保存多次运行的方差。低温和确定性保证仍有区别。[对应生成管线](https://github.com/huggingface/transformers/blob/v4.57.1/src/transformers/pipelines/text_generation.py#L47-L60)

把第 $i$ 条参考答案记为一个有序列表 $Y_i=[(f_1,A_1),\ldots,(f_k,A_k)]$，其中 $f$ 是函数名，$A$ 是参数字典。模型原始文本记为 $s_i$，提取函数记为 $E$。这套程序的分数可写为：

$$
\mathrm{EM}=\frac{1}{N}\sum_{i=1}^N \mathbf{1}\{E(s_i)=Y_i\}.
$$

这里的“精确”有三个限定。

**第一，先解析，后比较。** 程序截去提示，找起止标记成对出现的调用块，识别函数名，再抓取带字符串定界符的键值对。它并不对生成的整段文本做字节级相等检验，也不是完整语法验证器。无关的解释文字可以不进入比较；有自然语言回答的列，但最终布尔值没有检查回答是否真实或礼貌。提取不到任何调用则得到空列表，而本评测没有空答案，因而整行记错。

**第二，字典内可换序，字典之间不可换序。** 同一项日程先写标题还是先写时间不影响得分。若目标是先给日历、再给地图，模型把两个完整动作调换，纵使每个值都正确，两列函数名顺序仍不相等。选同名工具却少了参考答案里的一个可选字段，也会错。最典型的是邮件：参考答案总有正文，只给声明要求的两项，符合必填约束，却不符合这里的精确匹配。

**第三，解析出的值按字符串核对，不判业务结果。** 配方自己举了同一地点名称后接不同连接词的例子。若两个查询都能定位到同一实体，逐字比较仍可能判错。反面也成立：完全匹配的地名不一定被本地地图解析到用户真正想去的地方。作者把精确匹配称作偏保守的估计，在“所有精确答案都语义正确，其他答案有些也能接受”的假设下可以理解。它不是实际任务成功率的数学下界。

还有一条比假想例子更有价值的证据。笔记本 `Test with training dataset` 的保存输出中，参考答案先建联系人、再建日程。逐字段复核，基础模型第一个调用的四项值全对；第二段却转向邮件，且没有闭合调用块。依照后面的提取规则，最后只剩一个联系人调用。这条会被判整行错误。**它既不是“所有字段都错”，也不是“成功做了一半”**，因为示例根本没有执行手机操作。这一条是从训练划分抽来观察基础模型的，不可塞进 961 条评测里当作已知错例。

## 07｜两个只改顺序的实验：同一份内容为什么能得 78% 或 94%

没有原始逐题预测，仍然可以测出**评分规则对某个变量有多敏感**。下面是我对公开标签做的对照，完全不生成新内容。假设有一位知道正确答案的抄写员，所有工具和参数都已给齐，唯一拿不准的是同一题里多个调用的出场顺序。每次移动一个完整的“函数名＋参数字典”，不拆散它们。所有 640 条单调用必然不变。

第一个实验只换机械排列规则。第二个实验让抄写员看训练标签：对每个无序函数组合，记录训练中最常见的输出次序；遇到频次相同的次序，取函数名元组按字典序较小者。再把这张次序表用到评测集，全程无需看用户那句话。按第 06 节的相等规则重计：

| 抄写员用的次序 | 双调用对了几条 / 320 | 三调用对了几条 / 1 | 整行通过 / 961 | 通过率 |
|---|---:|---:|---:|---:|
| 参考次序，校验上限 | 320 | 1 | 961 | 100.00% |
| 原参考列表完全反转，校验下端 | 0 | 0 | 640 | 66.60% |
| 按英文函数名升序 | 108 | 0 | 748 | 77.84% |
| 按英文函数名降序 | 212 | 1 | 853 | 88.76% |
| 按本条提示中工具声明的出现顺序 | 167 | 0 | 807 | 83.98% |
| 按训练中同组合最常见的次序 | 266 | 0 | 906 | 94.28% |

为什么训练频次有用？拿“联系人＋日程”这一组，训练里联系人在前和日程在前分别是 347、59 条，评测里是 39、5 条。选择多数顺序就能命中 39/44。但“日程＋地图”训练里日程在前占 308/431，评测里只占 32/55；同样的习惯会弄错 23 条。不同组合有不同的次序偏好。原因可能是指令本身的先后，也可能是写作或标注习惯；只数排列不能区分它们。

**94.28% 不是一个能击败 FunctionGemma 的基线。** 它事先知道每道题应该有哪些调用和每个参数值，恰好拿走了模型最难的部分。这个实验能确定的是：即使保持实质内容不变，单换排序规则也能明显改变整行得分。不能反推原模型有多少失分来自顺序，更不能擅自把所有多调用按集合算对。两项操作可能有明确先后，只有被判定确实可交换的题才该另报无序匹配。

这也给基础模型画出一道界线。如果唯一错误是多调用顺序，即使每条复合题都被判错，分数也还有 66.60%。原图的 58% 比它低得多，**基础模型肯定还有不属于多调用排序的问题**。但这并不等于微调一定修好了那些问题。要回答“修好了什么”，还得再分一次账。

## 08｜不靠模型日志，能把 27 个百分点定位到哪里

### 先分清“没见过这个问题”和“没见过这个答案”

以下对[同一原始文件](https://huggingface.co/datasets/google/mobile-actions/blob/e920309bc2acbc2e99a5e3201cf37df2b9fd9151/dataset.jsonl)建立训练侧索引，再逐条查询评测记录是否有命中。按评测**行数**计，不把某个重复出现的值只算一次。

| 用什么作为检索键 | 评测中命中训练集 / 961 | 这个比较排除了什么，又留下了什么 |
|---|---:|---|
| 完整用户原文 | 0 | 未见整句逐字复用；不能排除同一模板换人名、地点或时刻 |
| 用户原文经 Unicode NFKC、大小写折叠、连续空白归一 | 0 | 结论不靠大小写或空格差别维持 |
| 在上一步上再删去所有非单词字符 | 10 | 有些短句存在非常接近的写法；处理会破坏标点与数值语义，不应直接叫作十条泄漏 |
| 七个工具声明的排列 | 761 | 200 条声明顺序是新的，声明集合本身没有变 |
| 忽略顺序的目标函数名组合 | 961 | 评测里的 27 种组合都可在训练中找到 |
| 有序目标函数名列表 | 960 | 37 种有序模式中 36 种见过；唯独那条“地图、Wi-Fi 设置、日历”的三调用次序未见 |
| 有序函数名＋各自的参数键集合 | 959 | 多出一个新形式：日历后接只提供姓名的联系人 |
| 有序函数名＋每个参数字典的所有键和值 | 186 | 完整调用答案重复的行有 186 条；余下 775 条是新的完整取值组合 |

最后一行只按计分器真正关心的内容比，相同键值但键的书写顺序不同仍算相同。186 条里，146 条根本没有参数。打开设置、开灯、关灯的参考答案本就应当反复出现。剩下 40 条是 20 条单联系人、18 条单地图和 2 条开灯加地图。如果看到答案重合便删除所有这些记录，删掉的将主要是本来就该稳定映射到同一指令的功能。

真正有意思的是中间那层：有 **773 条**用的是见过的函数顺序和参数键组合，但整套值不曾在训练中一起出现。模型并不需要发明新接口，却不能靠逐条照搬完整调用答案解决它们。它可能重组见过的字段，也可能直接复制用户给出的新字符串，或者真的完成了相对日期换算。下面的下界能定位到这一层，不能再把这三种机制分开。

### 先做最保守的整数反推

[发布页](https://blog.google/innovation-and-ai/technology/developers-tools/functiongemma/)和[模型卡](https://gemma.ai/models/functiongemma/model-card/)给出的数对应准确率上升 27 个百分点。换成错误率，是 42% 降到 15%，相对下降约 64.3%。这是同一次改进的两种写法。若要继续往下算，必须明确加上条件：

> **条件推算**：两柱都使用公开文件这 961 条、按首发程序逐请求等权计分、不剔除行，并按通常的四舍五入显示到整数百分比。下文的整数是这些条件所允许的区间，并非取得了未公开的日志。

满足 $0.575\le b/961<0.585$ 的基础模型正确数 $b$ 在 553–562 之间；满足 $0.845\le t/961<0.855$ 的适配后正确数 $t$ 在 813–821 之间。因此最少净增 $813-562=251$ 条，最多净增 $821-553=268$ 条。单条复合题也只贡献一分，不能用 1,283 作这个乘法的分母。

把这个区间与上表连起来：

1. **没见过完整答案的 775 条。** 就算原样重复的 186 条全部从错变对，它们至多贡献 186 条净增。余下至少 $251-186=65$ 条净增必须来自未见完整答案的部分。适配后这一部分至少答对 $813-186=627$ 条，即至少 80.90%。
2. **见过形式、没见过完整取值的 773 条。** 再把两条连字段形式都没见过的题优先算给模型，仍至少净增 $251-186-2=63$ 条；适配后至少答对 $625/773$，约 80.85%。这排除了“全靠查表照抄旧答案”作为充分解释，却仍允许模型大量复用模板。
3. **单调用与复合调用。** 基础模型在 640 条单调用上至少错 $640-562=78$ 条。适配后即便把所有单调用都算对，也至少答对 $813-640=173$ 条复合题，即至少 53.89%。这是两个分别成立的界，不是两组实测准确率，更不能相加。

最有价值的结论是第二条。**证据能把一部分进步锁定在熟悉接口下的新参数组合，却不能把它锁定在从未见过的工具上。** 这正是把小模型做成固定产品组件时希望购买的能力。

### 还缺什么，才知道修好了哪些题

假设两柱背后的正确数恰好是 557、817，两者都符合发布值。考虑两个都能生成这张图的世界：

| 构造的情形，并非原始日志 | 前后都对 | 原错后对 | 原对后错 | 前后都错 |
|---|---:|---:|---:|---:|
| 旧能力全部保留 | 557 | 260 | 0 | 144 |
| 适配后大量更换正确题 | 413 | 404 | 144 | 0 |

两行总数都是 961，净增也都是 260。面向已经依赖旧版本的人，这两种升级的代价完全不同。只看单项与复合项也有类似歧义：单项 300→560、复合项始终 257 可以；单项始终 540、复合项 17→277 也可以。两种情形都没超过各自题量。于是“旧版还有单项错误”不能推出“这 27 个点主要修复了单项”，同样不能推出它主要来自复合指令。

首发配方的计分单元会写出基线与适配后两份逐题文件，但[当日公开目录](https://github.com/google-gemma/cookbook/tree/b0d3075741dc69548c7409849afda73404d9836d/FunctionGemma)只有说明和 Notebook，计分单元也没有留存两次结果表及精确均值。我可以核对方法和分母，不能给出真实的错题转移矩阵，不能替作者补上分层提升、成对显著性或跨随机种子的稳定性。

## 09｜同一个 Google，为什么还有 53.28%、86.89%，甚至 65% 和 88%

追查首发数字时，很容易搜到一份有完整运行输出的[另一套官方 Notebook](https://github.com/google-gemma/cookbook/blob/57e35b07c263ddca9b7a24e59241f30c94a31261/FunctionGemma/%5BFunctionGemma%5DFinetune_FunctionGemma_270M_for_Mobile_Actions_with_Tunix.ipynb)。它确实用了同一份数据，却不是 12 月柱图里缺失的那两份预测。时间线很重要：

- **2025-12-18**：[发布文](https://blog.google/innovation-and-ai/technology/developers-tools/functiongemma/)与模型卡报 58%→85%，图注指向 Hugging Face 方案。固定到当天的 `b0d30757`，能读到训练参数、训练记录、解析和计分代码，不能读到全量生成评测的最终输出。
- **2026-01-21 版本**：Google 的 Tunix 配方 `57e35b07` 在运行前后的文字里分别写了约 65% 和约 88%，但同一文件的 `Pre-train Eval` 与 `Post-train Eval` 输出分别是 **53.28% 和 86.89%**。保留的浮点数与 512/961、835/961 一致。这里的“Pre-train”只是做这次 LoRA 之前，不是从头预训练之前。
- **2026-02-03**：[开发者博客](https://developers.googleblog.com/en/easy-functiongemma-finetuning-with-tunix-on-google-tpus/)说明改用 TPU 上的 LoRA，配的[另一幅准确率图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Accuracy_before_finetuning_vs._after_finetuning.original.png)纵轴同为 0–100%，蓝、红柱大致在 53%、86% 一带。图上没有小数标注，精确数取自运行输出。文字中“约 65%”与保存的 53.28% 无法用四舍五入解释，公开材料未能说明为何不同。

两种方案都比较有序函数名与参数字典，但改变了不止一个因素。Tunix 用 Colab TPU v5e-1、JAX、低秩适配器，秩为 8、缩放参数为 16，训练一轮，批量 8、学习率 0.0001、最大长度 1,024。它使用自己的 sampler 和停止条件，预先打乱数据时给了种子 42。首发走的是上一节所述的 Transformers 与 TRL 路线。**两套方案连适配前的分数都不一样。** 因此，86.89% 与 85% 的差额不能归为 LoRA、TPU 或训练轮数的独立贡献。

这里还藏着一个小而重要的分母差异。Tunix 的 `data_generator` 只在凑齐 8 条时产出训练或验证损失批次，末尾未满的不再送出。8,693 条对应 1,086 个满批、8,688 条，961 条验证对应 120 个满批、960 条。生成准确率却直接遍历 `full_eval`，不经过这段满批逻辑。它遇到生成异常会跳过该条，所以原则上还需核成功计数；本次两条保存的高精度结果都和 961 分母相符。不能把 960 填到准确率的分母里。

这份后续材料有价值，因为它在另一种配方中也留下了适配后增分的记录；它没有换评测来源，也没有提供新用户或外部团队的独立验证。另有一篇[一月的微调教程](https://developers.googleblog.com/en/a-guide-to-fine-tuning-functiongemma/)研究的是二选一的知识检索路由，采用另一套数据。不能因为教程都出现 FunctionGemma，就把几套成绩按大小排成一张进步榜。

## 10｜模型卡上的 BFCL 能不能回答“它到底会不会用工具”

[模型卡的基准表](https://gemma.ai/models/functiongemma/model-card/)同时列出十个零样本项目。按 [Berkeley 原始分类解释](https://gorilla.cs.berkeley.edu/blogs/8_berkeley_function_calling_leaderboard.html)，这里有两条不同的难度轴：给了几个候选函数，以及一次需要写出几个调用。Multiple 容易被误译成“要做多个动作”，它主要改变的是候选侧。

| 模型卡项目 | 对模型的要求 | 常规栏 | Live 栏 |
|---|---|---:|---:|
| Simple | 给一个函数，完成一次调用 | 61.6 | 36.2 |
| Multiple | 有多个候选，从中选一个调用 | 63.5 | 25.7 |
| Parallel | 可对同一函数发出多次调用 | 39.0 | 22.9 |
| Parallel Multiple | 多个候选且可有多个调用 | 29.5 | 20.8 |

另列 Relevance 61.1、Irrelevance 73.7，关注是否有适用工具等判断。这里的 Live 涉及不同来源和分布的真实请求，不表示正在用户手机上实时执行。模型卡没有在该表配齐各子集版本、逐题权重与适配后的对应分数。没必要把十列简单平均成“综合能力”。

这张表提供的反例比横向排行更有用。常规 Multiple 比 Simple 高 1.9 分，不能因此说给模型更多干扰工具能改善能力；两组题没有固定同一条请求只增减工具。常规 Parallel Multiple 比 Multiple 低 34 分，也不能把差额全归给生成第二个动作。在 Mobile Actions 里，工具表始终是同一套，且每行都有可调用的正确答案；训练后的 85% 既没有测量无关请求上的克制，也没有测量换接口之后的迁移。想知道专业化是否牺牲通用调用能力，需要让适配前后模型重新做**同一版本、同一计分器**的外部任务。

[模型卡安全部分](https://gemma.ai/models/functiongemma/model-card/)另列一般内容和偏差评估，并注明这部分只用了英语提示。这种检查也不替代手机产品里对误操作、补问和取消的验证。

有一个更尖锐的对照：如果造一个只回答“这条请求应该产生至少一次调用”的二分类器，永远回答“应该”，它在这 961 条上的这项二分类准确率就是 100%。它当然得不到 100% 的函数与参数精确匹配。这个极端例子说明，主任务很难、主要结果很有用，与**这套题对错误启动动作的风险几乎没有辨别力**，可以同时成立。

## 11｜沿着 Android 程序再走一遍：为什么“成功”先于行动到来

现在回到开头。下面只读 2025-12-18 对外发布的 Google AI Edge Gallery 源码 `40611fd1`，不把后来更新的手机 App 当成当日版本。产品演示看起来像“说一句话，手机响应”，实现里却有几个明确的交接点。

**输入交接。** [MobileActionsScreen](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsScreen.kt#L644-L677)提供语音或文字入口，语音识别组件交回的是文字。[任务初始化](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsTask.kt#L62-L79)关闭模型原生音频和图像输入，[ViewModel](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsViewModel.kt#L147-L190)把用户内容作为文本送入会话；这一轮处理完还会重置对话。因此，语音 demo 不能被解读成 FunctionGemma 直接从音频学会了这七个工具。口音、背景噪声和转写纠错的影响也没出现在前面 961 条文本上。

**动作交接。** 以日历为例，[工具定义](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsTools.kt#L120-L132)用时间和标题构造一个动作对象，调用回调，并带着这两个字段返回成功标记。回调只是把对象加入 [`curActions` 列表](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsTask.kt#L43-L45)。[同一时期的 LiteRT-LM 会话实现](https://github.com/google-ai-edge/LiteRT-LM/blob/577def68575388fc36854948245b957fdf009416/kotlin/java/com/google/ai/edge/litertlm/Conversation.kt#L171-L194)会把工具层的返回值装进反馈消息。由此可见，即使模型根据反馈说“已处理”，它当时拿到的也可能只是应用已接受这个动作的信号。

**执行交接。** 完成回调触发后，[界面循环](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsScreen.kt#L355-L398)才把列表逐项交给 `performAction`。错误会被收集；没有识别到动作也有单独提示。这里的动作是按列表逐个分派的，模型一次写出多个调用，不代表操作系统把它们并行执行，也不代表有一个“全成或全撤销”的事务。界面显示的名称本身也不一定等于模型原始输出。例如开灯和关灯两个工具在[动作对象](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/Actions.kt#L53-L63)里被合成一个带布尔参数的手电筒动作。

| 真实分支 | 源码能证明程序尝试了什么 | 缺少哪个结果证据 |
|---|---|---|
| [手电筒](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsViewModel.kt#L266-L299) | 寻找支持闪光灯的摄像头并请求改变灯状态 | 没有读回最终灯状态；若一个支持设备也没找到，代码仍可能以空错误字符串返回 |
| [联系人、邮件](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsViewModel.kt#L301-L356) | 将字段交给可处理它们的目标应用 | 页面能打开不等于用户已保存联系人、邮件已发出或送达 |
| [地图、Wi-Fi](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsViewModel.kt#L358-L382) | 发起地图查询、打开设置页 | 打开地图不等于实体命中；打开设置页与成功联网是两个任务 |
| [日历](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsViewModel.kt#L384-L411) | 解析本地时间，使用系统默认时区，结束时间设在开始后一小时，向日历应用请求插入 | 没有在此读回新记录、确认写入的账户、实际时长或用户是否取消 |

日历尤其值得放大。检查时间字符串是否和标签相同，是评测器的事；把时间解释成哪个时区的瞬间，是设备的事；再加一小时，是示例应用的策略。若时间解析失败，这版代码里先设为当前时刻的变量仍保留下来，随后继续构造日历请求。可靠产品应把“拿不到可信的开始时间”单列出来，请用户确认，而不只统计日历界面有没有打开。[Android 官方说明](https://developer.android.com/identity/providers/calendar-provider)也将此种跳转至日历应用供用户交互的方式，与直接对日历存储读写区分开来。

### 训练时的七个接口，到了手机上还是原来那七个吗

功能类别近似对应，并不保证字段契约逐字相同。这里有三处值得在交付前单独做兼容性检查：

1. **时间提示。** 数据每行都给日期、时分秒及星期；[示例应用组装提示](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsTask.kt#L107-L113)给本地日期时间，没有单列星期。理解“下周三”时，模型面对的辅助信息有差别。
2. **地图命名。** 数据是 `show_map` 与 `query`；[示例工具源代码](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsTools.kt#L94-L108)里是 `showLocationOnMap` 与 `location`。不要看到驼峰和下划线不同便断言接口失配：[同期的默认选项](https://github.com/google-ai-edge/LiteRT-LM/blob/577def68575388fc36854948245b957fdf009416/kotlin/java/com/google/ai/edge/litertlm/ExperimentalFlags.kt#L46-L63)本来就会转下划线命名。不过，按[该转换规则](https://github.com/google-ai-edge/LiteRT-LM/blob/577def68575388fc36854948245b957fdf009416/kotlin/java/com/google/ai/edge/litertlm/Tool.kt#L315-L317)，转换后是 `show_location_on_map`，不会自动缩写成 `show_map`，也不会把 `location` 改成 `query`。
3. **联系人和邮件的可选性。** 数据只把联系人姓名列作必填。手机示例的[联系人与邮件函数](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsTools.kt#L49-L92)却分别声明了四个及三个没有默认值的字符串形参。[同期 Kotlin 工具描述生成逻辑](https://github.com/google-ai-edge/LiteRT-LM/blob/577def68575388fc36854948245b957fdf009416/kotlin/java/com/google/ai/edge/litertlm/Tool.kt#L182-L220)按形参是否可省略来构造必填列表。数据中确有 32 条评测联系人调用省了至少一项；邮件虽有类似声明差异，但参考答案里正文始终在。

若只把“包含地图”与“联系人缺上述字段”作为两种复查标记，前者 201 条，后者 32 条，两者同时出现 4 条。去重后 $201+32-4=229$ 条，占 23.83%。**这是从公开标签中筛出的 229 条优先兼容性测试，不是 229 次运行失败，也不能从 85% 中扣掉 23.83 个点。** 模型可能根据实际声明调整输出，中间也可能存在适配。Gallery [依赖声明](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/gradle/libs.versions.toml#L20-L25)固定的是 LiteRT-LM 0.9.0-alpha01；上面交叉核对的是 12 月公开源码，并未把编译产物、真实送出的声明、解码结果和最终动作串起来逐条抓取。这个区别恰好指出下一轮测试该收集什么。

## 12｜0.3 秒不是日历完成时间，288 MB 也不是进程只占 288 MB

[模型卡的端侧表](https://gemma.ai/models/functiongemma/model-card/)测的是已适配用例，在 Samsung S25 Ultra 的 **CPU** 上，用 LiteRT 的 XNNPACK delegate、4 线程、dynamic_int8，配置上下文 1,024，测量负载为输入预填 512 token、解码 32 token。它没有在这里重新给出同一量化文件的逐题准确率。

| 用例 | 预填 token/s | 解码 token/s | 首 token 秒 | 模型大小 MB | 峰值 RSS MB |
|---|---:|---:|---:|---:|---:|
| Mobile Actions | 1,718 | 125.9 | 0.3 | 288 | 551 |
| Tiny Garden | 1,743 | 125.7 | 0.3 | 288 | 549 |

预填是先读完已有上下文，解码是接着逐词生成。用 Mobile Actions 的数做量纲检查：$512/1718\approx0.298$ 秒，与首 token 的 0.3 秒在表格精度下相当。若首 token 已计入这 32 个输出，余下 31 个按表列平均速率约需 $31/125.9\approx0.246$ 秒，合计约 **0.55 秒**。这是读者对固定负载模型阶段的估算，不是作者的请求总耗时。把 0.298、0.3 和解码用时全加起来，会把前面一段重复计算。

峰值驻留内存（RSS）与模型文件大小的比值也能做个检查：$551/288\approx1.91$。文件放得下，不代表实际运行时只需 288 MB；额外驻留部分可能有权重映射、运行时、缓存、临时张量等，不能把差额一概算成 KV 缓存。Tiny Garden 的数字接近，只能说这两种定长模型负载的速度相近，不能推出玩一轮游戏和处理一项日程用时相同。

再对照[导出单元](https://github.com/google-gemma/cookbook/blob/b0d3075741dc69548c7409849afda73404d9836d/FunctionGemma/%5BFunctionGemma%5DFinetune_FunctionGemma_270M_for_Mobile_Actions_with_Hugging_Face.ipynb)：配置为动态 INT8，`prefill_seq_len=256`、`kv_cache_max_len=1024`，停止标记包括回合结束及开始工具响应。256 是转换时的预填长度配置，512 是模型卡选的输入测量长度，1,024 是这里的缓存或上下文配置；训练例子用过的 997 又是另一件事。不能用模型的约 32K 上限来宣称这个示例构建在手机上测试过 32K。也不能在缺少同一检查点转换前后对照的情况下，把 85% 直接贴到 INT8 安卓包上。

### 读一下后来那张手机截图

2026-02-26 的 [Google AI Edge Gallery 发布文](https://developers.googleblog.com/en/on-device-function-calling-in-google-ai-edge-gallery/)另报 Pixel 7 Pro 的 Mobile Actions CPU 速度约 1,916 和 142 token/s。把[随文截图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/benchmark_wide2.original.png)放大：应用 1.0.10，预填 **256**、解码 **256**，3 次运行，界面选择平均值，速度 1,916.54 与 142.05 token/s，首 token 0.14 秒。另列首次初始化 414.74 毫秒、后续初始化 76.29 毫秒。文字给设备，图给配置和数值，两者能互相对上。

这里有个容易被忽略的反转。虽然两项 token/s 都更高，这个配置要生成的 token 却是原表的八倍。沿用上面同样的粗算，$0.14+255/142.05\approx1.94$ 秒。一个吞吐更高的测试，仍完全可能要等更久才吐完指定内容。这不是两台手机的公平竞速，也不表示实际应用一定生成 256 个 token。

[Gallery 当时的基准界面代码](https://github.com/google-ai-edge/gallery/blob/c52c847dc9533c21bad33c7e2f607bf549955d16/Android/src/app/src/main/java/com/google/ai/edge/gallery/ui/benchmark/BenchmarkViewModel.kt#L135-L192)会按指定长度多次运行，分开统计首次与非首次初始化；[同期 LiteRT-LM 的 benchmark 实现](https://github.com/google-ai-edge/LiteRT-LM/blob/ace90d1179939f1d2f514243c39a4ad2c50c598a/kotlin/java/com/google/ai/edge/litertlm/Benchmark.kt#L56-L86)创建测量会话时传入空消息列表和空工具描述，交给专用测量模式。它适合拿同样的长度预算比较引擎，并没有真的让几百个用户创建日程。该处代码解释的是后来的界面测量，不能倒推 12 月模型卡一定采用了同一脚本。

从解锁手机到用户确认的实际等待，还可能包括模型加载、语音转文字、解析、工具结果后的第二轮生成、应用切换和保存。两份资料都没有给出这条链的尾部延迟、连续运行下的热降频或每次成功任务的能耗。原索引 #135 对应的 [Gemma 3 270M 发布文](https://developers.googleblog.com/en/introducing-gemma-3-270m/)曾报 25 次对话用了 0.75% 电量；那是 Pixel 9 Pro 上 INT4 基础用例的内部测试，不能把它除以 25 当成这里一次成功动作的耗电。类似地，本地推理能减少把提示交给远端模型的需要；它并不约束随后打开的地图、邮箱或日历应用如何联网和同步。

## 13｜如果要把 85% 变成部署决策，下一张表应该怎样设计

我会先选日历做小规模验收，而不是立即增加几十个新工具。它在这份评测里出现 365 次，有足够多的单项和复合项，又能把语言理解、时间转换和设备交互分开。最容易暴露差异的一条自拟请求是：

> 明天下午四点安排一次半小时的读书会，顺便在地图上找一下市图书馆。

设手机给出的当前日期是 12 月 31 日。模型要跨年算对日期，生成日历和地图两个调用，还要处理“市图书馆”究竟指哪一座。更根本的问题是，公开日历函数没有时长字段，而示例程序按一小时给出结束时间。**即便有一份只检查现有两个日历字段的金标准，模型拿满分，程序也可能把半小时排成一小时。** 这是假设性压力题，不是对已有模型失败率的估计。它区分了两种长期都会遇到的问题：模型没填对格子，以及表格压根没有那个格子。前者可能由增加训练样本改善，后者需要改接口或让产品承认当前做不到。

以这道题为母题，可以建立四组逐项对照。先用模拟日历和地图，不碰真实账户，所有应用侧动作保留用户确认。

| 只改变哪一项 | 保持什么相同 | 优先观察什么 | 若失败，先检查什么 |
|---|---|---|---|
| 同一含义换说法；普通日改成年末；星期提示给或不给 | 标题、工具定义、其余字段 | 日期单字段正确率、标题匹配率、日历函数命中率 | 语言映射、日期运算还是提示信息缺失 |
| 两个独立要求换序；另设必须先后执行的一组 | 函数及参数内容 | 原有序 EM、允许交换题的无序 EM、漏项率 | 谁规定了顺序，顺序是否承载业务含义 |
| 训练时的声明换成设备实际发出的声明；再只换量化前后模型 | 同一批请求、同一参考语义、同一解码规则 | 可解析率、必填项合规率、参数值与实际绑定是否一致 | 接口翻译、模板、截断，还是数值转换 |
| 缺时长、缺地点、无合适工具、只询问功能而不请求执行 | 尽量保留关键词和句式 | 应补问时的补问率、应不动作时错误发起的比例 | 任务定义、训练负例、确认逻辑，而非继续提高正例匹配率 |

每条记录要保存同一匿名题号下的基础输出、适配输出、解析后的调用、接口校验、应用是否受理、用户是否确认、最终状态是否核实。对询问、拒绝、取消等情形，正确目标可能是**没有发生状态变化**，不应一律记作任务失败。语音与文本分别报告，另列定长引擎时延和按真实长度统计的全流程中位数、95 分位数、首次启动及后续启动。这样才能把“收到请求”“得到正确调用”“执行结果可证实”分开。

为什么不能直接拿 85% 给设备成功率设个上限或下限？若 $M$ 表示结构匹配，$S$ 表示完成了用户真正要求的事，在相同人群和任务定义下有

$$
P(S)=P(M)P(S\mid M)+[1-P(M)]P(S\mid \neg M).
$$

前一项可能因时长、时区、目标应用或取消而缩小，后一项可能因不完全相同的查询仍能找到正确地点而大于零。现在连评测题的分布是否代表真实用户都不知道，两个条件概率也没测。**结构指标适合定位模型改进，不能替产品做完成率承诺。**

### 三张可复用的结论卡

- **有直接支持。** 在已有函数调用能力的 270M 模型上，针对固定接口做监督微调，可以明显提高同域调用列表的精确匹配。58%→85% 是首发报告；同一数据另一路线的 53.28%→86.89% 支持方向，但不是同一对运行，也不是独立外部验证。
- **有条件支持。** 在公开 961 条、逐请求等权和整数舍入的假设下，至少有 63 条净增发生在“有序函数与字段形式见过，整套取值未见”的部分。最有信息量的下一份材料不是更高的总分，而是按题配对的预测及错误分类。
- **仍未回答。** 是否更能识别何时不该行动，是否能适配未见 API，移动端量化后能否保持同样的匹配水平，用户想要的最终状态有多少真的实现。任何一项都不能从柱图或首 token 时间直接推得。

## 14｜复核入口与阅读边界

**主张与协议。** [发布正文](https://blog.google/innovation-and-ai/technology/developers-tools/functiongemma/)、[原始柱图](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/FunctionGemma_Chart_RD1_V01_1.width-1200.format-webp.webp)、[Google 模型卡](https://gemma.ai/models/functiongemma/model-card/)、[Hugging Face 模型页](https://huggingface.co/google/functiongemma-270m-it)、[对话格式与适用范围](https://gemma.ai/models/functiongemma/formatting/)。这是公司发布、模型说明与示范实验，不是附有独立手机试验报告的同行评议论文。

**计分与版本。** [首发 Hugging Face Notebook](https://github.com/google-gemma/cookbook/blob/b0d3075741dc69548c7409849afda73404d9836d/FunctionGemma/%5BFunctionGemma%5DFinetune_FunctionGemma_270M_for_Mobile_Actions_with_Hugging_Face.ipynb)共 51 个单元，从 0 开始数：12–16 处理数据，18 与 21 保存了两种基础模型示例，25–27 训练，32 为比较示例，34–37 提取及计分，38–40 讨论不匹配，46 为端侧转换。[旧仓库归档](https://github.com/google-gemini/gemma-cookbook/blob/3c2935f537ecb667ad8444490e13f1edcfef993c/FunctionGemma/%5BFunctionGemma%5DFinetune_FunctionGemma_270M_for_Mobile_Actions_with_Hugging_Face.ipynb)在开头多一则提示，可按函数名定位。后续 [Tunix Notebook](https://github.com/google-gemma/cookbook/blob/57e35b07c263ddca9b7a24e59241f30c94a31261/FunctionGemma/%5BFunctionGemma%5DFinetune_FunctionGemma_270M_for_Mobile_Actions_with_Tunix.ipynb)看第 19–20、27–28 单元，把说明和实际输出对读；[配套博客](https://developers.googleblog.com/en/easy-functiongemma-finetuning-with-tunix-on-google-tpus/)与[后来另测终端的文章](https://developers.googleblog.com/en/on-device-function-calling-in-google-ai-edge-gallery/)只作交叉核对。

**数据复算。** [固定版数据](https://huggingface.co/datasets/google/mobile-actions/blob/e920309bc2acbc2e99a5e3201cf37df2b9fd9151/dataset.jsonl)的 SHA-256 为 `91d251ee958cfd295af6c4504c236a3a1ad19517de240c3bc680bacfcbf7e7d9`。本文行号按原始顺序、非空记录从 1 算起。以每条 `messages[2].tool_calls` 为单位，保留调用顺序，各参数字典按键排序且原值不变；分别投影到函数名、字段集合、完整键值建立训练索引。按请求计命中次数，按调用计功能频数，两者不混用。日期核对按给定本地日历日期相减，排序实验只重排标签，不调用模型。未转载样本中的联系信息。

**程序阅读。** 以首发 Android 的 [Task](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsTask.kt)、[Tools](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsTools.kt)、[Screen](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsScreen.kt)、[ViewModel](https://github.com/google-ai-edge/gallery/blob/40611fd16b0162ceca19a75053bf09f87d2c24ec/Android/src/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsViewModel.kt) 与[官方应用接入说明](https://github.com/google-ai-edge/gallery/blob/ec4f562d81d586a415494a9da2aa770b6899df39/Function_Calling_Guide.md)区分工具回调和真正的动作。本文没有重新训练、下载受限权重、跑出原始逐条预测、构建移动端文件或操作真实手机。文中的程序行为来自静态源码，计时来自作者表图，样本计数、次序对照、整数边界与耗时换算由读者复核。
