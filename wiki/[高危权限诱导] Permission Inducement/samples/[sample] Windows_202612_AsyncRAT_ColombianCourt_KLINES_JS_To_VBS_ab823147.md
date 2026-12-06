---
title: "Windows 2026-12 AsyncRAT 哥伦比亚法院传票 1.48 MB JS（KLINES 跨引擎写释放 VBScript + wscript //b 无痕链实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "AsyncRAT-JS2VBS-CourtLure"
sha256: "ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992"
first_seen: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ab82314758c26b54\ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-WSH-CrossEngine-JS2VBS", "Windows-RAT-Delivery"]
coercion_mechanisms: ["colombian-judicial-court-summons-fear"]
evasion_techniques: ["148mb-jscript-array-embedded-vbscript-chaff", "cross-engine-js-to-vbs-dropper", "wscript-batch-nologo-hidden-exec"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 AsyncRAT 哥伦比亚法院传票 1.48 MB JS（KLINES 跨引擎写释放 VBScript + wscript //b 无痕链实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992` |
| **归档 SHA-256（MalwareBazaar）** | `ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992` |
| **原始文件名 / 类型** | `Citación de Despacho – RAD 73001119014920258613218 – Actuación.js` / `js`（`1,484,001` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `AsyncRAT-JS2VBS-CourtLure` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `AsyncRAT, js` |
| **本地解包实样路径** | [ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ab82314758c26b54/ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ab82314758c26b54\ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.js`) |
| **本地原始加密归档路径** | [ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的针对哥伦比亚目标的高压司法恐吓诱饵 **`Citación de Despacho – RAD 73001119014920258613218 – Actuación.js`**（“法院传唤通知”，1.48 MB，`AsyncRAT`）。样本采用 **JScript -> VBScript 跨脚本引擎接力** 架构：将包含海量伪造工程变量噪声（`Dim g3 = "branch mode 294"`、`' axis core item schema 580`）的巨型 VBScript 代码按行存放在 JS 数组 `KLINES` 中，运行期写入临时 `.vbs` 后以 **`sh.Run("wscript.exe //b //nologo " + kp, 0, false)`** 隐藏静默拉起 `AsyncRAT`。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `1,484,001` 字节
- 跨引擎 JScript 释放 VBScript 链：`fo.CreateTextFile(kp, true); kf.Write(KLINES); sh.Run("wscript.exe //b //nologo ...", 0, false)`，外层 JS 与内层 VBS 双重割裂规避单一引擎静态解析。
- 1.48 MB 伪造代码噪声填充：以数万行虚构 `Dim`/`Const`/短词注释填充 `KLINES` 数组稀释恶意逻辑密度。

## 4. 真实诱导与攻击链还原

以高仿真哥伦比亚法院案号传票恐吓收件人双击 `.js` -> `wscript.exe` 解析 JScript 并写盘 1.48 MB 混淆 `.vbs` -> 二次静默派生 `wscript.exe //b //nologo` 加载 `AsyncRAT` 控制终端。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.js` 内含 `CreateTextFile` + 写出 `Dim ` VBScript 数组并紧接 `sh.Run("wscript.exe //b"...)` 静态定黑；`HSDR` 对 `wscript.exe -> wscript.exe` 递归自派生实施高危拦截。
