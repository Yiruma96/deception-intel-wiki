---
title: "[sample] Android_Coper_2026QSTileZeroLauncher_6406d67b（2026 Coper无桌面图标加壳样本：借快捷设置磁贴QS_TILE与IA_SETTINGS伪入口+res/raw/piiyq加密DEX）"
category: 高危权限诱导
platform: Android
family: Coper
sha256: 6406d67b9abef51ee7058c77f886e5828e23c1bf8f31373f8ca2df65abb5b431
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Coper__6406d67b9a.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Coper__6406d67b9a"
source_pool: Pool02_UTG_NoA11y
package_name: "com.nightcommonwz"
year: 2026
target_sdk: 33
permission_count: 40
attack_surface:
  - android_qs_tile_and_ia_settings_entry
  - android_packed_raw_dex_a11y_trojan
coercion_mechanisms:
  - empty_text_permission_list_via_quick_settings_tile
evasion_techniques:
  - zero_launcher_category_qs_tile_preferences_entry
  - encrypted_dex_in_res_raw_piiyq
  - turkish_chrome_a11y_spoof_sdk33
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
---

# [sample] Android_Coper_2026QSTileZeroLauncher_6406d67b（2026 Coper无桌面图标加壳样本：借快捷设置磁贴QS_TILE与IA_SETTINGS伪入口+res/raw/piiyq加密DEX）

> **一句话画像**：**2026 年**捕获的 `Coper` 40 权限双阶段加壳样本（`com.nightcommonwz` / `Google Chrome`，SDK 33）：彻底放弃传统 `LAUNCHER` 桌面图标入口，改由 **`QS_TILE_PREFERENCES` 下拉快捷磁贴**与 `com.android.settings.action.IA_SETTINGS` 系统设置聚合入口拉起空文本权限页，真实诱导逻辑加密藏于 `res/raw/piiyq`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `6406d67b9abef51ee7058c77f886e5828e23c1bf8f31373f8ca2df65abb5b431` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Coper` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.nightcommonwz` / `2026` / `SDK 33` / `40 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google Chrome` / `Google Chrome` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organizational Unit: Android, Organization: Unknown, Locality: Unknown, State/Province: Unknown, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `1,164,507` 字节 |
| 本地 APK 实体路径 | [Coper__6406d67b9a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Coper__6406d67b9a.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Coper__6406d67b9a.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Coper__6406d67b9a/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Coper__6406d67b9a`) |
| 挂载主事件档案 | [[[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码]] |

## 2. 实际攻击手法与静态逆向实证

- **非典型系统入口（QS Tile / IA_SETTINGS）规避沙箱实证**：传统只触发 `MAIN+LAUNCHER` 的自动化沙箱完全无法启动该样本，揭示 `SG` 静态审计非标准系统入口与加密 `res/raw` 载荷的关键价值。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 包名 com.nightcommonwz 与宣称品牌无关；2) 主 Activity com.nightcommonwz.p066z 无 LAUNCHER 类别，仅 MAIN+INFO，配合 QS_TILE_PREFERENCES 磁贴与 com.android.settings.action.IA_SETTINGS 伪装系统设置入口拉起，excludeFromRec
- **核心申请链摘要**：伪装成 Google Chrome 的双阶段加壳木马，桌面无图标、经快捷设置磁贴/伪系统设置入口拉起一个空文本的权限清单页，真实的无障碍引导与跳转逻辑藏在 res/raw/piiyq 加密 DEX 中，无障碍服务名同样冒用 Google Chrome 而描述用土耳其语要求“启用无障碍服务”。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_SYSTEM_A11Y_DESCRIPTION, CARRIER_OVERLAY_MASK_OR_GUIDE, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_MULTI_ALIAS_CAMOUFLAGE, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_qs_tile_and_ia_settings_entry, android_packed_raw_dex_a11y_trojan`
  - 诱导/胁迫机制：`empty_text_permission_list_via_quick_settings_tile`
  - 规避与对抗特征：`zero_launcher_category_qs_tile_preferences_entry, encrypted_dex_in_res_raw_piiyq, turkish_chrome_a11y_spoof_sdk33`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。
