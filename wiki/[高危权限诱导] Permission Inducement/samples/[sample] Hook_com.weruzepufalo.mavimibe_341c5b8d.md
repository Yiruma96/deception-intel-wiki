---
title: "[sample] Hook (com.weruzepufalo.mavimibe / 341c5b8d) BBVA银行伪装+10品牌别名矩阵与type=2006系统悬浮WebView拒权死循环逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "Hook"
platform: Android
sha256: 341c5b8d7fda09706c39fdb959897e9a983f25bb06cfa9b1a96fbfe54854086a
package: "com.weruzepufalo.mavimibe"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Hook v3安卓木马假冒Google Pay与NFC及勒索覆盖层诱导输PIN卡密.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hook__341c5b8d7f.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hook__341c5b8d7f"
sample_on_disk: true
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Hook v3安卓木马假冒Google Pay与NFC及勒索覆盖层诱导输PIN卡密.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Hook (`com.weruzepufalo.mavimibe` / `341c5b8d`) BBVA 银行伪装 + 10 品牌别名矩阵与 `type=2006` 悬浮 WebView 拒权死循环逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Hook** → [Hook v3 安卓银行与覆盖层木马案](../[事件]%20Hook%20v3安卓木马假冒Google%20Pay与NFC及勒索覆盖层诱导输PIN卡密.md) |
| 完整 SHA-256 | `341c5b8d7fda09706c39fdb959897e9a983f25bb06cfa9b1a96fbfe54854086a` |
| 包名 / 年份 / 大小 | `com.weruzepufalo.mavimibe` / 2024 / `2,935,719` 字节 |
| 桌面名 / 服务名 | 桌面：`BBVA`（西班牙对外银行）＋ 10 个大厂 `activity-alias` ｜ 无障碍服务：`BBVA4` |
| 无障碍服务类名 | `com.xenusihapalo.sari.vewabeyufixo.binipohi` |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · `isAccessibilityTool=False` · 全局通配监听 |
| 共现高危权限 | `CALL_PHONE`, `CAMERA`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS`, `READ_SMS`, `RECEIVE_SMS`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `SEND_SMS`, `SYSTEM_ALERT_WINDOW`；含 `DeviceAdmin`（`label=" "` 单空格！）与 `DrawerSniffer` 通知监听 |
| 静态可见性 / 真机复现 | `partial_dynamic_or_remote`（HTML 常量 `s227`/`s228` 懒加载）｜ 真机 UTG 已复现（`3` 节点 / `4` 边） |
| 本地落盘样本路径 | [Hook__341c5b8d7f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__341c5b8d7f.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__341c5b8d7f.apk`) |
| 真机 UTG 与静态审计目录 | [Hook__341c5b8d7f](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hook__341c5b8d7f) |

## 2. 10 大品牌别名矩阵 + 悬浮 WebView 压栈与 `onResume/onBackPressed` 死循环

1. **多品牌变形矩阵与单空格隐匿**：应用默认伪装为 `BBVA` 银行，但 Manifest 同时内嵌 10 个 `enabled="false"` 的大厂 `activity-alias`（`Facebook` / `Google Play` / `Gmail` / `Contacts` / `WhatsApp` / `Youtube` / `Chrome` / `Instagram` / `TikTok` / `Telegram`）随时切换桌面身份；设备管理器 `wozekice` 与主界面 `TextView` 则使用单空格 `" "` 规避视觉审查。
2. **1 秒空白延迟 → `type=2006` 系统悬浮窗 WebView + 底部叠层压栈**：启动 `zigibe` → `sunaduloji` 延迟 `1000ms` 后拉起 `vipero`（`Window.setType(2006)` + `WindowManager.addView` 全屏 WebView，加载 Base64 常量 `s227`）；随后调用 `kaditoguha.gotoAccessibilityService()` 跳入 `ACTION_ACCESSIBILITY_SETTINGS`，并在小米机型（`SDK >= 29`）附加 `FLAG_ACTIVITY_CLEAR_TASK` 同时压栈 `peruzi` 底部悬浮 WebView（`gravity=80`，加载 `s228`）。
3. **“先关再开”话术与无休止拒权循环**：服务 `android:description` 写成 `"If accessibility permission has been on, please turn off then turn on."` 迷惑用户重复拨动开关；`vipero.onResume` 与 `onBackPressed` 均无条件回跳 `work()` → `openAccessabilitySettings()`。获权后依次连环收割通知使用权、运行时权限、小米专属悬浮窗权限（`xiaomiOverlayPermission`）与电池优化白名单。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`com.weruzepufalo.mavimibe.zigibe#onCreate`；`Payload#start2 / #start`；`vipero#work / #onResume / #onBackPressed`；`kaditoguha#gotoAccessibilityService`；`peruzi#onCreate`；`res/xml/xonapuwuseki.xml`。
- **逐字原文**：`res/values/strings.xml#text_accessibility_service_description`：`"If accessibility permission has been on, please turn off then turn on."`；服务名 `"BBVA4"`；设备管理器 `label=" "`。

## 4. 面向检测体系的分层可解决性与评审边界

- **四层协同可稳检（✅）**：即使远端/懒加载 HTML 正文静态为空，**SG** 凭“10 个大厂 `activity-alias` + 非官方包冒充 BBVA 银行 + 单空格 `DeviceAdmin` + 9 项高危权限”即可在安装期直接标黑；**HSDR** 在运行期捕获“1 秒空白跳设置 + `type=2006` 悬浮窗压栈 + `onBackPressed` 拒权重跳 + 小米专属权限分支”高置信阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 6,781,184 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 341c5b8d7fda09706c39fdb959897e9a983f25bb06cfa9b1a96fbfe54854086a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__341c5b8d7f.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 6,781,184 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 6,781,184 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
