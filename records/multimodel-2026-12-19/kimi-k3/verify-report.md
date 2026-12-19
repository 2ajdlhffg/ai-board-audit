# RA6E2 · AI 讲解对账报告

模型：月之暗面 / Kimi K3（豆包工作模式最高推理, 2026-12-19）；对账由确定性程序完成，模型自述不算证据。

## 对账总表

| 指标 | 数 |
|---|---|
| 断言总数 | 119（连接断言 85） |
| 已证实 / 被推翻 / 无法核验 / 推断 | 111 / 0 / 0 / 8 |
| 对账率（只算可核验） | 100.0% |
| 编造（不存在的位号/网络/料号） | 0 |
| 讲错连接 | 0 |
| 讲错属性/计数 | 0 |
| 本应拒答却断言了电学数值 | 0 |
| 推断占比 | 6.7% |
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
| c08 | connection | ✅ 已证实 | PCB 焊盘连接：C5 焊盘 2 → XCIN |
| c09 | connection | ✅ 已证实 | PCB 焊盘连接：C5 焊盘 1 → GND |
| c10 | connection | ✅ 已证实 | PCB 焊盘连接：C6 焊盘 2 → XOUT |
| c11 | connection | ✅ 已证实 | PCB 焊盘连接：C6 焊盘 1 → GND |
| c12 | connection | ✅ 已证实 | PCB 焊盘连接：C7 焊盘 2 → 3V3 |
| c13 | connection | ✅ 已证实 | PCB 焊盘连接：C7 焊盘 1 → GND |
| c14 | connection | ✅ 已证实 | PCB 焊盘连接：C8 焊盘 2 → 3V3 |
| c15 | connection | ✅ 已证实 | PCB 焊盘连接：C8 焊盘 1 → GND |
| c16 | connection | ✅ 已证实 | PCB 焊盘连接：C10 焊盘 2 → P213 |
| c17 | connection | ✅ 已证实 | PCB 焊盘连接：C10 焊盘 1 → GND |
| c18 | connection | ✅ 已证实 | PCB 焊盘连接：C11 焊盘 2 → P212 |
| c19 | connection | ✅ 已证实 | PCB 焊盘连接：C11 焊盘 1 → GND |
| c20 | connection | ✅ 已证实 | PCB 焊盘连接：C12 焊盘 2 → 3V3 |
| c21 | connection | ✅ 已证实 | PCB 焊盘连接：C13 焊盘 2 → 3V3 |
| c22 | connection | ✅ 已证实 | PCB 焊盘连接：C14 焊盘 2 → 3V3 |
| c23 | connection | ✅ 已证实 | PCB 焊盘连接：C15 焊盘 2 → NRST |
| c24 | connection | ✅ 已证实 | PCB 焊盘连接：C16 焊盘 2 → $1N5874 |
| c25 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 1 → GND |
| c26 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 2 → SWCLK |
| c27 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 3 → SWDIO |
| c28 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 4 → 3V3 |
| c29 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 4 → NRST |
| c30 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 12 → USB_VBUS |
| c31 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 20 → 3V3 |
| c32 | connection | ✅ 已证实 | PCB 焊盘连接：H3 焊盘 1 → 3V3 |
| c33 | connection | ✅ 已证实 | PCB 焊盘连接：H3 焊盘 3 → +5V |
| c34 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 1 → 3V3 |
| c35 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 2 → $1N2980 |
| c36 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 3 → GND |
| c37 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 1 → +5V |
| c38 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 2 → GND |
| c39 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 3 → +5V |
| c40 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 5 → 3V3 |
| c41 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 2 → $1N2278 |
| c42 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 2 → $1N2281 |
| c43 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 1 → $1N2258 |
| c44 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 2 → GND |
| c45 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 1 → USB_VBUS |
| c46 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 2 → +5V |
| c47 | connection | ✅ 已证实 | PCB 焊盘连接：R3 焊盘 1 → $1N2278 |
| c48 | connection | ✅ 已证实 | PCB 焊盘连接：R3 焊盘 2 → 3V3 |
| c49 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 1 → $1N2281 |
| c50 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 2 → P402 |
| c51 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 2 → USB_VBUS |
| c52 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 1 → GND |
| c53 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 1 → $1N2270 |
| c54 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 2 → GND |
| c55 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 1 → NRST |
| c56 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 2 → 3V3 |
| c57 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 1 → $1N2980 |
| c58 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 2 → MD |
| c59 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 1 → GND |
| c60 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 2 → NRST |
| c61 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 9 → 3V3 |
| c62 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 3 → $1N5874 |
| c63 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 4 → XCIN |
| c64 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 5 → XOUT |
| c65 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 12 → USB_VBUS |
| c66 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 14 → P815_USB_DM |
| c67 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 15 → P814_USB_DP |
| c68 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 19 → NRST |
| c69 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 20 → MD |
| c70 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 24 → SWCLK |
| c71 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 25 → SWDIO |
| c72 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 16 → 3V3 |
| c73 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 1 → GND |
| c74 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 2 → +5V |
| c75 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 4 → $1N2270 |
| c76 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 5 → P815_USB_DM |
| c77 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 6 → P814_USB_DP |
| c78 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 10 → $1N2258 |
| c79 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 11 → +5V |
| c80 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 1 → XCIN |
| c81 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 2 → XOUT |
| c82 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 1 → P213 |
| c83 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 3 → P212 |
| c84 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 2 → GND |
| c85 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 4 → GND |
| c86 | component_attr | ✅ 已证实 | C2.value = 100nF（属性来源见快照 24 项） |
| c87 | component_attr | ✅ 已证实 | C3.value = 1uF（属性来源见快照 24 项） |
| c88 | component_attr | ✅ 已证实 | C5.value = 12pF（属性来源见快照 24 项） |
| c89 | component_attr | ✅ 已证实 | C10.value = 20pF（属性来源见快照 24 项） |
| c90 | component_attr | ✅ 已证实 | C16.value = 220nF（属性来源见快照 24 项） |
| c91 | component_attr | ✅ 已证实 | R1.value = 5.1kΩ（属性来源见快照 27 项） |
| c92 | component_attr | ✅ 已证实 | R2.value = 15kΩ（属性来源见快照 27 项） |
| c93 | component_attr | ✅ 已证实 | R5.value = 30kΩ（属性来源见快照 27 项） |
| c94 | component_attr | ✅ 已证实 | R7.value = 4.7kΩ（属性来源见快照 27 项） |
| c95 | component_attr | ✅ 已证实 | R8.value = 10kΩ（属性来源见快照 27 项） |
| c96 | component_attr | ✅ 已证实 | LDO1.manufacturer_part = ME6211C33M5G-N（属性来源见快照 28 项） |
| c97 | component_attr | ✅ 已证实 | LDO1.footprint = SOT-23-5（属性来源见快照 28 项） |
| c98 | component_attr | ✅ 已证实 | U1.manufacturer_part = R7FA6E2BB3CNE#BA0（属性来源见快照 17 项） |
| c99 | component_attr | ✅ 已证实 | U1.footprint = HWQFN-48(7x7)（属性来源见快照 17 项） |
| c100 | pin_name | ✅ 已证实 | 符号引脚：LDO1.1 = VIN |
| c101 | pin_name | ✅ 已证实 | 符号引脚：LDO1.2 = VSS |
| c102 | pin_name | ✅ 已证实 | 符号引脚：LDO1.3 = CE |
| c103 | pin_name | ✅ 已证实 | 符号引脚：LDO1.5 = VOUT |
| c104 | pin_name | ✅ 已证实 | 符号引脚：U1.19 = RES |
| c105 | pin_name | ✅ 已证实 | 符号引脚：U1.24 = P300/SWCLK |
| c106 | pin_name | ✅ 已证实 | 符号引脚：U1.25 = P108/SWDIO |
| c107 | pin_name | ✅ 已证实 | 符号引脚：U1.14 = P815/USB_DM |
| c108 | pin_name | ✅ 已证实 | 符号引脚：U1.15 = P814/USB_DP |
| c109 | pin_name | ✅ 已证实 | 符号引脚：USB1.2 = VBUS |
| c110 | count | ✅ 已证实 | components = 35 |
| c111 | count | ✅ 已证实 | vias = 113 |
| c112 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c113 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c114 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c115 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c116 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c117 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c118 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c119 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |

