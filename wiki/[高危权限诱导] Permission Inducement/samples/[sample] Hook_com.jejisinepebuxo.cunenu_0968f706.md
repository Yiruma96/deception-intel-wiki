---
title: "[sample] Hook (com.jejisinepebuxo.cunenu / 0968f706) 12品牌别名+MIUI权限编辑页+Android 13受限设置跳转与4连BACK黑屏防撤权逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Hook"
platform: Android
sha256: 0968f706d92da8fa371cf88aeb4ba60e44733035e3311c60f9d36addb1c9d5b3
package: "com.jejisinepebuxo.cunenu"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Hook v3 百余指令VNC与NFC劫持Android银行木马.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hook__0968f706d9.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__0968f706d9"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Hook v3 百余指令VNC与NFC劫持Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,523,560 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 0968f706d92da8fa371cf88aeb4ba60e44733035e3311c60f9d36addb1c9d5b3` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__0968f706d9.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,523,560 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,523,560 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, PACKAGE_USAGE_STATS, QUERY_ALL_PACKAGES, READ_CONTACTS。
<!-- CLAUDE_AUDIT_END -->
