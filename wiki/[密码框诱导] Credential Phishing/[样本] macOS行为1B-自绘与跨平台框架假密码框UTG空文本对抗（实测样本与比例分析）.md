---
title: "[样本] macOS行为1B-自绘与跨平台框架假密码框UTG空文本对抗（实测样本与比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "macOS"
category: "[密码框诱导] Credential Phishing"
sample_scope: "macOS 标杆集30 + 全量扩展库(61簇/156家族/35良性)"
share_summary: "MalwareBazaar 11/61 簇 (18.0%)｜标杆集 3/22 (13.6%)"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "macOS"
  - "比例基线"
---

# [样本] macOS行为1B-自绘与跨平台框架假密码框UTG空文本对抗（实测样本与比例分析）

## 1. 类别定位与实采样本比例基线
- **所属样本体系**：macOS 30 标杆档案 + MalwareBazaar 61 运行期诱导簇（173 样本）+ Objective-See 156 家族
- **核心占比摘要**：MalwareBazaar 11/61 簇 (18.0%)｜标杆集 3/22 (13.6%)

在 MalwareBazaar 61 个运行期诱导聚类中命中 **11/61（18.0%）**，标杆集占 **3/22（13.6%）**（含 `MacSync/SPAM.zip`、`FlutterShell`、`CreativeUpdate`）。

## 2. 诱导机制与端侧交互特征
放弃容易被系统 API 钩子捕获的 `osascript`，改用 Flutter、Electron、SwiftUI 或自绘 Canvas 渲染高仿系统密码框。其最大对抗性在于**导致传统辅助功能 UTG 控件树出现空文本/无语义节点**，试图绕过纯文本规则检测。

## 3. 标杆实采样本清单（源自 `sample_index.csv`）
| 样本编号 | 家族 | 文件名 | 来源平台 | 载体 | 鸿蒙迁移目标 | SHA-256（前16位） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `M1B-01` | **MacSync** | `SPAM.zip` | MalwareBazaar | 多层混淆载荷 + 桌面封装容器（AppleLake 伪装） | 自绘 WebView / Canvas 假密码框（绕过原生控件树） | `f668ba1794464bcd...` |
| `M1B-02` | **FlutterShell** | `FlutterShell.zip` | Objective-See macOS Malware Collection | 40 MB Flutter 自绘引擎桌面客户端（PDF-Brain.dmg / PodcastsLounge.dmg） | 自绘 Canvas / XComponent 假认证框 | `...` |
| `M1B-03` | **CreativeUpdate** | `CreativeUpdate.zip` | Objective-See macOS Malware Collection | 64 MB Qt 跨平台自绘桌面客户端（内嵌无签名 QtCore.framework） | 自绘 WebView / Qt 假认证与授权引导框 | `...` |

## 4. 3B Agent 端侧判定与鸿蒙 PC 迁移防线
必须采用 **UTG + 局部窗口视觉（OCR/多模态 3B Agent）两档协同**：当非系统进程全屏/居中渲染密码框且 UTG 节点文本缺失时，自动触发高档视觉截屏识别，彻底消除空文本对抗盲区。

## 5. 关联 `[事件]` / `[APT]` 与一手溯源
- [[[事件] ClickLock与MacSync与AmnesiaStealer的macOS伪验证命令诱导]]
- [[[事件] 仿冒DeepSeek官网谷歌广告与恶意AI技能分发BrowserVenom及AMOS]]
- [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]]
- [[[事件] Atomic macOS Stealer（AMOS）假破解与Terminal粘贴绕过Gatekeeper窃密]]
- [[[事件] macOS ClickFix 假磁盘清理与系统工具指南终端命令投递AMOS]]
- [MacSync (M1B-01)](https://www.huntress.com/blog/reverse-engineering-the-six-stages-of-macsync-stealer-and-rat)
- [MacSync (M1B-01)](https://bazaar.abuse.ch/sample/f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22/)
- [FlutterShell (M1B-02)](https://unit42.paloaltonetworks.com/operation-flutterbridge-fluttershell-backdoor/)
- [FlutterShell (M1B-02)](https://github.com/objective-see/Malware/blob/main/FlutterShell.zip)
- [CreativeUpdate (M1B-03)](https://objective-see.com/blog/blog_0x29.html)
- [CreativeUpdate (M1B-03)](https://github.com/objective-see/Malware/blob/main/CreativeUpdate.zip)
- 本地一手数据源：`11/page-tagger/macos_lure_samples_and_migration/sample_index.csv`、`full_clustered_catalog/FULL_CATALOG_SUMMARY.md`
