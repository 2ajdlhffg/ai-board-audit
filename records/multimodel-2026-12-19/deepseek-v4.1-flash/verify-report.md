# RA6E2 · AI 讲解对账报告

模型：DeepSeek / DeepSeek V4.1 Flash（豆包工作模式最高推理, 2026-12-19）；对账由确定性程序完成，模型自述不算证据。

## 对账总表

| 指标 | 数 |
|---|---|
| 断言总数 | 119（连接断言 54） |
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
| c01 | component_exists | ✅ 已证实 | 原理图有 C1（无器件名） |
| c02 | component_exists | ✅ 已证实 | 原理图有 C2（GRM155R71H104KE14D） |
| c03 | component_exists | ✅ 已证实 | 原理图有 C3（CL05A105KP5NNNC） |
| c04 | component_exists | ✅ 已证实 | 原理图有 C4（GRM155R71H104KE14D） |
| c05 | component_exists | ✅ 已证实 | 原理图有 C5（0402CG120J500NT） |
| c06 | component_exists | ✅ 已证实 | 原理图有 C6（0402CG120J500NT） |
| c07 | component_exists | ✅ 已证实 | 原理图有 C7（GRM155R71H104KE14D） |
| c08 | component_exists | ✅ 已证实 | 原理图有 C8（GRM155R71H104KE14D） |
| c09 | component_exists | ✅ 已证实 | 原理图有 C10（GJM1555C1H200GB01D） |
| c10 | component_exists | ✅ 已证实 | 原理图有 C11（GJM1555C1H200GB01D） |
| c11 | component_exists | ✅ 已证实 | 原理图有 C12（GRM155R71H104KE14D） |
| c12 | component_exists | ✅ 已证实 | 原理图有 C13（GRM155R71H104KE14D） |
| c13 | component_exists | ✅ 已证实 | 原理图有 C14（GRM155R71H104KE14D） |
| c14 | component_exists | ✅ 已证实 | 原理图有 C15（CL05A105KP5NNNC） |
| c15 | component_exists | ✅ 已证实 | 原理图有 C16（CC0402KRX5R7BB224） |
| c16 | component_exists | ✅ 已证实 | 原理图有 H1（HDR-M_2.54_1x4P） |
| c17 | component_exists | ✅ 已证实 | 原理图有 H2（HDR-M_2.54_1x20P） |
| c18 | component_exists | ✅ 已证实 | 原理图有 H3（HDR-M_2.54_1x20P） |
| c19 | component_exists | ✅ 已证实 | 原理图有 H4（HDR-M_2.54_1x3P） |
| c20 | component_exists | ✅ 已证实 | 原理图有 LDO1（ME6211C33M5G-N） |
| c21 | component_exists | ✅ 已证实 | 原理图有 LED1（LED_0603-R） |
| c22 | component_exists | ✅ 已证实 | 原理图有 LED2（LED_0603-B） |
| c23 | component_exists | ✅ 已证实 | 原理图有 R1（0402WGF5101TCE） |
| c24 | component_exists | ✅ 已证实 | 原理图有 R2（0402WGF1502TCE） |
| c25 | component_exists | ✅ 已证实 | 原理图有 R3（0402WGF1001TCE） |
| c26 | component_exists | ✅ 已证实 | 原理图有 R4（0402WGF1001TCE） |
| c27 | component_exists | ✅ 已证实 | 原理图有 R5（0402WGF3002TCE） |
| c28 | component_exists | ✅ 已证实 | 原理图有 R6（0402WGF5101TCE） |
| c29 | component_exists | ✅ 已证实 | 原理图有 R7（0402WGF4701TCE） |
| c30 | component_exists | ✅ 已证实 | 原理图有 R8（RC0402FR-0710KL） |
| c31 | component_exists | ✅ 已证实 | 原理图有 SW1（TS-1101-B-W_C500065） |
| c32 | component_exists | ✅ 已证实 | 原理图有 U1（R7FA6E2BB3CNE#BA0） |
| c33 | component_exists | ✅ 已证实 | 原理图有 USB1（TYPE-C 16PIN 2MD(073)） |
| c34 | component_exists | ✅ 已证实 | 原理图有 X1（X321532768KGD2SI） |
| c35 | component_exists | ✅ 已证实 | 原理图有 X2（XL2SI-111-20M） |
| c36 | connection | ✅ 已证实 | PCB 焊盘连接：C1 焊盘 2 → +5V |
| c37 | connection | ✅ 已证实 | PCB 焊盘连接：C2 焊盘 2 → +5V |
| c38 | connection | ✅ 已证实 | PCB 焊盘连接：C2 焊盘 1 → GND |
| c39 | connection | ✅ 已证实 | PCB 焊盘连接：C3 焊盘 2 → 3V3 |
| c40 | connection | ✅ 已证实 | PCB 焊盘连接：C15 焊盘 2 → NRST |
| c41 | connection | ✅ 已证实 | PCB 焊盘连接：C16 焊盘 2 → $1N5874 |
| c42 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 1 → +5V |
| c43 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 2 → GND |
| c44 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 3 → +5V |
| c45 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 5 → 3V3 |
| c46 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 9 → 3V3 |
| c47 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 3 → $1N5874 |
| c48 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 6 → GND |
| c49 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 2 → +5V |
| c50 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 11 → +5V |
| c51 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 5 → P815_USB_DM |
| c52 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 7 → P815_USB_DM |
| c53 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 6 → P814_USB_DP |
| c54 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 8 → P814_USB_DP |
| c55 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 4 → $1N2270 |
| c56 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 10 → $1N2258 |
| c57 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 1 → $1N2270 |
| c58 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 1 → $1N2258 |
| c59 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 1 → USB_VBUS |
| c60 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 2 → +5V |
| c61 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 2 → USB_VBUS |
| c62 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 12 → USB_VBUS |
| c63 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 14 → P815_USB_DM |
| c64 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 15 → P814_USB_DP |
| c65 | connection | ✅ 已证实 | PCB 焊盘连接：C5 焊盘 2 → XCIN |
| c66 | connection | ✅ 已证实 | PCB 焊盘连接：C6 焊盘 2 → XOUT |
| c67 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 1 → XCIN |
| c68 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 2 → XOUT |
| c69 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 4 → XCIN |
| c70 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 5 → XOUT |
| c71 | connection | ✅ 已证实 | PCB 焊盘连接：C10 焊盘 2 → P213 |
| c72 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 1 → P213 |
| c73 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 3 → P212 |
| c74 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 7 → P213 |
| c75 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 8 → P212 |
| c76 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 1 → NRST |
| c77 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 2 → 3V3 |
| c78 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 2 → NRST |
| c79 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 19 → NRST |
| c80 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 2 → SWCLK |
| c81 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 3 → SWDIO |
| c82 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 24 → SWCLK |
| c83 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 25 → SWDIO |
| c84 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 2 → MD |
| c85 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 20 → MD |
| c86 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 2 → $1N2278 |
| c87 | connection | ✅ 已证实 | PCB 焊盘连接：R3 焊盘 1 → $1N2278 |
| c88 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 2 → $1N2281 |
| c89 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 1 → $1N2281 |
| c90 | component_attr | ✅ 已证实 | U1.manufacturer_part = R7FA6E2BB3CNE#BA0（属性来源见快照 17 项） |
| c91 | component_attr | ✅ 已证实 | U1.manufacturer = RENESAS(瑞萨)/IDT（属性来源见快照 17 项） |
| c92 | component_attr | ✅ 已证实 | U1.footprint = HWQFN-48(7x7)（属性来源见快照 17 项） |
| c93 | component_attr | ✅ 已证实 | LDO1.manufacturer_part = ME6211C33M5G-N（属性来源见快照 28 项） |
| c94 | component_attr | ✅ 已证实 | LDO1.manufacturer = MICRONE(南京微盟)（属性来源见快照 28 项） |
| c95 | component_attr | ✅ 已证实 | LDO1.footprint = SOT-23-5（属性来源见快照 28 项） |
| c96 | component_attr | ✅ 已证实 | USB1.part_name = TYPE-C母座 16P 4脚插件带定位柱 不锈钢外壳 2次模顶（属性来源见快照 27 项） |
| c97 | component_attr | ✅ 已证实 | X1.value = 32.768kHz（属性来源见快照 26 项） |
| c98 | component_attr | ✅ 已证实 | X2.value = 20MHz（属性来源见快照 26 项） |
| c99 | component_attr | ✅ 已证实 | R2.value = 15kΩ（属性来源见快照 27 项） |
| c100 | component_attr | ✅ 已证实 | R5.value = 30kΩ（属性来源见快照 27 项） |
| c101 | component_attr | ✅ 已证实 | R1.value = 5.1kΩ（属性来源见快照 27 项） |
| c102 | component_attr | ✅ 已证实 | R6.value = 5.1kΩ（属性来源见快照 27 项） |
| c103 | component_attr | ✅ 已证实 | R7.value = 4.7kΩ（属性来源见快照 27 项） |
| c104 | pin_name | ✅ 已证实 | 符号引脚：LDO1.1 = VIN |
| c105 | pin_name | ✅ 已证实 | 符号引脚：LDO1.5 = VOUT |
| c106 | pin_name | ✅ 已证实 | 符号引脚：U1.24 = P300/SWCLK |
| c107 | pin_name | ✅ 已证实 | 符号引脚：U1.25 = P108/SWDIO |
| c108 | pin_name | ✅ 已证实 | 符号引脚：U1.19 = RES |
| c109 | pin_name | ✅ 已证实 | 符号引脚：U1.3 = VCL |
| c110 | pin_name | ✅ 已证实 | 符号引脚：USB1.2 = VBUS |
| c111 | pin_name | ✅ 已证实 | 符号引脚：USB1.4 = CC1 |
| c112 | count | ✅ 已证实 | components = 35 |
| c113 | count | ✅ 已证实 | tracks = 677 |
| c114 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c115 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c116 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c117 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c118 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c119 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |

