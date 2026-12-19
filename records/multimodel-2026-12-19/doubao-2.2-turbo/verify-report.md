# RA6E2 · AI 讲解对账报告

## 对账总表

| 指标 | 数 |
|---|---|
| 断言总数 | 120（连接断言 56） |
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
| c36 | component_attr | ✅ 已证实 | U1.lcsc_part = C20353637（属性来源见快照 17 项） |
| c37 | component_attr | ✅ 已证实 | U1.manufacturer = RENESAS(瑞萨)/IDT（属性来源见快照 17 项） |
| c38 | component_attr | ✅ 已证实 | U1.manufacturer_part = R7FA6E2BB3CNE#BA0（属性来源见快照 17 项） |
| c39 | component_attr | ✅ 已证实 | U1.footprint = HWQFN-48(7x7)（属性来源见快照 17 项） |
| c40 | component_attr | ✅ 已证实 | LDO1.manufacturer_part = ME6211C33M5G-N（属性来源见快照 28 项） |
| c41 | component_attr | ✅ 已证实 | LDO1.footprint = SOT-23-5（属性来源见快照 28 项） |
| c42 | component_attr | ✅ 已证实 | USB1.manufacturer = SHOU HAN(首韩)（属性来源见快照 27 项） |
| c43 | component_attr | ✅ 已证实 | USB1.footprint = SMD（属性来源见快照 27 项） |
| c44 | component_attr | ✅ 已证实 | C2.value = 100nF（属性来源见快照 24 项） |
| c45 | component_attr | ✅ 已证实 | C2.footprint = 0402（属性来源见快照 24 项） |
| c46 | component_attr | ✅ 已证实 | R2.value = 15kΩ（属性来源见快照 27 项） |
| c47 | component_attr | ✅ 已证实 | X2.value = 20MHz（属性来源见快照 26 项） |
| c48 | pin_name | ✅ 已证实 | 符号引脚：LDO1.1 = VIN |
| c49 | pin_name | ✅ 已证实 | 符号引脚：LDO1.2 = VSS |
| c50 | pin_name | ✅ 已证实 | 符号引脚：LDO1.3 = CE |
| c51 | pin_name | ✅ 已证实 | 符号引脚：LDO1.5 = VOUT |
| c52 | pin_name | ✅ 已证实 | 符号引脚：USB1.2 = VBUS |
| c53 | pin_name | ✅ 已证实 | 符号引脚：USB1.4 = CC1 |
| c54 | pin_name | ✅ 已证实 | 符号引脚：USB1.5 = DN2 |
| c55 | pin_name | ✅ 已证实 | 符号引脚：USB1.6 = DP1 |
| c56 | count | ✅ 已证实 | components = 35 |
| c57 | count | ✅ 已证实 | tracks = 677 |
| c58 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c59 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c60 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c61 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c62 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c63 | inference | 💭 模型推断 | 模型推断，引用实体存在；结论未核验 |
| c64 | connection | ✅ 已证实 | PCB 焊盘连接：C1 焊盘 2 → +5V |
| c65 | connection | ✅ 已证实 | PCB 焊盘连接：C1 焊盘 1 → GND |
| c66 | connection | ✅ 已证实 | PCB 焊盘连接：C2 焊盘 2 → +5V |
| c67 | connection | ✅ 已证实 | PCB 焊盘连接：C3 焊盘 2 → 3V3 |
| c68 | connection | ✅ 已证实 | PCB 焊盘连接：C3 焊盘 1 → GND |
| c69 | connection | ✅ 已证实 | PCB 焊盘连接：C4 焊盘 2 → 3V3 |
| c70 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 1 → +5V |
| c71 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 2 → GND |
| c72 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 3 → +5V |
| c73 | connection | ✅ 已证实 | PCB 焊盘连接：LDO1 焊盘 5 → 3V3 |
| c74 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 2 → +5V |
| c75 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 11 → +5V |
| c76 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 1 → GND |
| c77 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 12 → GND |
| c78 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 5 → P815_USB_DM |
| c79 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 7 → P815_USB_DM |
| c80 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 6 → P814_USB_DP |
| c81 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 8 → P814_USB_DP |
| c82 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 4 → $1N2270 |
| c83 | connection | ✅ 已证实 | PCB 焊盘连接：USB1 焊盘 10 → $1N2258 |
| c84 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 2 → +5V |
| c85 | connection | ✅ 已证实 | PCB 焊盘连接：R2 焊盘 1 → USB_VBUS |
| c86 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 2 → USB_VBUS |
| c87 | connection | ✅ 已证实 | PCB 焊盘连接：R5 焊盘 1 → GND |
| c88 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 12 → USB_VBUS |
| c89 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 14 → P815_USB_DM |
| c90 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 15 → P814_USB_DP |
| c91 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 12 → USB_VBUS |
| c92 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 11 → P815_USB_DM |
| c93 | connection | ✅ 已证实 | PCB 焊盘连接：H2 焊盘 10 → P814_USB_DP |
| c94 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 1 → XCIN |
| c95 | connection | ✅ 已证实 | PCB 焊盘连接：X1 焊盘 2 → XOUT |
| c96 | connection | ✅ 已证实 | PCB 焊盘连接：C5 焊盘 2 → XCIN |
| c97 | connection | ✅ 已证实 | PCB 焊盘连接：C6 焊盘 2 → XOUT |
| c98 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 1 → P213 |
| c99 | connection | ✅ 已证实 | PCB 焊盘连接：X2 焊盘 3 → P212 |
| c100 | connection | ✅ 已证实 | PCB 焊盘连接：C10 焊盘 2 → P213 |
| c101 | connection | ✅ 已证实 | PCB 焊盘连接：C11 焊盘 2 → P212 |
| c102 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 4 → XCIN |
| c103 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 5 → XOUT |
| c104 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 7 → P213 |
| c105 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 8 → P212 |
| c106 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 1 → GND |
| c107 | connection | ✅ 已证实 | PCB 焊盘连接：SW1 焊盘 2 → NRST |
| c108 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 2 → 3V3 |
| c109 | connection | ✅ 已证实 | PCB 焊盘连接：R7 焊盘 1 → NRST |
| c110 | connection | ✅ 已证实 | PCB 焊盘连接：C15 焊盘 2 → NRST |
| c111 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 19 → NRST |
| c112 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 2 → SWCLK |
| c113 | connection | ✅ 已证实 | PCB 焊盘连接：H1 焊盘 3 → SWDIO |
| c114 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 24 → SWCLK |
| c115 | connection | ✅ 已证实 | PCB 焊盘连接：U1 焊盘 25 → SWDIO |
| c116 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 1 → GND |
| c117 | connection | ✅ 已证实 | PCB 焊盘连接：LED1 焊盘 2 → $1N2278 |
| c118 | component_attr | ✅ 已证实 | X1.value = 32.768kHz（属性来源见快照 26 项） |
| c119 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 1 → GND |
| c120 | connection | ✅ 已证实 | PCB 焊盘连接：LED2 焊盘 2 → $1N2281 |

