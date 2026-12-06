---
title: "[sample] Android_Hawkshaw_IdeaSecurity_NICFSCert_6PermSerialChain_fa7fcbf0（Hawkshaw远控Idea Security：6大高危权限串行逼权链+不可取消循环弹窗+获权瞬间GLOBAL_ACTION_BACK关设置页）"
category: 高危权限诱导
platform: Android/APK
family: Hawkshaw
sha256: fa7fcbf01a252e1f0d3028512e5d58ab18674bc415d4956e28d1e3fea835d724
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\hawkshaw__fa7fcbf01a.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\hawkshaw__fa7fcbf01a"
source_pool: Pool02_UTG_NoA11y
attack_surface:
  - android_accessibility_hijack
  - android_device_admin_lock
  - android_mediaprojection_capture
  - android_notification_listener
coercion_mechanisms:
  - non_cancelable_alertdialog_refusal_loop
  - 6_stage_serial_permission_gauntlet
evasion_techniques:
  - instant_global_action_back_settings_dismiss
  - package_display_namespace_triple_mismatch
  - hw_app_name_system_settings_residue
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
---

# [sample] Android_Hawkshaw_IdeaSecurity_NICFSCert_6PermSerialChain_fa7fcbf0（Hawkshaw远控Idea Security：6大高危权限串行逼权链+不可取消循环弹窗+获权瞬间GLOBAL_ACTION_BACK关设置页）

> **一句话画像**：`Hawkshaw` 商业间谍远控实样 `Idea Security`（`com.demo.testing`，42 项权限，签名含 `O=NICFS, L=New Delhi`）：以不可取消的原生 `AlertDialog` 将用户死循环送往系统无障碍设置，随即沿**电池白名单 → 无障碍 → 录屏（`MediaProjection`）→ 通知监听 → 设备管理器（锁屏/改密/擦除）→ 悬浮窗** 6 连环串行逼权，并在无障碍开启瞬间调用 `GLOBAL_ACTION_BACK` 强行关闭设置页防止用户反悔。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `fa7fcbf01a252e1f0d3028512e5d58ab18674bc415d4956e28d1e3fea835d724` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `Hawkshaw` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2021` / `clear` |
| 包名 / 显示名 / TargetSDK | `com.demo.testing` / `Idea Security` / `SDK 28` |
| 权限数 / 无障碍 / 设备管理 / VPN | `42` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Common Name: Sharon Isaac John, Organizational Unit: NICFS, Organization: NICFS, Locality: Delhi, State/Province: New Delhi, Country: 91` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_global_action, device_admin_lock, device_admin_reset_pwd, device_admin_wipe, keyguard_pin_check, mediaprojection_capture, notif_listener_jump, package_installer_session, virtual_display` |
| 本地 APK 实体路径 | [hawkshaw__fa7fcbf01a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hawkshaw__fa7fcbf01a.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\hawkshaw__fa7fcbf01a.apk`) |
| 本地 UTG/静态审计目录 | [hawkshaw__fa7fcbf01a](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/hawkshaw__fa7fcbf01a) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/hawkshaw__fa7fcbf01a/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **六连环全栈监控权限收割链**：静态 DEX 实证全量命中 `device_admin_lock/reset_pwd/wipe`、`mediaprojection_capture`、`notif_listener_jump`、`keyguard_pin_check` 与 `a11y_global_action`。
- **三重身份错配 + `System Settings` 残留**：包名 `com.demo.testing`、展示名 `Idea Security` 与代码空间 `me.hawkshaw` 三者背离，且 `strings.xml` 残留 `hw_app_name="System Settings"` 企图混充系统组件。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_device_admin_lock, android_mediaprojection_capture, android_notification_listener`
  - 诱导/胁迫机制：`non_cancelable_alertdialog_refusal_loop, 6_stage_serial_permission_gauntlet`
  - 规避与对抗特征：`instant_global_action_back_settings_dismiss, package_display_namespace_triple_mismatch, hw_app_name_system_settings_residue`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：命中 `me.hawkshaw` 家族代码指纹 + 42 项全量监控权限（`lockNow`/`resetPassword`/`wipeData` + `MediaProjection` + 无障碍 + 通知监听）。
  - **HSDR（高敏行为识别）**：检测短时间窗内连续 3+ 次跳转不同系统高危授权页的“串行逼权波峰”及获权后毫秒级触发 `GLOBAL_ACTION_BACK`。
  - **page-tagger / 3B-Agent**：拦截不可取消的泛化安全弹窗与连续逼权路径。
