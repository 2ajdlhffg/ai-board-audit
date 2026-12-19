# RA6E2 · AI 讲解对账报告

模型：智谱 / GLM 5.4（豆包工作模式最高推理, 2026-12-19）；对账由确定性程序完成，模型自述不算证据。

## 对账总表

| 指标 | 数 |
|---|---|
| 断言总数 | 119（连接断言 82） |
| 已证实 / 被推翻 / 无法核验 / 推断 | 113 / 0 / 0 / 6 |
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
| c01 | component_exists | ✅ 已证实 | 原理图有 LDO1（ME6211C33M5G-N） |
| c02 | component_attr | ✅ 已证实 | LDO1.manufacturer = MICRONE(南京微盟)（属性来源见快照 28 项） |
| c03 | component_attr | ✅ 已证实 | LDO1.footprint = SOT-23-5（属性来源见快照 28 项） |
| c04 | component_attr | ✅ 已证实 | LDO1.part_name = ME6211C33M5G-N（属性来源见快照 28 项） |
| c05 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 1 → +5V |
| c06 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 3 → +5V |
| c07 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 5 → 3V3 |
| c08 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 2 → GND |
| c09 | pin_name | ✅ 已证实 | 符号引脚：LDO1.1 = VIN |
| c10 | pin_name | ✅ 已证实 | 符号引脚：LDO1.5 = VOUT |
| c11 | connection | ✅ 已证实 | PCB 焊盘连接：C1 焊盘 2 → +5V |
| c12 | connection | ✅ 已证实 | PCB 焊盘连接：C1 焊盘 1 → GND |
| c13 | connection | ✅ 已证实 | PCB 焊盘连接：C2 焊盘 2 → +5V |
| c14 | connection | ✅ 已证实 | PCB 焊盘连接：C2 焊盘 1 → GND |
| c15 | component_attr | ✅ 已证实 | C2.value = 100nF（属性来源见快照 24 项） |
| c16 | connection | ✅ 已证实 | PCB 焊盘连接：C3 焊盘 2 → 3V3 |
| c17 | connection | ✅ 已证实 | PCB 焊盘连接：C3 焊盘 1 → GND |
| c18 | component_attr | ✅ 已证实 | C3.part_name = 1uF ±10% 10V（属性来源见快照 24 项） |
| c19 | connection | ✅ 已证实 | PCB 焊盘连接：C4 焊盘 2 → 3V3 |
| c20 | connection | ✅ 已证实 | PCB 焊盘连接：C7 焊盘 2 → 3V3 |
| c21 | connection | ✅ 已证实 | PCB 焊盘连接：C8 焊盘 2 → 3V3 |
| c22 | connection | ✅ 已证实 | PCB 焊盘连接：C12 焊盘 2 → 3V3 |
| c23 | connection | ✅ 已证实 | PCB 焊盘连接：C13 焊盘 2 → 3V3 |
| c24 | connection | ✅ 已证实 | PCB 焊盘连接：C14 焊盘 2 → 3V3 |
| c25 | connection | ✅ 已证实 | PCB 焊盘连接：C16 焊盘 2 → $1N5874 |
| c26 | connection | ✅ 已证实 | PCB 焊盘连接：C16 焊盘 1 → GND |
| c27 | connection | ✅ 已证实 | PCB 焊盘连接：C15 焊盘 2 → NRST |
| c28 | connection | ✅ 已证实 | PCB 焊盘连接：C15 焊盘 1 → GND |
| c29 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c30 | component_exists | ✅ 已证实 | 原理图有 U1（R7FA6E2BB3CNE#BA0） |
| c31 | component_attr | ✅ 已证实 | U1.manufacturer = RENESAS(瑞萨)/IDT（属性来源见快照 17 项） |
| c32 | component_attr | ✅ 已证实 | U1.footprint = HWQFN-48(7x7)（属性来源见快照 17 项） |
| c33 | component_attr | ✅ 已证实 | U1.part_name = R7FA6E2BB3CNE#BA0（属性来源见快照 17 项） |
| c34 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 9 → 3V3 |
| c35 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 30 → 3V3 |
| c36 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 42 → 3V3 |
| c37 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 16 → 3V3 |
| c38 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 6 → GND |
| c39 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 31 → GND |
| c40 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 49 → GND |
| c41 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 3 → $1N5874 |
| c42 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 12 → USB_VBUS |
| c43 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 20 → MD |
| c44 | pin_name | ✅ 已证实 | 符号引脚：U1.19 = RES |
| c45 | pin_name | ✅ 已证实 | 符号引脚：U1.20 = P201/MD |
| c46 | pin_name | ✅ 已证实 | 符号引脚：U1.24 = P300/SWCLK |
| c47 | pin_name | ✅ 已证实 | 符号引脚：U1.25 = P108/SWDIO |
| c48 | pin_name | ✅ 已证实 | 符号引脚：U1.14 = P815/USB_DM |
| c49 | pin_name | ✅ 已证实 | 符号引脚：U1.15 = P814/USB_DP |
| c50 | component_exists | ✅ 已证实 | 原理图有 USB1（TYPE-C 16PIN 2MD(073)） |
| c51 | component_attr | ✅ 已证实 | USB1.part_name = TYPE-C母座 16P 4脚插件带定位柱 不锈钢外壳 2次模顶（属性来源见快照 27 项） |
| c52 | component_attr | ✅ 已证实 | USB1.footprint = SMD（属性来源见快照 27 项） |
| c53 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 2 → +5V |
| c54 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 11 → +5V |
| c55 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 5 → P815_USB_DM |
| c56 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 7 → P815_USB_DM |
| c57 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 6 → P814_USB_DP |
| c58 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 8 → P814_USB_DP |
| c59 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 4 → $1N2270 |
| c60 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 10 → $1N2258 |
| c61 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 1 → GND |
| c62 | pin_name | ✅ 已证实 | 符号引脚：USB1.2 = VBUS |
| c63 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 14 → P815_USB_DM |
| c64 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 15 → P814_USB_DP |
| c65 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 1 → USB_VBUS |
| c66 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 2 → +5V |
| c67 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 2 → USB_VBUS |
| c68 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 1 → GND |
| c69 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 1 → $1N2258 |
| c70 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 2 → GND |
| c71 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 1 → $1N2270 |
| c72 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 2 → GND |
| c73 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c74 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c75 | component_exists | ✅ 已证实 | 原理图有 X1（X321532768KGD2SI） |
| c76 | component_attr | ✅ 已证实 | X1.value = 32.768kHz（属性来源见快照 26 项） |
| c77 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 1 → XCIN |
| c78 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 2 → XOUT |
| c79 | connection | ✅ 已证实 | PCB 焊盘连接：C5 焊盘 2 → XCIN |
| c80 | connection | ✅ 已证实 | PCB 焊盘连接：C5 焊盘 1 → GND |
| c81 | connection | ✅ 已证实 | PCB 焊盘连接：C6 焊盘 2 → XOUT |
| c82 | connection | ✅ 已证实 | PCB 焊盘连接：C6 焊盘 1 → GND |
| c83 | component_attr | ✅ 已证实 | C5.value = 12pF（属性来源见快照 24 项） |
| c84 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c85 | component_exists | ✅ 已证实 | 原理图有 X2（XL2SI-111-20M） |
| c86 | component_attr | ✅ 已证实 | X2.value = 20MHz（属性来源见快照 26 项） |
| c87 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 1 → P213 |
| c88 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 3 → P212 |
| c89 | connection | ✅ 已证实 | PCB 焊盘连接：C10 焊盘 2 → P213 |
| c90 | connection | ✅ 已证实 | PCB 焊盘连接：C10 焊盘 1 → GND |
| c91 | connection | ✅ 已证实 | PCB 焊盘连接：C11 焊盘 2 → P212 |
| c92 | connection | ✅ 已证实 | PCB 焊盘连接：C11 焊盘 1 → GND |
| c93 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c94 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 4 → XCIN |
| c95 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 5 → XOUT |
| c96 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 24 → SWCLK |
| c97 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 25 → SWDIO |
| c98 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 2 → SWCLK |
| c99 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 3 → SWDIO |
| c100 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 2 → NRST |
| c101 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 1 → GND |
| c102 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 1 → NRST |
| c103 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 2 → 3V3 |
| c104 | component_attr | ✅ 已证实 | R7.value = 4.7kΩ（属性来源见快照 27 项） |
| c105 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 12 → USB_VBUS |
| c106 | connection | ✅ 已证实 | PCB 焊盘连接：H3 焊盘 1 → 3V3 |
| c107 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 2 → $1N2980 |
| c108 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 2 → MD |
| c109 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 1 → $1N2980 |
| c110 | component_attr | ✅ 已证实 | R8.value = 10kΩ（属性来源见快照 27 项） |
| c111 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 2 → $1N2278 |
| c112 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 2 → $1N2281 |
| c113 | connection | ✅ 已证实 | PCB 焊盘连接：R3 焊盘 1 → $1N2278 |
| c114 | connection | ✅ 已证实 | PCB 焊盘连接：R3 焊盘 2 → 3V3 |
| c115 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 1 → $1N2281 |
| c116 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 2 → P402 |
| c117 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c118 | count | ✅ 已证实 | components = 35 |
| c119 | count | ✅ 已证实 | tracks = 677 |

