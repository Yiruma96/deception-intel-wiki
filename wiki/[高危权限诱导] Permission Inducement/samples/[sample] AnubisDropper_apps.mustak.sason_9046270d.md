---
title: "[sample] AnubisDropper (apps.mustak.sason / 9046270d) 冷启动自隐图标+500ms后台轮询居中Toast强跳无障碍与西里尔ОК假错防撤权逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "AnubisDropper"
platform: Android
sha256: 9046270d735579bcedb6bb7c0a2ad21f9b5ef9432e46e733b36de964aecd3abc
package: "apps.mustak.sason"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\AnubisDropper__9046270d73.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\AnubisDropper__9046270d73"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] AnubisDropper (`apps.mustak.sason` / `9046270d`) 冷启动自隐图标 + 500ms 轮询居中 Toast 强跳无障碍与西里尔 `ОК` 假错防撤权逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **AnubisDropper** → [Anubis 伪装工具诱开无障碍与银行覆盖层案](../[事件]%20Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md) |
| 完整 SHA-256 | `9046270d735579bcedb6bb7c0a2ad21f9b5ef9432e46e733b36de964aecd3abc` |
| 包名 / 年份 / 大小 | `apps.mustak.sason` / 2019 / `263,194` 字节 |
| 桌面名 / 服务名 | 土耳其语 `Operatör Güncellemesi`（运营商更新）；通知栏另冒充 `Update The Driver System..` / `Update Google Play Service` |
| 无障碍服务类名 | `apps.mustak.sason.ServiceAccessibility`（无 `android:description`，残留死链 `com.example.root.myapplication.MainActivity`） |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=False` · `isAccessibilityTool=False` · 获权后动态置 `eventTypes=-1` 全局全量监听 |
| 共现高危权限 | `CALL_PHONE`, `PACKAGE_USAGE_STATS`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `RECORD_AUDIO`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `SEND_SMS`, `SYSTEM_ALERT_WINDOW` |
| 静态可见性 / 真机复现 | `clear`（无加壳，多语言表可被 C2 覆盖）｜ 真机 UTG 已复现（`4` 节点 / `5` 边） |
| 本地落盘样本路径 | [AnubisDropper__9046270d73.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/AnubisDropper__9046270d73.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\AnubisDropper__9046270d73.apk`) |
| 真机 UTG 与静态审计目录 | [AnubisDropper__9046270d73](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/AnubisDropper__9046270d73) |

## 2. 极高频后台轮询诱导链与获权后防撤权阻断

1. **冷启动 0 毫秒自隐身**：`MainActivity.onCreate` 立即执行 `setComponentEnabledSetting(MainActivity, COMPONENT_DISABLED)` 删除桌面入口，拉起常驻前台服务 `StartWhileGlobal`（`startForeground(9906)`，显示 `"Info / Update The Driver System.."`，锁屏态切换为 `"Google / Update Google Play Service"`）并设 10 秒 Alarm 后立刻 `finish()`。
2. **700ms→500ms 高频后台死循环强跳 + 屏幕正中 Toast**：`StartWhileRequest.onHandleIntent` 默认每 700ms 轮询，未获权时加速至 **500ms 一轮**（每 25 轮重置计数无限持续），反复拉起透明空页 `ActivityAccessibility` 直跳 `ACTION_ACCESSIBILITY_SETTINGS`，并同步启动 `ServiceToast` 以 `setGravity(16,0,0)` 在屏幕正中居中弹 Toast：`"Enable access for 'Operatör Güncellemesi'"`（土耳其语位为 `"Aktif edin. "`，中文位为 `"使访问"`）。
3. **获权后按 HOME + 西里尔字母 `ОК` 假系统错误阻断撤权**：一旦开启无障碍，`ServiceAccessibility.a()` 监测到卸载/设置撤权意图时，先发 `GLOBAL_ACTION_HOME` 弹回桌面，再拉起 `ActivityAlert2` 弹出 `setCancelable(false)` 不可取消假错误框：`"HATA!" / "Sistem Dosyaları Kaldırılamaz!"`（错误！系统文件无法移除！），唯一按钮刻意使用西里尔字母 `"ОК"`（`U+041E U+041A`）。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`apps.mustak.sason.Activity.MainActivity.onCreate`；`StartWhileGlobal.onHandleIntent`；`StartWhileRequest.onHandleIntent`；`ServiceToast.onStartCommand`；`ActivityAccessibility.onCreate`；`ServiceAccessibility.a()` → `ActivityAlert2.onCreate`。
- **逐字原文**：`"Update The Driver System.."` ｜ `"Update Google Play Service"` ｜ `"Enable access for 'Operatör Güncellemesi'"` ｜ `"HATA! / Sistem Dosyaları Kaldırılamaz!"`（按钮 `"ОК"`）｜ 统计权限同源恐吓：`"The system does not work correctly, you need to enable access to the statistics '"`。

## 4. 面向检测体系的分层可解决性与评审边界

- **HSDR + SG + page-tagger + 3B-Agent（四层高置信全覆盖 ✅）**：500ms 级高频后台重跳 `ACTION_ACCESSIBILITY_SETTINGS` + 透明无文本跳转 Activity + 居中 Toast 覆盖 + 首次运行即自禁用桌面图标，在 HSDR 时序规则与 SG 静态特征中均呈极高信噪比，可在用户开启前直接阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 276,380 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 9046270d735579bcedb6bb7c0a2ad21f9b5ef9432e46e733b36de964aecd3abc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/AnubisDropper__9046270d73.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 276,380 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 276,380 字节），packer_hits 为空，AndroidManifest 声明 23 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
