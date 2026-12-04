---
title: "[样本] macOS行为1A-原生与脚本高仿系统密码框（实测样本与比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "macOS"
category: "[密码框诱导] Credential Phishing"
sample_scope: "macOS 标杆集30 + 全量扩展库(61簇/156家族/35良性)"
share_summary: "MalwareBazaar 25/61 簇 (41.0%)｜Objective-See 74/156 家族 (47.4%)｜标杆集 5/22 (22.7%)"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "macOS"
  - "比例基线"
---

# [样本] macOS行为1A-原生与脚本高仿系统密码框（实测样本与比例分析）

## 1. 类别定位与实采样本比例基线
- **所属样本体系**：macOS 30 标杆档案 + MalwareBazaar 61 运行期诱导簇（173 样本）+ Objective-See 156 家族
- **核心占比摘要**：MalwareBazaar 25/61 簇 (41.0%)｜Objective-See 74/156 家族 (47.4%)｜标杆集 5/22 (22.7%)

高占比核心威胁：在 MalwareBazaar 61 个运行期诱导聚类中命中 **25/61（41.0%）**，在 Objective-See 156 个家族中命中 **74/156（47.4%）**，是 macOS 窃密木马最高频的凭证诱骗手法。

## 2. 诱导机制与端侧交互特征
调用 AppleScript `display dialog ... with hidden answer` 或原生 `osascript`/系统对话框 API，高仿 macOS 系统认证弹窗（常伪装“System Preferences / Chrome / Zoom 需要更新或修复”），配合 `dscl` 本地校验密码正确性，输错即无限循环重弹直至窃取真实开机登录密码。

## 3. 标杆实采样本清单（源自 `sample_index.csv`）
| 样本编号 | 家族 | 文件名 | 来源平台 | 载体 | 鸿蒙迁移目标 | SHA-256（前16位） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `M1A-01` | **AmosStealer** | `zoom.scpt` | MalwareBazaar | AppleScript (.scpt) 弹窗 + dscl 本机口令校验循环 | UserIAM 认证宿主伪造（非系统包名弹出索密模态框） | `3803279044bccd2a...` |
| `M1A-02` | **MacSync** | `macsync.applescript` | MalwareBazaar | AppleScript (2026 MacSync) + 伪造 System Preferences 标题 | UserIAM 认证宿主伪造 | `593c2d77f1bf98f5...` |
| `M1A-03` | **Banshee** | `Banshee.zip` | Objective-See macOS Malware Collection | Mach-O + osascript 伪造系统设置密码弹窗 | UserIAM 认证宿主伪造 | `5aac4d558554a895...` |
| `M1A-04` | **PamStealer** | `PamStealer.zip` | Objective-See macOS Malware Collection | 原生 AppKit NSAlert + libpam（无 osascript） | UserIAM 认证宿主伪造 | `a149325ec7771f57...` |
| `M1A-05` | **FlexibleFerret** | `FlexibleFerret.zip` | Objective-See macOS Malware Collection | 83 MB Swift 原生 GUI 客户端（MediaPatcher.app） | UserIAM 认证宿主伪造 | `...` |

## 4. 3B Agent 端侧判定与鸿蒙 PC 迁移防线
端侧阻断非系统签名进程（尤其是 `osascript`、临时目录脚本、未公证 App）弹出含密码输入框的伪系统认证窗，并监测“弹窗关闭后紧跟 `dscl /Local/Default -authonly` 密码校验”行为链。

