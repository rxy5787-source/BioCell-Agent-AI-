# D5 真实产品部分验收

D5 部分验收：实际重新探测 PyPI、BBBC、GitHub DNS 均失败，Cellpose/Streamlit缺失，Ollama 11434连接失败。新增4百万像素单图读取限制、Web规则Agent调用及状态展示、3项验收测试。D4本地副本加同内容修改执行 pytest：29 passed in 0.87s；app.py语法编译成功。真实无标注 skimage.data.cell 样本经规则Agent、批处理、定量、证据报告及ZIP导出测试通过；另一次运行成功1张、失败0张、候选1个，总耗时0.123933752秒，非准确率或独立泛化评估。16位TIFF读入测试通过。未执行浏览器、真实模型、真实人工标注对照、全新依赖安装或远端完整检出。Web历史目录改为 outputs/agent/jobs，旧任务仍在原目录但不显示。像素限制仅覆盖 image_io 读取路径，不是全局内存/时间限制；任务仍同步，未实现恢复。规则Agent非LLM，Web尚无真实模型入口。

## 本地复现
1. `python -m pytest -q`
2. `python -m pip install -r requirements-web.txt`，`python -m streamlit run app.py --server.address 127.0.0.1`，上传合法二维图像，检查规则Agent状态、叠加图、CSV、JSON、ZIP。
3. 从 https://bbbc.broadinstitute.org/BBBC038 获取标注数据，核验许可与哈希，使用 `python compare.py data/stage1_train/<sample_id> --weights models/<licensed_weight>`；权重许可及训练重叠仍待核验。Cellpose 3.x 在独立兼容环境安装并验证接口。
4. 本地启动 Ollama 并安装合法 Qwen 模型，调用 agent.ollama_plan，记录真实响应及失败，不把规则结果冒充模型。

不得宣称临床诊断或科研疗效。未完成项不得视为通过。
