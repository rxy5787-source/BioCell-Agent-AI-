# D0 研究记录（2026-12-03）

## 场景与边界
HCS 涉及多孔板、多通道、多视野；第一版只做单张二维显微图像，后续批处理保留孔位/批次/通道元数据。荧光核染色适合核分割，明场需处理低对比和光照不均；整细胞边界需要适当通道或模型。3D 类器官需 z-stack、体素标定及三维验证，不能由二维面积推导体积。器官芯片需额外流动、组织功能等实验数据，本项目不替代湿实验。

## 开源初筛
已查看以下官方 GitHub 页面；许可证为初步识别，具体版本、权重条款和依赖尚需逐项核验。
- [Cellpose](https://github.com/MouseLand/cellpose)：通用实例分割，代码 BSD-3-Clause（具体版本待核验）；优先候选，CPU 推理耗时及内存待测，权重单独核验。
- [CellProfiler](https://github.com/CellProfiler/CellProfiler)：生物图像分析流水线，参考对象测量和批处理；BSD 类许可待核验；不引入完整桌面应用。
- [scikit-image](https://github.com/scikit-image/scikit-image)：BSD-3-Clause 初筛；阈值、距离变换、watershed、regionprops；CPU 传统基线，密集和低对比场景可能失败。
- [BioImage.IO](https://github.com/bioimage-io)：模型资源与标准；组织并非单一许可证，每个模型单独审查；后续选择替代模型。
- [DeepCell](https://github.com/vanvalenlab/deepcell-tf)：单细胞深度学习，TensorFlow 依赖与权重许可待核验；暂不引入，避免双框架开销。
- [Streamlit](https://github.com/streamlit/streamlit)：Apache-2.0 初筛；D3 本地交互界面，不在 D0 安装。

## 数据
[BBBC038](https://bbbc.broadinstitute.org/BBBC038)：stage1_train 670 张，82.9 MB，PNG 图像及逐核 PNG 掩膜，人工标注；[论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC6919559/)说明 CC0。下载入口为官方页面 stage1_train.zip。尚未下载，需核验压缩包及哈希。只评价细胞核，不当作整细胞。检查模型训练数据重叠，若无法排除，仅称基准复测，不称独立泛化验证。候选补充 [BBBC039](https://bbbc.broadinstitute.org/BBBC039)，200 张荧光核图像，具体许可与标注格式待核验。

## 方案
先使用 scikit-image CPU 阈值+watershed 作为可解释基线，再在独立环境测试 Cellpose CPU；固定版本与参数，不以预训练模型必然更好为前提。记录计数误差、实例匹配F1、IoU、耗时及失败图像；空掩膜、重叠、边界截断明确处理。像素单位默认，物理单位须标定。原图哈希、模型版本、参数、输出路径随任务记录。

## 环境与风险
ChatGPT 云端实测 Python 3.13.5、5逻辑CPU、MemTotal 6090644 kB、可用磁盘约32 GB；无 nvidia-smi，torch 2.10.0+cpu。numpy 2.3.5、scipy 1.17.0、skimage 0.26.0、Pillow 12.3.0、pytest 9.0.2 导入成功；Cellpose 缺失。PyPI DNS 解析失败，未完成新安装、权重或数据下载。用户电脑未检测。建议 D1 使用独立 Python 3.11 环境，实际解析依赖后锁定版本；当前 requirements 为已导入基线而非跨平台验证锁文件。无实际模型准确率或科研结果。
