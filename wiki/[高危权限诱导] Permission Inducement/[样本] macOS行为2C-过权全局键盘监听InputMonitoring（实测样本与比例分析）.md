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
- [[[事件] 仿冒Ledger实体邮政信件附二维码诱骗输入24词助记词诈骗]]
- [[[事件] 欧美假冒Coinbase与Ledger泄露告警诱导导入预生成助记词盗币案]]
- [[[事件] Crypto Clipper剪贴板劫持木马借GitVenom与Triada替换钱包地址]]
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
