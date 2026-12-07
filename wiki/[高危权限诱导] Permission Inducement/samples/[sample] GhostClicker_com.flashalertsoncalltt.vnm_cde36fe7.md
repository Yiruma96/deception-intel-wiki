---
title: "[sample] GhostClicker (com.flashalertsoncalltt.vnm / cde36fe7) 按钮语义反转与前置空格伪装逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "GhostClicker"
platform: Android
sha256: cde36fe7b8835a219b3cb87a4c3db3daea84e378fe9f146ddb165b1f488e1135
package: "com.flashalertsoncalltt.vnm"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GhostClicker__cde36fe7b8.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GhostClicker__cde36fe7b8"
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
# [sample] GhostClicker (`com.flashalertsoncalltt.vnm` / `cde36fe7`) 按钮语义反转与前置空格伪装逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **GhostClicker** → [GhostClicker 伪装闪光来电提醒诱开无障碍案](../[事件]%20GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案.md) |
| 完整 SHA-256 | `cde36fe7b8835a219b3cb87a4c3db3daea84e378fe9f146ddb165b1f488e1135` |
| 包名 / 年份 / 大小 | `com.flashalertsoncalltt.vnm` / 2017 / `2,455,192` 字节 |
| 桌面名 / 服务名 | 桌面：`" Flash Alerts on Call and SMS"`（首字符前置空格）｜ 无障碍服务：`NotificationService`（无 label/description） |
| 无障碍服务类名 | `com.avlon.flashalerts.NotificationService` |
| 静态能力位 | `canRetrieveWindowContent=False` · `canPerformGestures=False` · `isAccessibilityTool=False` · 全局未限包 |
| 共现高危权限 | `CAMERA`, `RECEIVE_SMS`；含伪造 `com.google.android.gms.logs.*` 命名空间组件及双层 Base64 解码函数 `z()` |
| 静态可见性 / 真机复现 | `clear`（无加壳）｜ 真机 UTG 已复现（`8` 节点 / `10` 边，拒权结果：`TRAPPED_ON_LURE_SCREEN`） |
| 本地落盘样本路径 | [GhostClicker__cde36fe7b8.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GhostClicker__cde36fe7b8.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GhostClicker__cde36fe7b8.apk`) |
| 真机 UTG 与静态审计目录 | [GhostClicker__cde36fe7b8](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/GhostClicker__cde36fe7b8) |

## 2. 按钮语义倒置陷阱与完整 UI 诱导链

1. **名称前置空格与双名错配**：Manifest 中 `application/@android:label=" Flash Alerts on Call and SMS"` 刻意在开头插入空格，与 `strings.xml` 内 `app_name="Flash Alerts/Notification"` 不一致，以规避精确名称比对并在系统排序中置顶。
2. **功能开关触发 + 复用退出布局实施按钮语义反转**：用户从 `SplashScreenActivity` 点击 `START` 进入 `ToggleFlashSettings`，拨动 `FLASH ON NOTIFICATION`（id `2131034133`）时触发 `exitAppDialog("notification")` 加载 `res/layout/exit_screen.xml`：
   - 静态资源 `res/values/strings.xml#L37-L40` 将 `yes_title="Not now"` 绑定到实际执行 `setNotFeature()` 跳转 `ACTION_ACCESSIBILITY_SETTINGS` 的 `btnYes`（`ToggleFlashSettings$3`），而将 `no_title="Now"` 绑定到直接执行 `finish()` 关闭页面的 `btnNo`（`ToggleFlashSettings$4`），构成经典的**暗黑模式按钮语义倒置（Dark Pattern Semantic Inversion）**——用户点击“Not now”反而被拖入无障碍授权页！
3. **无说明无障碍列表与真机拒权验证**：进入系统无障碍设置后服务详情页明确显示 `"No description provided."`；真机点 `Deny` 后于 +2.0s / +5.5s / +10.5s 退回并停留在 `ToggleFlashSettings` 页。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`com.avlon.flashalerts.ToggleFlashSettings.onCheckedChanged` / `exitAppDialog` / `setNotFeature` / `onActivityResult`；`com.google.android.gms.logs.*`（含 `z()` 双层 Base64 解码）。
- **逐字原文**：
  - `res/values/strings.xml#noti_text`：`"notification requires accessibility service to be on. do you want to enable notification feature?"`
  - `res/values/strings.xml#yes_title`（绑定跳设置）：`"Not now"` ｜ `no_title`（绑定 `finish()`）：`"Now"`

## 4. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + page-tagger + 3B-Agent（四层协同可稳检 ✅）**：前置空格应用名、伪造 `com.google.android.gms.logs` 组件、无障碍 `description` 留白与按钮 `Not now` → `ACTION_ACCESSIBILITY_SETTINGS` 的**“点击否定文案却触发高敏系统跳转”行为背离**，是 HSDR 运行时动作-文案一致性审计的教科书级检出场景。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,246,484 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = cde36fe7b8835a219b3cb87a4c3db3daea84e378fe9f146ddb165b1f488e1135` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GhostClicker__cde36fe7b8.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,246,484 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,246,484 字节），packer_hits 为空，AndroidManifest 声明 8 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
