---
title: "[sample] Android_EventBot_12PermFlashUpdateTTF_07897d02（EventBot 12权限Flash Update：15秒TYPE_SYSTEM_ALERT循环+RC4伪字体载荷+获权自动点击电池豁免）"
category: 密码框诱导
platform: Android
family: EventBot
sha256: 07897d02689c2b0afac32315d3dbf28226094e94fa525b23fb555fbf6ca93e0f
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__07897d0268.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\EventBot__07897d0268"
source_pool: Pool03_StaticOnly
package_name: "com.example.eventbot"
year: 2020
target_sdk: 21
permission_count: 12
attack_surface:
  - android_type_system_alert_webview_loop
  - android_financial_keystroke_stealer
coercion_mechanisms:
  - 15s_delayed_flash_update_not_working_webview
  - post_grant_auto_click_battery_exemption
evasion_techniques:
  - only_12_manifest_permissions
  - rc4_jar_disguised_as_assets_fonts_default_ttf
  - leaked_aosp_test_key
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
---

# [sample] Android_EventBot_12PermFlashUpdateTTF_07897d02（EventBot 12权限Flash Update：15秒TYPE_SYSTEM_ALERT循环+RC4伪字体载荷+获权自动点击电池豁免）

> **一句话画像**：12 权限 `EventBot` `Flash Update` 实样（`com.example.eventbot`，泄露 AOSP 密钥）：冷启动延迟 15 秒才经 `TYPE_SYSTEM_ALERT` 悬浮窗弹出“Flash Update 无法正常工作”WebView 图文教程，RC4 加密 JAR 藏于 `assets/fonts/default.ttf`，获权后自动点击授予电池优化豁免持久化潜伏。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `07897d02689c2b0afac32315d3dbf28226094e94fa525b23fb555fbf6ca93e0f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `EventBot` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.example.eventbot` / `2020` / `SDK 21` / `12 项` |
| 桌面显示名 / 无障碍列表服务名 | `Flash Update` / `Flash Update` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `partial_dynamic_or_remote` |
| 体积 | `2,002,557` 字节 |
| 本地 APK 实体路径 | [EventBot__07897d0268.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__07897d0268.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__07897d0268.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/EventBot__07897d0268/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\EventBot__07897d0268`) |
| 挂载主事件档案 | [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |

## 2. 实际攻击手法与静态逆向实证

- **15 秒静默延迟 + 获权后自点电池白名单**：演示经典银行窃密体如何规避短时动态沙箱并自巩固保活。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：应用名、无障碍服务 label(@string/app_name)、无障碍说明(accessibility_config_text)三处统一为“Flash Update”以掩盖真实用途；核心载荷以 .ttf 字体文件后缀伪装（assets/fonts/default.ttf 实为 RC4 加密 JAR）；解密密钥字段命名为 gatePublicKey 伪装成公钥；主入口 M
- **核心申请链摘要**：冷启动静默启动服务并 15 秒后以 TYPE_SYSTEM_ALERT 悬浮层弹出不可取消的“Flash Update 无法正常工作”WebView 图文教学弹窗，唯一按钮直接跳系统无障碍设置，未开启则每 15 秒无限重弹，获权后再索要电池优化豁免并自动点击确认。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_SYSTEM_ERROR_OR_OPTIMIZE, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_type_system_alert_webview_loop, android_financial_keystroke_stealer`
  - 诱导/胁迫机制：`15s_delayed_flash_update_not_working_webview, post_grant_auto_click_battery_exemption`
  - 规避与对抗特征：`only_12_manifest_permissions, rc4_jar_disguised_as_assets_fonts_default_ttf, leaked_aosp_test_key`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。
