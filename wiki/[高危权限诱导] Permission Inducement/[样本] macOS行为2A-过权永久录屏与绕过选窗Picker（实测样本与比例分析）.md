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

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](./%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](./%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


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
- [【APT】 LightSpy iOS WebKit漏洞模块化插件监控与破坏行动](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/%5BAPT%5D%20LightSpy%20iOS%20WebKit%E6%BC%8F%E6%B4%9E%E6%A8%A1%E5%9D%97%E5%8C%96%E6%8F%92%E4%BB%B6%E7%9B%91%E6%8E%A7%E4%B8%8E%E7%A0%B4%E5%9D%8F%E8%A1%8C%E5%8A%A8.md)
- [【APT】 FinSpy FinFisher 仿冒Adobe Flash跨平台监控木马投放](./%5BAPT%5D%20FinSpy%20FinFisher%20%E4%BB%BF%E5%86%92Adobe%20Flash%E8%B7%A8%E5%B9%B3%E5%8F%B0%E7%9B%91%E6%8E%A7%E6%9C%A8%E9%A9%AC%E6%8A%95%E6%94%BE.md)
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

<!-- LINKED_ONDISK_SAMPLES_START -->
## 7. 本库关联落盘单样本剖析直达（界面呈现文字与行为序列实证）

- [【sample】 APT_HackingTeam_CrisisMac_58e4e485](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_HackingTeam_CrisisMac_58e4e485.md)（家族：`OSX.Crisis-HackingTeam` · `SHA-256=58e4e4853c6c...`）
- [【sample】 macOS_BlackHole_FakePasswordTextField_d1a0c589](./samples/%5Bsample%5D%20macOS_BlackHole_FakePasswordTextField_d1a0c589.md)（家族：`OSX.BlackHole` · `SHA-256=d1a0c589b3ac...`）
- [【sample】 CloudMensis_WindowServer_1c2ee16e](./samples/%5Bsample%5D%20CloudMensis_WindowServer_1c2ee16e.md)（家族：`CloudMensis` · `SHA-256=1c2ee16e7871...`）
- [【sample】 macOS_Janicab_UnicodeRTLOSigned_962b879e](./samples/%5Bsample%5D%20macOS_Janicab_UnicodeRTLOSigned_962b879e.md)（家族：`OSX.Janicab` · `SHA-256=962b879e9c5c...`）
- [【sample】 macOS_LazarusYort_DotHiddenFlash_ValidMacDevCert_e472ffb6](./samples/%5Bsample%5D%20macOS_LazarusYort_DotHiddenFlash_ValidMacDevCert_e472ffb6.md)（家族：`Lazarus-Yort` · `SHA-256=e472ffb6fb34...`）
- [【sample】 macOS_NightPaw_SystemEventsRename_d64e2688](./samples/%5Bsample%5D%20macOS_NightPaw_SystemEventsRename_d64e2688.md)（家族：`NightPaw` · `SHA-256=d64e2688344c...`）
- [【sample】 macOS_XcodeSpy_SecondHuobi_TCCSupplyChain_6d93a714](./samples/%5Bsample%5D%20macOS_XcodeSpy_SecondHuobi_TCCSupplyChain_6d93a714.md)（家族：`XcodeSpy` · `SHA-256=6d93a714dd00...`）
<!-- LINKED_ONDISK_SAMPLES_END -->
