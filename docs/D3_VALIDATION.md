# D3 部分验收
参考此前D0调研的 CellProfiler 对象测量/批处理与 Streamlit 交互工作台设计；本轮未重新访问官方文档。新增 app.py、workbench.py、独立Web依赖及3项测试。云端使用D2本地副本与本次新增同内容代码，实际 python -m pytest -q：19 passed in 0.58s；python -m py_compile app.py workbench.py 成功。测试覆盖人工空白PNG、损坏文件、历史任务、ZIP导出、空上传及非法扩展名。未执行浏览器或Streamlit AppTest：环境无Streamlit，PyPI DNS仍失败。未验证远端完整检出。界面代码已编写但未实际启动。任务同步运行，仅完成任务历史，无取消、重启恢复、实时进度或清理机制；失败初始化可能留下目录。限制20张及20MiB压缩文件，尚无独立解码像素预算，不对公网开放。仅传统算法；真实模型与真实标注仍未验证，Web未提供标注上传。原始文件本地保存，ZIP仅含结果及名称映射。未进入D4。

启动：python -m pip install -r requirements-web.txt；python -m streamlit run app.py --server.address 127.0.0.1。依赖组合未完成新环境安装验证。
