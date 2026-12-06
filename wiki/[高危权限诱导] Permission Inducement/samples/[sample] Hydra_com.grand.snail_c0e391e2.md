---
title: "[sample] Hydra (com.grand.snail / c0e391e2) Commerzbank德国商业银行全屏四步禁返回教学+关Play Protect与小米三星专页弹窗逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Hydra"
platform: "Android"
sha256: "c0e391e254b74359896d287069883652a4b8bfd9ce2fd20a3cd7b441e1cbd600"
package: "com.grand.snail"
parent_event: "../[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hydra__c0e391e254.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hydra__c0e391e254"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_overlay", "android_media_projection", "android_device_admin", "android_default_sms", "android_banking_overlay"]
coercion_mechanisms: ["fullscreen_4step_non_backable_dialog", "oncancel_immediate_relaunch", "120s_alarm_persistent_recheck", "play_protect_disable_lure", "oem_xiaomi_samsung_dedicated_dialogs"]
evasion_techniques: ["blank_a11y_label_and_description", "settings_alias_camouflage", "google_do_not_disable_admin_label", "hide_app_icon"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] Hydra (`com.grand.snail` / `c0e391e2`) Commerzbank 德国商业银行全屏四步禁返回教学 + 关 Play Protect 与小米/三星专页弹窗逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Hydra** → [Hydra 安卓银行木马诱开无障碍权限案](../[事件]%20Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限.md) |
| 完整 SHA-256 | `c0e391e254b74359896d287069883652a4b8bfd9ce2fd20a3cd7b441e1cbd600` |
| 包名 / 年份 / 大小 | `com.grand.snail` / 2023 / `1,074,122` 字节 |
| 桌面名 / 伪装别名 / 服务名 | 主名：`Commerzbank Sicherheitsupdate`（德国商业银行安全更新）｜ 第二别名：`Settings`（系统设置图标）｜ 无障碍服务：**既无 label 又无 description** |
| 无障碍服务类名 | `com.grand.snail.bot.components.injects.system.InjAccessibilityService` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · `isAccessibilityTool=False` · 全局通配监听 |
| 共现高危权限 | `CALL_PHONE`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `REQUEST_INSTALL_PACKAGES`, `SEND_SMS`, `SYSTEM_ALERT_WINDOW`, `WRITE_SETTINGS`；另索 `MediaProjection` + `DeviceAdmin` |
| 静态可见性 / 真机复现 | `clear`（全明文 Java + 布局资源）｜ 真机 UTG 已复现（`5` 节点 / `6` 边） |
| 本地落盘样本路径 | [Hydra__c0e391e254.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hydra__c0e391e254.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hydra__c0e391e254.apk`) |
| 真机 UTG 与静态审计目录 | [Hydra__c0e391e254](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hydra__c0e391e254) |

## 2. 全屏禁返回四步教学 + 厂商差异化弹窗与 Play Protect 拆盾链

1. **屏蔽返回键的全屏四步教学弹窗（UTG Step 1）**：冷启动经透明全屏 `RootMainActivity` 立刻进入 `PermissionsActivity` 弹出 `InstructionDialog`（`onBackPressed` 空实现彻底屏蔽返回键，`OnCancelListener` 被外部取消即立刻 `PermissionsActivity.start()` 重拉！），正文呈现标准四步分步引导：
   - `"In order for the latest version of Commerzbank Sicherheitsupdate to work, you will need to enable accessibility. Please follow the steps below: Step 1 - Go to 'Settings' / Step 2 - Open 'Accessibility' / Step 3 - Open 'Installed Services' / Step 4 - Turn 'Commerzbank Sicherheitsupdate' on"` + 唯一按钮 `GO TO SETTINGS`。
2. **小米/三星专属引导分支 + 120 秒 Alarm 常驻复检**：针对小米机型首启额外弹出 `XiaomiEnableBackgroundActivityDialog`（`"Step 2 - Allow to display pop-up windows from background mode"`），针对三星弹出 `SamsungShowTopDialog`（`"Give permission to 'Appear on top'"`）；点 `GO TO SETTINGS` 后挂起常驻通知 `"Please enable Portal service under Accessibility settings"` 并注册每 120 秒唤醒一次 `MainReceiver` 的 `AlarmManager` 定时复查。
3. **显式教唆关闭 Play Protect 拆盾 + 冒名 Google 设备管理器**：`checkAllPermissions` 顺次索取悬浮窗、`MediaProjection` 录屏、通知监听、默认短信、电池白名单与设备管理器（`HelperAdmin$MyHomeReceiver` 将 label 与 description 伪造为 `"Google - do not disable this app"`），并通过 `requestPlayProtect` 直接教唆受害者拆盾：`"To install Security update you must disable 'Scan device' option!"`。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`com.grand.snail.bot.PermissionsActivity.onResume / requestServices / checkAllPermissions / startMonitor`；`InstructionDialog.onCreate / onBackPressed`；`XiaomiEnableBackgroundActivityDialog` / `SamsungShowTopDialog`；`InjAccessibilityService`；`res/layout/instruction_dialog.xml`。
- **逐字原文**：`"In order for the latest version of Commerzbank Sicherheitsupdate to work, you will need to enable accessibility..."` ｜ `"To install Security update you must disable 'Scan device' option!"` ｜ `"Google - do not disable this app"` ｜ `"Please enable Portal service under Accessibility settings"`。

## 4. 面向检测体系的分层可解决性与评审边界

- **四层高置信全覆盖（✅）**：`page-tagger` + `3B-Agent` 在首屏四步教学弹窗与“关闭 Play Protect 扫描选项”拆盾话术处 100% 检出；SG 同步检出 10 项全量隐私权限、`Settings` 别名伪装、`"Google - do not disable this app"` 设备管理器与零描述 `InjAccessibilityService`；HSDR 捕获禁返回键弹窗重拉与 120 秒闹钟复检链。
