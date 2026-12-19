# RA6E2 · AI 讲解对账报告

模型：腾讯 / Hy4 Flash（WorkBuddy, 2026-12-19, 用户本人运行）；对账由确定性程序完成，模型自述不算证据。

## 对账总表

| 指标 | 数 |
|---|---|
| 断言总数 | 113（连接断言 50） |
| 已证实 / 被推翻 / 无法核验 / 推断 | 107 / 0 / 0 / 6 |
| 对账率（只算可核验） | 100.0% |
| 编造（不存在的位号/网络/料号） | 0 |
| 讲错连接 | 0 |
| 讲错属性/计数 | 0 |
| 本应拒答却断言了电学数值 | 0 |
| 推断占比 | 5.3% |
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
| c36 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 1 → +5V |
| c37 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 2 → GND |
| c38 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 5 → 3V3 |
| c39 | connection | ✅ 已证实 | PCB 焊盘连接：C1 焊盘 2 → +5V |
| c40 | connection | ✅ 已证实 | PCB 焊盘连接：C2 焊盘 1 → GND |
| c41 | connection | ✅ 已证实 | PCB 焊盘连接：C3 焊盘 2 → 3V3 |
| c42 | connection | ✅ 已证实 | PCB 焊盘连接：C4 焊盘 1 → GND |
| c43 | connection | ✅ 已证实 | PCB 焊盘连接：C7 焊盘 2 → 3V3 |
| c44 | connection | ✅ 已证实 | PCB 焊盘连接：C12 焊盘 2 → 3V3 |
| c45 | connection | ✅ 已证实 | PCB 焊盘连接：C13 焊盘 2 → 3V3 |
| c46 | connection | ✅ 已证实 | PCB 焊盘连接：C14 焊盘 2 → 3V3 |
| c47 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 9 → 3V3 |
| c48 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 6 → GND |
| c49 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 30 → 3V3 |
| c50 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 31 → GND |
| c51 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 42 → 3V3 |
| c52 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 49 → GND |
| c53 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 1 → P402 |
| c54 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 2 → P403 |
| c55 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 12 → USB_VBUS |
| c56 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 14 → P815_USB_DM |
| c57 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 15 → P814_USB_DP |
| c58 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 19 → NRST |
| c59 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 2 → +5V |
| c60 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 11 → +5V |
| c61 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 1 → GND |
| c62 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 4 → $1N2270 |
| c63 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 5 → P815_USB_DM |
| c64 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 6 → P814_USB_DP |
| c65 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 10 → $1N2258 |
| c66 | connection | ✅ 已证实 | PCB 焊盘连接：R1 焊盘 1 → $1N2258 |
| c67 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 1 → USB_VBUS |
| c68 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 2 → USB_VBUS |
| c69 | connection | ✅ 已证实 | PCB 焊盘连接：R6 焊盘 1 → $1N2270 |
| c70 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 1 → XCIN |
| c71 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 2 → XOUT |
| c72 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 1 → P213 |
| c73 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 3 → P212 |
| c74 | connection | ✅ 已证实 | PCB 焊盘连接：C5 焊盘 2 → XCIN |
| c75 | connection | ✅ 已证实 | PCB 焊盘连接：C6 焊盘 2 → XOUT |
| c76 | connection | ✅ 已证实 | PCB 焊盘连接：C10 焊盘 2 → P213 |
| c77 | connection | ✅ 已证实 | PCB 焊盘连接：C11 焊盘 2 → P212 |
| c78 | connection | ✅ 已证实 | PCB 焊盘连接：C15 焊盘 2 → NRST |
| c79 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 1 → NRST |
| c80 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 2 → NRST |
| c81 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 2 → SWCLK |
| c82 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 3 → SWDIO |
| c83 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 2 → $1N2278 |
| c84 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 2 → $1N2281 |
| c85 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 12 → USB_VBUS |
| c86 | component_attr | ✅ 已证实 | U1.lcsc_part = C20353637（属性来源见快照 17 项） |
| c87 | component_attr | ✅ 已证实 | U1.footprint = HWQFN-48(7x7)（属性来源见快照 17 项） |
| c88 | component_attr | ✅ 已证实 | U1.manufacturer = RENESAS(瑞萨)/IDT（属性来源见快照 17 项） |
| c89 | component_attr | ✅ 已证实 | LDO1.lcsc_part = C82942（属性来源见快照 28 项） |
| c90 | component_attr | ✅ 已证实 | LDO1.footprint = SOT-23-5（属性来源见快照 28 项） |
| c91 | component_attr | ✅ 已证实 | USB1.lcsc_part = C2765186（属性来源见快照 27 项） |
| c92 | component_attr | ✅ 已证实 | USB1.part_name = TYPE-C母座 16P 4脚插件带定位柱 不锈钢外壳 2次模顶（属性来源见快照 27 项） |
| c93 | component_attr | ✅ 已证实 | C2.value = 100nF（属性来源见快照 24 项） |
| c94 | component_attr | ✅ 已证实 | C3.value = 1uF（属性来源见快照 24 项） |
| c95 | component_attr | ✅ 已证实 | X1.value = 32.768kHz（属性来源见快照 26 项） |
| c96 | component_attr | ✅ 已证实 | X2.value = 20MHz（属性来源见快照 26 项） |
| c97 | component_attr | ✅ 已证实 | R1.value = 5.1kΩ（属性来源见快照 27 项） |
| c98 | pin_name | ✅ 已证实 | 符号引脚：LDO1.1 = VIN |
| c99 | pin_name | ✅ 已证实 | 符号引脚：LDO1.5 = VOUT |
| c100 | pin_name | ✅ 已证实 | 符号引脚：U1.19 = RES |
| c101 | pin_name | ✅ 已证实 | 符号引脚：U1.24 = P300/SWCLK |
| c102 | pin_name | ✅ 已证实 | 符号引脚：U1.25 = P108/SWDIO |
| c103 | pin_name | ✅ 已证实 | 符号引脚：USB1.2 = VBUS |
| c104 | pin_name | ✅ 已证实 | 符号引脚：USB1.4 = CC1 |
| c105 | pin_name | ✅ 已证实 | 符号引脚：LED1.2 = A |
| c106 | count | ✅ 已证实 | components = 35 |
| c107 | count | ✅ 已证实 | tracks = 677 |
| c108 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c109 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c110 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c111 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c112 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c113 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |

