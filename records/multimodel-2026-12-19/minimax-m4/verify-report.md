# RA6E2 · AI 讲解对账报告

## 对账总表

| 指标 | 数 |
|---|---|
| 断言总数 | 116（连接断言 70） |
| 已证实 / 被推翻 / 无法核验 / 推断 | 108 / 0 / 0 / 8 |
| 对账率（只算可核验） | 100.0% |
| 编造（不存在的位号/网络/料号） | 0 |
| 讲错连接 | 0 |
| 讲错属性/计数 | 0 |
| 本应拒答却断言了电学数值 | 0 |
| 推断占比 | 6.9% |
| 器件覆盖率 | 100.0%（35/35） |
| 拒答 | 0 条 |

少说少错刷不了分：对账率旁边永远放着覆盖率和推断占比。

## 被拦下的（原文照展示）

没有。

## 逐条对账

| id | 类型 | 判定 | 证据/真值 |
|---|---|---|---|
| c01 | component_exists | ✅ 已证实 | 原理图有 U1（R7FA6E2BB3CNE#BA0） |
| c02 | component_exists | ✅ 已证实 | 原理图有 LDO1（ME6211C33M5G-N） |
| c03 | component_exists | ✅ 已证实 | 原理图有 USB1（TYPE-C 16PIN 2MD(073)） |
| c04 | component_exists | ✅ 已证实 | 原理图有 X1（X321532768KGD2SI） |
| c05 | component_exists | ✅ 已证实 | 原理图有 C4（GRM155R71H104KE14D） |
| c06 | component_exists | ✅ 已证实 | 原理图有 C7（GRM155R71H104KE14D） |
| c07 | component_exists | ✅ 已证实 | 原理图有 C8（GRM155R71H104KE14D） |
| c08 | component_exists | ✅ 已证实 | 原理图有 C12（GRM155R71H104KE14D） |
| c09 | component_exists | ✅ 已证实 | 原理图有 C13（GRM155R71H104KE14D） |
| c10 | component_exists | ✅ 已证实 | 原理图有 C14（GRM155R71H104KE14D） |
| c11 | component_exists | ✅ 已证实 | 原理图有 H2（HDR-M_2.54_1x20P） |
| c12 | component_exists | ✅ 已证实 | 原理图有 H3（HDR-M_2.54_1x20P） |
| c13 | component_attr | ✅ 已证实 | U1.part_name = R7FA6E2BB3CNE#BA0（属性来源见快照 17 项） |
| c14 | component_attr | ✅ 已证实 | U1.manufacturer = RENESAS(瑞萨)/IDT（属性来源见快照 17 项） |
| c15 | component_attr | ✅ 已证实 | U1.footprint = HWQFN-48(7x7)（属性来源见快照 17 项） |
| c16 | component_attr | ✅ 已证实 | U1.lcsc_part = C20353637（属性来源见快照 17 项） |
| c17 | component_attr | ✅ 已证实 | LDO1.manufacturer = MICRONE(南京微盟)（属性来源见快照 28 项） |
| c18 | component_attr | ✅ 已证实 | LDO1.footprint = SOT-23-5（属性来源见快照 28 项） |
| c19 | component_attr | ✅ 已证实 | USB1.part_name = TYPE-C母座 16P 4脚插件带定位柱 不锈钢外壳 2次模顶（属性来源见快照 27 项） |
| c20 | component_attr | ✅ 已证实 | USB1.manufacturer = SHOU HAN(首韩)（属性来源见快照 27 项） |
| c21 | component_attr | ✅ 已证实 | X1.value = 32.768kHz（属性来源见快照 26 项） |
| c22 | component_attr | ✅ 已证实 | X2.value = 20MHz（属性来源见快照 26 项） |
| c23 | component_attr | ✅ 已证实 | C2.value = 100nF（属性来源见快照 24 项） |
| c24 | component_attr | ✅ 已证实 | R2.value = 15kΩ（属性来源见快照 27 项） |
| c25 | pin_name | ✅ 已证实 | 符号引脚：U1.19 = RES |
| c26 | pin_name | ✅ 已证实 | 符号引脚：U1.20 = P201/MD |
| c27 | pin_name | ✅ 已证实 | 符号引脚：U1.24 = P300/SWCLK |
| c28 | pin_name | ✅ 已证实 | 符号引脚：U1.25 = P108/SWDIO |
| c29 | pin_name | ✅ 已证实 | 符号引脚：U1.14 = P815/USB_DM |
| c30 | pin_name | ✅ 已证实 | 符号引脚：U1.15 = P814/USB_DP |
| c31 | pin_name | ✅ 已证实 | 符号引脚：U1.7 = P213/XTAL |
| c32 | pin_name | ✅ 已证实 | 符号引脚：U1.8 = P212/EXTAL |
| c33 | pin_name | ✅ 已证实 | 符号引脚：U1.12 = P407 |
| c34 | pin_name | ✅ 已证实 | 符号引脚：LDO1.1 = VIN |
| c35 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 1 → +5V |
| c36 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 5 → 3V3 |
| c37 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 2 → GND |
| c38 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 3 → +5V |
| c39 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 9 → 3V3 |
| c40 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 16 → 3V3 |
| c41 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 6 → GND |
| c42 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 13 → GND |
| c43 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 49 → GND |
| c44 | connection | ✅ 已证实 | PCB 焊盘连接：C1 焊盘 2 → +5V |
| c45 | connection | ✅ 已证实 | PCB 焊盘连接：C2 焊盘 2 → +5V |
| c46 | connection | ✅ 已证实 | PCB 焊盘连接：C3 焊盘 2 → 3V3 |
| c47 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 2 → +5V |
| c48 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 11 → +5V |
| c49 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 1 → GND |
| c50 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 13 → GND |
| c51 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 5 → P815_USB_DM |
| c52 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 7 → P815_USB_DM |
| c53 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 6 → P814_USB_DP |
| c54 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 8 → P814_USB_DP |
| c55 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 4 → $1N2270 |
| c56 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 10 → $1N2258 |
| c57 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 14 → P815_USB_DM |
| c58 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 15 → P814_USB_DP |
| c59 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 12 → USB_VBUS |
| c60 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 2 → +5V |
| c61 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 1 → USB_VBUS |
| c62 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 2 → USB_VBUS |
| c63 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 1 → GND |
| c64 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 1 → $1N2270 |
| c65 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 1 → $1N2258 |
| c66 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 12 → USB_VBUS |
| c67 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 1 → XCIN |
| c68 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 2 → XOUT |
| c69 | connection | ✅ 已证实 | PCB 焊盘连接：C5 焊盘 2 → XCIN |
| c70 | connection | ✅ 已证实 | PCB 焊盘连接：C6 焊盘 2 → XOUT |
| c71 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 4 → XCIN |
| c72 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 5 → XOUT |
| c73 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 1 → P213 |
| c74 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 3 → P212 |
| c75 | connection | ✅ 已证实 | PCB 焊盘连接：C10 焊盘 2 → P213 |
| c76 | connection | ✅ 已证实 | PCB 焊盘连接：C11 焊盘 2 → P212 |
| c77 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 7 → P213 |
| c78 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 8 → P212 |
| c79 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 19 → NRST |
| c80 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 20 → MD |
| c81 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 24 → SWCLK |
| c82 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 25 → SWDIO |
| c83 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 1 → GND |
| c84 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 2 → SWCLK |
| c85 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 3 → SWDIO |
| c86 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 4 → 3V3 |
| c87 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 1 → NRST |
| c88 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 2 → 3V3 |
| c89 | connection | ✅ 已证实 | PCB 焊盘连接：C15 焊盘 2 → NRST |
| c90 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 2 → NRST |
| c91 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 1 → GND |
| c92 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 1 → 3V3 |
| c93 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 2 → $1N2980 |
| c94 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 3 → GND |
| c95 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 1 → $1N2980 |
| c96 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 2 → MD |
| c97 | connection | ✅ 已证实 | PCB 焊盘连接：C16 焊盘 2 → $1N5874 |
| c98 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 3 → $1N5874 |
| c99 | connection | ✅ 已证实 | PCB 焊盘连接：R3 焊盘 1 → $1N2278 |
| c100 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 2 → $1N2278 |
| c101 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 1 → $1N2281 |
| c102 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 2 → P402 |
| c103 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 2 → $1N2281 |
| c104 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 18 → P402 |
| c105 | net_exists | ✅ 已证实 | 原理图命名网络有 +5V |
| c106 | net_exists | ✅ 已证实 | 原理图命名网络有 3V3 |
| c107 | count | ✅ 已证实 | pcb_components = 35 |
| c108 | count | ✅ 已证实 | tracks = 677 |
| c109 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c110 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c111 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c112 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c113 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c114 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c115 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c116 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |

