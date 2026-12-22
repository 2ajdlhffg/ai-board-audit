# 案例2 真生成的AI板：555呼吸灯（2026-12-22 实跑）

生成器：外部 AI（WorkBuddy，DeepSeek V4.1 Flash）经嘉立创官方 easyeda-cli 技能在嘉立创EDA专业版 4.1.128 内绘制，非嘉立创官方 AI。提示词原文见准备包第2节，一次发送、未改题；09:15 发送，约 10:31 工程落盘，第一次交回完整工程即主样本，未挑样本。

工程原件在 `project/`（原理图+PCB，未改）。审板真结果（2026-12-22 本工具 audit 实跑）：

- 21 器件、PCB1 已布线（110 直线、7 过孔）、板框 33.02×24.13mm、C 号齐
- **六项门禁没查出红黄项**——判决不是「放心下单」，查不了清单（镜像/极性/封装对实物/耐压/功能/库存/原生DRC等）照常附
- 疑似提醒：2 处丝印小字可能糊；扩展库 4 种、基础库 10 种

复现：`python cases/run_cases.py --ai-board cases/ai_board/project`
或 `python -m engine.cli audit cases/ai_board/project`

#嘉立创EDA AI生态热身赛
