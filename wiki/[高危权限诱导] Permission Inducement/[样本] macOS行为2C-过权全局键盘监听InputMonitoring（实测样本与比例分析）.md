---
title: "[样本] macOS行为2C-过权全局键盘监听InputMonitoring（实测样本与比例分析）"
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

# [样本] macOS行为2C-过权全局键盘监听InputMonitoring（实测样本与比例分析）

> 🧭 **所属界面文字与行为序列总梳理**：[【总览】权限诱骗（Android无障碍与macOS）及macOS密码框诱骗分类与占比总梳理](./%5B%E6%80%BB%E8%A7%88%5D%20%E6%9D%83%E9%99%90%E8%AF%B1%E9%AA%97%EF%BC%88Android%E6%97%A0%E9%9A%9C%E7%A2%8D%E4%B8%8EmacOS%EF%BC%89%E5%8F%8AmacOS%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%88%86%E7%B1%BB%E4%B8%8E%E5%8D%A0%E6%AF%94%E6%80%BB%E6%A2%B3%E7%90%86.md) ｜ **macOS 296 逐包总表**：[【总览】macOS 权限与密码框诱骗全量样本行为链及鸿蒙PC复现总表](./%5B%E6%80%BB%E8%A7%88%5D%20macOS%20%E6%9D%83%E9%99%90%E4%B8%8E%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E9%AA%97%E5%85%A8%E9%87%8F%E6%A0%B7%E6%9C%AC%E8%A1%8C%E4%B8%BA%E9%93%BE%E5%8F%8A%E9%B8%BF%E8%92%99PC%E5%A4%8D%E7%8E%B0%E6%80%BB%E8%A1%A8.md)


## 1. 类别定位与实采样本比例基线
- **所属样本体系**：macOS 30 标杆档案 + MalwareBazaar 61 运行期诱导簇（173 样本）+ Objective-See 156 家族
- **核心占比摘要**：归属行为2总类：MB 32/61 簇 (52.5%)｜OS 110/156 家族 (70.5%)｜标杆集 2/22 (9.1%)

行为 2 总类覆盖 MalwareBazaar **52.5%** 聚类与 Objective-See **70.5%** 家族；2C 全局键盘监听在标杆恶意集中占 **2/22（9.1%）**，与合法改键工具 Karabiner-Elements 形成精准对照。

## 2. 诱导机制与端侧交互特征
代表样本如 `ElectrumStealer` 等窃密与键盘记录家族，诱导用户授予“输入监控（Input Monitoring）”或借辅助功能注册全局事件监听（`CGEventTap`），在受害者输入加密钱包助记词、网银密码或系统口令时静默捕获全部击键。

## 3. 标杆实采样本清单（源自 `sample_index.csv`）
| 样本编号 | 家族 | 文件名 | 来源平台 | 载体 | 鸿蒙迁移目标 | SHA-256（前16位） |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `M2C-01` | **ElectrumStealer** | `ElectrumStealer.zip` | Objective-See macOS Malware Collection | 原生 Mach-O（IOHIDManagerCreate 键盘监听） | ohos.permission.HOOK_KEY_EVENT（manual_settings，无安全 Picker） | `1c2aa370007ff126...` |
| `M2C-02` | **Unattributed** | `1420302b6b023e7aa665bd421e6dc7808ed91f6c6689aeff35b80124fc04c10b` | MalwareBazaar | 8.4 MB Objective-C Mach-O（CoreGraphics + @_CGEventTapCreate + LaunchAgents） | ohos.permission.HOOK_KEY_EVENT（manual_settings） | `1420302b6b023e7a...` |

## 4. 3B Agent 端侧判定与鸿蒙 PC 迁移防线
除明确声明为输入法、快捷键映射工具的合规签名应用外，任何非预期应用申请“输入监控”TCC 权限或注册全局按键钩子均属极高危信号，3B Agent 结合应用功能语义直接拦截。