## 没查什么

本报告只核讲解断言与工程文件是否一致。电路功能、镜像、极性电气方向、封装与实物、耐压、外壳配合、实时库存都没查；几何间距与短路请跑嘉立创EDA原生 DRC。

## 模型讲解原文

LDO1 是板上的稳压器件，型号为 ME6211C33M5G-N，封装为 SOT-23-5，厂商为 MICRONE (南京微盟) [c02][c03][c04]。它的 1 脚与 3 脚都接在 +5V 网络上，5 脚接 3V3，2 脚接 GND [c05][c06][c07][c08]；1 脚名为 VIN，5 脚名为 VOUT [c09][c10]。C1 与 C2 跨接在 +5V 与 GND 之间，其中 C2 的值为 100nF [c11][c12][c13][c14][c15]。C3、C4、C7、C8、C12、C13、C14 的 2 脚都接 3V3 [c16][c19][c20][c21][c22][c23][c24]；C3 的型号描述为 1uF ±10% 10V [c18]。C16 的 2 脚接网络 $1N5874、1 脚接 GND，C15 的 2 脚接 NRST、1 脚接 GND [c25][c26][c27][c28]。讲解包中 C1 的 part 字段为空，因此无法确认它的容值与厂商。从网络归属看，+5V 网络上接着 USB1 的 2、11 脚，LDO1 的 1、3 脚，以及 C1、C2 的 2 脚 [c53][c54][c05][c06][c11][c13]；3V3 网络上接着 LDO1 的 5 脚、U1 的 9、16、30、42 脚和多只电容的 2 脚 [c07][c34][c35][c36][c37][c16][c19]；GND 则是板上多个器件共用的地网络 [c08][c38][c39][c40]。推断：C1、C2 位于 LDO1 的输入侧，C3、C4 位于 3V3 侧，推测它们分别充当输入端与输出端的去耦电容 [c29]。
U1 的型号为 R7FA6E2BB3CNE#BA0，厂商为 RENESAS (瑞萨)/IDT，封装为 HWQFN-48 (7x7) [c31][c32][c33]。它的 9、16、30、42 脚接 3V3 [c34][c35][c36][c37]，6、31、49 脚接 GND [c38][c39][c40]；3 脚接 $1N5874，与 C16 同网 [c41]，12 脚接 USB_VBUS [c42]，20 脚接 MD [c43]。19 脚名为 RES，24 脚名为 P300/SWCLK，25 脚名为 P108/SWDIO [c44][c46][c47]；14 脚名为 P815/USB_DM，15 脚名为 P814/USB_DP [c48][c49]。
USB1 是 TYPE-C 16PIN 母座，封装为 SMD [c51][c52]。它的 2 脚与 11 脚接 +5V [c53][c54]，1 脚接 GND [c61]，2 脚名为 VBUS [c62]；5 脚与 7 脚接 P815_USB_DM，6 脚与 8 脚接 P814_USB_DP [c55][c56][c57][c58]，4 脚接 $1N2270，10 脚接 $1N2258 [c59][c60]。U1 的 14、15 脚分别接 P815_USB_DM 与 P814_USB_DP [c63][c64]。R2 的 1 脚接 USB_VBUS、2 脚接 +5V，R5 的 2 脚接 USB_VBUS、1 脚接 GND [c65][c66][c67][c68]。从网络归属看，U1 的 12 脚、R2 的 1 脚、R5 的 2 脚和 H2 的 12 脚同处 USB_VBUS 网络 [c42][c65][c67][c105]。推断：R1 与 R6 分别从 $1N2258、$1N2270 接到 GND，推测二者为 Type-C 的 CC 下拉电阻 [c73]；R2 与 R5 跨接在 USB_VBUS 上，推测构成给 U1 的 12 脚的 VBUS 检测分压 [c74]。
X1 的值为 32.768kHz，1 脚接 XCIN、2 脚接 XOUT [c76][c77][c78]；C5 的 2 脚接 XCIN，C6 的 2 脚接 XOUT [c79][c81]，C5 的值为 12pF [c83]。X2 的值为 20MHz，1 脚接 P213、3 脚接 P212 [c86][c87][c88]；C10 的 2 脚接 P213，C11 的 2 脚接 P212 [c89][c91]。推断：X1 与 C5、C6 构成 32.768kHz 晶振电路，X2 与 C10、C11 构成 20MHz 晶振电路 [c84][c93]。U1 的 4、5 脚分别接 XCIN、XOUT，与 X1 的两个脚一一对应 [c94][c95]；C10、C11 的 1 脚都接 GND [c90][c92]。U1 与 H1 均接出 SWCLK、SWDIO [c96][c97][c98][c99]。SW1 的 1 脚接 GND、2 脚接 NRST [c99][c100]，R7 的 1 脚接 NRST、2 脚接 3V3 [c102][c103]，R7 的值为 4.7kΩ [c104]。
H2 的 12 脚接 USB_VBUS，H3 的 1 脚接 3V3，H4 的 2 脚接 $1N2980 [c105][c106][c107]；R8 的 2 脚接 MD [c108]，R8 的值为 10kΩ [c110]。LED1 与 LED2 的 2 脚分别接 $1N2278、$1N2281 [c111][c112]，R3 与 R4 分别接在这两个网络上 [c113][c115]，它们的另一端分别接 3V3 与 P402 [c114][c116]；推断：R3、R4 串在 3V3 与 LED 之间，推测为 LED 的限流电阻 [c117]。全板共 35 个器件位号、677 条走线 [c118][c119]。另需说明：讲解包只解析了器件最多的一页原理图，跨页网络未合并，本讲解仅覆盖该页的 35 个位号 [c118]。
