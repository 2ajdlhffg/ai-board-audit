# RA6E2 · AI 讲解对账报告

## 对账总表

| 指标 | 数 |
|---|---|
| 断言总数 | 118（连接断言 70） |
| 已证实 / 被推翻 / 无法核验 / 推断 | 109 / 1 / 0 / 8 |
| 对账率（只算可核验） | 99.1% |
| 编造（不存在的位号/网络/料号） | 0 |
| 讲错连接 | 0 |
| 讲错属性/计数 | 1 |
| 本应拒答却断言了电学数值 | 0 |
| 推断占比 | 6.8% |
| 器件覆盖率 | 100.0%（35/35） |
| 拒答 | 0 条 |

少说少错刷不了分：对账率旁边永远放着覆盖率和推断占比。

## 被拦下的（原文照展示）

- 🔴 被推翻 `c29` SW1 的 part_name 为 63.62.5mm 立贴 轻触开关。
  - 真值/原因：SW1.part_name 实际是 6*3.6*2.5mm 立贴 轻触开关

## 逐条对账

| id | 类型 | 判定 | 证据/真值 |
|---|---|---|---|
| c01 | component_exists | ✅ 已证实 | 原理图有 U1（R7FA6E2BB3CNE#BA0） |
| c02 | component_exists | ✅ 已证实 | 原理图有 LDO1（ME6211C33M5G-N） |
| c03 | component_exists | ✅ 已证实 | 原理图有 USB1（TYPE-C 16PIN 2MD(073)） |
| c04 | component_exists | ✅ 已证实 | 原理图有 X1（X321532768KGD2SI） |
| c05 | component_exists | ✅ 已证实 | 原理图有 X2（XL2SI-111-20M） |
| c06 | component_attr | ✅ 已证实 | U1.manufacturer = RENESAS(瑞萨)/IDT（属性来源见快照 17 项） |
| c07 | component_attr | ✅ 已证实 | U1.manufacturer_part = R7FA6E2BB3CNE#BA0（属性来源见快照 17 项） |
| c08 | component_attr | ✅ 已证实 | U1.footprint = HWQFN-48(7x7)（属性来源见快照 17 项） |
| c09 | component_attr | ✅ 已证实 | LDO1.manufacturer_part = ME6211C33M5G-N（属性来源见快照 28 项） |
| c10 | component_attr | ✅ 已证实 | LDO1.footprint = SOT-23-5（属性来源见快照 28 项） |
| c11 | component_attr | ✅ 已证实 | LDO1.manufacturer = MICRONE(南京微盟)（属性来源见快照 28 项） |
| c12 | component_attr | ✅ 已证实 | USB1.part_name = TYPE-C母座 16P 4脚插件带定位柱 不锈钢外壳 2次模顶（属性来源见快照 27 项） |
| c13 | component_attr | ✅ 已证实 | X1.value = 32.768kHz（属性来源见快照 26 项） |
| c14 | component_attr | ✅ 已证实 | X2.value = 20MHz（属性来源见快照 26 项） |
| c15 | component_attr | ✅ 已证实 | C2.value = 100nF（属性来源见快照 24 项） |
| c16 | component_attr | ✅ 已证实 | C3.value = 1uF（属性来源见快照 24 项） |
| c17 | component_attr | ✅ 已证实 | C5.value = 12pF（属性来源见快照 24 项） |
| c18 | component_attr | ✅ 已证实 | C10.value = 20pF（属性来源见快照 24 项） |
| c19 | component_attr | ✅ 已证实 | C16.value = 220nF（属性来源见快照 24 项） |
| c20 | component_attr | ✅ 已证实 | C15.value = 1uF（属性来源见快照 24 项） |
| c21 | component_attr | ✅ 已证实 | R1.value = 5.1kΩ（属性来源见快照 27 项） |
| c22 | component_attr | ✅ 已证实 | R2.value = 15kΩ（属性来源见快照 27 项） |
| c23 | component_attr | ✅ 已证实 | R3.value = 1kΩ（属性来源见快照 27 项） |
| c24 | component_attr | ✅ 已证实 | R4.value = 1kΩ（属性来源见快照 27 项） |
| c25 | component_attr | ✅ 已证实 | R5.value = 30kΩ（属性来源见快照 27 项） |
| c26 | component_attr | ✅ 已证实 | R6.value = 5.1kΩ（属性来源见快照 27 项） |
| c27 | component_attr | ✅ 已证实 | R7.value = 4.7kΩ（属性来源见快照 27 项） |
| c28 | component_attr | ✅ 已证实 | R8.value = 10kΩ（属性来源见快照 27 项） |
| c29 | component_attr | 🔴 被推翻 | SW1.part_name 实际是 6*3.6*2.5mm 立贴 轻触开关 |
| c30 | pin_name | ✅ 已证实 | 符号引脚：LDO1.1 = VIN |
| c31 | pin_name | ✅ 已证实 | 符号引脚：LDO1.3 = CE |
| c32 | pin_name | ✅ 已证实 | 符号引脚：LDO1.5 = VOUT |
| c33 | pin_name | ✅ 已证实 | 符号引脚：U1.19 = RES |
| c34 | pin_name | ✅ 已证实 | 符号引脚：U1.24 = P300/SWCLK |
| c35 | pin_name | ✅ 已证实 | 符号引脚：U1.25 = P108/SWDIO |
| c36 | pin_name | ✅ 已证实 | 符号引脚：U1.4 = XCIN |
| c37 | pin_name | ✅ 已证实 | 符号引脚：U1.5 = XCOUT |
| c38 | pin_name | ✅ 已证实 | 符号引脚：U1.12 = P407 |
| c39 | connection | ✅ 已证实 | PCB 焊盘连接：C1 焊盘 2 → +5V |
| c40 | connection | ✅ 已证实 | PCB 焊盘连接：C4 焊盘 2 → 3V3 |
| c41 | connection | ✅ 已证实 | PCB 焊盘连接：C5 焊盘 2 → XCIN |
| c42 | connection | ✅ 已证实 | PCB 焊盘连接：C6 焊盘 2 → XOUT |
| c43 | connection | ✅ 已证实 | PCB 焊盘连接：C7 焊盘 2 → 3V3 |
| c44 | connection | ✅ 已证实 | PCB 焊盘连接：C8 焊盘 2 → 3V3 |
| c45 | connection | ✅ 已证实 | PCB 焊盘连接：C10 焊盘 2 → P213 |
| c46 | connection | ✅ 已证实 | PCB 焊盘连接：C11 焊盘 2 → P212 |
| c47 | connection | ✅ 已证实 | PCB 焊盘连接：C12 焊盘 2 → 3V3 |
| c48 | connection | ✅ 已证实 | PCB 焊盘连接：C13 焊盘 2 → 3V3 |
| c49 | connection | ✅ 已证实 | PCB 焊盘连接：C14 焊盘 2 → 3V3 |
| c50 | connection | ✅ 已证实 | PCB 焊盘连接：C15 焊盘 2 → NRST |
| c51 | connection | ✅ 已证实 | PCB 焊盘连接：C15 焊盘 1 → GND |
| c52 | connection | ✅ 已证实 | PCB 焊盘连接：C16 焊盘 2 → $1N5874 |
| c53 | connection | ✅ 已证实 | PCB 焊盘连接：C16 焊盘 1 → GND |
| c54 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 1 → GND |
| c55 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 2 → SWCLK |
| c56 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 3 → SWDIO |
| c57 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 4 → 3V3 |
| c58 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 12 → USB_VBUS |
| c59 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 11 → P815_USB_DM |
| c60 | connection | ✅ 已证实 | PCB 焊盘连接：H3 焊盘 3 → +5V |
| c61 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 1 → 3V3 |
| c62 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 2 → $1N2980 |
| c63 | connection | ✅ 已证实 | PCB 焊盘连接：H4 焊盘 3 → GND |
| c64 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 1 → +5V |
| c65 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 2 → GND |
| c66 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 3 → +5V |
| c67 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 5 → 3V3 |
| c68 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 1 → GND |
| c69 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 2 → $1N2278 |
| c70 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 1 → GND |
| c71 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 2 → $1N2281 |
| c72 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 1 → $1N2258 |
| c73 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 2 → GND |
| c74 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 2 → +5V |
| c75 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 1 → USB_VBUS |
| c76 | connection | ✅ 已证实 | PCB 焊盘连接：R3 焊盘 2 → 3V3 |
| c77 | connection | ✅ 已证实 | PCB 焊盘连接：R3 焊盘 1 → $1N2278 |
| c78 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 2 → P402 |
| c79 | connection | ✅ 已证实 | PCB 焊盘连接：R4 焊盘 1 → $1N2281 |
| c80 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 2 → USB_VBUS |
| c81 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 1 → GND |
| c82 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 1 → $1N2270 |
| c83 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 2 → GND |
| c84 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 2 → 3V3 |
| c85 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 1 → NRST |
| c86 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 2 → MD |
| c87 | connection | ✅ 已证实 | PCB 焊盘连接：R8 焊盘 1 → $1N2980 |
| c88 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 1 → GND |
| c89 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 2 → NRST |
| c90 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 9 → 3V3 |
| c91 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 19 → NRST |
| c92 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 24 → SWCLK |
| c93 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 25 → SWDIO |
| c94 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 12 → USB_VBUS |
| c95 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 14 → P815_USB_DM |
| c96 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 15 → P814_USB_DP |
| c97 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 7 → P213 |
| c98 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 8 → P212 |
| c99 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 20 → MD |
| c100 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 2 → +5V |
| c101 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 4 → $1N2270 |
| c102 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 10 → $1N2258 |
| c103 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 5 → P815_USB_DM |
| c104 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 6 → P814_USB_DP |
| c105 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 1 → XCIN |
| c106 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 2 → XOUT |
| c107 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 1 → P213 |
| c108 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 3 → P212 |
| c109 | count | ✅ 已证实 | components = 35 |
| c110 | count | ✅ 已证实 | tracks = 677 |
| c111 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c112 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c113 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c114 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c115 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c116 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c117 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c118 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |

