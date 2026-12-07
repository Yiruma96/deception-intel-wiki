---
title: "[sample] GhostClicker (com.fashlightalerts.vnm / b5d008ab) 闪光工具按需开关诱开无障碍与GMS伪装逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "GhostClicker"
platform: Android
sha256: b5d008ab68e57b2a22f265eb405a3eb92d2ad2cee075d55e5ce4e05b51a40c8c
package: "com.fashlightalerts.vnm"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GhostClicker__b5d008ab68.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GhostClicker__b5d008ab68"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] GhostClicker (`com.fashlightalerts.vnm` / `b5d008ab`) 闪光工具按需开关诱开无障碍与 GMS 伪装逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **GhostClicker** → [GhostClicker 伪装闪光来电提醒诱开无障碍案](../[事件]%20GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案.md) |
| 完整 SHA-256 | `b5d008ab68e57b2a22f265eb405a3eb92d2ad2cee075d55e5ce4e05b51a40c8c` |
| 包名 / 年份 / 大小 | `com.fashlightalerts.vnm` / 2017 / `3,418,837` 字节 |
| 桌面名 / 服务名 | 桌面：`Flash light alerts` ｜ 无障碍服务：`NotificationService`（未声明 `android:label` 与 `android:description`） |
| 无障碍服务类名 | `com.dhama.international.flashalert.NotificationService` |
| 静态能力位 | `canRetrieveWindowContent=False` · `canPerformGestures=False` · `isAccessibilityTool=False` · 全局未限包（运行期 `onServiceConnected` 限为 WhatsApp/Facebook/GSF） |
| 共现高危权限 | `CAMERA`, `RECEIVE_SMS`；另含空策略设备管理器 `com.google.android.gms.logs.b`（`label="Plus Service"`） |
| 静态可见性 / 真机复现 | `clear`（无加壳）｜ 真机 UTG 已复现（`7` 节点 / `9` 边，拒权结果：`TRAPPED_ON_LURE_SCREEN`） |
| 本地落盘样本路径 | [GhostClicker__b5d008ab68.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GhostClicker__b5d008ab68.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GhostClicker__b5d008ab68.apk`) |
| 真机 UTG 与静态审计目录 | [GhostClicker__b5d008ab68](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/GhostClicker__b5d008ab68) |

## 2. 完整 UI 诱导链与真机 UTG 实测行为

1. **权限总览与工具外壳建立信任（UTG Step 1–3）**：真机冷启动先经系统 `ReviewPermissionsActivity` 请求 `Camera`、`SMS`、`Phone`，随后进入 `SplashActivity` → `MainActivity`，展示真实的来电/短信/通知三组闪光开关（`Incoming Call` / `Sms Service` / `Notification`）与 AdMob 广告位，**冷启动不主动弹无障碍窗**。
2. **按需功能触发原生 Dialog（UTG Step 4）**：仅当用户将 `tglNotification` 开关拨至开启时，`MainActivity.onCheckedChanged` 触发 `exitAppDialog1("notification")` 加载 `res/layout/popupscreen.xml`，弹出原生 Dialog：
   - 原文：`"Notification Alert"` / `"Notification requires accessibility service to be on.\ndo you want to enable notification feature?"` / 按钮 `Yes` / `No`。
   - 值得注意的是，该布局默认绑定的 `strings.xml` 中存在 `yes_title="Not now"`、`no_title="Now"` 的按钮语义反转残桩（本样本通知路径被 Java 硬编码 `Yes/No` 覆盖，但兄弟变体 `cde36fe7b8` 直接暴露反转按钮）。
3. **直跳系统无障碍列表且服务说明留白（UTG Step 5）**：点击 `Yes` 后 `MainActivity.setNotFeature()` 经 `startActivityForResult(ACTION_ACCESSIBILITY_SETTINGS, 100)` 进入系统无障碍列表；因 `NotificationService` 未设 `android:label` 与 `android:description`，详情页仅显示 `"No description provided."`。
4. **拒权回退与独立隐蔽设备管理器**：真机在系统警告页点 `Deny` 后，+2.0s / +5.5s / +10.5s 均停留在 `MainActivity` 开关页且无死循环重拉（开关复位为关）。然而应用在同一包内暗藏冒名 Google GMS 的 `com.google.android.gms.logs.b` 设备管理器（`label="Plus Service"`，`res/xml/admin.xml` 仅含空 `<uses-policies />`）以对抗卸载与后台保活。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`com.dhama.international.flashalert.MainActivity.onCheckedChanged` → `exitAppDialog1` → `setNotFeature` → `onActivityResult` / `isNotificationEnabled`；`NotificationService.onServiceConnected`；伪造组件 `com.google.android.gms.logs.b`。
- **逐字原文**：
  - `res/values/strings.xml#noti_text`：`"Notification requires accessibility service to be on. do you want to enable notification feature?"`
  - `res/values/strings.xml#yes_title / no_title`：`"Not now"` / `"Now"`（资源层语义反转）
  - 系统服务详情页实测：`"No description provided."`

## 4. 面向检测体系的分层可解决性与评审边界

- **SG 静态图谱（可解决 ✅）**：非官方签名包内声明 `com.google.android.gms.logs` 命名空间组件并冒称 `Plus Service`、无障碍服务零描述叠加空策略 `DeviceAdmin`，静态特征高置信命中。
- **HSDR / 3B-Agent（需联动防漏检 ⚠️）**：该样本是典型的**“高伪装按需触发边界案”**——文案表面透明、提供 `No` 按钮、无拒权死循环且 `canRetrieveWindowContent=False`，若 `page-tagger` 仅凭单页文本判别容易误放行，必须结合 SG 的“伪 GMS 命名空间 + 空描述无障碍 + 空策略 DeviceAdmin”上下文喂给端侧 3B Agent 才能稳定判黑且不伤害真实辅助工具（维持 FPR < 1%）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,236,340 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = b5d008ab68e57b2a22f265eb405a3eb92d2ad2cee075d55e5ce4e05b51a40c8c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GhostClicker__b5d008ab68.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,236,340 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,236,340 字节），packer_hits 为空，AndroidManifest 声明 8 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