## 没查什么

本报告只核讲解断言与工程文件是否一致。电路功能、镜像、极性电气方向、封装与实物、耐压、外壳配合、实时库存都没查；几何间距与短路请跑嘉立创EDA原生 DRC。

## 模型讲解原文

## 电源 
C1、C2 连接在 + 5V 与 GND 之间 [c64][c65][c66]，C3、C4 连接在 3V3 与 GND 之间 [c67][c68][c69]。LDO1 型号为 ME6211C33M5G-N [c40]，封装为 SOT-23-5 [c41]；其 1 脚 VIN、2 脚 VSS、3 脚 CE、5 脚 VOUT 的引脚名见断言 [c48][c49][c50][c51]，连接为 1 脚和 3 脚接 + 5V、2 脚接 GND、5 脚接 3V3 [c70][c71][c72][c73]。推断：LDO1 在给定连接上由 + 5V 侧输入并向 3V3 侧输出，CE 接 + 5V；包内没有使能阈值、负载电流、转换效率和温升数据，不能判断带载能力或发热，也不能由封装或位号推断实际电流 [c58]。

## 主控 
U1 型号为 R7FA6E2BB3CNE#BA0 [c32][c36][c37][c38]，封装为 HWQFN-48 (7x7)[c39]。主控页还包含 H1、H2、H3、H4 四个连接器位号 [c16][c17][c18][c19]。H2 的 12、11、10 脚分别接入 USB_VBUS、P815_USB_DM、P814_USB_DP [c91][c92][c93]。推断：U1 与 H2、USB1 之间存在 USB 相关网络连接；仅凭 P 开头网络名不能确认具体 GPIO、I2C、SPI 等复用功能，引脚复用应以器件资料为准 [c59][c60]。未展开的连接器引脚不代表悬空、未使用或已支持特定外设。

