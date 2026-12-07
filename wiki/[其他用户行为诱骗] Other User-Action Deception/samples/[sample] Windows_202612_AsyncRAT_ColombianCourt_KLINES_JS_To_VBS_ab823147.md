---
title: "Windows 2026-12 AsyncRAT 哥伦比亚法院传票 1.48 MB JS（KLINES 跨引擎写释放 VBScript + wscript //b 无痕链实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "AsyncRAT-JS2VBS-CourtLure"
sha256: ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992
first_seen: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ab82314758c26b54\\ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-JS2VBS-Dropper", "Hidden-Temp-Execution"]
coercion_mechanisms: ["none-visible-in-bytes"]
evasion_techniques: ["klines-chaff-array", "wscript-b-nologo-hidden"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含SG：尾段明文含 ActiveXObject("Scripting.FileSystemObject"/"WScript".Shell)、向 %TEMP% 写入 WindowsKX.vbs 并以 wscript //b 隐藏执行，属可直接静态命中的投放链，1.48MB chaff 不影响尾部判定。
- **落盘二进制精确校验**：`SHA-256 = ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ab82314758c26b54/ab82314758c26b54895f3749b90b676c568e5d816846c7f02cec19c74b7e4992.js)

**实证复核摘要**：该样本为纯文本 Windows JScript 释放器：以 1.48MB 无意义 KLINES chaff 数组掩盖尾部逻辑，将内嵌 VBScript 写入 %TEMP%\WindowsKX.vbs 并经 wscript 隐藏执行，构成 JS→VBS 静默投放链；字节内无 C2 URL、无传票诱饵文本、无密码框或权限 UI，AsyncRAT 载荷与投递诱饵超出本文件静态可证边界。故从[高危权限诱导]改判为载器/投放器子轨。

**本地磁盘实测证据锚点**：
- 尾段实测：先 new ActiveXObject("Scripting."+"FileSystemObject") 向 %TEMP%\WindowsKX.vbs 写入 KLINES（最多 15 次重试），再以 sh.Run("wscript.exe //b //nologo ...", 0, false) 隐藏启动。
- 文件 1,484,001 字节、printable_ratio=1.0、magic="var KLINES = ["、sha256 与 MD 一致；urls=[]、has_pwd_input=false，全部恶意逻辑集中于 KLINES 数组 join 后的尾部明文。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 evasion 标签写 "148mb-jscript-array"，但实测 size=1,484,001 字节（≈1.48 MB），疑似单位笔误。
- MD 标题称 AsyncRAT 与哥伦比亚法院传票诱饵，但 ground_truth 中 urls=[]，text_head/tail 仅见通用 chaff 字符串（如 "axis rule hook debug table range 755"），无传票/法律关键词，C2 与 AsyncRAT 阶段不可由本文件静态证实。
- 目录分类为[高危权限诱导]，但字节中无任何权限申请或诱导 UI（has_pwd_input=false，ui_pwd_hits=["cvv"] 仅为关键字误命中），行为实为静默投放链，应改挂载器/投放器子轨。
- MD 的 parent_page 为 MuddyWater APT 页，但 family 标 AsyncRAT、来源 live_malwarebazaar，APT 诱饵→RAT 的归属链在字节层面无痕可证。
<!-- CLAUDE_AUDIT_END -->