## 没查什么

本报告只核讲解断言与工程文件是否一致。电路功能、镜像、极性电气方向、封装与实物、耐压、外壳配合、实时库存都没查；几何间距与短路请跑嘉立创EDA原生 DRC。

## 模型讲解原文

讲解包中存在 +5V 与 3V3 两条电源网络，这是全板供电的两条主干[c36][c38][c41]。LDO1 的 1 脚接 +5V[c36]、2 脚接 GND[c37]、5 脚接 3V3[c38]，其引脚 1 名为 VIN[c98]、5 脚名为 VOUT[c99]，器件 lcsc_part 为 C82942[c89]、封装 footprint 为 SOT-23-5[c90]。C1、C2 的相应焊盘分别接 +5V 与 GND[c39][c40]，C3、C4、C7、C12、C13、C14 的相应焊盘则接到 3V3 或 GND[c41][c42][c43][c44][c45][c46]。C2 的 value 为 100nF[c93]，C3 的 value 为 1uF[c94]。这些电容连同 C8、C10、C11、C15、C16 均以独立位号登记在讲解包中[c01][c02][c03][c04][c07][c08][c09][c10][c11][c12][c13][c14][c15]。以上电容的连接均以讲解包中 components 的 connections 字段为准，未列出的焊盘不作推断[c01][c15]。主控 U1 的 lcsc_part 为 C20353637[c86]，封装 footprint 为 HWQFN-48(7x7)[c87]，厂商为 RENESAS(瑞萨)/IDT[c88]。U1 的 9、30、42 脚接 3V3[c47][c49][c51]，6、31、49 脚接 GND[c48][c50][c52]；1 脚接 P402[c53]、2 脚接 P403[c54]、12 脚接 USB_VBUS[c55]、14 脚接 P815_USB_DM[c56]、15 脚接 P814_USB_DP[c57]、19 脚接 NRST[c58]，19 脚名为 RES[c100]。U1 的 24 脚与 25 脚分别名为 P300/SWCLK 与 P108/SWDIO[c101][c102]。U1 作为讲解包中登记的位号之一[c32]，其多数 IO 还通过其他网络引出。关于主控的供电与信号连接，讲解只依据焊盘连接与引脚名，不引入外部电气参数[c47][c100]。USB1 的 lcsc_part 为 C2765186[c91]，part_name 为 TYPE-C母座 16P 4脚插件带定位柱 不锈钢外壳 2次模顶[c92]。USB1 的 2 脚与 11 脚均接 +5V[c59][c60]，1 脚接 GND[c61]，2 脚名为 VBUS[c103]、4 脚名为 CC1[c104]；4 脚接 $1N2270[c62]、10 脚接 $1N2258[c65]。R1 的 1 脚接 $1N2258[c66]，R6 的 1 脚接 $1N2270[c69]，R2 的 1 脚接 USB_VBUS[c67]，R5 的 2 脚接 USB_VBUS[c68]。上述 R1、R2、R5、R6 均以独立位号出现在讲解包中[c23][c24][c27][c28]。需要注意 USB1 的 VBUS 脚接的是 +5V[c59][c60]，与 U1 的 12 脚所接 USB_VBUS[c55] 并非同一网络。Type-C 母座的引脚名与连接均照抄讲解包，包内未给出电流或耐压数据[c103][c104]。X1 的 value 为 32.768kHz[c95]，1 脚接 XCIN[c70]、2 脚接 XOUT[c71]；X2 的 value 为 20MHz[c96]，1 脚接 P213[c72]、3 脚接 P212[c73]。C5、C6 的 2 脚分别接 XCIN[c74]、XOUT[c75]，C10、C11 的 2 脚分别接 P213[c76]、P212[c77]，与 X2 的两个信号脚一一对应。C15[c78]、R7[c79]、SW1[c80] 的相应焊盘均接到 NRST。H1 的 2 脚接 SWCLK[c81]、3 脚接 SWDIO[c82]；U1 的 24 脚名为 P300/SWCLK[c101]、25 脚名为 P108/SWDIO[c102]。X1、X2、H1、SW1 分别作为位号登记在包中[c34][c35][c16][c31]。时钟与复位相关的连接同样是焊盘级事实，晶振频率照抄 part 字段[c95][c96]。LED1 的 2 脚接 $1N2278[c83]、2 脚名为 A[c105]，LED2 的 2 脚接 $1N2281[c84]，H2 的 12 脚接 USB_VBUS[c85]。H3 与 H4 同样是讲解包登记的排针位号[c18][c19]，R3、R4、R8 与 C8、C15、C16 也各有独立位号[c25][c26][c30][c08][c14][c15]。工程包记录 35 个元件[c106]，PCB1 有 677 条走线[c107]。其余器件的讲解同样只覆盖讲解包中已登记的连接与属性，不补充包外信息[c106][c107]。推断：LDO1 将 +5V 降压为 3V3 为主控 U1 供电[c108]。推断：X1 与 X2 分别提供低速与高速时钟源[c109]。推断：R1、R6 作为 USB Type-C 的 CC 引脚下拉电阻用于角色检测[c110]。推断：R3、R4、LED1、LED2 构成两路 GPIO 状态指示灯[c111]。推断：H1 为 SWD 调试下载接口排针[c112]。推断：H2、H3 为 GPIO 扩展排针，引出主控多数 IO[c113]。