## 没查什么

本报告只核讲解断言与工程文件是否一致。电路功能、镜像、极性电气方向、封装与实物、耐压、外壳配合、实时库存都没查；几何间距与短路请跑嘉立创EDA原生 DRC。

## 模型讲解原文

USB1 的 2 脚与 11 脚接 + 5V [c74][c79]；+5V 经 C1、C2 送入 LDO1（ME6211C33M5G-N，SOT-23-5）[c01][c96][c97]，其 1 脚 VIN、3 脚 CE 接 + 5V，2 脚 VSS 接 GND，5 脚 VOUT 输出 3V3 [c37][c39][c40]；3V3 由 C3、C4、C7、C8、C12、C13、C14 去耦 [c05][c07]。
U1 为 R7FA6E2BB3CNE#BA0，HWQFN-48 (7x7) 封装 [c98][c99]，9 脚、16 脚接 3V3 [c61][c72]。
USB1 的 5、6 脚接 P815_USB_DM、P814_USB_DP 并连 U1 的 14、15 脚 [c76][c77][c66][c67]；R2、R5 分别接在 USB_VBUS 与 + 5V、GND 之间 [c45][c46][c51][c52]，推断构成 USB_VBUS 分压 [c116]。
X1 接 XCIN、XOUT 至 U1 的 4、5 脚 [c80][c81][c63][c64]，推断构成 32.768kHz 低速时钟 [c114]；X2 的 1、3 脚接 P213、P212 [c82][c83]，推断构成 20MHz 主时钟 [c115]。NRST 接 U1 的 19 脚（RES）[c68][c104]，R7 跨接 NRST 与 3V3 [c55][c56]，SW1 跨接 NRST 与 GND [c59][c60]，推断组成复位电路 [c118]。H1 的 1~4 脚为 GND、SWCLK、SWDIO、3V3 [c25][c26][c27][c28]。
H4 的 2 脚经 $1N2980 与 R8 接 MD [c35][c57][c58]，推断为 MD 模式选择 [c119]。LED1 经 $1N2278 与 R3 接 3V3 [c41][c47][c48]，推断为电源指示 [c117]；LED2 经 $1N2281 与 R4 接 P402 [c42][c49][c50]。

