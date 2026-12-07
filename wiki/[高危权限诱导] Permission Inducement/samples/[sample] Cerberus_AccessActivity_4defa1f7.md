---
title: "[sample] Cerberus 2023 (com.framull.test / 4defa1f7) 吞掉返回与菜单键全屏AlertDialog+多语种模板引导与获权自动反卸载逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Cerberus"
platform: Android
sha256: 4defa1f795d69d38168bffecbc19f571c61a095862713fd91cb646f344ef53c0
package: "com.framull.test"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus安卓银行木马伪装Flash播放器隐藏图标并循环诱导开启无障碍服务与设备管理器.md"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Cerberus__4defa1f795.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Cerberus__4defa1f795"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus安卓银行木马伪装Flash播放器隐藏图标并循环诱导开启无障碍服务与设备管理器.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Cerberus 2023 (com.framull.test / 4defa1f7) 吞掉返回与菜单键全屏AlertDialog+多语种模板引导与获权自动反卸载逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Cerberus** (2023) → [Cerberus 隐藏图标循环诱导无障碍与设备管理器案](../%5B%E4%BA%8B%E4%BB%B6%5D%20Cerberus%E5%AE%89%E5%8D%93%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E4%BC%AA%E8%A3%85Flash%E6%92%AD%E6%94%BE%E5%99%A8%E9%9A%90%E8%97%8F%E5%9B%BE%E6%A0%87%E5%B9%B6%E5%BE%AA%E7%8E%AF%E8%AF%B1%E5%AF%BC%E5%BC%80%E5%90%AF%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9C%8D%E5%8A%A1%E4%B8%8E%E8%AE%BE%E5%A4%87%E7%AE%A1%E7%90%86%E5%99%A8.md) |
| 完整 SHA-256 | `4defa1f795d69d38168bffecbc19f571c61a095862713fd91cb646f344ef53c0` |
| 包名 / 年份 / 大小 | `com.framull.test` / 2023 / `4,261,423` 字节 |
| 桌面名 / 无障碍服务 | 桌面：test ｜ 无障碍：`com.example.mmm.Services.Access` |
| 静态能力位 | `canRetrieveWindowContent=False` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `CALL_PHONE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_IGNORE_BATTERY_OPTIMIZATIONS, SEND_SMS, SYSTEM_ALERT_WINDOW` |
| 静态可见性 / 真机复现 | `clear` ｜ 真机 UTG 已复现（`5` 节点 / `6` 边，拒权结果：`GRACEFUL_STAY_OR_DEGRADE`） |
| 本地落盘样本路径 | [Cerberus__4defa1f795.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Cerberus__4defa1f795.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__4defa1f795.apk`) |
| 真机 UTG 与静态审计目录 | [Cerberus__4defa1f795](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Cerberus__4defa1f795) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Cerberus__4defa1f795`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **1 秒后台轮询 + 拦截物理返回/菜单键的全屏单按钮弹窗**：后台 `srvWhileWorker.onHandleIntent` 每秒轮询无障碍状态，达到阈值即拉起空布局 `AccessActivity`，通过 `showPopup` 弹出仅含 `OK` 按钮的全屏 `AlertDialog`，并在 `AccessActivity.onKeyDown` 中直接吞噬物理返回键与菜单键，彻底剥夺用户退出路径。
2. **多语种统一分步指引模板（含简体中文位！）与获权反卸载**：内置英/中/德多语种引导模板，英文原文为 `"Please enable accessibility permissions to use {APPNAME}: Select Downloaded apps → {APPNAME} → Allow"`，中文位为 **`"请开启辅助功能权限，以便于使用 {APPNAME} 功能:"`**；尽管静态 `canRetrieveWindowContent=False`，但运行期无障碍服务 `Access.onAccessibilityEvent` 获权后仍通过自动点击确认与发送 `GLOBAL_ACTION_BACK` 阻断用户卸载与撤权。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`com.example.mmm.Services.srvWhileWorker.onHandleIntent`；`AccessActivity.showPopup / onKeyDown / $1.onClick`；`Services.Access.onAccessibilityEvent`。
- **逐字原文**：`"Please enable accessibility permissions to use {APPNAME}: Select Downloaded apps → {APPNAME} → Allow"` ｜ 中文：`"请开启辅助功能权限，以便于使用 {APPNAME} 功能:"` ｜ `"Enable Test Service"`。

## 4. 面向检测体系的分层可解决性与评审边界
- **四层高置信全覆盖（✅）**：Cerberus 源码家族典型特征 `com.example.mmm.*` + 8 项通信/悬浮窗权限 + 吞噬返回键单按钮分步引导弹窗 + 1 秒轮询循环，四层均稳定检出。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（18 DEX, 7,948,444 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 4defa1f795d69d38168bffecbc19f571c61a095862713fd91cb646f344ef53c0` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Cerberus__4defa1f795.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（18 个 DEX 共 7,948,444 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 18 个未加壳 DEX（总计 7,948,444 字节），packer_hits 为空，AndroidManifest 声明 24 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