## 没查什么

本报告只核讲解断言与工程文件是否一致。电路功能、镜像、极性电气方向、封装与实物、耐压、外壳配合、实时库存都没查；几何间距与短路请跑嘉立创EDA原生 DRC。

## 模型讲解原文

### 电源 
LDO1 焊盘 1 接 +5V [c35]，焊盘 5 接 3V3 [c36]。
U1 焊盘 9 接 3V3 [c39]。
 推断：LDO1 承担 +5V 到 3V3 的降压供电 [c109]。
### 主控 
U1 的 part_name 为 R7FA6E2BB3CNE#BA0 [c13]。
U1 的 19 号脚名为 RES [c25]，接 NRST [c79]。
U1 焊盘 12 接 USB_VBUS [c59]，脚名为 P407 [c33]。
### USB
USB1 焊盘 2 接 +5V [c47]，焊盘 1 接 GND [c49]。
USB1 焊盘 5、7 同接 P815_USB_DM [c51][c52]。
USB1 焊盘 6、8 同接 P814_USB_DP [c53][c54]。
R2 焊盘 2 接 +5V [c60]，焊盘 1 接 USB_VBUS [c61]。
 推断：R2 与 R5 构成 USB_VBUS 分压网络 [c111]。
### 时钟 / 复位 / 调试 
X1 的 value 为 32.768kHz [c21]，焊盘 1 接 XCIN [c67]。
X2 的 value 为 20MHz [c22]。
U1 的 7 号脚名为 P213/XTAL [c31]。
H1 焊盘 2 接 SWCLK [c84]，焊盘 3 接 SWDIO [c85]。
SW1 焊盘 2 接 NRST [c90]，R7 焊盘 1 接 NRST [c87]。
 推断：X1 是 U1 的时钟源 [c113]。
### 其余器件 
LED1 焊盘 2 接 $1N2278 [c100]，R3 焊盘 1 同接 [c99]。
LED2 焊盘 2 接 $1N2281 [c103]，R4 焊盘 2 接 P402 [c102]。
PCB1 的 pcb_components 为 35 [c107]。
 推断：R3、LED1、R4、LED2 为指示灯支路 [c116]。