## 5. 关联 `[事件]` / `[APT]` 与一手溯源
- [[[事件] 仿冒DeepSeek官网谷歌广告与恶意AI技能分发BrowserVenom及AMOS]]
- [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]]
- [[[事件] Atomic macOS Stealer（AMOS）假破解与Terminal粘贴绕过Gatekeeper窃密]]
- [[[事件] macOS ClickFix 假磁盘清理与系统工具指南终端命令投递AMOS]]
- [[[事件] Poseidon与Banshee Stealer 窃用XProtect解密算法与源码泄露macOS窃密器]]
- [AmosStealer (M1A-01)](https://www.sentinelone.com/blog/atomic-stealer-threat-actor-spawns-second-variant-of-macos-malware-sold-on-telegram/)
- [AmosStealer (M1A-01)](https://bazaar.abuse.ch/sample/3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218/)
- [MacSync (M1A-02)](https://www.huntress.com/blog/reverse-engineering-the-six-stages-of-macsync-stealer-and-rat)
- [MacSync (M1A-02)](https://bazaar.abuse.ch/sample/593c2d77f1bf98f5beff03fc094b950e4e4d1c8a306397a7db1f18bda9b5c695/)
- [Banshee (M1A-03)](https://www.elastic.co/security-labs/beyond-the-wail)
- [Banshee (M1A-03)](https://github.com/objective-see/Malware/blob/main/Banshee.zip)
- [PamStealer (M1A-04)](https://www.jamf.com/blog/pamstealer-a-rust-based-macos-infostealer-that-validates-credentials-through-pam/)
- [PamStealer (M1A-04)](https://github.com/objective-see/Malware/blob/main/PamStealer.zip)
- 本地一手数据源：`11/page-tagger/macos_lure_samples_and_migration/sample_index.csv`、`full_clustered_catalog/FULL_CATALOG_SUMMARY.md`

## 6. 本地 JSON 逆向档案摘录（逐字诱骗文案与 UTG 可观测性）

- **`M1A-01` · AmosStealer**（`zoom.scpt`）：原版话术："Required App Helper. Please enter the password to start recording Zoom Meeting." 仅保留 Continue 按钮屏蔽取消，并循环调用 dscl . authonly 校验真伪。  
  - **UTG 可观测性 / 状态机**：一档自研可稳检（UTG + 窗口真实 bundleName）  
  - **脱敏实采原话 / 静态特征**：`sanitized_dialog_and_auth_lines`: repeat with currentItem in fileList；`sanitized_dialog_and_auth_lines`: end repeat；`sanitized_interesting_strings`: on checkvalid(username, password_entered)
- **`M1A-02` · MacSync**（`macsync.applescript`）：2026 年在野最新变体："You should update the settings to launch the application." 标题冒充 "System Preferences"、隐藏输入、150 秒超时重试。  
  - **UTG 可观测性 / 状态机**：一档自研可稳检（UTG + 窗口真实 bundleName）  
  - **脱敏实采原话 / 静态特征**：`sanitized_dialog_and_auth_lines`: repeat with currentItem in fileList；`sanitized_dialog_and_auth_lines`: end repeat；`sanitized_interesting_strings`: on checkvalid(username, password_entered)
- **`M1A-03` · Banshee**（`Banshee.zip`）：原版话术："To launch the application, you need to update the system settings. Please enter your password."（标题 System Preferences，结合 dscl 校验与 login.keychain-db 窃取）。  
  - **UTG 可观测性 / 状态机**：一档自研可稳检（UTG + 窗口真实 bundleName）  
  - **脱敏实采原话 / 静态特征**：`code_signing_hints`: Banshee/install_setup_v1.2.0.dmg:adhoc_or_self_signed；`inferred_harmony_permissions`: ohos.permission.ACCESS_USER_FULL_DISK；`macos_attack_patterns`: M1_DMG_GATEKEEPER_LURE
- **`M1A-04` · PamStealer**（`PamStealer.zip`）：绕过静态脚本扫描的代表样本：进程内直接用原生 NSAlert 渲染密码弹窗并用 libpam 校验本机密码。  
  - **UTG 可观测性 / 状态机**：一档自研可稳检（UTG + 窗口真实 bundleName）  
  - **脱敏实采原话 / 静态特征**：`macos_attack_patterns`: M1_DMG_GATEKEEPER_LURE；`macos_attack_patterns`: M4_NATIVE_MODAL_CRED_WALLET；`sanitized_dialog_snippets`: NSAlert
- **`M1A-05` · FlexibleFerret**（`FlexibleFerret.zip`）：83 MB 重型 Swift 客户端（bundle_id: Chrome.MediaPatcher），内置循环校验文案："Incorrect password. Please re-enter your password." / "The password field cannot be empty."  
  - **UTG 可观测性 / 状态机**：一档自研可稳检（UTG + 窗口真实 bundleName）  
  - **脱敏实采原话 / 静态特征**：`framework_hints`: Swift；`macos_attack_patterns`: M7_FUNC_PREALERT_OVERREACH；`sanitized_gui_lure_snippets`: SiblingLocationNameOrderingByteSizeBitOffsetBitSizeStmtListLowpcHighpcLanguageDiscrDiscrValueVisibilityImportS…
