---
title: "macOS 2026-04 MacSync 162KB 标准化无签名 DMG 模板实样（47a5467c）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "MacSync"
sha256: "47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82"
first_seen: "2026-04-15"
source_pool: "live_malwarebazaar"
parent_event: "[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\47a5467c35b34a28\47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.dmg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.zip"
attack_surface: ["macOS-DMG-Gatekeeper-Bypass", "macOS-Unsigned-App-Bundle"]
coercion_mechanisms: ["dmg-visual-gatekeeper-bypass-coaching"]
evasion_techniques: ["standardized-162kb-www-app-dmg", "unsigned-ad-hoc-bundle"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# macOS 2026-04 MacSync 162KB 标准化无签名 DMG 模板实样（47a5467c）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82` |
| **原始交付文件名 / 归档** | `47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.dmg` |
| **归属家族 / 赛道** | `MacSync` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-04-15`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `165,927` 字节 |
| **本地落盘路径（永久留存）** | [47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.dmg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/47a5467c35b34a28/47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.dmg) |
| **本地归档路径** | [47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/47a5467c35b34a28035d82ad75b75a3c1b26bdc6891e1e342db7d4a94f31ed82.zip) |
| **父级事件档案** | [[[事件] MacSync窃密木马伪装常用桌面工具下发定制背景磁盘映像图文引导放行并骗取密码案]] |

## 2. 核心发现摘要

2026-04-15 实时捕获的 `MacSync` 162 KB 无签名 DMG（`47a5467c`），内部再次精准复现 `www.app` 极简占位结构。连同 2026-01 `Start.dmg`（48 KB）、2026-07 `Launcher.dmg`（115 KB）与 2026-09 `Wavel.dmg`，纵向实证 `MacSync` 在 2026 年四个季度均稳定保持 `<200 KB` 极简 `www.app` DMG 工业化投递模具。

## 3. 逆向与静态结构实证

- 跨季度工业化模具铁证：162 KB UDIF DMG 内嵌 `www.app` 占位启动器且零 Apple Developer ID 签名，与 1 月 `013c6bba`、7 月 `12f1e8ea` 共享完全相同的生成模板。
- 规避传统桌面应用体量特征：极小体量表明其仅承担视觉引导与二阶段 `osascript`/`curl` 触发壳职责。

## 4. 完整诱导与攻击链还原

经假工具官网或搜索广告下载 162 KB DMG -> 挂载卷内图文引导用户手动绕过 Gatekeeper 或拖入终端 -> 触发二阶段 `MacSync` 假密码框与 FDA 权限诱导。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Gatekeeper-Bypass`, `macOS-Unsigned-App-Bundle`
- **诱导心理机制**：`dmg-visual-gatekeeper-bypass-coaching`
- **对抗逃逸特征**：`standardized-162kb-www-app-dmg`, `unsigned-ad-hoc-bundle`
- **分层落地判定**：`SG` 锁定 `<250 KB` 无签名 DMG + `www.app` 模板特征；`HSDR` 与 `page-tagger` 在挂载执行阶段阻断由挂载卷派生的 `osascript`/`curl` 外联链；`3B-Agent` 串联全年度 `MacSync` 家族特征拦截。
