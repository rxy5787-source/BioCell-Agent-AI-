# D2 验收

D2部分验收：新增 quantify.py、image_io.py、batch.py、tests/test_quantify.py，修复 compare.py 灰度高位深读取。云端副本全部16项测试通过（0.76s），包含旧12项及新增4项。Git clone 因 DNS 失败，使用已有旧代码副本和本次同内容新增代码测试，未验证远端完整检出。面积、周长为像素单位，圆度为离散估计可超过1，零周长为空；边界目标标记但不剔除。批处理仅传统算法，支持可选人工标注及计数MAE、逐图F1，记录失败、文件及标注哈希、依赖版本。真实模型、真实标注对照仍未完成；本次测试为人工数据，未测试完整 compare.py 入口。RGB转灰度，不支持多通道定量或多帧；16位灰度PNG读取测试通过，TIFF未单独验证。输出目录必须不存在。未进入D3。

运行：`python -m pytest -q`；`python batch.py data/images outputs/run1 --annotations data/annotations`，标注目录为 annotations/<图像文件名不含扩展名>/masks/*.png。省略 --annotations 时不计算准确率。输出 objects.csv、report.json 和逐图掩膜、叠加图。