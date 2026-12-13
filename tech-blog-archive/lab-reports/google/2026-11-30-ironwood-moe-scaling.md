# 8,192 片芯片跑了 1.70 分钟，这次“训练”到哪里为止？

> ID: MK-20261213-LR-551
> Google 增量 G15 · Google Developers Blog · Ran Ran 等，2026-11-30，[Part 1: Scaling to 8K Chips](https://developers.googleblog.com/en/benchmarking-moe-training-on-ironwood-part-1-scaling-to-8k-chips/)；Kevin Wang 等，2026-12-02，[Part 2: Pursuing peak performance](https://developers.googleblog.com/en/benchmarking-moe-training-on-ironwood-part-2-pursuing-peak-performance/)。
> Benchmarking MoE Training on Ironwood · 工程报告及其公开基准记录，两篇合读 · PaperMods 0.5.6 · Understand / Audit / Cards

把 1.70 分钟换成 102 秒，再打开 Google 提交的三份 8,192 片训练日志。没有一次跑了 102 秒。三次分别是 **97.504、112.828、100.507 秒**。更有意思的是，最快那次的[第 1,173 行](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_0.txt#L1172-L1190)明明已经显示验证损失 `3.600`，训练却又继续了一步。

这两个看似细小的出入，恰好把问题分成两半。一次运行在哪一步结束，取决于怎样判断模型达到了目标；一组运行最终报多少分钟，取决于怎样把机器速度和收敛快慢分开。**1.70 分钟是一个从既有权重出发、达到规定验证目标、经过多次运行汇总与收敛校正的成绩。** 不能把它当作从随机初始化拿到 DeepSeek-V3 的工期，甚至不能把它直接当作某一次作业的秒表读数。

还有一个读日志才会看见的反转：若把起点向前挪到初始化开始，同样九份记录里，4,096 片这组的中位用时反而短于 8,192 片。评测没算错，改变的是要回答的问题。

要解释这组成绩，最值得追踪的量是**每次通信从数据就绪到首次被需要，中间还剩多少别的计算可以做**。芯片增加四倍，每个设备能做的事越来越少。Google 先压缩要搬的字节，后来甚至改变了下一层何时开始。最后这一步，才是这两篇文章合在一起最有价值的地方。

## 01｜起跑线上已经有些什么

[Google 11 月 16 日发布说明的脚注](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus/)把这三档成绩标为 MLPerf Training v6.1 Closed 的 6.1-0018、0019、0020。正式任务名是 `deepseekv3_671b`，属于大语言模型预训练。这里的“预训练”描述要执行的学习工作：做前向传播、算梯度、更新参数、检查验证损失。任务名没有承诺从空白模型开始，也没有承诺重建原模型的全部能力。

[MLCommons 参考实现的 Starting checkpoint](https://github.com/mlcommons/training/blob/e309244f7f81ecb00da434cae98355a73fc50ff0/llm_moe_pretraining/nemo/README.md#starting-checkpoint)与 [Google 提交说明 §3、§5](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/benchmarks/deepseekv3_671b/implementations/tpu7x-8x32x32/README.md)把起点交代得很具体。基准从已发布的 DeepSeek-V3 671B 权重出发，先在 Megatron-Bridge 中做 50 次迭代，使用系数 0.01 的序列级辅助负载均衡损失，再转回 Hugging Face 格式，作为分发给参测者的参考检查点。Google 还需要把参数转成目标框架和设备网格能读的布局。日志的 `init_checkpoint_step=0` 指这段基准从零计步，不是参数从零开始学习。

**为什么先有这 50 步？** 因为基准给英文 C4 语料换用了 Llama 3.1 8B 的分词器。对稠密网络，分词变化已经会改变输入；对混合专家模型（MoE），它还可能改变每层路由器把多少词元送给哪一组专家。若开跑时少数设备异常繁忙，测到的时间会掺入适应词元分布的过程。参考实现明确把这次预适应与路由不均衡联系起来。它不等于冻结路由器，也不意味着此后专家负载完全均匀。

计时段里，每次参数更新使用 16,384 条长度 4,096 的序列，即 **67,108,864 个训练位置**。这里的计数单位不是文档篇数，也不是专家实际收到的行数。一次更新能把同一位置路由给多个专家，但不能据此把读到的语料量再乘八。[模型配置](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/configs/models/deepseek3-671b-lineage.yml)有 61 个主干层，前 3 层是稠密前馈，后 58 层是 MoE；每个 MoE 层有 256 个路由专家，单个位置选 8 个，另有共享专家。还开了 1 层多词元预测（MTP），它增加训练工作量，不给输入批量再加一倍。

后面会看到，九次运行实际只做了 45～47 次参数更新，约 30.2 亿～31.5 亿个训练位置。[DeepSeek-V3 原技术报告 v2](https://arxiv.org/pdf/2412.19437v2#page=1)说的是 14.8 万亿词元的预训练，之后还有上下文扩展与后训练。两者连分词、数据、学习阶段都不同。用比例说明量级可以，按比例放大 1.70 分钟估算重训工期，就连“每一步都还在同一种工作区间”这个前提也没有。

## 02｜第 45 步显示 3.600，为什么不能停

先写出裁判实际看的量。把验证集中有效预测位置的负对数似然加起来，再按有效权重取平均，得到对数困惑度。若用自然对数，阈值 3.6 对应的困惑度是 `exp(3.6) ≈ 36.598`。**越小越好。** [MLLOG 写出函数](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/utils/mllog_utils.py#L394-L418)把这个损失写进统一字段 `eval_accuracy`，其名虽像准确率，判断式却是 `eval_loss <= target_eval_loss`。

[规则表](https://github.com/mlcommons/training_policies/blob/14bc89fe00691a5181f401bd67dc242dc928b205/training_rules.adoc#L509)规定首次评估的累计训练样本数为 `GBS × floor(42 + 24,576/GBS)`，此后每步评一次。代入全局批量 GBS = 16,384，首次是第 43 次更新结束，共 704,512 条序列。[提交配置](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/benchmarks/deepseekv3_671b/implementations/tpu7x-8x32x32/config.yml)写 `eval_start_step: 42`，因为内部步骤从 0 编号；[训练循环](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/trainers/pre_train/train.py#L915-L952)先把已完成步数记为 `step + 1`。这叫第一次**在规定检查点观测到**达标，不知道此前未评估的每一步损失。

把最快一次[最后四次评估](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_0.txt#L1152-L1190)逐行拆开：

| 已完成的参数更新 | 累计训练序列 | 验证损失，按事件值保留六位 | 该次评估后的动作 |
|---:|---:|---:|---|
| 43 | 704,512 | 3.648155 | 继续 |
| 44 | 720,896 | 3.614283 | 继续 |
| 45 | 737,280 | 3.600304 | 仍高于阈值 |
| 46 | 753,664 | 3.575572 | 成功，停止计时 |

第 45 步的三位小数遮住了约 0.000304 的差。若拿界面读数代替事件值，既会少算 6,710.9 万个训练位置，也会让这次成绩凭空快约 2.45 秒。反过来，步骤编号 `45` 的训练摘要已经对应**完成 46 次更新**；它报的训练总损失仍为 4.716，语言模型项约 3.620，另有约 0.598 的负载均衡项和约 0.497 的 MTP 项。分项有舍入，训练批次也不是验证集。用其中任何一项判断验证是否过线都会出错。

验证还藏着另一个分母。基准用定制验证语料开头打包出的 **1,024 条不同序列**，即 4,194,304 个位置。为何三档日志中 `running total_weights` 依次是 4,194,304、8,388,608、16,777,216？

- [数据构造函数](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/benchmarks/deepseekv3_671b/implementations/tpu7x-8x32x32/data_scripts/build_dataset.py#L262-L309)按循环索引把这批序列铺进文件，每片放 8 条，128 片覆盖全集一次。2,048 片文件为并行读入服务，并不是 2,048 份独立验证集。
- 正式三档每个 JAX 设备的验证批量都是 0.25。[读入逻辑](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/input_pipeline/tfds_data_processing_c4_mlperf.py#L694-L733)区分加载行数与计损失的行数。计损失的全局行数为 [1,024](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x16/deepseekv3_671b/result_2.txt#L283)、[2,048](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x32/deepseekv3_671b/result_2.txt#L283)、[4,096](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_2.txt#L283)，乘以 4,096 就得到上述权重。
- 若每条等次重复，分子、分母同比增大，平均值不变；独立证据量也没有增加。这是构造脚本与日志相符的解释，未拿到逐设备输入张量做逐项哈希比对。不能把 8,192 片组当作多验证了三倍新文本，更不能由此推断最终模型在别的能力测验上等价。

## 03｜找不到 102 秒：把九份原始记录合成三栏成绩

Google 公布了三档各三次的提交日志。下表是逐次复算；原始用时取同一份记录中 `run_stop.time_ms − run_start.time_ms`，除以 1,000。更新数由末次 `samples_count / 16,384` 得到，评估次数从第 43 步数起。右一栏先保留，稍后用它检查计时起点。

| 芯片 | 运行与原记录 | 实际更新 | 评估 | 末次验证损失 | 计时段（秒） | 初始化开始至成功（秒） |
|---:|---|---:|---:|---:|---:|---:|
| 2,048 | [0](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x16/deepseekv3_671b/result_0.txt#L978-L1215) | 47 | 5 | 3.58743 | 302.702 | 765.902 |
| 2,048 | [1](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x16/deepseekv3_671b/result_1.txt#L978-L1204) | 46 | 4 | 3.59950 | 296.207 | 748.677 |
| 2,048 | [2](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x16/deepseekv3_671b/result_2.txt#L978-L1204) | 46 | 4 | 3.59702 | **296.811** | 785.314 |
| 4,096 | [0](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x32/deepseekv3_671b/result_0.txt#L975-L1195) | 46 | 4 | 3.59589 | **154.820** | 640.244 |
| 4,096 | [1](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x32/deepseekv3_671b/result_1.txt#L975-L1185) | 45 | 3 | 3.59730 | 150.905 | 648.841 |
| 4,096 | [2](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x32/deepseekv3_671b/result_2.txt#L975-L1195) | 46 | 4 | 3.58329 | 154.868 | 631.335 |
| 8,192 | [0](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_0.txt#L970-L1190) | 46 | 4 | 3.57557 | 97.504 | 686.674 |
| 8,192 | [1](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_1.txt#L970-L1190) | 46 | 4 | 3.59311 | 112.828 | 717.010 |
| 8,192 | [2](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_2.txt#L970-L1200) | 47 | 5 | 3.58767 | **100.507** | 696.188 |

### 两次排序，分别解决两个问题

**先排时间。** 三次都成功，按该项目的 Olympic average 去掉一个最快和一个最慢，留下加粗的中位时间。8,192 片的代表时间来自做了 47 次更新的第 2 号运行，不是 97.504 秒这个纪录，也不是三数的算术平均值。

**再排收敛样本数。** 机器甲若偶然少走一步，未必比机器乙每步更快。[MLPerf 规则](https://github.com/mlcommons/training_policies/blob/14bc89fe00691a5181f401bd67dc242dc928b205/training_rules.adoc#L604-L633)对在允许范围内、但收敛样本数少于参考均值的提交做校正。三档**各自**把达标样本数排序去极值，恰好都留下 753,664 条，即 46 次更新。8,192 片尤其能说明为什么要分开排序：中位时间那次做了 47 步，按数量排序却取 46 步，不能强行选定一份“全指标代表日志”。

**参考值从哪来？** [v6.1 收敛参考表，BS=16,384](https://github.com/mlcommons/logging/blob/53b389a061c0c9392baf49b781a07e93ffab3ee2/mlperf_logging/rcp_checker/training_6.1.0/rcps_deepseekv3_671b.json)沿用了 `Epochs to converge` 的字段名，这一项目的单位实际是训练序列数。六个数除以 16,384 得 47、48、47、46、46、47。去掉一个 46 和一个 48，余下均值为 46.75 步等价量，即 765,952 条。这是统计平均，训练里没有执行四分之三步。

[参考集去极值](https://github.com/mlcommons/logging/blob/53b389a061c0c9392baf49b781a07e93ffab3ee2/mlperf_logging/rcp_checker/rcp_checker.py#L297-L310)、[提交集去极值与归一化](https://github.com/mlcommons/logging/blob/53b389a061c0c9392baf49b781a07e93ffab3ee2/mlperf_logging/rcp_checker/rcp_checker.py#L482-L497)、[时间汇总](https://github.com/mlcommons/logging/blob/53b389a061c0c9392baf49b781a07e93ffab3ee2/mlperf_logging/result_summarizer/result_summarizer.py#L410-L417)三处代码合起来，对本例就是：

$$
T_{\text{score}} = \operatorname{median}(T_{\text{run}})\times
\frac{765\,952}{753\,664}
=\operatorname{median}(T_{\text{run}})\times1.016304347826087 .
$$

直接读 [2,048](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x16/deepseekv3_671b/scaling.json)、[4,096](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x32/deepseekv3_671b/scaling.json)、[8,192](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/scaling.json) 三个 `scaling.json`，系数完全一致。于是得到：

| 芯片 | 时间去极值后（秒） | 校正后（秒，复算） | 除以 60（分钟，复算） | [官方公布](https://mlcommons.org/wp-content/uploads/2026/11/MLPerf-Training-v6.1-Supplemental.pdf#page=11) |
|---:|---:|---:|---:|---:|
| 2,048 | 296.811 | 301.6503 | 5.02751 | 5.03 |
| 4,096 | 154.820 | 157.3442 | 2.62240 | 2.62 |
| 8,192 | 100.507 | 102.1457 | 1.70243 | **1.70** |

这解释了开头的第一个疑点。校正并不等于给末尾真实插入了一次验证。**102.1457 秒是计分用的等效时间**，而 100.507 秒是一次真实运行跨过目标的时间。两者都可核查，用途不同。

### 同样 46 步，也可以差 15 秒

8,192 片的第 0、1 号运行都评估四次。它们的时差 15.324 秒，不能靠“多了一步”解释。翻到两份日志同一个 [第 30 号步，运行 0](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_0.txt#L1103) 和 [运行 1](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_1.txt#L1103)，框架记录的步时分别为 1.990 和 12.812 秒。单这一处相差 10.822 秒，另有开头几步的差别。两次的普通步时中位数却都约为 1.99 秒。

从这些记录能定位长尾，不能定位它是输入、网络、专家偏载、主机调度还是一次同步等待。没有同一时刻的跨设备剖析轨迹，给这根尖峰指认根因并不可靠。三次去极值适合按规则计分，不适合预测连续训练数日会遇到多少次长尾。

## 04｜把起点向前挪一次，4,096 与 8,192 的名次换了

这里有三种经常混称为“预热”的工作：

1. **检查点预适应。** 前述 50 次更新真改了参数，在基准起点之前。
2. **程序准备。** 第一篇 Warm-up 一节说，开发时 8,192 片有过首步约 55 秒、常态约 4 秒的情况。作者把训练文件从 2,048 片重分至 16,384 片，减少主机打开不需要的数据；并在正式计时前编译训练和评估程序，用合成批次执行一次。[最终配置](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/configs/models/deepseek3-671b-lineage.yml)和[初始化代码](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/trainers/pre_train/train.py#L1404-L1470)还区分了用占位输入准备重分片，与计时开始后在后台读入验证数据。这里省的是正式窗口里的等待，初始化本身仍需占用资源。早期的 55 秒也不能从最终的 102 秒里再减一遍。
3. **学习率预热。** 正式优化器是 AdamW，基准学习率 2.4×10⁻⁵，前 4 次更新线性升温，随后使用余弦衰减。共 12,000 步是学习率曲线的横轴，100 步是本次运行上限；两者都不是实际停止步数。这 4 步在表内计时。[实际日志](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_2.txt#L940-L969)

现在把每次起点从 `run_start` 改成 `init_start`，仍止于同一个 `run_stop`。不做收敛校正，只取上一表最右列每组三次的中位数：**765.902、640.244、696.188 秒**。4,096 片比 8,192 片短 55.944 秒，而且后者最短的一次也长于前者最慢的一次。

为什么会反转？以 8,192 片[第 2 号运行](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_2.txt#L912-L970)为例，`init_start → init_stop` 是 595.680 秒，之后约 1 毫秒开始计时，真正 `run_start → run_stop` 是 100.507 秒。一次性准备的量级，足以吞掉后段扩容省下的几十秒。若任务是反复复用已准备好的程序，分摊方式又会不同。

这是**读者更换测量窗口的敏感性分析**，没有改写榜单。初始化时间不是单项编译时间；作业排队、分配机器、上游准备参考权重等也未必落在这段区间。三组不是同时段配对实验。不能由这个反转宣称 4,096 片普遍最优，但要为一份短作业排工期，忽略这张表的最右列就会选错要优化的部分。

还有一个容易重复计时的地方。[训练循环](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/trainers/pre_train/train.py#L915-L992)在进入评估分支前记录步间时间；当前评估的等待可能反映在下一次步间间隔里。[运行 0 末段](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_0.txt#L1172-L1189)同时出现 `Completed eval step` 的 0.009 秒和 `validation_time` 的约 2.51 秒。两者不是两笔可相加的独立开销。正式计分用边界事件；判断哪个算子占时，才需要同步后的设备时间线。

## 05｜单片吞吐、收敛扩展效率与算力利用率，分母各是什么

第二篇开头和结尾都给出了每片吞吐与有效模型算力利用率（EMFU）。MLCommons 的 [Google 补充说明第 11 页](https://mlcommons.org/wp-content/uploads/2026/11/MLPerf-Training-v6.1-Supplemental.pdf#page=11)给了另一组三个利用率，且明确标为整个计时运行相对 BF16 峰值的结果。先并排保留，不把它们平均。

| 芯片 | 第二篇词元/秒/片 | 全组百万词元/秒，约 | 第二篇 EMFU | 补充说明计时 EMFU | 校正秒数 × 芯片数折算的芯片时 |
|---:|---:|---:|---:|---:|---:|
| 2,048 | 4,997 | 10.23 | 57% | 56% | 171.61 |
| 4,096 | 4,790 | 19.62 | 55% | 54% | 179.02 |
| 8,192 | 3,689 | 30.22 | 45% | 42% | 232.44 |

中间的全组吞吐和最右一列由读者换算。后者是归一化工作量占用了多少“芯片 × 时间”的比较尺，不是云账单，也没把多次试跑与初始化计入。

### 5.1 为什么 74% 能从两条路算出来

强扩展指总问题不变，观察多给资源能否成比例缩短时间。令 `T(C)` 为 C 片的达标计分时间，扩展效率为 `[T(C₀)/T(C)] ÷ (C/C₀)`。用未舍入数，2,048 → 4,096 为 95.86%，4,096 → 8,192 为 77.02%；连起来，四倍资源换来 2.953 倍速度，效率 73.83%。这相当于后者用约 35.45% 更多的归一化芯片时换更早结束。

再试一次反算。三档去极值后的收敛量都为 46 步，令 `W = 46 × 67,108,864 = 3,087,007,744`。以 `W / [C × T(C)]` 计算单片吞吐，得到 **4,996.938、4,789.905、3,689.162**，舍入后逐项重现第二篇。若改用 8,192 片第 2 号实际运行的 47 步和 100.507 秒，得到的却是 **3,830.818** 词元/秒/片。

这是一种与公布数字相符的重建，第二篇没有给出生成表格的统计脚本。它的意义在于：**只要三行共享同一个分子 W，单片吞吐之比在代数上就是收敛扩展效率。** 因而 `3,689 / 4,997 ≈ 74%` 与达标时间算出的 74% 不能当作相互独立的测量。换成各次实际步数、拿掉评估或改用另一批序列，等式就未必成立。

### 5.2 每个词元该算多少次浮点运算

直接用 671B 乘一个训练常数会把未被路由到的专家也算进去。反过来，只看被激活的权重，又会漏掉随序列长度变化的注意力乘法。[MaxText 的 MLA 与前馈计算器](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/utils/maxtext_utils.py#L651-L754)、[主干和 MTP 汇总](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/utils/maxtext_utils.py#L1152-L1354)允许把这一口径复原到每个输入位置。

以下是对提交版本公式的代入，按一次乘加算两次浮点操作。模型宽度 `d=7,168`，头数 `h=128`，长度 `s=4,096`。下表先只算**前向**，还没有乘训练系数。

| 计入哪一块 | 每位置的算法 | 前向 GFLOP，约 |
|---|---|---:|
| 一层稠密前馈 D | `6d × 18,432`，门控、上投影、下投影三次矩阵乘 | 0.792723 |
| 一层 MoE 前馈 M | `6d × 2,048 × (8+1) + 2d × 256`，最后一项是路由打分 | 0.796393 |
| 查询投影 Q | `2(d × 1,536 + 1,536 × h × 192)` | 0.097518 |
| 键值投影 K | `2[d × (512+64) + 512 × h × (128+128)]` | 0.041812 |
| 注意力输出 O | `2d × h × 128` | 0.234881 |
| 因果注意力两次乘法 S | `s × h × (192+128)`，按半个注意力方阵 | 0.167772 |
| 词表投影 V | `2d × 129,280`，只计一次输出投影 | 1.853358 |

令 `A = Q + K + O + S`。按计算器对 MTP 的近似，把它当作额外一个末层，不再加一套词表投影；前向、输入梯度、权重梯度合计按前向三倍估算。由未舍入值：

$$
F = 3[3D + (58+1)M + (61+1)A + V]
  = 254.465015808\ \text{GFLOP/token}.
$$

有两个细节很有用。其一，9 个激活专家的宽度相加恰为 18,432，所以两类前馈的主要有效乘法量很接近；**相近的算术工作量可以对应完全不同的通信和存储要求**。其二，这是记账用的模型运算量，不是芯片指令计数。填充、重算、等待、拷贝会占时间，不能因此给有效工作多记一遍分。计算器也不是把归一化、路由排序、优化器每个标量操作都逐一计数。

### 5.3 三档各差 1、1、3 个百分点，能否用同一批日志解释

[硬件文档](https://docs.cloud.google.com/tpu/docs/tpu7x)给出的 BF16 峰值为每片 2,307 TFLOP/s；第一篇的原生 FP8 峰值为 4,614。提交用混合精度，补充说明把**整片 BF16 峰值**作为分母。照这个口径，有效利用率为 `每片每秒输入位置 × F ÷ 2,307,000`，其中 F 用 GFLOP 表示。若读的是框架的 `TFLOP/s/device`，要先乘 2，因为每片有两个 JAX 设备。

以下做两次独立定义窗口的复算，都选各档原始用时居中的运行：2,048 片第 2 号、4,096 片第 0 号、8,192 片第 2 号。

| 读者选的窗口与分子 | 2,048 片 | 4,096 片 | 8,192 片 |
|---|---:|---:|---:|
| 该次实际更新数 × 每步训练位置，除以该次未校正完整计时与片数 | 5,078.41 | 4,868.00 | 3,830.82 |
| 上行吞吐换成 EMFU | **56.02%** | **53.69%** | **42.25%** |
| 编号 3 至 41 的常规步，取日志设备 TFLOP/s 中位数 | [655.220](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x16/deepseekv3_671b/result_2.txt#L1064) | [633.812](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x32/deepseekv3_671b/result_0.txt#L1088) | [522.598](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_2.txt#L1071) |
| 上行 × 2 ÷ 2,307 | **56.80%** | **54.95%** | **45.31%** |
| 若直接拿第二篇吞吐乘 F 再除同一峰值 | 55.12% | 52.83% | 40.69% |

第一种算法逐档舍入为 56%、54%、42%。第二种把起步和末尾反复验证的区间拿开，39 个步时样本的中位数体现常规训练节拍，得到 57%、55%、45%。换用九份日志各自的同一段，按片数分组的区间分别约为 56.75%～56.80%、54.95%～55.06%、45.31%～45.35%。上表三个步记录的链接指向恰好落在各段中位数的行。拿最后一个例子，`522.598 / 2,053.713 × 1,000 ≈ 254.465`，也与代码的每词元记账量吻合。

**可确认的是两套公开数字能在同一数据中兼容，不能确认的是作者究竟用了哪组筛选、平均与舍入步骤。** 取编号 3 至 41 是本稿明确选的检验窗口，不是官方规定。第三种混用窗口的算法三档都对不上。也因此，不能把第二篇的 45% 当作从开表到停表的平均值，更不能说另外 55% 的时间机器在闲着。

## 06｜第一篇的实验从哪里开始失去线性

现在把正式计分表暂时放下。第一篇写的是另一条开发记录：先用全分片数据并行（FSDP）和专家并行（EP）做出一套可运行方案，再逐项找瓶颈。它开头引用了最终成绩，正文多数图表却属于**还没有第二篇交错调度**的方案。

[图 1](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image6_7.original.png)横轴是 2026 年 9 月 28 日至 10 月 5 日的优化日期，不是训练步数。上图每条线取该规模当天的最佳单片吞吐，包含训练期间的评估；下图分母是各自第一天的值。2,048 片从 2,057 到 3,736，4,096 片从 1,971 到 3,084，8,192 片从 1,568 到 2,501 词元/秒/片。下图的 1.82、1.56、1.60 倍描述同一规模跨日期变化；末端对应报告的 EMFU 为 42.8%、34.9%、28.9%。这既不是从小集群扩到大集群的倍数，也不是同一份模型越训练越擅长计算。每天取最好一次，还不能估计优化的日常稳定收益。

### 每次加一倍芯片，究竟从哪里减一半工作

每个 Ironwood 芯片有两个芯粒，各自有一个 TensorCore、两个 SparseCore 和 96 GiB 物理高带宽内存（HBM）。两个芯粒在 JAX 中呈现为两个设备，内存空间分开，不能当成一个可随手调用 192 GiB 的设备。令 PBS 表示一次微步每设备处理的序列当量，GA 表示多少微步累积成一次参数更新，则：

$$
2\times C\times\mathrm{PBS}\times\mathrm{GA}=16\,384 .
$$

将第一篇[表 1](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Table_1_updated.original.png)的网格和[表 2](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Table_2_updated.original.png)的时间对齐。表中每行取这一开发方案当时最快的配置，不是最终 MLPerf 提交表。

| 芯片 | 物理拓扑 | PBS × GA | EP × FSDP | 达标秒数 | 相对 512 片效率 | 相对芯片时 |
|---:|---|---|---|---:|---:|---:|
| 512 | 4×8×16 | 4×4 | 8×128 | 1,625.5 | 100% | 1.00 |
| 1,024 | 4×16×16 | 4×2 | 8×256 | 840.9 | 97% | 1.03 |
| 2,048 | 4×16×32 | 4×1 | 8×512 | 406.9 | 100% | 1.00 |
| 4,096 | 4×32×32 | 2×1 | 8×1,024 | 249.8 | 81% | 1.23 |
| 8,192 | 8×32×32 | 1×1 | 16×1,024 | 153.7 | 66% | 1.51 |

前两次扩容可以把 GA 从 4 降到 2 再降到 1。每个设备一次仍然看四条序列，矩阵形状、每次取得权重之后能做的工作大体保留，只少跑了几轮。到 2,048 片时可砍的轮次用完了，再加一倍设备，就得从每轮四条减到两条，再减到一条。对同一层、同一分片布局而言，少一半输入，不代表要取的专家权重也少一半。

[图 2](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image2_6.original.png)的纵轴是整段时间的对数刻度；图框里拟合的却是**整段秒数对 GA**。三个近似式按 PBS 4、2、1 依次为 `14.6 + 404.2 GA`、`29.8 + 213.4 GA`、`24.6 + 135.7 GA`。截距约 15～30 秒，指这一段运行中不随累积微步数按比例缩小的部分，包括每次更新一次的梯度归并、优化器工作等，不是每一步都额外花几十秒。若粗略把斜率除以 PBS，摊到一条序列当量的系数为 101.1、106.7、135.7。缩小小批量的代价直接可见。这是读者比较拟合斜率，不是单条序列时延；同一条曲线上的 GA 与芯片数联动，拟合优度再高也不能把硬件和软件影响分别识别出来。

**66% 和 89% 如何同时成立？** 表 2 的起点是最快的 512 片、PBS 4。用它算 `1,625.5 / (16 × 153.7) ≈ 66.1%`。若要求两端一律 PBS 1，就得改用更慢的 512 片起点。此时 GA 为 16，图 2 拟合给出约 2,196 秒，算得约 89.3%，与作者的固定 PBS 比较接近。第二个问题把小批量的损失在起点就付掉了。它有助于诊断瓶颈，却不能替换用户会选的最快小集群基线。至于最终 74%，起点已改成 2,048 片，程序也已改变。

## 07｜同一个词元，为什么要走两次网络

先把两类“找数据”分开。**FSDP 找的是权重**：权重平时分开放，用到某层前，持有分片的设备互相补齐各自需要的部分（all-gather）。**EP 找的是输入**：每个设备只负责一部分专家，但输入原先按批次分给设备，所以要让词元接触到被选中的专家（dispatch），再把分散的贡献加起来送回原处（combine）。

如果只做 FSDP，让每个设备临时取齐 256 个专家，代价不止是权重大。每个设备自己的少量位置摊给 256 个专家，每次矩阵乘的有效行数太少，权重读一遍、用不了几次，便容易受内存带宽限制。再把许多张量硬分成 16,384 份，尺寸往往还得补齐。EP 的作用是把需要取的专家变少，同时把可送给每个专家的输入汇到一起。EP=16 时每设备负责 16 个路由专家，EP=8 时是 32 个。

可以做一个只看权重搬运的粗算。把一次专家前向矩阵乘看成 R 行输入乘同一张 FP8 权重矩阵，假设每个权重只从 HBM 读一次且先不计输入输出，理想算术强度为每字节约 2R 次运算。8,192 片、PBS 1，先不拆交错微批：若各设备各做 256 位专家，均衡下每位只见 `4,096 × 8 / 256 = 128` 行；聚合 16 台设备的输入后，本地专家平均见 2,048 行。这个只计权重的上界便从 256 抬到 4,096 次运算/字节。按第一篇每片 FP8 峰值和约 7.38 TB/s HBM 带宽，理想分界约为 `4,614 / 7.38 ≈ 625` 次运算/字节。前者在这套假设下就已受带宽约束，后者才有机会受算力约束。真实还要读写激活、处理非均匀行和通信，这个算例只解释为什么汇集词元值得考虑，并非设备实测。

第一篇的处理有意不按路由结果直接发送许多大小不同的包。它在小规模 EP 环里先收齐各设备原有的词元，再在接收设备内部按所选专家展开。各设备算出本地部分和，最后用 reduce-scatter 全组求和并把每个结果交回归属设备。这不是说网络只传一个字节，或一个词元在整个环上只走一跳；它避免在发送前就把每个词元膨胀成 top-k 份载荷。通信形状规则，不会仅因某专家突然热门而形成一个特别大的通信包。**本地有效行数却仍然不规则。**

### 图 3：拿六个词元手算一次

[原图](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image7_5.original.png)为了画得下，只用两个分片、四位专家、每位置选两位，不是正式的 256 选 8。分片 0 管 E0、E1；分片 1 管 E2、E3。两边都看得到 `t0…t5`。

- 分片 0 把 `t1,t2,t3,t4` 送给 E0，把 `t0,t2,t4` 送给 E1。共 7 行，9 行缓冲剩 2 行。
- 分片 1 把 `t0,t5` 送给 E2，把 `t1,t3,t5` 送给 E3。共 5 行，剩 4 行。两边合计 12，正是 6×2 次分配。
- `t2` 的两份贡献都在分片 0，那里可以直接得到 `w₀E₀(t2)+w₁E₁(t2)`。`t0` 则要把分片 0 的 E1 贡献与分片 1 的 E2 贡献相加。按原位置归并以前，任何一边单看 `t0` 都还没有完整结果。

这就解释了两套容易混淆的 gather。一次通过网络让各分片看到原始输入；另一次在本地按专家顺序间接读取相应行。后者只需读本地那段动态区间，不必把全组展开后的每个位置都排序一遍。把选行视为一个稀疏矩阵，转置就是把同一来源位置的多行贡献加回去。因此前向的 gather 和 gather-reduce 在反向中能交换角色复用。路由权重本身如何求导是另外一项，不由这条转置关系自动解决。

注意力的分片动机又不同。第一篇在大 FSDP 维度下，认为把较小的注意力投影继续细切会让每片太短，通信由启动延迟主导，于是在较小的 EP 轴切权重、沿 FSDP 复制；处理训练激活时 EP 轴却主要分批次。验证序列少于设备数，还要把部分设备改用来分同一条上下文。**一个物理轴在不同算子里做的事会变。** 后文的正式方案甚至改了注意力分片，不能把这一段当成全篇统一的网格定义。

## 08｜第一篇的三笔节省：空乘法、传输量和重算

### 不能只数模型需要的乘法，还要看机器实际做了多少

专家输入按专家编号排好以后，一层有许多输入行数可变的矩阵乘，适合做分组矩阵乘（GMM）。旧内核按固定行网格切块。如果一个块正好跨了两位专家的边界，它可能读入和计算两次，每次都遮掉另一位的行。新内核从每个专家的第一行重新起块，按有效行数安排搬运和计算。第一篇报告从旧 ragged-dot 切到 GMM v2，端到端吞吐提升约 10%。这是这次替换的实测描述，并不意味着每个矩阵乘都快了 10%。

因果注意力的浪费可以算得更直观。4,096 个位置按 2,048 切，QK 矩阵有 2×2 个大块，右上块全不需要。其余三个块中，两个对角块各约一半无效，大致白算了三个块中的一个。

把每个大块想成 4×4 个小格。原先访问 48 格，理想有效面积约 32 格。每个对角块能直接跳过 6 个全空小格，两块合计跳过 12 格，剩下 36 格，其中约 4 格面积仍被浪费。**浪费率从 16/48 变为 4/36，约 11%；访问面积减少的是 12/48，约 25%。** 分母不同，都不能说成整个训练提速 25%。这里忽略离散主对角线的微小修正。作者还去掉了分段掩码，因为这套 C4 路径先用 EOS 接成连续流，训练序列内只有一个有效段。若数据本来要求文档之间互不可见，照搬此优化会改变学习问题。

### 图 4：FP8 到底快在乘法还是搬运

[图 4](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image8_6.original.png)是整组报告里最适合做归因、也最容易被误用的一张图。它在 **512 片、PBS=1、GA=1、EP=16、FSDP=64** 上每次多开一个功能，测单步耗时。按前面的批量公式，这里是 1,024 条序列，只有正式全局批量的 1/16。不能拿它当成表 2 那条 512 片运行的局部放大图。

| 顺序加入的功能 | 本次节省（秒） | 本次相对上一步 | 由秒数倒推的新步时 |
|---|---:|---:|---:|
| BF16 起点 | — | — | 4.375 |
| 矩阵乘和 GMM 改用 FP8 | 0.205 | 4.7% | 4.170 |
| 量化权重再汇集 | 0.762 | 18.3% | 3.408 |
| 摊平 FSDP 权重布局 | 0.059 | 1.7% | 3.349 |
| 量化词元再汇集 | 0.114 | 3.4% | 3.235 |
| 固定反向缩放 | 0.123 | 3.8% | 3.112 |
| 反向预量化 | 0.047 | 1.5% | 3.065 |
| Splash 注意力用 FP8 | 0.050 | 1.6% | 3.015 |

从头到尾省 1.360 秒，步时下降 31.1%；固定工作量下，吞吐增加 `4.375/3.015 − 1 ≈ 45.1%`。图中每一行的百分比是相对刚才那一步，不能加起来。按原图分组，通信相关节省 `0.762+0.114+0.047=0.923` 秒，占总节省 67.9%；计算 0.255 秒，占 18.75%；缩放与布局 0.182 秒，约 13.4%。**68% 是所省时间里的份额，既不表示原来 68% 的时间花在通信，也不表示通信本身快了 68%。**

[图 5](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image4_7.original.png)解释了为什么最值钱的一项能比单改矩阵乘大得多。先把本地权重分片和本地词元量化，再过网络，集体通信就能搬半宽的元素；本地重排仍搬 FP8 行，第一组矩阵乘直接消费它们。权重汇集方案还改变了权重梯度的归并方式，从所有设备都拿完整归并结果，变为只取本来负责的那片。第一篇把前向范围截在 ±224，映射到 E4M3 的 ±448；反向的合并梯度先用固定尺度转为 E5M2，权重梯度 reduce-scatter 仍用 BF16。路由打分保持较高精度，语言模型输出头保留 BF16。

静态尺度省掉了每次寻找绝对最大值，以及为跨设备统一尺度而做的归并。代价是需要按规模校准反向范围；新的激活分布如果超界，就有截断风险。图 4 是**按既定次序累加**的结果，前一项可能让后一项变得可行，也可能遮住它。要问某项在最终程序里仍值多少，应在最终配置上分别撤掉它，不能从这里直接抄 0.762 秒。

[表 3](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Table_3_updated.original.png)还列了这一开发路线的 QK Splash、投影、前馈和 MTP 量化范围。它与正式提交的“FP8 专家及注意力投影、BF16 核心注意力、FP32 主权重”应分开写。[公开开发配置](https://github.com/AI-Hypercomputer/maxtext/blob/32eb86f05e50557f844c18433c9bcf44a47cf8ce/benchmarks/deepseek3_671b_tpu7x/config.py#L197-L206)可直接见到一组 Q/K 的 FP8 开关；[最终日志](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_0.txt#L960-L966)则把线性层、核心注意力、通信的最低精度分别列为 FP8、BF16、FP8。FP32 主权重与计算时取出的低精度副本也可以同时存在。

### 放不下的时候，应该重算哪一部分

第一篇先沿序列把 MoE 输入切为若干块。每块各自通过汇集、路由、排序、GMM、还原和归并，因此瞬时缓冲只要放得下一块。令全组已汇集的位置数为 N，EP 大小为 E，每位置选 k 个专家，均匀负载为 `Nk/E` 行；若一台设备的专家容得下所有 k 个选择，保守容量上界可达 `Nk` 行。这个上界按缓冲安全性估算，实际还受路由分组等约束。平时照上界全留，反而挤掉本来可以留给反传的有用中间值。

第一篇[表 4](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Table_4_updated.original.png)给两种不丢词元的退路。整步重试在超限时抛弃候选更新，按大缓冲重放同一步，代价可能包括临时编译和整步重复，适合超限很少时。逐层方案在 top-k 已知后决定该层是否转入预编译的分块路径，少重跑别的层，却有额外的内存预留。表里是设计选择，不是两种都在正式运行中触发过的统计。[早期 8,192 片配置](https://github.com/AI-Hypercomputer/maxtext/blob/32eb86f05e50557f844c18433c9bcf44a47cf8ce/benchmarks/deepseek3_671b_tpu7x/config.py#L558-L564)确实选择整步兜底、两块处理。

这还牵涉另一对交换。早期 2,048 片、PBS 4 时，作者称 HBM 已用约九成，采取全面重算；4,096 和 8,192 片内存稍宽松，保留层输入、部分注意力投影、注意力归一化统计及路由映射。反向少算了一些，代价是前向保存、反向读回。作者又随规模缩小部分 GMM 的块尺寸。扩容曲线因而混合了分片、矩阵形状和内存策略变化，不能单解释为网络的物理扩展上限。

## 09｜第二篇：只剩一条序列时，从哪儿再找出并行性

[图 1](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image6_Xa6UiFt.original.png)用紫色表示要藏在计算后面的通信，蓝色表示同一设备还能做的计算。扩容后蓝条越来越短。困难在于[图 2](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image9_CCku6Xx.original.png)的两端都不理想：EP 小，本地负责的专家多，下一层权重还没到，本层计算已经做完；EP 大，本地需要取的权重变少了，词元却要经过更大的环，发出和收回的时间又露在外面。作者判断，在这套 8,192 片布局上只调 EP，无法让两种通信都与计算充分重叠。图是机制示意，不是所有可能拓扑上的不可能性证明。

把某一批数据记为 A。对 A 自己而言，有一条不能绕过的依赖：

`注意力 A → 路由并分发 A → 专家计算 A → 汇回 A → 下一层注意力 A`。

先算它的专家再送到专家显然不行。作者没有拆掉这条依赖，而是借来另一条**不需要等 A 的链 B**。按图逐步推演，才能看出真正带来收益的是哪一步。

| 第二篇的图 | 改了什么 | 计算单元还在等什么 |
|---|---|---|
| [图 3](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image8_HmyuBRS.original.png) | 权重到用时才汇集，只有一条链 | 既等权重，又等本层的输入分发和结果归并 |
| [图 4](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image1_qMt9zyn.original.png) | 在第 n 层预取第 n+1 层权重 | 在权重能按时到的假设下，仍等本层词元 |
| [图 5](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image7_u3xxnHe.original.png) | 将工作分成 A、B，做完 A 再做 B | 两个半批各自等，图示总时间没缩短 |
| [图 6](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image15_rb8zAfD.original.png) | 发 A 时算 B 的注意力；发 B 时算 A 的专家；收 A 时算 B 的专家 | 四次通信遮住三次，最后收 B 时还空着 |
| [图 7](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image5_Eu0XiOK.original.png) | 收 B 时，A 的结果已经齐了，开始**下一层 A 的注意力** | 下一层的注意力权重必须先到；还要处理流水开头和结尾 |

最后这次移动最重要。A 的下一层并不需要读 B 的结果；先前规定“同一层所有事情完毕才能进下一层”，比数学上真正需要的顺序更严格。只要下一层的注意力权重先于其他大权重送到，就能把等待 B 的时间还给 A。[图 8](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image10_Y6WfrOD.original.png)把五种排法画在同一时间轴上。它说明哪些等待有机会移走，并没有给出每项的实测毫秒数。

一个读者自拟的反例：假设可同时执行的计算只有 7 毫秒，某次分发要 10 毫秒，其他资源都空闲，最理想也还得等 3 毫秒。若两次传输还挤在同一条硬件队列上，等待会更多。图中没有空白的矩形，不能替代真实机器上的占用率曲线。调度节省的是**进度必须停下来等的时间**，不是让网络少传了同样比例的数据。

### 把一篇文章劈成前后两半，真的能互不依赖吗

不能。后半段的因果注意力通常要看前半段，直接把它们当作 A、B 会改变模型。第二篇说“每设备半条序列一个微批”，关键在于**两半来自不同的序列**。

以 8,192 片为例，一个物理芯片平均承担两条 4,096 位置的序列，叫甲、乙。两个芯粒各拿甲的一半、乙的一半。于是单个设备总量恰好一条，局部张量却有两行、每行 2,048 个位置。把甲的半行划给微批 A，乙的半行划给 B。两条独立样本没有跨行注意力依赖。到真正计算甲的注意力时，两个芯粒通过片内 D2D 链接汇集压缩后的注意力潜变量，使彼此都能访问甲所需的完整上下文；128 个头分成各 64 个。乙同理。[本地拆分函数](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/ops.py#L2794-L2828)明确沿批次轴切，不沿序列轴再腰斩。

因此要分清三种“二”：每芯片有两个 JAX 设备；每个微步内部有两个交错微批；只有当 GA=2 时，才有两个微步累积成一次参数更新。8,192 片这组 GA 是 1，内部交错不会让全局批量翻倍。日志里还有 `micro_batch_size=2`，那又是[披露函数](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/utils/mllog_utils.py#L295-L331)把每设备批量乘二换算到芯片的结果，不是用来读取交错链数量的字段。

## 10｜在硅片、网络和编译器上保住这个顺序

### 先把两条路分开

[图 9](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image4_VZOBgPf.original.png)把三维环面拆成一条线和一个平面。X 方向 8 片，每片两个芯粒，共 16 个 EP 成员。词元走 X 方向的芯片互连（ICI）和片内 D2D，用第一个 SparseCore，记为 SC0。Y、Z 方向构成二维 FSDP 平面，汇集专家权重由另一个 SparseCore（SC1）负责。8,192 片时平面有 32×32=1,024 个位置。两类大流量不必争同一条环，也不必争同一个顺序执行的通信单元。矩阵运算仍主要由 TensorCore 完成。

要核实这个解释，应看[提交版本的物理映射](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/dsv3_sharding.py#L420-L508)和各档提交材料，而不是把第一篇表 1 再抄一次。下面给的是**正式**配置，FSDP 列指路由专家权重；两个微批的大小均按全组一轮微步算。

| 芯片与提交说明 | 拓扑 | PBS × GA | EP × 专家 FSDP | 每个交错微批的全组序列数 |
|---|---|---|---|---:|
| [2,048](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/benchmarks/deepseekv3_671b/implementations/tpu7x-8x16x16/README.md#parallelism) | 8×16×16 | **2×2** | 16×256 | 4,096 |
| [4,096](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/benchmarks/deepseekv3_671b/implementations/tpu7x-8x16x32/README.md#parallelism) | 8×16×32 | 2×1 | 16×512 | 8,192 |
| [8,192](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/benchmarks/deepseekv3_671b/implementations/tpu7x-8x32x32/README.md#parallelism) | 8×32×32 | 1×1 | 16×1,024 | 8,192 |

2,048 片从第一篇的 4×1 换成 2×2，一次更新仍是 16,384 条；2,048、4,096 两档还都换了切片形状和 EP 度数。8,192 片虽保留同样的 EP 和专家 FSDP 度数，也不表示整网统一按 1,024 切。该档低秩 Q/KV 下投影按 Z 轴分为 32 份，词嵌入与输出头跨 Y、Z 和芯粒分为 2,048 份，若干上投影及输出投影才是 1,024 份。

第一篇说曾排除张量并行（TP）与流水并行（PP），顾虑分别是把宽度仅 2,048 的专家再切细、以及流水首尾空转。正式日志却写 TP=2、PP=1。前者是**注意力头跨芯粒**，并非把每个已很窄的专家照同一规则再切；而相邻层间做预取，也不要求把层分派到不同 PP 阶段。算法的流水化和模型的流水并行不是同一个观测量。

### 再让编译后的执行顺序与推演相符

[图 10](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image17_HcaHSyH.original.png)显示实际前向被划成八个阶段。[逐阶段调用处](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/dsv3_sparse_layer.py#L2713-L2738)可以直接读出四组配对：阶段 2 是分发 A 与注意力 B，4 是分发 B 与专家 A，5 是归并 A 与专家 B，7 是归并 B 与下一层注意力 A。1、3、6、8 是较窄的归一化、路由元数据处理、残差合并等工作，作者明确没有让这四段在两个微批之间重叠。优化屏障固定阶段次序，阶段内部仍交给编译器调度和融合。这比“全程没有空闲”更接近可核验的说法。

权重预取也会制造新开销。假设当前层从缓冲 A 取权重，下一层写入 B。若循环边界规定下一次仍要从 A 读，编译器可能插入一次 B 到 A 的大拷贝。把相邻两层组成一轮，第一次读 A 写 B，第二次读 B 写 A，回到循环入口时位置恰好复原。[前向成对扫描](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/ops.py#L1287-L1325)还单独处理边界和剩余层，并非把 58 层简单写成 29 次完全相同的迭代。反向按相反依赖次序组织，借助自定义反向求导规则，把权重梯度的归并分发也放入流水。

最后还有一个看不见的队列。写下“异步通信”不等于它一定来得及：

- [图 11](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image16_lBXkpDp.original.png)：若量化和数据格式准备都排在很晚，即使通信调用是异步的，开始与等待完成也可能紧挨在一起。把准备和启动一起前移到依赖允许的最早位置，把等待与消费者一起后移，才腾出真实的重叠区间。
- [图 12](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image11_8KxEBlN.original.png)：同一 SparseCore 先进先出。若稍后才用的 B 先入队，先要的 A 只能排在它后面。能同时启动时按结果需要的先后排序，比不分轻重地“尽早启动”更接近目标。[调度后变换](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/xla_transforms/max_async_overlap_transform.py#L1075-L1135)显式考虑了依赖与队列约束。

这段工程最有启发的地方，是它把“代码里没写等待”“时间线上允许重叠”“实测硬件持续忙碌”分成了三种强度不同的陈述。原图和源码有力支持前两种设计意图；没有逐周期轨迹，就不能把最后一种量化为 100%。

## 11｜图 13 的 16、3、1.2，分别乘在哪一块内存上

如果通信可以和计算重叠，接下来的问题是：前向结果存得下吗？存不下就要在反向时重新算。存得下也未必够快，因为中间结果每写回、读回一次 HBM，又可能吃掉重叠省下的时间。

[第二篇图 13](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/fig10-moe-memory_1.original.png)上半部说的是**当前一层的工作区**，下半部说的是**为反向保留的跨层记录**。这两个对象的生存期不同。把三个数写成“16 降到 3，再降到 1.2，所以整机只用了原来 7.5% 的内存”是错误读法。

### 先把一层算完

以正式 8,192 片方案的**一个设备、一个交错微批**为单位。本地有 2,048 个位置，每位置 8 份选择。若 EP=16 个设备负载均衡，整个 EP 组有 `16 × 2,048 × 8` 次专家分配，平摊到一个设备是 `m=16,384` 行。这里的行是路由槽位，同一个词元可贡献多行。

上界按 16m 即 262,144 行预留太贵。作者选择每轮只装 3m 即 49,152 行；若某台设备实际需要 55,000 行，就先处理 49,152 行，再处理剩下 5,848 行并累加结果。55,000 是说明机制的假设，不是日志事件。[分块容量函数](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/dsv3_router.py#L706-L725)做对齐并受全组槽位数限制；[循环](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/dsv3_sparse_layer.py#L717-L799)在已经完成分发之后迭代处理。它与第一篇“沿序列先切，每块重新做整个 MoE 通信路径”作用位置不同。

### 再问哪些结果要活到反向

每层一直留足 3m，58 层就要 174m；若全按 16m 则是 928m。图下半部把各层真正有用的行顺次写进跨层共享区，以平均每层 1.2m 设计，共 69.6m。相对于 174m，这部分标称容量少 60%，不是整机 HBM 少 60%。超出可长期保存区域的块先在临时区完成本次计算，反向需要时重算。**当前层放不下要多跑一轮；跨层留不住要日后再算。** 两类开销不能混在一个“溢出率”里。

正式版本还给了一个比图更精确的答案。[建库代码](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/dsv3_sparse_layer.py#L519-L581)为两个交错微批分别建跨层区与游标，并非两条链共用一个写指针。每个区的长期部分先取 `int(倍率 × 58 × m)`，再向上对齐到 32 行，另加一个处理块的临时区。[地址选择](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/dsv3_experts.py#L106-L139)明确先扣掉临时区，才判断能否保留；[反向路径](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/dsv3_experts.py#L379-L395)在不能保留时重新生成门控投影。对 8,192 片，每个微批由此得到 1,140,352 个长期行位，另有 49,152 行临时空间。真实写入还有逐块对齐开销。

### 一条改变原图适用范围的配置差异

第二篇说调好后没有用到额外迭代，也没有发生共享区不够用。**这句话不能不加区分地移到正式三档配置。** [适配器](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/lineage_adapter.py#L329-L345)把单层容量系数和跨层保存系数分别传递：后者显式为正时直接用，否则才取[默认的 1.2](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/lineage_adapter.py#L44)。逐份查九次运行，三档的单层 `capacity_factor` 都是 3；跨层值却不同。

| 芯片 | 记录的 `ragged_buffer_factor` | 生效的跨层倍率 | 一设备一微批平均行数 m | 对齐后长期行位，读者复算 |
|---:|---:|---:|---:|---:|
| [2,048](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x16/deepseekv3_671b/result_2.txt#L649) | 0.4 | 0.4 | 32,768 | 760,224 |
| [4,096](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x32/deepseekv3_671b/result_2.txt#L648) | 0.4 | 0.4 | 32,768 | 760,224 |
| [8,192](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_2.txt#L646) | −1.0 | 1.2 | 16,384 | 1,140,352 |

[2,048 片](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/benchmarks/deepseekv3_671b/implementations/tpu7x-8x16x16/config.yml)和 [4,096 片](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/benchmarks/deepseekv3_671b/implementations/tpu7x-8x16x32/config.yml)的配置注释都解释了 0.4 是给跨层保存用、超出后反传重算。[模型传参](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/dsv3_model.py#L274-L299)与[稀疏层调用](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/dsv3_sparse_layers.py#L172-L208)也没有把 0.4 再乘单层容量 3。两个系数相乘恰好等于 1.2，反倒很容易让人误读。

做一个守恒检查。即使每层都**完全均衡**，前两档一设备一微批的 58 层也合计有 1,900,544 个路由行，760,224 个长期行位不可能同时全留。换到全集看，只要每个有效路由槽按该路径对应一个待保存行，负载从一台移到另一台也不会补足总容量。代码允许部分重算，和不丢词元毫不冲突。由此可以否定“这三档都靠 1.2 倍长期区保存全部行”这一读法；不能据此断言恰好重算了 60% 的整网 FLOPs，更没有从事件日志量到各层的超限次数。

反过来，8,192 片采用 1.2 也不是理论保证。若同一设备连续很多层都接到平均值 1.3 倍的行，单层从未接近 3 倍，跨层总和仍可能不够放。跨层共享之所以省，依赖累计负载比单层峰值更稳定；只看某一层的最大值无法验证这个前提。

## 12｜图 14、15：相同的数学结果，不必往 HBM 走相同的路

[图 14](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image13_nwEtIZk.original.png)画的是一个很具体的错位。按二维 `[B,D]` 存词元，一个 8×128 的块含八行不同词元的一部分。路由偏偏经常只要其中某一个词元，于是读取变成许多跨步访问和布局变换。将其组织成 `[B,D/128,128]`，这里 D=7,168，得到每个词元 56 行、每行 128 个元素，按图中未额外打包的示意正好连续七块。整行搬运可用一次直接内存传输（DMA）描述。元素个数没变，改变的是硬件一次搬走的内容有多少能立刻使用。

另一种形状 `[N/8,8,D]` 解决的是编译器跨循环和保存激活时不能维持期望布局的问题。[实际携带缓冲的转换](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/dsv3_sparse_layer.py#L596-L621)把 8 写入张量形状，避免循环边界重新排布。对无效填充行，作者选择不清零，前提是每一个消费者都只读有效区间。若有一步按整块读入并把无效行带入求和，这种省写入的方法就失效了。

[图 15](https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image3_8dsIDmE.original.png)则把局部重排从通信单元移回计算单元，与矩阵乘放进同一个内核。第一组 GMM 从已分发的词元按索引取行，做门控和上投影，衔接 SwiGLU、路由加权及量化；第二组做下投影，写回时就按原位置累加 top-k 贡献。少掉了两份有完整大小的 HBM 中间数组：一份排好专家次序的输入、一份尚未归并的各专家输出。跨芯片的汇集与归并仍然存在。

一个值得沿代码追的细节：[融合调用](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/dsv3_experts.py#L274-L339)返回 `bank, act` 两个对象。供反向使用的门控投影与马上送往下投影的量化激活，不宜因图里只有一个绿色方框就视为同一块 FP8 数组。[内核说明](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/gmmv2/expert_mlp.py#L18-L49)给出的门控输出宽 4,096，经过门控非线性后的激活宽 2,048；[接口](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/gmmv2/expert_mlp.py#L331-L380)也分别接收写入保存区的地址与融合输出的数据类型。

为什么路由权重能移到第二个矩阵乘之前？若下投影是无偏线性映射 L，某专家对该词元的权重是标量 w，则 `wL(a)=L(wa)`。但一般 `w·SwiGLU(x)` 不等于 `SwiGLU(wx)`，不能随便再往前移。即便只是跨过线性层，有限精度下先加权再量化也未必与最后加权逐位相同。这是读者对融合边界的推导，而非两套模型逐元素一致的证明。

注意力也有同类问题。Q、K 每头 192 维，V 每头 128 维。第二篇指出非方形分块曾让第一篇所讲的对角跳过无法直接使用，后续才扩展到这类块；反传又把查询梯度的累积留在片上。上投影把归一化、低精度转换、旋转位置处理等相邻工作与输出布局衔接起来，使下一个内核不必先转置。**同样的网络结构，前一个内核用什么形状交出结果，会决定后一个内核是否先做一次无用的搬家。**

## 13｜如果我要为下一次实验选机器

**先看任务是否真的相同。** [Google 新闻稿](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/training-performance-benchmarks-tpus/)还列出了 256 块 GB300 在同一 DeepSeek-V3 基准上用时 31.96 分钟。把 31.96 除以 1.70，约 18.8 倍，说的是两套具体系统的计分时间之比。一边用了 32 倍的加速器数量；另一边的[提交说明](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/benchmarks/deepseekv3_671b/implementations/64xGB300_NVL72/README.md)写的是 GBS 15,360、TP1、PP4、EP32、MXFP8 和整步 CUDA Graph。机器、网络、软件、批量和并行方案都变了。这能比较不同资源配置交付同一类目标的用时，不能把 18.8 倍安到一片 TPU 上。芯片时也不是两种设备等价的货币，若要判断成本或耗电，还缺实际占用、价格与功率。

**即使只比 Ironwood，也要问改了几件事。** 第一篇 8,192 片开发末端是 2,501，第二篇为 3,689 词元/秒/片，表面上升约 47.5%。但两次的核函数、激活保存、量化与计时汇总不只改了微批交错。正式三档之间还有细微差别：[较小两档](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x32/deepseekv3_671b/result_2.txt#L392)采用 `fp8_full_combine_per_hop`，[最大档](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_2.txt#L390)为 `fp8_full`；[量化定义](https://github.com/AI-Hypercomputer/maxtext/blob/24e75daf8e16a644d3a2db5a36212cdfd9bc4331/src/maxtext/experimental/lineage/quantization.py#L120-L161)显示前者为结果归并的环上各跳引入缩放。即使模型、语料和目标相同，这仍是多项联合优化的系统结果。

若真要判断这个方案值不值得迁移，我会优先补三组能推翻自己判断的实验：

1. **把交错的收益与拆分本身分开。** 固定同一硬件网格、精度和每步输入，依次比较预取权重、双微批顺排、双微批交错、跨层前移。复用同批路由负载做单步剖析，另外用多组配对种子跑到同一目标。逐阶段记录 TensorCore 等词元、等权重的时间和完整步时分布。若最后前移没有减少末尾的裸露归并，图 7 的解释就不足以说明改进。
2. **把“省内存”兑换成可测的代价。** 固定单层 3 倍处理块，独立改变跨层保存倍率，分别数额外迭代、重算块与行数、峰值实际 HBM、持续吞吐及尾部步时。若保存更多激活反而拥挤到触发别处重算，就不能只选能留最多行的配置。[编译时日志](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/result_2.txt#L928-L931)自己也提示内存估值可能偏高，不能拿那一行代替实测峰值。
3. **让时钟跟任务走。** 对短而独立的实验报告从冷启动到拿到结果；对可复用准备工作的训练报告稳态、定期验证与保存、失败恢复、总占用。单 ICI 域里 X 与 Y/Z 分流的结论，换成跨域训练必须重测。若是线上逐词生成，则批量、缓存与延迟目标都换了，这张训练榜不回答请求多久返回。

我的判断是：这组材料最有说服力的成果，是在越来越少的本地计算下，找到了一部分原本不必等待的依赖，并把它落实到分片、通信队列和内存布局上。它最难单独回答的是“哪一项贡献了多少”。图 4 对一套小配置给了有次序的增量证据，图 8 对一层给了解释，九份日志对三套完整系统给了计分证据。**不能拿最后一种证据替前两种补上缺失的因果对照。**

## 14｜回读卡与核验范围

**卡一 · 只看日志能认出达标吗？** 找 `eval_accuracy` 的未舍入损失和累计序列数，再核 `run_stop` 是否成功。先试着解释为什么同一运行中 3.600 没停、训练总损失 4.716 时却停了。

**卡二 · 为什么 2,048 片出现两种配置？** 第一篇表 1 用 PBS 4、GA 1；正式用 PBS 2、GA 2。每次参数更新的总量没变，每次取到权重后能处理的序列量变了。用两者去解释扩展曲线，会得到不同答案。

**卡三 · 一个词元太多次挤到同一处，哪里先出问题？** 固定形状的跨片消息不因专家热门而变长；设备内的有效行数会变。单层过大、跨层累计过大分别导致多轮处理和反向重算。若只监测网络吞吐，就会漏掉这两种代价。

**卡四 · 1.70、74%、42%、45% 能放在同一句话里吗？** 可以，前提是分别注明：正式达标计分分钟数、相对 2,048 片的收敛强扩展效率、补充材料的计时运行 EMFU、第二篇给出的 EMFU。最后一项可由常规步窗口近似重现，不能省略与计时平均的区别。

**材料与版本。** 两篇主文覆盖第一篇图 1～5、表 1～4，第二篇图 1～15。开发路线对照 [MaxText 早期配方 32eb86f](https://github.com/AI-Hypercomputer/maxtext/tree/32eb86f05e50557f844c18433c9bcf44a47cf8ce/benchmarks/deepseek3_671b_tpu7x/)和[第二篇对应的 Lineage 实现 ae6e4eb](https://github.com/AI-Hypercomputer/maxtext/tree/ae6e4eb2fdb8bd115c14ad9d3331d7e6dd407e43/src/maxtext/experimental/lineage/)；正式结果以 [MLCommons v6.1 Google 提交 d5458b9](https://github.com/mlcommons/training_results_v6.1/tree/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/)内的配置、日志和[版本声明](https://github.com/mlcommons/training_results_v6.1/blob/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/benchmarks/deepseekv3_671b/implementations/maxtext/SOURCE_VERSION.txt)指定的 MaxText `24e75daf8e16` 为准。三组原记录：[2,048 片](https://github.com/mlcommons/training_results_v6.1/tree/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x16/deepseekv3_671b/)、[4,096 片](https://github.com/mlcommons/training_results_v6.1/tree/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x16x32/deepseekv3_671b/)、[8,192 片](https://github.com/mlcommons/training_results_v6.1/tree/d5458b9f8c3c4a767e6f2c894b008cb95200e6f7/Google/results/tpu7x-8x32x32/deepseekv3_671b/)。Google 新闻稿、两篇博客、补充材料和日志是同一批工作的不同层次记录，不是四次独立复现。

**复核边界。** 逐次检查九份事件记录和对应的 415 条训练步摘要，复算计分、吞吐、运算量及窗口敏感性；代码按版本静态核读。未下载受限参考权重，未在 TPU 或 GPU 上重训，未独立测量每条互连的占用、重算频率、能耗或模型长期质量。文中的窗口重建、容量手算和待做实验分别属于读者分析、算例和验证建议。