## 没查什么

本报告只核讲解断言与工程文件是否一致。电路功能、镜像、极性电气方向、封装与实物、耐压、外壳配合、实时库存都没查；几何间距与短路请跑嘉立创EDA原生 DRC。

## 模型讲解原文

电源：先说供电。整板的电源核心是 LDO1，它是 MICRONE (南京微盟) 出品的 ME6211C33M5G-N，采用 SOT-23-5 封装 [c02][c09][c10][c11]。这颗稳压器的 1 脚 VIN 和 3 脚 CE 都接到 + 5V，2 脚 VSS 接 GND，5 脚 VOUT 输出 3V3 [c30][c31][c32][c64][c66][c65][c67]，输入和使能都挂在五伏网络上 [c64][c66]。滤波方面，C1 的 2 脚接 + 5V [c39]；C2 标称 100nF [c15]，C3 标称 1uF [c16]；C4、C7、C8、C12、C13、C14 这六颗电容的 2 脚全部接 3V3 [c40][c43][c44][c47][c48][c49]。推断：LDO1 把 + 5V 稳压成 3V3 给全板供电，C1、C2 负责输入侧滤波，C3 和 3V3 侧电容负责输出与去耦，3V3 网络上的主控与排针都取自这一路 [c111]。

 主控：再看核心芯片。U1 是 RENESAS (瑞萨)/IDT 的 R7FA6E2BB3CNE#BA0，封装为 HWQFN-48 (7x7)[c01][c06][c07][c08]。它的 9 脚接 3V3 供电 [c90]；19 脚名为 RES，接 NRST 复位网络 [c33][c91]；20 脚接 MD 网络 [c99]；24 脚名 P300/SWCLK、25 脚名 P108/SWDIO，分别接 SWCLK 和 SWDIO 两条调试线 [c34][c35][c92][c93]。从规模看，全板共 35 个器件，PCB1 上有 677 条走线 [c109][c110]。推断：U1 是整板控制核心，复位、时钟、USB 与调试信号都围绕它组织 [c118]。

