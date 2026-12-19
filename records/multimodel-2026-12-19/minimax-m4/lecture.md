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