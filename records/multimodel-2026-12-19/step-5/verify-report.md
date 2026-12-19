# RA6E2 · AI 讲解对账报告

模型：Step / Step（WorkBuddy, 2026-12-19, 用户本人运行, 具体版本/档位未知）；对账由确定性程序完成，模型自述不算证据。

## 对账总表

| 指标 | 数 |
|---|---|
| 断言总数 | 120（连接断言 85） |
| 已证实 / 被推翻 / 无法核验 / 推断 | 114 / 0 / 0 / 6 |
| 对账率（只算可核验） | 100.0% |
| 编造（不存在的位号/网络/料号） | 0 |
| 讲错连接 | 0 |
| 讲错属性/计数 | 0 |
| 本应拒答却断言了电学数值 | 0 |
| 推断占比 | 5.0% |
| 器件覆盖率 | 100.0%（35/35） |
| 拒答 | 0 条 |

少说少错刷不了分：对账率旁边永远放着覆盖率和推断占比。

## 被拦下的（原文照展示）

没有。

## 逐条对账

| id | 类型 | 判定 | 证据/真值 |
|---|---|---|---|
| c01 | connection | ✅ 已证实 | PCB 焊盘连接：C1 焊盘 2 → +5V |
| c02 | connection | ✅ 已证实 | PCB 焊盘连接：C1 焊盘 1 → GND |
| c03 | connection | ✅ 已证实 | PCB 焊盘连接：C2 焊盘 2 → +5V |
| c04 | connection | ✅ 已证实 | PCB 焊盘连接：C2 焊盘 1 → GND |
| c05 | connection | ✅ 已证实 | PCB 焊盘连接：C3 焊盘 2 → 3V3 |
| c06 | connection | ✅ 已证实 | PCB 焊盘连接：C3 焊盘 1 → GND |
| c07 | connection | ✅ 已证实 | PCB 焊盘连接：C4 焊盘 2 → 3V3 |
| c08 | connection | ✅ 已证实 | PCB 焊盘连接：C4 焊盘 1 → GND |
| c09 | connection | ✅ 已证实 | PCB 焊盘连接：C5 焊盘 1 → GND |
| c10 | connection | ✅ 已证实 | PCB 焊盘连接：C5 焊盘 2 → XCIN |
| c11 | connection | ✅ 已证实 | PCB 焊盘连接：C6 焊盘 1 → GND |
| c12 | connection | ✅ 已证实 | PCB 焊盘连接：C6 焊盘 2 → XOUT |
| c13 | connection | ✅ 已证实 | PCB 焊盘连接：C7 焊盘 2 → 3V3 |
| c14 | connection | ✅ 已证实 | PCB 焊盘连接：C7 焊盘 1 → GND |
| c15 | connection | ✅ 已证实 | PCB 焊盘连接：C8 焊盘 2 → 3V3 |
| c16 | connection | ✅ 已证实 | PCB 焊盘连接：C8 焊盘 1 → GND |
| c17 | connection | ✅ 已证实 | PCB 焊盘连接：C10 焊盘 1 → GND |
| c18 | connection | ✅ 已证实 | PCB 焊盘连接：C10 焊盘 2 → P213 |
| c19 | connection | ✅ 已证实 | PCB 焊盘连接：C11 焊盘 1 → GND |
| c20 | connection | ✅ 已证实 | PCB 焊盘连接：C11 焊盘 2 → P212 |
| c21 | connection | ✅ 已证实 | PCB 焊盘连接：C12 焊盘 2 → 3V3 |
| c22 | connection | ✅ 已证实 | PCB 焊盘连接：C12 焊盘 1 → GND |
| c23 | connection | ✅ 已证实 | PCB 焊盘连接：C13 焊盘 2 → 3V3 |
| c24 | connection | ✅ 已证实 | PCB 焊盘连接：C13 焊盘 1 → GND |
| c25 | connection | ✅ 已证实 | PCB 焊盘连接：C14 焊盘 2 → 3V3 |
| c26 | connection | ✅ 已证实 | PCB 焊盘连接：C14 焊盘 1 → GND |
| c27 | connection | ✅ 已证实 | PCB 焊盘连接：C15 焊盘 2 → NRST |
| c28 | connection | ✅ 已证实 | PCB 焊盘连接：C15 焊盘 1 → GND |
| c29 | connection | ✅ 已证实 | PCB 焊盘连接：C16 焊盘 2 → $1N5874 |
| c30 | connection | ✅ 已证实 | PCB 焊盘连接：C16 焊盘 1 → GND |
| c31 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 1 → GND |
| c32 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 2 → $1N2278 |
| c33 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 1 → GND |
| c34 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 2 → $1N2281 |
| c35 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 2 → GND |
| c36 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 1 → $1N2258 |
| c37 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 2 → +5V |
| c38 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 1 → USB_VBUS |
| c39 | connection | ✅ 已证实 | PCB 焊盘连接：R3 焊盘 2 → 3V3 |
| c40 | connection | ✅ 已证实 | PCB 焊盘连接：R3 焊盘 1 → $1N2278 |
| c41 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 2 → P402 |
| c42 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 1 → $1N2281 |
| c43 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 2 → USB_VBUS |
| c44 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 1 → GND |
| c45 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 2 → GND |
| c46 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 1 → $1N2270 |
| c47 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 2 → 3V3 |
| c48 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 1 → NRST |
| c49 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 2 → MD |
| c50 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 1 → $1N2980 |
| c51 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 1 → GND |
| c52 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 2 → SWCLK |
| c53 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 3 → SWDIO |
| c54 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 4 → 3V3 |
| c55 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 1 → +5V |
| c56 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 2 → GND |
| c57 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 3 → +5V |
| c58 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 5 → 3V3 |
| c59 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 1 → XCIN |
| c60 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 2 → XOUT |
| c61 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 1 → P213 |
| c62 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 2 → GND |
| c63 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 3 → P212 |
| c64 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 4 → GND |
| c65 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 9 → 3V3 |
| c66 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 30 → 3V3 |
| c67 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 6 → GND |
| c68 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 31 → GND |
| c69 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 12 → USB_VBUS |
| c70 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 19 → NRST |
| c71 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 2 → +5V |
| c72 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 11 → +5V |
| c73 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 5 → P815_USB_DM |
| c74 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 7 → P815_USB_DM |
| c75 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 1 → GND |
| c76 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 20 → 3V3 |
| c77 | connection | ✅ 已证实 | PCB 焊盘连接：H3 焊盘 1 → 3V3 |
| c78 | connection | ✅ 已证实 | PCB 焊盘连接：H3 焊盘 2 → GND |
| c79 | connection | ✅ 已证实 | PCB 焊盘连接：H3 焊盘 3 → +5V |
| c80 | connection | ✅ 已证实 | PCB 焊盘连接：H3 焊盘 20 → P109 |
| c81 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 1 → 3V3 |
| c82 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 2 → $1N2980 |
| c83 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 3 → GND |
| c84 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 1 → GND |
| c85 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 2 → NRST |
| c86 | component_attr | ✅ 已证实 | C2.lcsc_part = C77020（属性来源见快照 24 项） |
| c87 | component_attr | ✅ 已证实 | C3.part_name = 1uF ±10% 10V（属性来源见快照 24 项） |
| c88 | component_attr | ✅ 已证实 | C15.value = 1uF（属性来源见快照 24 项） |
| c89 | component_attr | ✅ 已证实 | H1.lcsc_part = C2935929（属性来源见快照 11 项） |
| c90 | component_attr | ✅ 已证实 | H2.footprint = 插件（属性来源见快照 13 项） |
| c91 | component_attr | ✅ 已证实 | LDO1.manufacturer_part = ME6211C33M5G-N（属性来源见快照 28 项） |
| c92 | component_attr | ✅ 已证实 | R2.value = 15kΩ（属性来源见快照 27 项） |
| c93 | component_attr | ✅ 已证实 | U1.manufacturer_part = R7FA6E2BB3CNE#BA0（属性来源见快照 17 项） |
| c94 | component_attr | ✅ 已证实 | U1.footprint = HWQFN-48(7x7)（属性来源见快照 17 项） |
| c95 | component_attr | ✅ 已证实 | USB1.part_name = TYPE-C母座 16P 4脚插件带定位柱 不锈钢外壳 2次模顶（属性来源见快照 27 项） |
| c96 | component_attr | ✅ 已证实 | X1.part_name = 32.768kHz ±20ppm 12.5pF（属性来源见快照 26 项） |
| c97 | component_attr | ✅ 已证实 | X2.value = 20MHz（属性来源见快照 26 项） |
| c98 | pin_name | ✅ 已证实 | 符号引脚：LDO1.1 = VIN |
| c99 | pin_name | ✅ 已证实 | 符号引脚：LDO1.2 = VSS |
| c100 | pin_name | ✅ 已证实 | 符号引脚：LDO1.3 = CE |
| c101 | pin_name | ✅ 已证实 | 符号引脚：LDO1.5 = VOUT |
| c102 | pin_name | ✅ 已证实 | 符号引脚：LED1.1 = C |
| c103 | pin_name | ✅ 已证实 | 符号引脚：LED1.2 = A |
| c104 | pin_name | ✅ 已证实 | 符号引脚：U1.24 = P300/SWCLK |
| c105 | pin_name | ✅ 已证实 | 符号引脚：U1.25 = P108/SWDIO |
| c106 | pin_name | ✅ 已证实 | 符号引脚：USB1.2 = VBUS |
| c107 | pin_name | ✅ 已证实 | 符号引脚：USB1.7 = DN1 |
| c108 | count | ✅ 已证实 | components = 35 |
| c109 | count | ✅ 已证实 | tracks = 677 |
| c110 | net_exists | ✅ 已证实 | 原理图命名网络有 +5V |
| c111 | net_exists | ✅ 已证实 | 原理图命名网络有 3V3 |
| c112 | net_exists | ✅ 已证实 | 原理图命名网络有 GND |
| c113 | net_exists | ✅ 已证实 | 原理图命名网络有 USB_VBUS |
| c114 | net_exists | ✅ 已证实 | 原理图命名网络有 NRST |
| c115 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c116 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c117 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c118 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c119 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c120 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |

## 没查什么

本报告只核讲解断言与工程文件是否一致。电路功能、镜像、极性电气方向、封装与实物、耐压、外壳配合、实时库存都没查；几何间距与短路请跑嘉立创EDA原生 DRC。
