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

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](../%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](../%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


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
- [【事件】 ClickLock与MacSync与AmnesiaStealer的macOS伪验证命令诱导](../%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20ClickLock%E4%B8%8EMacSync%E4%B8%8EAmnesiaStealer%E7%9A%84macOS%E4%BC%AA%E9%AA%8C%E8%AF%81%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC.md)
- [【事件】 仿冒DeepSeek官网谷歌广告与恶意AI技能分发BrowserVenom及AMOS](../%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20%E4%BB%BF%E5%86%92DeepSeek%E5%AE%98%E7%BD%91%E8%B0%B7%E6%AD%8C%E5%B9%BF%E5%91%8A%E4%B8%8E%E6%81%B6%E6%84%8FAI%E6%8A%80%E8%83%BD%E5%88%86%E5%8F%91BrowserVenom%E5%8F%8AAMOS.md)
- [【事件】 Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密](./%5B%E4%BA%8B%E4%BB%B6%5D%20Atomic_macOS_Stealer_AMOS%E6%90%9C%E7%B4%A2%E5%B9%BF%E5%91%8A%E5%81%87Homebrew%E4%B8%8E%E6%AD%BB%E5%BE%AA%E7%8E%AF%E7%B3%BB%E7%BB%9F%E5%AF%86%E7%A0%81%E6%A1%86%E7%AA%83%E5%AF%86.md)
- [【事件】 Atomic macOS Stealer（AMOS）假破解与Terminal粘贴绕过Gatekeeper窃密](../%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20Atomic%20macOS%20Stealer%EF%BC%88AMOS%EF%BC%89%E5%81%87%E7%A0%B4%E8%A7%A3%E4%B8%8ETerminal%E7%B2%98%E8%B4%B4%E7%BB%95%E8%BF%87Gatekeeper%E7%AA%83%E5%AF%86.md)
- [【事件】 macOS ClickFix 假磁盘清理与系统工具指南终端命令投递AMOS](../%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20macOS%20ClickFix%20%E5%81%87%E7%A3%81%E7%9B%98%E6%B8%85%E7%90%86%E4%B8%8E%E7%B3%BB%E7%BB%9F%E5%B7%A5%E5%85%B7%E6%8C%87%E5%8D%97%E7%BB%88%E7%AB%AF%E5%91%BD%E4%BB%A4%E6%8A%95%E9%80%92AMOS.md)
- [MacSync (M1B-01)](https://www.huntress.com/blog/reverse-engineering-the-six-stages-of-macsync-stealer-and-rat)
- [MacSync (M1B-01)](https://bazaar.abuse.ch/sample/f668ba1794464bcdb5a2428dfcc7230a3aaee208e917ef4b7d2a34e0d3ec3c22/)
- [FlutterShell (M1B-02)](https://unit42.paloaltonetworks.com/operation-flutterbridge-fluttershell-backdoor/)
- [FlutterShell (M1B-02)](https://github.com/objective-see/Malware/blob/main/FlutterShell.zip)
- [CreativeUpdate (M1B-03)](https://objective-see.com/blog/blog_0x29.html)
- [CreativeUpdate (M1B-03)](https://github.com/objective-see/Malware/blob/main/CreativeUpdate.zip)
- 本地一手数据源：`11/page-tagger/macos_lure_samples_and_migration/sample_index.csv`、`full_clustered_catalog/FULL_CATALOG_SUMMARY.md`

## 6. 本地 JSON 逆向档案摘录（逐字诱骗文案与 UTG 可观测性）

- **`M1B-01` · MacSync**（`SPAM.zip`）：2026 MacSync 多层 base64+gzip 载荷与内嵌 AppleLake 伪装容器，印证静态文本与原生树盲区。  
  - **UTG 可观测性 / 状态机**：二档外部依赖（局部自绘模态窗按需截屏 OCR）  
  - **脱敏实采原话 / 静态特征**：`sanitized_dialog_and_auth_lines`: repeat with currentItem in fileList；`sanitized_dialog_and_auth_lines`: end repeat；`sanitized_interesting_strings`: d13798=$(base64 -D <<'PAYLOAD_m922215011353' \| gunzip
- **`M1B-02` · FlutterShell**（`FlutterShell.zip`）：采用 Flutter 自绘管线（io.flutter.flutter-macos）渲染桌面窗口，原生无障碍控件树缺失文本节点，对应鸿蒙 PC 自绘模态窗 OCR 兜底需求。  
  - **UTG 可观测性 / 状态机**：二档外部依赖（局部自绘模态窗按需截屏 OCR）  
  - **脱敏实采原话 / 静态特征**：`framework_hints`: Flutter；`sanitized_gui_lure_snippets`: windowShouldZoom:toFrame:；`sanitized_gui_lure_snippets`: @_OBJC_CLASS_$_NSAlert
- **`M1B-03` · CreativeUpdate**（`CreativeUpdate.zip`）：64 MB Qt 框架伪装浏览器/创意软件更新器，说明桌面端非原生框架广泛存在，单靠原生 UTG 控件树存在文本盲区。  
  - **UTG 可观测性 / 状态机**：二档外部依赖（局部自绘模态窗按需截屏 OCR）  
  - **脱敏实采原话 / 静态特征**：`framework_hints`: Qt；`macos_attack_patterns`: M1_DMG_GATEKEEPER_LURE；`sanitized_gui_lure_snippets`: Key_ZoomIn

<!-- LINKED_ONDISK_SAMPLES_START -->
## 7. 本库关联落盘单样本剖析直达（界面呈现文字与行为序列实证）

- [【sample】 macOS_202604_Lazarus_NativeSwiftUIFramework_216MB_TelegramBotC2_MachO_da4c156e](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20macOS_202604_Lazarus_NativeSwiftUIFramework_216MB_TelegramBotC2_MachO_da4c156e.md)（家族：`Lazarus-SwiftUI-Telegram-MachO` · `SHA-256=da4c156e240b...`）
- [【sample】 FlutterShell_FlutterMacOS_M1B-02](./samples/%5Bsample%5D%20FlutterShell_FlutterMacOS_M1B-02.md)（家族：`FlutterShell` · `SHA-256=ee86aa251277...`）
- [【sample】 macOS_202601_MacSync_FakeWeb3Game_OathboundLegends_UDIF_DMG_cbe6067a](./samples/%5Bsample%5D%20macOS_202601_MacSync_FakeWeb3Game_OathboundLegends_UDIF_DMG_cbe6067a.md)（家族：`MacSync-FakeGame-DMG` · `SHA-256=cbe6067a9e1a...`）
- [【sample】 macOS_202610_MacSync_Zsh_YouthfulIntelligence_SharedApiKey_93e784fd](./samples/%5Bsample%5D%20macOS_202610_MacSync_Zsh_YouthfulIntelligence_SharedApiKey_93e784fd.md)（家族：`MacSync-Stealer` · `SHA-256=93e784fdb589...`）
- [【sample】 macOS_202611_MacSync_Zsh_GzipBase64_FilelessCurlOsascript_cd86aee4](./samples/%5Bsample%5D%20macOS_202611_MacSync_Zsh_GzipBase64_FilelessCurlOsascript_cd86aee4.md)（家族：`MacSync-Stealer` · `SHA-256=cd86aee4882b...`）
- [【sample】 macOS_202612_MacSync_NativeObjCMachO_WaaakoLauncher_XUploadToken_4a7c2ec2](./samples/%5Bsample%5D%20macOS_202612_MacSync_NativeObjCMachO_WaaakoLauncher_XUploadToken_4a7c2ec2.md)（家族：`MacSync-Native-MachO` · `SHA-256=4a7c2ec21e4e...`）
- [【sample】 macOS_MacSync_2026Apr_2MBArchiveStealer_23026395](./samples/%5Bsample%5D%20macOS_MacSync_2026Apr_2MBArchiveStealer_23026395.md)（家族：`MacSync` · `SHA-256=2302639595cb...`）
- [【sample】 MacStealer_EsbuildNode9Hit_d72c1c75](./samples/%5Bsample%5D%20MacStealer_EsbuildNode9Hit_d72c1c75.md)（家族：`MacStealer-EsbuildJS` · `SHA-256=d72c1c75958a...`）
- [【sample】 MacStealer_FudCityNetPHP_9b5ba906](./samples/%5Bsample%5D%20MacStealer_FudCityNetPHP_9b5ba906.md)（家族：`MacStealer-FudCity` · `SHA-256=9b5ba906608c...`）
- [【sample】 MacStealer_RustEguiHeartbreaker_6bdf42a5](./samples/%5Bsample%5D%20MacStealer_RustEguiHeartbreaker_6bdf42a5.md)（家族：`Heartbreaker-RustStealer` · `SHA-256=6bdf42a575d2...`）
<!-- LINKED_ONDISK_SAMPLES_END -->
