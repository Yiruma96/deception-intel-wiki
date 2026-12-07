---
title: "[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "拉丁美洲"
date: "2019-08"
hop: "Hop-78B"
ui_self_check: "军政外交人员在钓鱼邮件附件界面被日常流转的真实军事电报标题话术迷惑，双击打开伪装公文的自解压归档包并在阅读前台真实掩护文档时触发后台间谍木马驻留。"
---

# [APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案

## 0. §四.4 界面诱骗一句话自检
> 军政外交人员在钓鱼邮件附件界面被日常流转的真实军事电报标题话术迷惑，双击打开伪装公文的自解压归档包并在阅读前台真实掩护文档时触发后台间谍木马驻留。

## 1. 事件摘要与核心载体
定向攻击组织向拉美军政外交机构发送内含自解压归档包的鱼叉邮件，诱使目标双击打开前台弹出的真实被盗机密电报公文，后台静默释放多组件间谍套件持续窃密。

## 2. 端侧交互行为链（4 阶段）
1. 投递贴合军方公文编号的鱼叉邮件附带自解压归档包 → 2. 诱导目标人员双击运行伪装机密电报的归档文件 → 3. 前台立即弹出真实被盗军事公文消除异常戒心 → 4. 后台释放间谍套件窃取涉密文档、按键记录与定位数据

## 3. 权威披露原话与界面诱骗信号
> Once the archive is unpacked by the self-extraction code, the extractor opens a PDF or Microsoft Office file that serves as a decoy, and then runs the downloader executable from the archive.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体关联检测自解压程序同步拉起文档阅读器与后台未知可执行程序的双分支障眼行为并实时阻断。

## 5. 权威一手信源
- [Sharpening the Machete: Venezuelan military under attack - ESET Research](https://www.welivesecurity.com/2019/08/05/sharpening-machete-cyberespionage/)
- [El Machete targeted cyberespionage campaign - Kaspersky Securelist](https://securelist.com/el-machete/66108/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202104_Machete_MilitaryDispatch_02RDGMA0538_WshShellMacro_DOC_a140a4e6|Windows 2021-04 拉美军政间谍组织 Machete（APT-C-43）军事电文诱饵 02-RDGMA-0538.doc（611 KB OLE2 Word 宏调用 WScript.Shell 定向渗透拉美军方实样）]]（`2021-04-16` | `Windows` | `a140a4e60c69`）
- [[samples/[sample] Windows_202506_BlindEagle_MinhacasaTV_FilelessDotNetAssemblyLoad_ReversedPasteEE_PS1_ae0c66a4|Windows 2025-06 拉美 BlindEagle（APT-C-36）459 字节无文件 .NET 反射加载器 minhacasa.tv.ps1（Assembly.Load 调用 Fiber.Home.VAI + 倒序 paste[.]ee 载荷实样）]]（`2025-06-12` | `Windows` | `ae0c66a4de4d`）
- [[samples/[sample] APT_202104_Machete_LATAMMilitary_02RAD2572_OLE2Macro_DOC_813c8b8b|APT 2021-04 拉美 Machete（首次入库组织）军政密电编号诱饵 02-RAD-2572.doc（AutoOpen + WScript.Shell 实样）]]（`813c8b8b43be` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_202309_TA558_LATAM_Hospitality_473KB_UTF16_Portuguese_JS_bb543077|APT 2023-09 拉美 TA558（首次入库组织）473 KB UTF-16LE 葡语变量混淆加载器 ta558.js（投放 QuasarRAT 实样）]]（`bb543077d798` · `Windows` · 本地实样已落盘）
- [[samples/[sample] APT_202508_BlindEagle_ColombianDIAN_400KB_WMI_Library_JS_38019ee8|APT 2025-08 拉美 BlindEagle（APT-C-36）哥伦比亚税务局 DIAN 假电子发票 400 KB WMI 硬件诊断伪装 JS 实样]]（`38019ee88bba` · `Windows` · 本地实样已落盘）
