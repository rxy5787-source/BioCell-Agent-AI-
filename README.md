# BioCell Agent

科研显微图像分析助手（开发中）。第一版仅支持二维图像，区分细胞核与整细胞；非临床诊断工具。

当前 D0：需求、技术选型、环境验证。尚无真实模型推理结果。

运行环境检查：`python scripts/check_env.py`。建议独立 Python 3.11 环境；依赖安装 `python -m pip install -r requirements.txt`。详见 GOAL.md、PROGRESS.md、docs/D0_RESEARCH.md。

## D1（部分验收）
已实现 CPU Otsu/watershed 分割、候选计数、掩膜及叠加图、JSON 溯源。云端副本 4 项测试通过；内置真实显微样本输出 1 个候选对象，非验证细胞数。运行 `python -m pytest -q` 和 `python segment.py --sample --out outputs/sample`。Cellpose 与 BBBC 下载仍受 DNS 阻塞；人工标注评估、模型适配、质量检测待完成。详见 docs/D1_VALIDATION.md。未进入 D2。

## D1.1（部分验收）
新增 validation.py、cellpose_adapter.py、compare.py 和8项人工测试（云端副本8项通过，0.54s）。真实模型、真实标注及完整对照入口尚未运行；DNS阻塞仍存在。Cellpose 3.x适配未实测，权重许可待核验。详见 [D1.1验收](docs/D1_1_VALIDATION.md)。未进入D2。

## D2
D2部分验收：新增 quantify.py、image_io.py、batch.py、tests/test_quantify.py，修复 compare.py 灰度高位深读取。云端副本全部16项测试通过（0.76s），包含旧12项及新增4项。Git clone 因 DNS 失败，使用已有旧代码副本和本次同内容新增代码测试，未验证远端完整检出。面积、周长为像素单位，圆度为离散估计可超过1，零周长为空；边界目标标记但不剔除。批处理仅传统算法，支持可选人工标注及计数MAE、逐图F1，记录失败、文件及标注哈希、依赖版本。真实模型、真实标注对照仍未完成；本次测试为人工数据，未测试完整 compare.py 入口。RGB转灰度，不支持多通道定量或多帧；16位灰度PNG读取测试通过，TIFF未单独验证。输出目录必须不存在。未进入D3。
详见 [D2验收](docs/D2_VALIDATION.md)。运行 `python batch.py data/images outputs/run1`。

## D3（部分验收）
新增本地Streamlit工作台、批量任务历史、图像对照、统计图及CSV/JSON/ZIP导出。云端副本19项测试通过（0.58s），界面语法编译通过；Streamlit缺失且DNS失败，未启动浏览器。真实模型和标注验证仍待完成。详见 [D3验收](docs/D3_VALIDATION.md)。安装 `python -m pip install -r requirements-web.txt`，启动 `python -m streamlit run app.py --server.address 127.0.0.1`。未进入D4。

## D4（部分验收）
新增有限两步科研工具执行器、规则规划、参数白名单、原子状态记录、证据哈希及确定性报告。云端副本26项回归测试通过（0.66s）。Ollama适配未实测，未接入Web，无动态规划或恢复。详见 [D4验收](docs/D4_VALIDATION.md)。保留D1-D3遗留任务，未进入D5。

## D5（部分验收）
D5 部分验收：实际重新探测 PyPI、BBBC、GitHub DNS 均失败，Cellpose/Streamlit缺失，Ollama 11434连接失败。新增4百万像素单图读取限制、Web规则Agent调用及状态展示、3项验收测试。D4本地副本加同内容修改执行 pytest：29 passed in 0.87s；app.py语法编译成功。真实无标注 skimage.data.cell 样本经规则Agent、批处理、定量、证据报告及ZIP导出测试通过；另一次运行成功1张、失败0张、候选1个，总耗时0.123933752秒，非准确率或独立泛化评估。16位TIFF读入测试通过。未执行浏览器、真实模型、真实人工标注对照、全新依赖安装或远端完整检出。Web历史目录改为 outputs/agent/jobs，旧任务仍在原目录但不显示。像素限制仅覆盖 image_io 读取路径，不是全局内存/时间限制；任务仍同步，未实现恢复。规则Agent非LLM，Web尚无真实模型入口。
详见 [D5验收](docs/D5_VALIDATION.md)。
