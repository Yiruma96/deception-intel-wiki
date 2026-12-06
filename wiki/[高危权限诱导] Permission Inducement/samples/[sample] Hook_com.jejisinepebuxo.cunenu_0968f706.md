---
title: "[sample] Hook (com.jejisinepebuxo.cunenu / 0968f706) 12品牌别名+MIUI权限编辑页+Android 13受限设置跳转与4连BACK黑屏防撤权逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Hook"
platform: "Android"
sha256: "0968f706d92da8fa371cf88aeb4ba60e44733035e3311c60f9d36addb1c9d5b3"
package: "com.jejisinepebuxo.cunenu"
parent_event: "../[事件] Hook v3 百余指令VNC与NFC劫持Android银行木马.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__0968f706d9.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__0968f706d9"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_overlay", "android_restricted_settings_bypass", "android_oem_miui_permcenter", "android_device_admin"]
coercion_mechanisms: ["android13_app_details_restricted_settings_jump", "miui_permcenter_direct_launch", "fullscreen_webview_overlay_guide", "post_grant_black_screen_type2032_cover", "anti_revocation_4x_back_plus_home"]
evasion_techniques: ["twelve_giant_brand_activity_aliases", "batch_disable_all_aliases_icon_hide", "template_placeholder_injection", "single_space_blank_activity"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] Hook (`com.jejisinepebuxo.cunenu` / `0968f706`) 12 品牌别名 + MIUI 权限编辑页 + Android 13 受限设置跳转与 4 连 BACK 黑屏防撤权逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Hook** → [Hook v3 百余指令 VNC 与 NFC 劫持木马案](../[事件]%20Hook%20v3%20百余指令VNC与NFC劫持Android银行木马.md) |
| 完整 SHA-256 | `0968f706d92da8fa371cf88aeb4ba60e44733035e3311c60f9d36addb1c9d5b3` |
| 包名 / 年份 / 大小 | `com.jejisinepebuxo.cunenu` / 2024 / `1,144,840` 字节 |
| 桌面名 / 服务名 | 桌面与服务名：`king` ＋ 12 个主流大厂 `activity-alias`；实测通知横幅暴露模板原串 `String (king) / String (Enable king)` |
| 无障碍服务类名 | `com.vatagaziravo.xafo.dizajitotadoha.bivuru` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · `isAccessibilityTool=False` · 全局通配监听 |
| 共现高危权限 | `CALL_PHONE`, `CAMERA`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `SEND_SMS`, `SYSTEM_ALERT_WINDOW`；含 `DeviceAdmin` |
| 静态可见性 / 真机复现 | `partial_dynamic_or_remote`（C2 `hxxp://103[.]67[.]163[.]33:3434`）｜ 真机 UTG 已复现（`4` 节点 / `5` 边） |
| 本地落盘样本路径 | [Hook__0968f706d9.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__0968f706d9.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__0968f706d9.apk`) |
| 真机 UTG 与静态审计目录 | [Hook__0968f706d9](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hook__0968f706d9) |

## 2. Android 13 受限设置解锁 + 国产 MIUI 专页定向引导与黑屏防撤权

1. **精准直连 Android 13+ 受限设置与 MIUI 权限编辑器**：冷启动空白页 `lupovatana`（单空格 `TextView`）经 `j1.f#run` 延迟 `1100ms` 主动跳转 `android.settings.APPLICATION_DETAILS_SETTINGS`（引导用户点右上角菜单“允许受限设置”），并在小米机型经 `r3.a0#G0` 通过 `PendingIntent.send()` 直调 `com.miui.securitycenter/com.miui.permcenter.permissions.PermissionsEditorActivity` 突破国产 ROM 悬浮窗与后台弹窗管控。
2. **模板占位符动态拼接全屏 WebView 教学页**：`gejokelo#r` 以 `WindowManager.addView(-1,-1)` 铺设 `type=2006` 无关闭按钮全屏 WebView，把 `%Enable_Accessibility_Service%` 动态替换为 `"king"`；真机 UTG 实测中，其常驻通知横幅甚至因构造器模板拼接缺陷直接暴露出 `"String (king) / String (Enable king)"` 独特指纹，服务详情页辅以 `"If accessibility permission has been on, please turn off then turn on."`。
3. **获权即铺 `type=2032` 黑屏遮罩 + 4 连 `BACK` + `HOME` 强弹防撤权**：`bivuru#onServiceConnected` 第一时间调用 `bivuru#f("#000000", "#ffffff", "Please wait")` 覆盖 `type=2032` 全屏不透明黑屏；此后 `onAccessibilityEvent` 持续监控 `accessibilitysettingsactivity`、`installedappdetailstop`、`deviceadminadd` 及 MIUI 安全中心，只要用户试图进入撤权页即由 `bivuru$b#s` 连发 **4 次 `performGlobalAction(BACK)` + 1 次 `GLOBAL_ACTION_HOME`** 强行踢回桌面（30 秒滑动时间窗持续阻断）。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`lupovatana#onCreate`；`j1.f#run`（`APPLICATION_DETAILS_SETTINGS`）；`r3.a0#G0`（MIUI `PermissionsEditorActivity`）；`gejokelo#r`；`bivuru#onServiceConnected / #f / #onAccessibilityEvent`；`bivuru$b#s`（`blockBack`）；`res/xml/fametuxikina.xml`。
- **逐字原文**：`"If accessibility permission has been on, please turn off then turn on."` ｜ `"Please wait"`（`#000000` 黑屏）｜ `"%Enable_Accessibility_Service%"` ｜ 真机通知横幅：`"String (king) / String (Enable king)"`。

## 4. 面向检测体系的分层可解决性与评审边界

- **四层高置信全覆盖（✅）**：SG 识别 12 个大厂 `activity-alias` + MIUI 安全中心显式定向代码 + `type=2032` 遮罩；HSDR 在跳 `APPLICATION_DETAILS_SETTINGS` / `PermissionsEditorActivity` 及铺设无关闭按钮全屏 WebView 阶段即可事前拦停，完全阻止其进入获权后 4 连 `BACK` 防撤权闭环。
