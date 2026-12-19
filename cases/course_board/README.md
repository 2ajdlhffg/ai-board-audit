# 案例1 自有课程板《马年挂件》

参赛者 2026 年 10 月的标准版课程工程（32 件、24 颗 RGB 灯、CR2032 座、
异形板框），经嘉立创EDA专业版官方导入路径转成专业版工程，放在
`project/`。入仓前扫过个人信息：姓名/学校/学号/电话/邮箱/账号昵称零命中，
图框 Drawn By 为空；工程索引里唯一的账号 UUID 已清零，设计数据未改。

一审真抓到两处漏布：`U6_3`（U6.3–U7.2）、`U9_3`（U9.3–U10.2）
零走线零过孔；异形板框如实标「铜距板边无法检查」。第一版工具其实没
报出来（无铜门禁只查命名网络、图框误报成器件），修复过程在提交历史里。

```bash
python cases/run_cases.py    # 默认就跑本案例并核预期表
python -m engine.cli scan cases/course_board/project -o snapshot.json
python -m engine.cli check snapshot.json
```

`board.png` 是快照静态渲染（红虚线标两处漏布），不是 EDA 截图；
EDA GUI 高亮两网的飞线截图是第二层证据，待补。
预期表见 `expected.json`。
