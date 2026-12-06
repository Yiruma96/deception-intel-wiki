---
title: "[sample] Android_SpyMax_IraqiCert_BitstringParallelAdminSu_7c87a510（SpyMax位串开关并发提权实样AppName/Service：伊拉克证书+空说明设备管理器+裸跳无障碍+su提权+spyandroid字符替换）"
category: 高危权限诱导
platform: Android/APK
family: SpyMax
sha256: 7c87a510ff43866ba135c3ab6623b1fab5d6924d6238daafc68276eda8c55bf6
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyMax__7c87a510ff.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SpyMax__7c87a510ff"
source_pool: Pool02_UTG_NoA11y
attack_surface:
  - android_accessibility_hijack
  - android_device_admin_lock
  - android_root_su_escalation
coercion_mechanisms:
  - generic_service_blank_explanation_disguise
  - cold_start_finish_background_bare_jump
evasion_techniques:
  - bitstring_config_parallel_a11y_admin_su
  - empty_buildconfig_flavor_admin_explanation
  - spyandroid_placeholder_string_replace
  - iraqi_builder_cert_arshad_alkaabi
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
---

# [sample] Android_SpyMax_IraqiCert_BitstringParallelAdminSu_7c87a510（SpyMax位串开关并发提权实样AppName/Service：伊拉克证书+空说明设备管理器+裸跳无障碍+su提权+spyandroid字符替换）

> **一句话画像**：`SpyMax` 并发提权实样（`yps.eton.application`，57 项权限，伊拉克证书 `arshad.alkaabi96@gmail.com`）：入口 Activity 立即销毁并由后台线程按配置位串**并发触发无障碍裸跳、空说明设备管理器（`ADD_EXPLANATION=BuildConfig.FLAVOR=""`）与 `su` Root 提权**，系统无障碍列表仅显示极度泛化的 **`Service`** 且省略说明，关键字符串以 `"spyandroid"` 占位符经 `String.replace` 运行期还原。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `7c87a510ff43866ba135c3ab6623b1fab5d6924d6238daafc68276eda8c55bf6` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `SpyMax` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2020` / `partial_dynamic_or_remote` |
| 包名 / 显示名 / TargetSDK | `yps.eton.application` / `AppName` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `57` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Email Address: arshad.alkaabi96@gmail.com, Common Name: arshad ali, Organizational Unit: sector2, Organization: non, Locality: diwanea, State/Province: non, Country: iq` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_find_by_text, device_admin_lock, device_admin_reset_pwd, device_admin_wipe, dynamic_dex_loader, keyguard_pin_check, mediaprojection_capture, type_accessibility_overlay, virtual_display` |
| 本地 APK 实体路径 | [SpyMax__7c87a510ff.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyMax__7c87a510ff.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyMax__7c87a510ff.apk`) |
| 本地 UTG/静态审计目录 | [SpyMax__7c87a510ff](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__7c87a510ff) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyMax__7c87a510ff/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控]] |

## 2. 实际攻击手法与静态逆向实证

- **与同家族跨国黑产证书关联实证**：该 `arshad.alkaabi96@gmail.com`（伊拉克迪瓦尼亚省）与本库前序波次捕获的另一起 `SpyMax` 样本共享完全一致的私钥指纹，而包名 `yps.eton.application` 又与阿尔及利亚证书 `SpyNote`（`0f0f86e0`）同源，直接证明地下 RAT 生成器包名模板的高度复用。
- **空说明 `DeviceAdmin` 隐藏风险告知**：刻意将 `EXTRA_ADD_EXPLANATION` 设为空串减少系统激活弹窗的可疑信息量。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_device_admin_lock, android_root_su_escalation`
  - 诱导/胁迫机制：`generic_service_blank_explanation_disguise, cold_start_finish_background_bare_jump`
  - 规避与对抗特征：`bitstring_config_parallel_a11y_admin_su, empty_buildconfig_flavor_admin_explanation, spyandroid_placeholder_string_replace, iraqi_builder_cert_arshad_alkaabi`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出 `yps.eton.application` 黑产默认包名 + `spyandroid` 字符替换模式 + `Service` 泛化裸无障碍 + 57 项全量高危权限。
  - **HSDR（高敏行为识别）**：拦截冷启动后台线程并发触发无障碍设置跳转、`DeviceAdmin` 激活及 `su` 提权命令。
