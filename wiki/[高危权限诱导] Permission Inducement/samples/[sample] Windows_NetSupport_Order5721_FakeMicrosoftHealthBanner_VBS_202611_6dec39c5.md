---
title: "Windows 2026-11 NetSupport Order 5721_6426.vbs（伪造微软内部更新健康检查注释头 + 静默 cscript 自删实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Windows"
family: "NetSupport"
sha256: "6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab"
first_seen: "2026-11-28"
source_pool: "live_malwarebazaar"
parent_event: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6dec39c5070b55e6\6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab.vbs"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab.zip"
attack_surface: ["Windows-VBS-CScript-Chain", "Windows-Commercial-RMM-Abuse"]
coercion_mechanisms: ["b2b-order-number-attachment-lure", "fake-microsoft-internal-tool-header"]
evasion_techniques: ["fake-microsoft-copyright-banner-camouflage", "hidden-cscript-nologo-drop-exec", "temp-script-self-deletion"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-11 NetSupport Order 5721_6426.vbs（伪造微软内部更新健康检查注释头 + 静默 cscript 自删实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab` |
| **原始交付文件名 / 归档** | `Order 5721_6426.vbs` |
| **归属家族 / 赛道** | `NetSupport` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-11-28`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `7,550` 字节 |
| **本地落盘路径（永久留存）** | [6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6dec39c5070b55e6/6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab.vbs) |
| **本地归档路径** | [6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6dec39c5070b55e66c3d20ccd47fb8315171026b0f9e1c73747f37f9ca3786ab.zip) |
| **父级事件档案** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 核心发现摘要

2026-11-28 捕获的 7 KB `NetSupport` 前置 VBS 脚本 `Order 5721_6426.vbs`（`6dec39c5`）。脚本顶部刻意伪造长达 5 行的“微软官方内部运维工具”版权与功能说明（`' Windows Update Health Verification Tool | Build: 13.8.505 | Microsoft Corporation - Internal Use Only`），实则释放隐藏二阶段脚本，以 `cscript.exe //Nologo ..., 0, True` 静默同步执行后立即调用 `DeleteFile` 擦除落地文件并清空全部 COM 对象引用。

## 3. 逆向与静态结构实证

- 反人工与反 LLM 审查伪装头：注释自称 `Microsoft Corporation - Internal Use Only` 与 `Validates system health metrics before applying patches`，专门针对只读取文件头部语义的静态规则或浅层 AI 研判引擎实施欺骗。
- 落盘-执行-自毁闭环：使用随机化变量名释放临时脚本，通过 `Run "cscript.exe //Nologo " & Chr(34) & vVVmWNHPu & Chr(34), 0, True` 阻塞执行完毕后立刻 `DeleteFile ..., True` 销毁物证。
- 订单附件外衣：外部文件名为 `Order 5721_6426.vbs`，外贸订单外衣与内部“微软更新检查工具”注释存在 100% 语义自相矛盾。

## 4. 完整诱导与攻击链还原

以采购订单附件投递 `Order 5721_6426.vbs` -> 诱导双击经 `wscript.exe` 释放并无窗调用 `cscript.exe` -> 自删中间脚本并在后台部署 `NetSupport` 远控客户端。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-VBS-CScript-Chain`, `Windows-Commercial-RMM-Abuse`
- **诱导心理机制**：`b2b-order-number-attachment-lure`, `fake-microsoft-internal-tool-header`
- **对抗逃逸特征**：`fake-microsoft-copyright-banner-camouflage`, `hidden-cscript-nologo-drop-exec`, `temp-script-self-deletion`
- **分层落地判定**：`SG` 识别“外部商业订单名与内部伪微软内部工具版权头矛盾 + 随机变量名 + `cscript //Nologo` 隐藏运行后 `DeleteFile` 自删”；`HSDR` 在 `wscript` 释放临时脚本再派生隐藏 `cscript` 并随后拉起网络下载时立即阻断；`3B-Agent` 免疫伪微软注释欺骗。