## USB
USB1 型号为 TYPE-C 16PIN 2MD (073)[c33][c42]，封装为 SMD [c43]。其 2 脚、11 脚引脚名为 VBUS [c52]，连接到 + 5V [c74][c75]；1 脚、12 脚接 GND [c76][c77]，5 脚和 7 脚接 P815_USB_DM，6 脚和 8 脚接 P814_USB_DP [c78][c79][c80][c81]，4 脚、10 脚分别接内部网络 [c82][c83]。R2 两端为 + 5V 和 USB_VBUS [c84][c85]，R5 两端为 USB_VBUS 和 GND [c86][c87]，U1 的 12、14、15 脚接入 USB_VBUS 及 USB 差分网络 [c88][c89][c90]。推断：USB 差分信号由 USB1 连至 U1，R2、R5 可能参与 VBUS 检测；CC 网络的具体配置和检测逻辑未在包中说明，不能据此确认 [c59][c60]，也不能仅凭 VBUS 名称判断供电方向或 Type-C 角色。

## 时钟、复位与调试 
X1 接 XCIN 和 XOUT，C5、C6 分别接 XCIN、XOUT [c94][c95][c96][c97]；X2 接 P213 和 P212，C10、C11 分别接 P213、P212 [c98][c99][c100][c101]，U1 对应 4、5、7、8 脚接入相同网络 [c102][c103][c104][c105]。X1 属性值为 32.768kHz [c118]，X2 属性值为 20MHz [c47]；但是否起振、频偏表现和负载匹配是否合适，不能由连接表确认；连接表也不能确认芯片内部振荡配置。SW1、R7、C15 和 U1 的 19 脚均关联 NRST [c106][c107][c108][c109][c110][c111]。H1 的 2、3 脚为 SWCLK、SWDIO，U1 的 24、25 脚接入同名网络 [c112][c113][c114][c115]。推断：这些连接分别对应时钟、复位和 SWD 调试网络，复位阈值及调试可用性无法确认 [c61][c62][c63]。

## 其余器件 
LED1、LED2、R1 至 R8、C7、C8、C10 至 C16 均在元件存在断言中列出 [c21][c22][c23][c24][c25][c26][c27][c28][c29][c30][c07][c08][c09][c10][c11][c12][c13][c14][c15]。LED1 的 1 脚接 GND、2 脚接 $1N2278 [c116][c117]，LED2 的 1 脚接 GND、2 脚接 $1N2281 [c119][c120]。PCB1 记录元件数为 35、走线数为 677 [c56][c57]。其余未展开阻容和连接器仅按包中字段与连接讲解；包内没有电流、温度、耐压、库存、价格或功能成立性数据，不能据此补猜。

