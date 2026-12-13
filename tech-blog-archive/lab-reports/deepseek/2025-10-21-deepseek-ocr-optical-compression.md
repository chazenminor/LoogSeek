# 把文字压进图像，能保留多少信息？ | DeepSeek-OCR: Contexts Optical Compression

> ID: MK-20261213-LR-579
> 作者原文 | Primary source: [DeepSeek-OCR: Contexts Optical Compression](https://arxiv.org/abs/2510.18234v1)
> PaperMods 0.5.6 · Understand / Audit / Cards

[图 2](https://arxiv.org/pdf/2510.18234v1#page=5)把页面特征压为视觉词元再交给语言模型还原；压缩比是参考文本词元数除以视觉词元数，不是文件大小或时间比。[表 2](https://arxiv.org/pdf/2510.18234v1#page=10)100 页英文中，900–1000 词元的 14 页压为 100 个视觉词元，压缩 9.7 倍、精度 96.8%；近 20 倍时的 59.1% 只有最长组 4 页。

**证据回执：** [表 4](https://arxiv.org/pdf/2510.18234v1#page=12)同为 64 个视觉词元，幻灯片与报纸编辑距离是 0.116、0.940。版面不同，恢复结果明显不同；字符识别也不代表问答质量或无损压缩。核读架构与压缩评测，未复现。
