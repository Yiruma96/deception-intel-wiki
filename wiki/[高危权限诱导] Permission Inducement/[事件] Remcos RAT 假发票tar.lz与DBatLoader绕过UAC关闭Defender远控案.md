---
title: "[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案"
category: "高危权限诱导"
hop: "Hop 31B"
active_period: "2016–2025"
region: "东欧及全球企业销售与外贸部门"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 31B"
---

# [事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2016–2025 ｜ **主要波及地区**：东欧及全球企业销售与外贸部门 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：DBatLoader + Remcos RAT 商业远控滥用团伙

## 一、事件核心摘要

SentinelOne（2024）披露合法商业软件 Remcos RAT 被大规模恶意滥用席卷东欧企业：借假发票/招标书 `tar.lz` 压缩包投递伪装 Office 图标的 DBatLoader，从 Google Drive/OneDrive 拉取二阶载荷，利用带尾随空格的假 `System32` 目录绕过 UAC 并将 `C:\Users` 加入 Defender 排除项。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 假发票/招标书 `tar.lz` 投递：向企业销售邮箱发送带本国语言假发票或采购订单压缩包。
- 2. 公有云拉取混淆二阶载荷：运行伪装文档图标的 DBatLoader，从 Google Drive/OneDrive 下载加密载荷。
- 3. 伪受信任目录绕过 UAC：借 `%SystemRoot%\System32 `（尾随空格）劫持 `easinvoker.exe` 静默提权并加 Defender 排除项。
- 4. 注入全权远控窃密：在 `%Public%\Libraries` 持久化并注入 Remcos，连接 DuckDNS C2 击键记录与窃取 Cookie。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 附件格式：`tar.lz` / `.ace`；提权手法：尾随空格伪造受信任目录 + `easinvoker.exe` 劫持 `netutils.dll`。

## 四、一手权威报告逐字原话

> The phishing emails distributing DBatLoader and Remcos have attachments in the form of tar.lz archives that typically masquerade as financial documents, such as invoices or tender documentation.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 强阻断非运维进程通过 PowerShell 将 `C:\Users` 添加至 Defender 排除目录及 `easinvoker.exe` DLL 劫持。

## 六、一手权威信源

- [DBatLoader and Remcos RAT Sweep Eastern Europe - SentinelOne](https://www.sentinelone.com/blog/dbatloader-and-remcos-rat-sweep-eastern-europe/)
- [Analysis: New Remcos RAT Arrives Via Phishing Email - Trend Micro](https://www.trendmicro.com/en/research/19/h/analysis-new-remcos-rat-arrives-via-phishing-email.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202612_RemcosRAT_OfficeScanner_515KB_SelfReadScriptFullName_VBS_c661b942|Windows 2026-12 RemcosRAT 办公扫描件诱饵 scan0475643463.vbs（515 KB 自读取 WScript.ScriptFullName 尾部编码块无外链解密加载实样）]]（`2026-12-03` | `Windows` | `c661b9427968`）
- [[samples/[sample] Windows_202309_BitRAT_ItalianOrslgroup_TokenSubReflectspend_TransferSh_DOC_17cfb90d|Windows 2023-09 BitRAT（首次入库商业远控家族）意大利语商业宏文档 Documento_Orslgroup_S.R.L.doc（用 reflectspend 替换字母 e 藏匿 curl transfer[.]sh/boat.exe 实样）]]（`2023-09-14` | `Windows` | `17cfb90deb53`）
- [[samples/[sample] Windows_202612_RemcosRAT_Quote87992_HangulEmojiUnicodeDelim_VBS_2ebfbf4d|Windows 2026-12 RemcosRAT 商业报价单 Quote.87992.vbs（152 KB 韩文+办公符号+古老脚本 13 字符 Unicode 周期分隔符流加密实样）]]（`2026-12-03` | `Windows` | `2ebfbf4d03ce`）
- [[samples/[sample] Windows_202608_RemcosRAT_Specification_CellBase64_ADODBStream_XLSM_0985cd77|Windows 2026-08 RemcosRAT 规格书宏表格 specification.xlsm（工作表单元格隐藏 Base64 + Workbook_Open 经 ADODB.Stream 释放 .js 实样）]]（`2026-08-04` | `Windows` | `0985cd773b33`）
- [[samples/[sample] Windows_202611_RemcosRAT_Niceworking_IEEmulateIE8_WhitespacePaddedVBS_HTA_80471f05|Windows 2026-11 RemcosRAT 兼容模式 HTA 载荷 niceworking.hta（IE=EmulateIE8 强降级渲染 + 250 空格拉伸超长 VBScript 变量混淆实样）]]（`2026-11-26` | `Windows` | `80471f058c53`）
- [[samples/[sample] Windows_202505_WarzoneRAT_GLSItaly_LogisticsLure_CyrillicCJKMix_JS_5c3fb11c|Windows 2025-05 WarzoneRAT（AveMariaRAT）意大利 GLS 快递通知 .js（西里尔字母函数膨胀 + 乱码葡/中文死代码注释混淆实样）]]（`2025-05-23` | `Windows` | `5c3fb11c406f`）
- [[samples/[sample] WinHTA_RemcosRAT_2026Dec_CaseRandomizedHiddenHTA_0770df32|[sample] WinHTA_RemcosRAT_2026Dec_CaseRandomizedHiddenHTA_0770df32（2026-12-05 RemcosRAT 492KB大小写随机混淆隐身HTA实样：<Hta:APplicaTiON ShOWinTaSkbaR="NO">绕过大小写敏感规则）]]（`sha256:0770df32caae` · 本地实样已落盘）
- [[samples/[sample] WinHTA_RemcosRAT_2026Dec_SystemUptimeHiddenHTA_738c0c31|[sample] WinHTA_RemcosRAT_2026Dec_SystemUptimeHiddenHTA_738c0c31（2026-12-05 RemcosRAT隐身HTA Cleanest.hta：伪装System Uptime无边框最小化隐藏任务栏释放远控）]]（`sha256:738c0c3109d8` · 本地实样已落盘）