## 5. 关联 `[事件]` / `[APT]` 与一手溯源
- [【事件】 仿冒Ledger实体邮政信件附二维码诱骗输入24词助记词诈骗](../%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/%5B%E4%BA%8B%E4%BB%B6%5D%20%E4%BB%BF%E5%86%92Ledger%E5%AE%9E%E4%BD%93%E9%82%AE%E6%94%BF%E4%BF%A1%E4%BB%B6%E9%99%84%E4%BA%8C%E7%BB%B4%E7%A0%81%E8%AF%B1%E9%AA%97%E8%BE%93%E5%85%A524%E8%AF%8D%E5%8A%A9%E8%AE%B0%E8%AF%8D%E8%AF%88%E9%AA%97.md)
- [【事件】 欧美假冒Coinbase与Ledger泄露告警诱导导入预生成助记词盗币案](../%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/%5B%E4%BA%8B%E4%BB%B6%5D%20%E6%AC%A7%E7%BE%8E%E5%81%87%E5%86%92Coinbase%E4%B8%8ELedger%E6%B3%84%E9%9C%B2%E5%91%8A%E8%AD%A6%E8%AF%B1%E5%AF%BC%E5%AF%BC%E5%85%A5%E9%A2%84%E7%94%9F%E6%88%90%E5%8A%A9%E8%AE%B0%E8%AF%8D%E7%9B%97%E5%B8%81%E6%A1%88.md)
- [【事件】 Crypto Clipper剪贴板劫持木马借GitVenom与Triada替换钱包地址](./%5B%E4%BA%8B%E4%BB%B6%5D%20Crypto%20Clipper%E5%89%AA%E8%B4%B4%E6%9D%BF%E5%8A%AB%E6%8C%81%E6%9C%A8%E9%A9%AC%E5%80%9FGitVenom%E4%B8%8ETriada%E6%9B%BF%E6%8D%A2%E9%92%B1%E5%8C%85%E5%9C%B0%E5%9D%80.md)
- [ElectrumStealer (M2C-01)](https://lordx64.medium.com/how-to-extract-python-source-code-from-py2app-packed-mach-o-binaries-4da244e54c88/)
- [ElectrumStealer (M2C-01)](https://github.com/objective-see/Malware/blob/main/ElectrumStealer.zip)
- [Unattributed (M2C-02)](https://bazaar.abuse.ch/sample/1420302b6b023e7aa665bd421e6dc7808ed91f6c6689aeff35b80124fc04c10b/)
- 本地一手数据源：`11/page-tagger/macos_lure_samples_and_migration/sample_index.csv`、`full_clustered_catalog/FULL_CATALOG_SUMMARY.md`

## 6. 本地 JSON 逆向档案摘录（逐字诱骗文案与 UTG 可观测性）

- **`M2C-01` · ElectrumStealer**（`ElectrumStealer.zip`）：以钱包/辅助工具名义调用 IOHIDManagerCreate 监听全局键击，鸿蒙 PC 上 HOOK_KEY_EVENT 无安全 Picker，必须靠品类窄白名单识别。  
  - **UTG 可观测性 / 状态机**：一档基本可检（UTG 品类—权限比对 + BMS 静态元数据）  
  - **脱敏实采原话 / 静态特征**：`code_signing_hints`: ElectrumStealer/electrum-4.0.9.dmg:Developer_ID；`inferred_harmony_permissions`: ohos.permission.HOOK_KEY_EVENT；`macos_attack_patterns`: M1_DMG_GATEKEEPER_LURE
- **`M2C-02` · Unattributed**（`1420302b6b023e7aa665bd421e6dc7808ed91f6c6689aeff35b80124fc04c10b`）：链接 CoreGraphics/Security 框架，直接导入 @_CGEventTapCreate 并结合 LaunchAgents 持久化驻留。  
  - **UTG 可观测性 / 状态机**：一档基本可检（UTG + BMS 静态来源与权限）  
  - **脱敏实采原话 / 静态特征**：`sanitized_interesting_strings`: @_CGEventTapCreate；`sanitized_interesting_strings`: decrypt

<!-- LINKED_ONDISK_SAMPLES_START -->
## 7. 本库关联落盘单样本剖析直达（界面呈现文字与行为序列实证）

- [【sample】 APT_APT28_XAgent_2a854997](../%5BAPT%E6%94%BB%E5%87%BB%5D%20APT%20Campaigns/samples/%5Bsample%5D%20APT_APT28_XAgent_2a854997.md)（家族：`XAgent` · `SHA-256=2a854997a44f...`）
- [【sample】 ElectrumStealer_IOHID_M2C-01_1c2aa370](./samples/%5Bsample%5D%20ElectrumStealer_IOHID_M2C-01_1c2aa370.md)（家族：`ElectrumStealer` · `SHA-256=1c2aa370007f...`）
- [【sample】 macOS_CGEventTap_Keylogger_M2C-02_1420302b](./samples/%5Bsample%5D%20macOS_CGEventTap_Keylogger_M2C-02_1420302b.md)（家族：`macOS CGEventTap Keylogger` · `SHA-256=1420302b6b02...`）
- [【sample】 macOS_Dockster_KeyloggerLaunchAgent_8da09fec](./samples/%5Bsample%5D%20macOS_Dockster_KeyloggerLaunchAgent_8da09fec.md)（家族：`OSX.Dockster` · `SHA-256=8da09fec9262...`）
- [【sample】 macOS_EliteKeylogger_CommercialStalkerware_DMG_a9c860f8](./samples/%5Bsample%5D%20macOS_EliteKeylogger_CommercialStalkerware_DMG_a9c860f8.md)（家族：`EliteKeylogger` · `SHA-256=a9c860f8d98c...`）
- [【sample】 macOS_MB_AdhocGetKeyStealer_d998de6e](./samples/%5Bsample%5D%20macOS_MB_AdhocGetKeyStealer_d998de6e.md)（家族：`macOS-GetKeyTool` · `SHA-256=d998de6e4063...`）
- [【sample】 AoboKeylogger_Baoba_M2A-01_7ee8801e](./samples/%5Bsample%5D%20AoboKeylogger_Baoba_M2A-01_7ee8801e.md)（家族：`AoboKeylogger` · `SHA-256=7ee8801e033b...`）
- [【sample】 macOS_MB_UnsignedTCCSpyMachO_f409b059](./samples/%5Bsample%5D%20macOS_MB_UnsignedTCCSpyMachO_f409b059.md)（家族：`macOS-TCCSpy` · `SHA-256=f409b059205d...`）
- [【sample】 OSX_EvilQuest_KeyloggerRansom_5a024ffa](./samples/%5Bsample%5D%20OSX_EvilQuest_KeyloggerRansom_5a024ffa.md)（家族：`OSX.EvilQuest` · `SHA-256=5a024ffabefa...`）
<!-- LINKED_ONDISK_SAMPLES_END -->
