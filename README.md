# BioCell Agent

科研显微图像分析助手（开发中）。第一版仅支持二维图像，区分细胞核与整细胞；非临床诊断工具。

当前 D0：需求、技术选型、环境验证。尚无真实模型推理结果。

运行环境检查：`python scripts/check_env.py`。建议独立 Python 3.11 环境；依赖安装 `python -m pip install -r requirements.txt`。详见 GOAL.md、PROGRESS.md、docs/D0_RESEARCH.md。

## D1（部分验收）
已实现 CPU Otsu/watershed 分割、候选计数、掩膜及叠加图、JSON 溯源。云端副本 4 项测试通过；内置真实显微样本输出 1 个候选对象，非验证细胞数。运行 `python -m pytest -q` 和 `python segment.py --sample --out outputs/sample`。Cellpose 与 BBBC 下载仍受 DNS 阻塞；人工标注评估、模型适配、质量检测待完成。详见 docs/D1_VALIDATION.md。未进入 D2。

## D1.1（部分验收）
新增 validation.py、cellpose_adapter.py、compare.py 和8项人工测试（云端副本8项通过，0.54s）。真实模型、真实标注及完整对照入口尚未运行；DNS阻塞仍存在。Cellpose 3.x适配未实测，权重许可待核验。详见 [D1.1验收](docs/D1_1_VALIDATION.md)。未进入D2。