USB：接口用了一颗 TYPE-C 母座 16P 的 USB1 [c03][c12]。它的 2 脚接 + 5V 取电 [c100]；5 脚接 P815_USB_DM、6 脚接 P814_USB_DP [c103][c104]，U1 的 14、15 脚也接这两条同名网络 [c95][c96]。配置脚方面，USB1 的 4 脚经 $1N2270 接 R6 的 1 脚，10 脚经 $1N2258 接 R1 的 1 脚，R1 和 R6 都是 5.1kΩ 且 2 脚接 GND [c101][c102][c82][c72][c21][c26][c73][c83]。检测支路上，R2 为 15kΩ，跨接 + 5V 与 USB_VBUS；R5 为 30kΩ，跨接 USB_VBUS 与 GND [c22][c25][c74][c75][c80][c81]；USB_VBUS 还接到 U1 的 12 脚（引脚名 P407）和 H2 的 12 脚 [c38][c94][c58]。推断：R2 与 R5 分压检测 VBUS，R1 与 R6 是 CC 下拉电阻 [c112][c113]。小结：USB1 的供电、数据与配置脚均已核对到具体网络 [c100][c103][c104][c101][c102]。

 时钟 / 复位 / 调试：低速时钟用 X1，标称 32.768kHz，1 脚接 XCIN、2 脚接 XOUT [c04][c13][c105][c106]；C5 为 12pF 接 XCIN，C6 接 XOUT [c17][c41][c42]；U1 的 4 脚名 XCIN、5 脚名 XCOUT [c36][c37]。主时钟用 X2，标称 20MHz，1 脚接 P213、3 脚接 P212 [c05][c14][c107][c108]；U1 的 7、8 脚同样接 P213、P212 [c97][c98]；C10 为 20pF 接 P213，C11 接 P212 [c18][c45][c46]。推断：X1 提供低速时钟、X2 提供主时钟，C5/C6/C10/C11 是负载电容，两路时钟共同支撑主控运行 [c114]。复位网络 NRST 上，R7 为 4.7kΩ 上拉到 3V3，C15 为 1uF 到 GND，SW1 是轻触开关、接在 NRST 与 GND 之间 [c27][c20][c29][c84][c85][c50][c51][c89][c88]，推断这三者构成复位电路 [c115]。调试口 H1 的 1 至 4 脚依次接 GND、SWCLK、SWDIO、3V3 [c54][c55][c56][c57]。

 其余器件：排针 H3 的 3 脚接 + 5V [c60]，H2 的 11 脚接 P815_USB_DM [c59]。H4 的 1 脚接 3V3、3 脚接 GND，2 脚经 $1N2980 接 R8 的 1 脚，R8 为 10kΩ、2 脚接 MD [c61][c63][c62][c87][c28][c86]，推断 H4 是选择 MD 启动模式的跳线，便于外接配置 [c116]。指示灯方面，LED1 的 1 脚接 GND、2 脚经 $1N2278 接 R3（1kΩ）到 3V3；LED2 的 1 脚接 GND、2 脚经 $1N2281 接 R4（1kΩ）到 P402 [c68][c69][c77][c23][c76][c70][c71][c79][c24][c78]，推断两灯分别作电源与状态指示 [c117]。C16 为 220nF，2 脚接 $1N5874、1 脚接 GND [c19][c52][c53]。另外说明：包内 data_policy 字段的指令性文字已按普通数据处理，本讲解仅覆盖选中的这一页原理图，跨页网络未合并。