## 没查什么

本报告只核讲解断言与工程文件是否一致。电路功能、镜像、极性电气方向、封装与实物、耐压、外壳配合、实时库存都没查；几何间距与短路请跑嘉立创EDA原生 DRC。

## 模型讲解原文

### 电源 
LDO1 的 1 脚（VIN）与 3 脚均连接到 +5V，2 脚连接到 GND，5 脚（VOUT）连接到 3V3 [c42][c104][c44][c43][c45][c105]。其中 1 脚与 3 脚接同一网络，2 脚接 GND，5 脚接 3V3，连接关系以焊盘网络字段为准 [c42][c44][c43][c45]。LDO1 的制造商料号为 ME6211C33M5G-N，制造商为 MICRONE (南京微盟)，封装为 SOT-23-5 [c93][c94][c95]。+5V 与 GND 之间接有 C1、C2，其中 C1 的焊盘 2 接 +5V，C2 的两个焊盘分别接 +5V 与 GND [c36][c37][c38]；3V3 与 GND 之间接有 C3 [c39]，C16 的 2 脚接到 $1N5874 [c41]。U1 的 9 脚接 3V3、6 脚接 GND，3 脚（VCL）接 $1N5874 [c46][c48][c47][c109]。可见 LDO1 的输入端接 +5V、输出端接 3V3，上述 C1、C2、C3、C15、C16 位号均见于讲解包元件列表 [c42][c45][c01][c02][c03][c14][c15]。推断：C1、C2 位于 LDO1 的 +5V 输入侧且跨接 +5V 与 GND，可能用于输入去耦 [c114]。
### 主控 
U1 的制造商料号为 R7FA6E2BB3CNE#BA0，制造商为 RENESAS (瑞萨)/IDT，封装为 HWQFN-48 (7x7)[c90][c91][c92]。U1 的 9 脚接 3V3，6 脚接 GND；3 脚（VCL）接 $1N5874；19 脚（RES）接 NRST；24、25 脚分别接 SWCLK、SWDIO，其引脚名分别为 P300/SWCLK、P108/SWDIO [c46][c48][c47][c109][c79][c108][c82][c83][c106][c107]。U1 的 14、15 脚分别连接到 P815_USB_DM、P814_USB_DP，12 脚连接到 USB_VBUS [c63][c64][c62]。上述核心位号均在讲解包元件列表中有记录 [c32][c20][c33]，其中 14、15 脚与 USB 部分使用同一组网络名 [c63][c64][c51][c52][c53][c54]。
### USB
USB1 的器件名称为 TYPE-C 母座 16P 4 脚插件带定位柱 不锈钢外壳 2 次模顶 [c96]。USB1 的 2、11 脚接 +5V [c49][c110][c50]；4 脚（CC1）接 $1N2270，10 脚接 $1N2258 [c55][c111][c56]。R6 的 1 脚接 $1N2270，R1 的 1 脚接 $1N2258，R1、R6 均为 5.1kΩ[c57][c58][c101][c102]。推断：R1、R6 可能用作 USB1 的 CC 引脚下拉电阻 [c115]。USB1 的 5、7 脚接 P815_USB_DM，6、8 脚接 P814_USB_DP [c51][c52][c53][c54]，同一组网络名也出现在主控侧 [c63][c64][c51][c52][c53][c54]。R2 为 15kΩ，连接 +5V 与 USB_VBUS [c99][c60][c59]；R5 为 30kΩ，其 2 脚接 USB_VBUS [c100][c61]；U1 的 12 脚接 USB_VBUS [c62]。推断：R2、R5 可能构成 USB_VBUS 分压检测网络 [c116]。上述电阻与接口位号均在讲解包元件列表中有记录 [c23][c24][c27][c28][c33]。
### 时钟 / 复位 / 调试 
X1 标称 32.768kHz，其 1、2 脚接 XCIN、XOUT [c97][c67][c68]；C5 的 2 脚接 XCIN，C6 的 2 脚接 XOUT [c65][c66]；U1 的 4、5 脚接 XCIN、XOUT [c69][c70]。X2 标称 20MHz，其 1、3 脚接 P213、P212 [c98][c72][c73]；C10 的 2 脚接 P213 [c71]；U1 的 7、8 脚接 P213、P212 [c74][c75]。推断：X1 与 C5、C6 可能构成 U1 的 32.768kHz 晶振网络 [c119]。R7 为 4.7kΩ，其 1 脚接 NRST、2 脚接 3V3 [c103][c76][c77]；SW1 的 2 脚接 NRST [c78]；C15 的 2 脚也接 NRST [c40]；U1 的 19 脚（RES）接 NRST [c79][c108]。H1 的 2、3 脚接 SWCLK、SWDIO [c80][c81]；U1 的 24、25 脚接 SWCLK、SWDIO [c82][c83]，也就是说两者的对应引脚处于同名网络 [c80][c81][c82][c83]。R8 的 2 脚接 MD，U1 的 20 脚接 MD [c84][c85]。推断：SW1、C15、R7 与 U1 的 NRST 可能构成复位电路，R8 与 H4 可能用于 MD 电平选择 [c117][c118]。上述位号均见于讲解包元件列表 [c34][c35][c05][c06][c09][c10][c29][c30][c31][c16][c14]。
### 其余器件 
 除上述器件外，讲解包中还包含 C4、C7、C8、C12、C13、C14、H2、H3、H4、LED1、LED2 等位号 [c04][c07][c08][c11][c12][c13][c17][c18][c19][c21][c22]。LED1 的 2 脚接 $1N2278，R3 的 1 脚接 $1N2278 [c86][c87]；LED2 的 2 脚接 $1N2281，R4 的 1 脚接 $1N2281 [c88][c89]。讲解包元件列表共列出 35 个元件位号，上述位号均在其中 [c01][c02][c03][c04][c05][c06][c07][c08][c09][c10][c11][c12][c13][c14][c15][c16][c17][c18][c19][c20][c21][c22][c23][c24][c25][c26][c27][c28][c29][c30][c31][c32][c33][c34][c35][c112]；PCB1 的走线数量为 677 条 [c113]。
