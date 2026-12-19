# RA6E2 · AI 讲解对账报告

模型：小米 / MiMo（WorkBuddy, 2026-12-19, 用户本人运行, 具体版本/档位未知）；对账由确定性程序完成，模型自述不算证据。

## 对账总表

| 指标 | 数 |
|---|---|
| 断言总数 | 120（连接断言 83） |
| 已证实 / 被推翻 / 无法核验 / 推断 | 113 / 0 / 0 / 7 |
| 对账率（只算可核验） | 100.0% |
| 编造（不存在的位号/网络/料号） | 0 |
| 讲错连接 | 0 |
| 讲错属性/计数 | 0 |
| 本应拒答却断言了电学数值 | 0 |
| 推断占比 | 5.8% |
| 器件覆盖率 | 100.0%（35/35） |
| 拒答 | 0 条 |

少说少错刷不了分：对账率旁边永远放着覆盖率和推断占比。

## 被拦下的（原文照展示）

没有。

## 逐条对账

| id | 类型 | 判定 | 证据/真值 |
|---|---|---|---|
| c01 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 1 → +5V |
| c02 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 3 → +5V |
| c03 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 5 → 3V3 |
| c04 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 2 → GND |
| c05 | connection | ✅ 已证实 | PCB 焊盘连接：C1 焊盘 2 → +5V |
| c06 | connection | ✅ 已证实 | PCB 焊盘连接：C2 焊盘 2 → +5V |
| c07 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 2 → +5V |
| c08 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 11 → +5V |
| c09 | connection | ✅ 已证实 | PCB 焊盘连接：H3 焊盘 3 → +5V |
| c10 | connection | ✅ 已证实 | PCB 焊盘连接：C3 焊盘 2 → 3V3 |
| c11 | connection | ✅ 已证实 | PCB 焊盘连接：C4 焊盘 2 → 3V3 |
| c12 | connection | ✅ 已证实 | PCB 焊盘连接：C7 焊盘 2 → 3V3 |
| c13 | connection | ✅ 已证实 | PCB 焊盘连接：C8 焊盘 2 → 3V3 |
| c14 | connection | ✅ 已证实 | PCB 焊盘连接：C12 焊盘 2 → 3V3 |
| c15 | connection | ✅ 已证实 | PCB 焊盘连接：C13 焊盘 2 → 3V3 |
| c16 | connection | ✅ 已证实 | PCB 焊盘连接：C14 焊盘 2 → 3V3 |
| c17 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 9 → 3V3 |
| c18 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 6 → GND |
| c19 | connection | ✅ 已证实 | PCB 焊盘连接：C16 焊盘 2 → $1N5874 |
| c20 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 3 → $1N5874 |
| c21 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 1 → P402 |
| c22 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 48 → P000 |
| c23 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 18 → P402 |
| c24 | connection | ✅ 已证实 | PCB 焊盘连接：H3 焊盘 4 → P000 |
| c25 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 1 → GND |
| c26 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 12 → GND |
| c27 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 5 → P815_USB_DM |
| c28 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 6 → P814_USB_DP |
| c29 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 7 → P815_USB_DM |
| c30 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 8 → P814_USB_DP |
| c31 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 15 → P814_USB_DP |
| c32 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 14 → P815_USB_DM |
| c33 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 4 → $1N2270 |
| c34 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 1 → $1N2270 |
| c35 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 2 → GND |
| c36 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 10 → $1N2258 |
| c37 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 1 → $1N2258 |
| c38 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 2 → GND |
| c39 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 12 → USB_VBUS |
| c40 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 12 → USB_VBUS |
| c41 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 1 → USB_VBUS |
| c42 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 2 → +5V |
| c43 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 2 → USB_VBUS |
| c44 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 1 → GND |
| c45 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 1 → XCIN |
| c46 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 2 → XOUT |
| c47 | connection | ✅ 已证实 | PCB 焊盘连接：C5 焊盘 2 → XCIN |
| c48 | connection | ✅ 已证实 | PCB 焊盘连接：C6 焊盘 2 → XOUT |
| c49 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 4 → XCIN |
| c50 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 5 → XOUT |
| c51 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 1 → P213 |
| c52 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 3 → P212 |
| c53 | connection | ✅ 已证实 | PCB 焊盘连接：C10 焊盘 2 → P213 |
| c54 | connection | ✅ 已证实 | PCB 焊盘连接：C11 焊盘 2 → P212 |
| c55 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 7 → P213 |
| c56 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 8 → P212 |
| c57 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 2 → NRST |
| c58 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 1 → GND |
| c59 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 1 → NRST |
| c60 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 2 → 3V3 |
| c61 | connection | ✅ 已证实 | PCB 焊盘连接：C15 焊盘 2 → NRST |
| c62 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 19 → NRST |
| c63 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 4 → NRST |
| c64 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 1 → GND |
| c65 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 2 → SWCLK |
| c66 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 3 → SWDIO |
| c67 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 4 → 3V3 |
| c68 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 24 → SWCLK |
| c69 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 25 → SWDIO |
| c70 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 20 → MD |
| c71 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 2 → MD |
| c72 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 1 → $1N2980 |
| c73 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 2 → $1N2980 |
| c74 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 1 → 3V3 |
| c75 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 3 → GND |
| c76 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 2 → $1N2278 |
| c77 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 1 → GND |
| c78 | connection | ✅ 已证实 | PCB 焊盘连接：R3 焊盘 1 → $1N2278 |
| c79 | connection | ✅ 已证实 | PCB 焊盘连接：R3 焊盘 2 → 3V3 |
| c80 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 2 → $1N2281 |
| c81 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 1 → GND |
| c82 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 1 → $1N2281 |
| c83 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 2 → P402 |
| c84 | pin_name | ✅ 已证实 | 符号引脚：LDO1.1 = VIN |
| c85 | pin_name | ✅ 已证实 | 符号引脚：LDO1.5 = VOUT |
| c86 | pin_name | ✅ 已证实 | 符号引脚：LDO1.3 = CE |
| c87 | pin_name | ✅ 已证实 | 符号引脚：U1.19 = RES |
| c88 | pin_name | ✅ 已证实 | 符号引脚：U1.24 = P300/SWCLK |
| c89 | pin_name | ✅ 已证实 | 符号引脚：U1.25 = P108/SWDIO |
| c90 | pin_name | ✅ 已证实 | 符号引脚：U1.20 = P201/MD |
| c91 | pin_name | ✅ 已证实 | 符号引脚：USB1.2 = VBUS |
| c92 | pin_name | ✅ 已证实 | 符号引脚：USB1.4 = CC1 |
| c93 | pin_name | ✅ 已证实 | 符号引脚：USB1.6 = DP1 |
| c94 | pin_name | ✅ 已证实 | 符号引脚：LED1.1 = C |
| c95 | pin_name | ✅ 已证实 | 符号引脚：LED1.2 = A |
| c96 | component_attr | ✅ 已证实 | C2.value = 100nF（属性来源见快照 24 项） |
| c97 | component_attr | ✅ 已证实 | C2.footprint = 0402（属性来源见快照 24 项） |
| c98 | component_attr | ✅ 已证实 | C3.value = 1uF（属性来源见快照 24 项） |
| c99 | component_attr | ✅ 已证实 | C3.manufacturer = SAMSUNG(三星)（属性来源见快照 24 项） |
| c100 | component_attr | ✅ 已证实 | C5.value = 12pF（属性来源见快照 24 项） |
| c101 | component_attr | ✅ 已证实 | U1.manufacturer = RENESAS(瑞萨)/IDT（属性来源见快照 17 项） |
| c102 | component_attr | ✅ 已证实 | U1.footprint = HWQFN-48(7x7)（属性来源见快照 17 项） |
| c103 | component_attr | ✅ 已证实 | U1.manufacturer_part = R7FA6E2BB3CNE#BA0（属性来源见快照 17 项） |
| c104 | component_attr | ✅ 已证实 | LDO1.manufacturer = MICRONE(南京微盟)（属性来源见快照 28 项） |
| c105 | component_attr | ✅ 已证实 | LDO1.footprint = SOT-23-5（属性来源见快照 28 项） |
| c106 | component_attr | ✅ 已证实 | X1.value = 32.768kHz（属性来源见快照 26 项） |
| c107 | component_attr | ✅ 已证实 | X2.value = 20MHz（属性来源见快照 26 项） |
| c108 | component_attr | ✅ 已证实 | R2.value = 15kΩ（属性来源见快照 27 项） |
| c109 | component_attr | ✅ 已证实 | R5.value = 30kΩ（属性来源见快照 27 项） |
| c110 | component_attr | ✅ 已证实 | SW1.part_name = 6*3.6*2.5mm 立贴 轻触开关（属性来源见快照 35 项） |
| c111 | component_attr | ✅ 已证实 | USB1.part_name = TYPE-C母座 16P 4脚插件带定位柱 不锈钢外壳 2次模顶（属性来源见快照 27 项） |
| c112 | count | ✅ 已证实 | named_nets = 40 |
| c113 | count | ✅ 已证实 | tracks = 677 |
| c114 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c115 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c116 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c117 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c118 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c119 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c120 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |

## 没查什么

本报告只核讲解断言与工程文件是否一致。电路功能、镜像、极性电气方向、封装与实物、耐压、外壳配合、实时库存都没查；几何间距与短路请跑嘉立创EDA原生 DRC。
