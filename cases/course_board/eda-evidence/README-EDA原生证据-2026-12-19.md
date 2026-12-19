# 马年挂件转换副本 · 嘉立创EDA专业版原生证据（2026-12-19 无头 CLI）

状态：真机通过有证据（无头 API + 原生 PDF）；**不是 GUI 截图**，PDF 不含飞线/高亮。

## 环境与隔离
- PC：laptop-btvs9sq5，JLCEDA Pro 4.1.128.eafc08c8，`doctor connected:true, versionMatch:true`，mode HALF_OFFLINE（cli-subhelp-doctor.txt）
- 源：`../ma-nian-converted/PCB/`；复制到 PC 新目录 `E:\jlc-evidence-20261219\PCB\` 后无头打开，未打开/未改 `E:\jlc-convert\` 原产物，未改 repo，未 commit，未 save 工程。
- 哈希：source-hashes-before/after.txt 逐一相同；PC 副本打开前 5 文件与源相同，关会话后 PCB.eprj3 / PCB.epcb2(f609bbaa…) / Sheet_1.ecfg / Sheet_1.esch2 仍相同（close-and-hashes-after.txt；eprj3-intro.md 当时被 EDA 进程锁定读不到，非工程数据文件，如实记）。
- 会话：open --headless true → 272f43b9-7393-4d0e-9f44-24a4ea20a343，用完 session close --destroy true，status closed。

## 实测 API（doc api 先查签名，见 doc-api-*.txt）
- `dmt_Project.waitForReady / dmt_Pcb.getAllPcbsInfo / dmt_EditorControl.openDocument+waitForDocumentReady`
- `pcb_Document.getCalculatingRatlineStatus` = "active"；`getRatlines({limit:500})` 及按网过滤（beta，纯只读）
- `pcb_Net.getAllNetsName/getNet/getNetLength/getAllPrimitivesByNet/getNetlist/highlightNet/unhighlightAllNets`
- `pcb_Drc.getDrcResult/checkDetailed({includeGroups:true})/check(true,false,false)/check(true,false,true)`
- `pcb_PrimitiveComponent.getAll`（32 件）
- `pcb_ManufactureData.getPdfFile/getNetlistFile` + `sys_FileSystem.saveFileToFileSystem`
- 不存在：doc api --search screenshot=0、capture=0、getImage=0；svg 只有 SCH getSvgFile，PCB 无 SVG/截图 API。

## 核心结果（逐字数字，源 JSON 见 invoke-step*.json）

### 飞线 getRatlines：total=2，hasMore=false，只有这两条
- U6_3：primitiveId rate598e22e608e23，e598e22 (5056.34,2702.5) → e608e23 (5288.66,2932.5)，length 326.9137231747848
- U9_3：primitiveId rate628e22e638e23，e628e22 (5276.34,2997.5) → e638e23 (6418.66,3592.5)，length 1287.990676363769
- 按网过滤各 total=1。getNet 两网 length:0，getNetLength 均 0。全板网络名 44 个。

### 图元/位号映射（getAllPrimitivesByNet + 组件表 + getNetlist）
- U6_3 只有 2 个图元，全是 Pad：e598e22 num"3" parent e598=U6；e608e23 num"2" parent e608=U7。即 U6.3–U7.2，零走线零过孔（图元清单里没有 Line/Via）。
- U9_3 只有 2 个图元，全是 Pad：e628e22 num"3" parent e628=U9；e638e23 num"2" parent e638=U10。即 U9.3–U10.2。
- 网表过滤同：U6 pin3=U6_3、U7 pin2=U6_3、U9 pin3=U9_3、U10 pin2=U9_3；网表元件 32。

### DRC
- checkDetailed：state "failed"，totalCount 8，failedItems 0；groups: Clearance Error count1（注：此字段与 verbose 口径不同，见下）、Connection Error count2、其余 0。violations 8 条 = 4 Safe Spacing + 4 No Connection（e598e22/e608e23/e628e22/e638e23，正是飞线四端点）。check(true,false,false)=false。
- check(true,false,true) verbose 分组树（口径=条数）：Clearance Error (4) SMD Pad to SMD Pad (4)；Connection Error (4) = "U6_3 (2)" + "U9_3 (2)"，描述逐字 "{obj1} is disconnected from other objects of the same network"，suffix 分别 (U6_3): U6_3 / (U6_3): U7_2 / (U9_3): U9_3 / (U9_3): U10_2。
- 额外真问题（工具六门禁外、原生 DRC 抓的，勿漏讲）：4 条间距——U9_4(GND)-U8_1(VCC) 0.129mm 应 >=0.152mm；U9_4(GND)-U7_2(U6_3) 0mm；U9_3(U9_3)-U7_1(VCC) 0mm；U22_4(GND)-U3_1(VCC) 0mm。0mm 疑似焊盘重叠/贴太近，提交文案引用前需人工在 GUI 复看是否转换伪影。

### 高亮与导出
- highlightNet('U6_3')=true、highlightNet('U9_3')=true，导出后 unhighlightAllNets=true。**但无头无画布截图 API，制造 PDF 目视不含飞线/高亮**——不能宣称「高亮图已拿到」。
- ma-nian-PCB-EDA.pdf：EDA getPdfFile 原生，1,034,749 字节，6 页，Producer jsPDF；p1 位号图、p3 BOM、p4 装配图（eda-pdf-page-1/4.png 为 pdftoppm 渲染，非 EDA 截图，须标注）。
- ma-nian-netlist.enet：61,771 字节，getNetlistFile JLCEDA_PRO。

## GUI 截图还需什么（用户 2 分钟或桌面控制）
1. PC 打开副本 `E:\jlc-evidence-20261219\PCB\PCB.eprj3`（别开原件也行，副本已验同哈希），进 PCB 页，确保飞线显示开。
2. 全板截图一张（应只剩 2 条飞线）；再分别点网络 U6_3 / U9_3 高亮或 DRC 面板展开 Connection Error→U6_3(2)/U9_3(2) 各截一张，含底部 DRC 窗口。
3. 截图时别保存工程（或保存也只伤副本）。网页版/浏览器控制不适用：工程在本机专业版，浏览器代理拿不到这个窗口；DeskBridge 桌面控制若恢复可由 Muse 点。

## 文件
invoke-step1-ratlines-nets.json / step2-drc / step3-primitives-probe / step4-mapping-highlight-pdf / step5-drc-verbose；eda-step*.js 为复现脚本；doc-api-*.txt 签名；cli-help/subhelp-doctor；open-session/close-and-hashes-after；PDF+enet+渲染 png。
