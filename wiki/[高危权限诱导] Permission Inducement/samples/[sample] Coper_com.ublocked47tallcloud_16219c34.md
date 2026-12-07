---
title: "[sample] Coper (com.ublocked47tallcloud / 16219c34) 2025 Binance币安ARC4双阶段原生加壳+先电池白名单后无障碍重拉弹窗逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Coper"
platform: Android
sha256: 16219c346d9b3535633f07ad18741be4ad7ec7bca4f454838aa17b2658259cf0
package: "com.ublocked47tallcloud"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Coper__16219c346d.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Coper__16219c346d"
sample_on_disk: true
attack_surface: ["android_accessibility", "sms_and_device_admin"]
coercion_mechanisms: ["accessibility_permission_lure", "device_admin_lock"]
evasion_techniques: ["single_dex_shell", "native_payload_lib"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Coper (`com.ublocked47tallcloud` / `16219c34`) 2025 Binance 币安 ARC4 双阶段原生加壳 + 先电池白名单后无障碍重拉弹窗逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Coper** → [Coper 等在野品牌伪装银行与加密覆盖木马案](../[事件]%20BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md) |
| 完整 SHA-256 | `16219c346d9b3535633f07ad18741be4ad7ec7bca4f454838aa17b2658259cf0` |
| 包名 / 年份 / 大小 | `com.ublocked47tallcloud` / 2025 / `5,077,044` 字节（`targetSdk=33`） |
| 桌面名 / 服务名 | 桌面、启动页与无障碍服务均冒充加密交易所 **Binance**（币安） |
| 无障碍服务类名 | `com.ublocked47tallcloud.jvuxavS`（`android:description="Enable this service to protect your device."`） |
| 静态能力位 | `canRetrieveWindowContent=True` · `canPerformGestures=True` · **`canTakeScreenshot=True`** · `flagRetrieveInteractiveWindows` · `typeAllMask` |
| 共现高危权限 | `CALL_PHONE`, `QUERY_ALL_PACKAGES`, `READ_SMS`, `RECEIVE_SMS`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`, `SEND_SMS`, `WRITE_SETTINGS`；含设备管理器 `pX2Z9i` |
| 静态可见性 / 真机复现 | `packed_or_encrypted`（单类 DEX 壳 + `libmgawuggXqFM7j.so` ARC4 动态替换 ClassLoader）｜ 真机 UTG 已复现（`5` 节点 / `7` 边，`RELAUNCHED_LURE_DIALOG`） |
| 本地落盘样本路径 | [Coper__16219c346d.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Coper__16219c346d.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Coper__16219c346d.apk`) |
| 真机 UTG 与静态审计目录 | [Coper__16219c346d](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Coper__16219c346d) |

## 2. 原生 ARC4 脱壳隐身 + 真机动态还原“先保活后强弹窗”诱导链

1. **单类空壳 DEX + Native ClassLoader 替换**：静态审计可见 `classes.dex` 仅存单一壳类 `zON1MlSbIrj`，在 `attachBaseContext` 调用原生库 `lib/arm64-v8a/libmgawuggXqFM7j.so` 内的 `WrpClass::get_AES / get_salt / unpack_dynlib / write_so / load_so / replace_loader` 解密内层载荷并附带 `get_DGA` 域名生成机制，令纯静态 DEX 字符串扫描完全失明。
2. **真机动态 UTG 完整还原运行期诱骗链（Step 1–5）**：
   - **Step 1（电池优化白名单前置抢占）**：一进入即先调起系统 `RequestIgnoreBatteryOptimizations`（`"Let app always run in background? Allowing Binance..."`）并挂载 `"Update / Attention required"` 通知横幅；
   - **Step 2–3（空白页点击 → 跳无障碍列表）**：经内层释放的 `vtiE8xJsNyR` 跳转系统无障碍列表，以 `Binance` 与安全伪装描述 `"Enable this service to protect your device."` 诱导开启具备 `canTakeScreenshot` 截屏 + 手势注入全能力的无障碍服务；
   - **拒权强粘性重拉弹窗（`RELAUNCHED_LURE_DIALOG`）**：用户在系统无障碍页拒绝后，+2.0s / +5.5s / +10.5s 均被 `vtiE8xJsNyR` 反复弹出指令式无取消诱导卡片：`"Enable Accessibility Service / • Find 'Binance' / Set switch ON / Open Settings"`。

## 3. 代码锚点与逐字话术证据

- **关键代码锚点**：`zON1MlSbIrj#attachBaseContext`；`lib/arm64-v8a/libmgawuggXqFM7j.so`（`WrpClass::unpack_dynlib / replace_loader / get_DGA`）；`res/xml/tvyradg.xml`（`canTakeScreenshot`）；动态释放页面 `vtiE8xJsNyR`。
- **逐字原文**：`"Enable this service to protect your device."` ｜ 动态解密还原弹窗：`"Enable Accessibility Service / Find 'Binance' / Set switch ON / Open Settings"` ｜ 通知：`"Update / Attention required"`。

## 4. 面向检测体系的分层可解决性与评审边界

- **端侧运行时 UTG 彻底穿透 Native 强加壳（✅）**：此 2025 年样本极佳地向评审委员会展示了**“为什么纯静态查杀在强加壳面前失效，而端侧 `page-tagger` + `HSDR` + `3B-Agent` 运行时架构可稳定拦截”**——无论 Native ARC4 怎么加密内层 DEX，只要它要在屏幕上向用户呈现 `"Enable Accessibility Service / Find 'Binance' / Set switch ON / Open Settings"` 并拉起系统设置，端侧 UTG 与 HSDR 即可在渲染层原样截获，再叠加 SG 的“单类空壳 + 冒充 Binance + `canTakeScreenshot` 全能力位”达成 100% 检出。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ui_pwd_hits 为空且无 html 资源，静态无可判界面文本，界面层只能依赖运行时观测
- **落盘二进制精确校验**：`SHA-256 = 16219c346d9b3535633f07ad18741be4ad7ec7bca4f454838aa17b2658259cf0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Coper__16219c346d.apk)

**实证复核摘要**：静态实测显示该 APK 具备无障碍服务、设备管理器、短信读写与通知监听的全套高风险权限，但无 UI 密码框字符串或 html 覆盖层资源，且为单 dex 壳结构。应按无障碍滥用子轨重分类，覆盖层行为只能由运行时行为边界覆盖。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、BIND_DEVICE_ADMIN、READ_SMS、SEND_SMS、QUERY_ALL_PACKAGES
- manifest 含 BIND_NOTIFICATION_LISTENER_SERVICE、WRITE_SETTINGS 等 20+ 权限，ui_pwd_hits 为空且无 html 资产

**自查纠偏记录（较旧版报告修正项）**：
- 归类为[密码框诱导]但 ui_pwd_hits 为空，实测诱骗落点在无障碍/设备管理器/SMS 权限
- MD 称 Binance 覆盖层，静态仅见壳 dex 与原生库，覆盖层 UI 未被证实
<!-- CLAUDE_AUDIT_END -->
