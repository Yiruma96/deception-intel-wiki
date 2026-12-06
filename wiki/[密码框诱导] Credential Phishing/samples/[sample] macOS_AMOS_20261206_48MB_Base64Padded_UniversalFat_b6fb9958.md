---
title: "macOS 2026-12-06 AMOS 4.8MB 大体量加密块填充 Universal Fat 实样（b6fb9958）"
type: sample_analysis
track: "密码框诱导"
platform: "macOS"
family: "AMOS"
sha256: "b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558"
first_seen: "2026-12-06"
source_pool: "live_malwarebazaar"
parent_event: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b6fb99589ce2ae4d\b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.zip"
attack_surface: ["macOS-Native-MachO-Infostealer", "macOS-Fake-System-Password-Dialog"]
coercion_mechanisms: ["staged-macos-stealer-payload"]
evasion_techniques: ["universal-fat-4.8mb-bloat", "embedded-base64-encrypted-blobs", "unsigned-macho"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# macOS 2026-12-06 AMOS 4.8MB 大体量加密块填充 Universal Fat 实样（b6fb9958）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558` |
| **原始交付文件名 / 归档** | `macho_b6fb99589ce2.bin` |
| **归属家族 / 赛道** | `AMOS` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `4,923,424` 字节 |
| **本地落盘路径（永久留存）** | [b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b6fb99589ce2ae4d/b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.macho) |
| **本地归档路径** | [b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.zip) |
| **父级事件档案** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 核心发现摘要

2026-12-06 当日最新捕获的 **`AMOS`** 4.81 MB `Universal Fat` Mach-O 变种（`b6fb9958`）。较 4 天前的 706 KB 紧凑版（`6cbcd5c5`）体积暴增 **6.8 倍**，二进制数据段充斥大量高熵 Base64 加密载荷块（单段 90–130 字符），用于包裹加密二阶段脚本/配置并稀释静态特征密度，代表 2026 年 12 月 macOS 窃密器最新一轮抗静态膨胀对抗。

## 3. 逆向与静态结构实证

- 高熵 Base64 密文块群聚：数据段连续排布大量定长随机 Base64 字符串（如 `+3gKEm00KF3C...`、`0OyCUFRrKbTH...`），取代明文 AppleScript 与 C2 路径，静态关键词几乎归零。
- 同周体量光谱实证：706 KB（`6cbcd5c5`）-> 4.81 MB（`b6fb9958`）-> 15.55 MB（Wave 35 `5d522023`），量化证实 AMOS 生成器支持动态密文/垃圾块膨胀。

## 4. 完整诱导与攻击链还原

由前置 ClickFix 或假工具安装镜像投递 4.8 MB 无签名双架构 Mach-O -> 内存解码 Base64 加密块恢复假密码框与窃密清单 -> 劫持 macOS 钥匙串、浏览器会话与加密钱包。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-Native-MachO-Infostealer`, `macOS-Fake-System-Password-Dialog`
- **诱导心理机制**：`staged-macos-stealer-payload`
- **对抗逃逸特征**：`universal-fat-4.8mb-bloat`, `embedded-base64-encrypted-blobs`, `unsigned-macho`
- **分层落地判定**：`SG` 针对无签名 Universal Fat Mach-O 出现超高密度 Base64 加密块与高段熵特征预警；`HSDR` 在内存解码后发起 `osascript` 密码框、`dscl` 验密与敏感目录遍历时无视静态膨胀直接阻断；`3B-Agent` 兜底定性。
