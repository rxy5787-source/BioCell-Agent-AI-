# D1 部分验收
云端实际运行 Python 3.13.5，numpy 2.3.5、scipy 1.17.0、skimage 0.26.0、Pillow 12.3.0、pytest 9.0.2。Cellpose 缺失；pypi.org 与 bbbc.broadinstitute.org DNS 解析失败，未安装模型或下载标注。

运行 `python -m pytest -q`：4 passed in 0.54s（人工测试，非模型准确率）。运行 `python segment.py --sample --out outputs/sample`：skimage.data.cell 内置真实显微图像 660×550，候选对象1，分割耗时0.053757678秒，像素字节 SHA256 dc464a59c68346fbe7a36fb75421d02a5e29780874b92efd3c920a319bfcb3b0。输出 labels.npy、overlay.png、result.json。无人工标注，不能确认计数正确。未上传样本或输出。

方法：Gaussian、Otsu、距离变换、局部峰值、watershed。仅二维灰度单帧；暗目标需显式 --dark。固定参数可能漏检或过分割；没有质量评分、人工标注匹配或 Cellpose 适配。D1 未完整验收，D2 未启动。用户电脑及全新依赖安装未验证。代码在云端副本测试，未在 GitHub Actions 测试。
