# 社区公开板案例库（只审不冒充）

2026-12-22 建。目的：拿嘉立创/立创开源硬件社区（oshwhub）的公开板扩审板
案例量，专挑能打工具边界的板型——拼板、邮票孔、开槽、多 PCB、多页原理图、
直插器件、无 BOM 页面、作者自述 DRC 通过的板。工具在这些板上误红/漏报，
都是真改进点；全绿也如实记，不挑样本。

## 授权纪律（先读）

- 每块板在 `registry.json` 登记：原标题、作者、oshwhub 原链接、页面明示
  协议。无协议、协议冲突的不收（已排除 2 块，理由在登记库里）。
- 页面多选 MIT，但平台知识产权声明同时写「仅供学习交流及研究，不包括
  商业性使用」。口径不一致，按更严的来：**克隆工程文件不进本仓、不再
  分发**，只留链接和本工具的审计结论。平台协议：
  https://oshwhub.com/page/license-agreement
- 审计结论是对工具门禁的检验，不是对原作者的评价；红项可能是设计意图
  （NC 脚、邮票孔、拼板边）。引用结论必须带原作者与原链接。
- 登记 ≠ 审过。状态「待克隆审计」的就是还没审，不许对外说审过这些板。

## 怎么审一块

1. 在嘉立创EDA专业版里以本人账号打开原项目链接，克隆到本地私有目录
   （不要放进本仓）。
2. 跑：

   python cases/community_boards/audit_registry.py --audit <登记id> <克隆工程路径>

   结论写到 `results/<id>.json`，自带署名块。
3. 把 `registry.json` 该条 status 改成已审+日期；误红/漏报修工具并加回归
   测试，修完在结果里注明。

校验登记库完整性（来源/授权/状态与 results 一致）：

    python cases/community_boards/audit_registry.py --check

## 当前登记（9 块，全部待克隆审计）

优先级 1：STC32F103C8T6最小系统核心板（xiaoleren，MIT）、
SF32LB52-DevKit-Nano（sifli，MIT，邮票孔+BOM 缺编号）。
优先级 2：STM32F103_BK（chinapc，MIT，已验证实板）、
Cherish-75 键盘（caiyahoho，MIT，开槽/多板/多页）、
「麻雀」电子时钟（joe_e，MIT，无 BOM 页面）。
优先级 3：USB测线仪（liugggge，MIT）、ESP32C5甲壳虫（kirto，MIT，双板）、
运放推挽放大器（drinkwatcherdgptea，MIT，直插）、
ESP32C5口袋开发板（tiny-development-board-studio，MIT，模组板）。
原链接与每块的检验点见 `registry.json`。
