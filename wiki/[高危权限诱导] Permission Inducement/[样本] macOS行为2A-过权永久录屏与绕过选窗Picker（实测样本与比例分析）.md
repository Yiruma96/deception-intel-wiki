---
title: "[样本] macOS行为2A-过权永久录屏与绕过选窗Picker（实测样本与比例分析）"
schema_version: "2.3"
entry_type: "样本"
platform: "macOS"
category: "[高危权限诱导] Permission Inducement"
sample_scope: "macOS 标杆集30 + 全量扩展库(61簇/156家族/35良性)"
share_summary: "归属行为2总类：MB 32/61 簇 (52.5%)｜OS 110/156 家族 (70.5%)｜标杆集 2/22 (9.1%)"
updated: "2026-12-04"
tags:
  - "样本分析"
  - "macOS"
  - "比例基线"
---

# [样本] macOS行为2A-过权永久录屏与绕过选窗Picker（实测样本与比例分析）

## 1. 类别定位与实采样本比例基线
- **所属样本体系**：macOS 30 标杆档案 + MalwareBazaar 61 运行期诱导簇（173 样本）+ Objective-See 156 家族
- **核心占比摘要**：归属行为2总类：MB 32/61 簇 (52.5%)｜OS 110/156 家族 (70.5%)｜标杆集 2/22 (9.1%)

行为 2（过权索取/绕过 Picker，含 2A 录屏、2B 全盘、2C 键盘监听）合计在 MalwareBazaar 61 簇中高达 **32/61（52.5%）**，在 Objective-See 156 家族中高达 **110/156（70.5%）**；其中 2A 录屏在标杆恶意集中占 **2/22（9.1%）**。

## 2. 诱导机制与端侧交互特征
恶意监控与窃密木马（如 AoboKeylogger、CloudMensis）借口截图、会议协作或故障排查，绕过系统单次安全选窗 Picker，直接诱导用户在“隐私与安全性 → 录屏与系统录音”中授予永久全屏录制 TCC 权限，随后在后台静默定时截屏回传。

## 3. 标杆实采样本清单（源自 `sample_index.csv`）
| 样本编号 | 家族 | 文件名 | 来源平台 | 载体 | 鸿蒙迁移目标 | SHA-256（前16位） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `M2A-01` | **AoboKeylogger (Baoba)** | `AoboKeylogger (Baoba).zip` | Objective-See macOS Malware Collection | 原生 Mach-O + System Preferences 诱导 | ohos.permission.CUSTOM_SCREEN_RECORDING（manual_settings） | `7ee8801e033b886b...` |
| `M2A-02` | **CloudMensis** | `CloudMensis.zip` | Objective-See macOS Malware Collection | 原生间谍软件（CGDisplayCreateImage + TCC 探测） | ohos.permission.CUSTOM_SCREEN_RECORDING + HOOK_KEY_EVENT | `1c2ee16e7871be0a...` |

## 4. 3B Agent 端侧判定与鸿蒙 PC 迁移防线
对比应用声明的功能品类与永久录屏权限的必要性：非录屏/远程协作类应用索取永久录屏 TCC 授权，或绕过单窗 Picker 强求全屏权限时触发高危预警。

## 5. 关联 `[事件]` / `[APT]` 与一手溯源
- [[[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动]]
- [[[APT] FinSpy FinFisher 仿冒Adobe Flash跨平台监控木马投放]]
- [AoboKeylogger (Baoba) (M2A-01)](https://www.symantec.com/security_response/writeup.jsp?docid=2009-102722-1157-99)
- [AoboKeylogger (Baoba) (M2A-01)](https://github.com/objective-see/Malware/blob/main/AoboKeylogger%20%28Baoba%29.zip)
- [CloudMensis (M2A-02)](https://www.welivesecurity.com/2022/07/19/i-see-what-you-did-there-look-cloudmensis-macos-spyware/)
- [CloudMensis (M2A-02)](https://github.com/objective-see/Malware/blob/main/CloudMensis.zip)
- 本地一手数据源：`11/page-tagger/macos_lure_samples_and_migration/sample_index.csv`、`full_clustered_catalog/FULL_CATALOG_SUMMARY.md`

## 6. 本地 JSON 逆向档案摘录（逐字诱骗文案与 UTG 可观测性）

- **`M2A-01` · AoboKeylogger (Baoba)**（`AoboKeylogger (Baoba).zip`）：通过静默截屏命令 screencapture -xC 与 AXUIElement 监控桌面，并引导前往 System Preferences 开启永久权限。  
  - **UTG 可观测性 / 状态机**：一档基本可检（UTG 品类—权限比对 + BMS 静态元数据）  
  - **脱敏实采原话 / 静态特征**：`inferred_harmony_permissions`: ohos.permission.ACCESS_USER_FULL_DISK；`inferred_harmony_permissions`: ohos.permission.CONTROL_DEVICE；`macos_attack_patterns`: M1_DMG_GATEKEEPER_LURE
- **`M2A-02` · CloudMensis**（`CloudMensis.zip`）：调用 CGDisplayCreateImage 持续截屏并检测 com.apple.TCC 数据库状态，以非专业录屏身份索取永久屏幕访问。  
  - **UTG 可观测性 / 状态机**：一档基本可检（UTG + BMS 静态来源与声明权限）  
  - **脱敏实采原话 / 静态特征**：`inferred_harmony_permissions`: ohos.permission.CUSTOM_SCREEN_RECORDING；`inferred_harmony_permissions`: ohos.permission.HOOK_KEY_EVENT；`macos_attack_patterns`: M6_SYS_MASQUERADE_DELAY
