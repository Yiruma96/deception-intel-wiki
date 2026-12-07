---
title: "[sample] GodFather (com.infosoft.docutain / 9dfb5b4a) 像素级复刻Google Play Protect扫描页与三星深链定位无障碍逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "GodFather"
platform: Android
sha256: 9dfb5b4ad9aac36c2d7fbb93f8668faa819cb0df16f4a55d00f1cdda89c9a6d2
package: "com.infosoft.docutain"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] GodFather 2025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GodFather__9dfb5b4ad9.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GodFather__9dfb5b4ad9"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] GodFather 2025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] GodFather (`com.infosoft.docutain` / `9dfb5b4a`) 像素级复刻 Google Play Protect 扫描页与三星深链定位无障碍逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **GodFather** → [GodFather 安卓银行木马权限与容器劫持案](../[事件]%20GodFather%202025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持.md) |
| 完整 SHA-256 | `9dfb5b4ad9aac36c2d7fbb93f8668faa819cb0df16f4a55d00f1cdda89c9a6d2` |
| 包名 / 年份 / 大小 | `com.infosoft.docutain` / 2023 / `12,008,461` 字节 |
| 桌面名 / 服务名 | 桌面与无障碍服务均伪装为 `Android Protect`（高仿 Google Play Protect） |
| 无障碍服务类名 | `com.spotify.music.InputService`（伪装进 Spotify 命名空间，复用开源 VNC 输入服务） |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · `isAccessibilityTool=False` · 全局通配监听 + WebSocket VNC 远控 |
| 共现高危权限 | `CALL_PHONE`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `SYSTEM_ALERT_WINDOW`；含 `DeviceAdmin` |
| 静态可见性 / 真机复现 | `clear`（控制流平坦化但诱导链明文可读）｜ 真机 UTG 已复现（`3` 节点 / `4` 边，拒权结果：`RELAUNCHED_A11Y_SETTINGS`） |
| 本地落盘样本路径 | [GodFather__9dfb5b4ad9.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GodFather__9dfb5b4ad9.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GodFather__9dfb5b4ad9.apk`) |
| 真机 UTG 与静态审计目录 | [GodFather__9dfb5b4ad9](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/GodFather__9dfb5b4ad9) |

## 2. 像素级伪造安全扫描页与 OEM 差异化深链诱导

1. **像素级复刻 Google Play Protect（UTG Step 1）**：入口 `datamediaGrenadian` 加载 `res/layout/activity_play.xml`，以 `GifImageView` 动效叠加 `guard1~guard6` 伪造“已扫描应用列表”，页面原样抄写 Google Play Protect 官方话术：`"Android Protect / No harmful apps found / Android protect hasn't scanned yet. / Scan / Recently scanned apps / +20 more / Android Protect regularly checks your apps and device for harmful behavior..."`，诱导用户自然点击绿色 `Scan` 按钮。
2. **伪扫描触发三星专用无障碍深链高亮（UTG Step 2）**：点击 `Scan` 并不执行任何安全扫描，而是直接调 `elsewardsreacquaintance.checkAccess()` 校验无障碍状态，未开启即调用 `access_intent`——在三星机型优先尝试 `com.samsung.accessibility.installed_service`，并向系统设置 `Intent` 注入 `:settings:fragment_args_key="com.infosoft.docutain/com.spotify.music.InputService"`，令系统页自动滚动高亮至本服务开关，同时居中弹 Toast 并以通知横幅催促 `"Please activate for updates to be active"`。
3. **15 秒定时后台 + OEM 机型分支死循环**：后台服务 `transectionhipjoint$1` 按 `DEVICE()==0/1/2/3` 与 `HUW_VERSION()`（显式适配华为机型分支）联合 `startAlarm(15000)` 持续复查重跳；真机 UTG 在系统页拒权后 +2.0s 实证触发 `RELAUNCHED_A11Y_SETTINGS`。获权后通过 `WebSocketConnection`（TAG `"Grabber"`）与 `Postdiocletiannonserious` 内 `switch_widget / action_button` 控件定位实现远控与自点击。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`com.infosoft.docutain.datamediaGrenadian.onCreate` / `access_intent` / `$3.onClick`；`transectionhipjoint$1.run`（`DEVICE()`/`HUW_VERSION()`）；`com.spotify.music.InputService`；`res/layout/activity_play.xml`。
- **逐字原文**：`"Android Protect"` ｜ `"No harmful apps found"` ｜ `"Android protect hasn't scanned yet."` ｜ `"Android Protect regularly checks your apps and device for harmful behavior. You'll be notified of any security risks found."` ｜ 通知横幅：`"手机正受Android Protect保护 / 请激活以使更新生效"`。

## 4. 面向检测体系的分层可解决性与评审边界

- **四层协同高置信稳检（✅）**：`page-tagger` + `3B-Agent` 在 Step 1 即可识别非系统包（`com.infosoft.docutain`）像素级冒充 Google Play Protect 安全扫描页并点击 `Scan` 直跳无障碍的语义背离；SG 同步捕获 `com.spotify.music.InputService` 跨品牌命名空间伪造、`fragment_args_key` 深链与 `HUW_VERSION()` 华为适配分支。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（8 DEX, 22,474,492 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 9dfb5b4ad9aac36c2d7fbb93f8668faa819cb0df16f4a55d00f1cdda89c9a6d2` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GodFather__9dfb5b4ad9.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（8 个 DEX 共 22,474,492 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 8 个未加壳 DEX（总计 22,474,492 字节），packer_hits 为空，AndroidManifest 声明 19 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, QUERY_ALL_PACKAGES, READ_CONTACTS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
