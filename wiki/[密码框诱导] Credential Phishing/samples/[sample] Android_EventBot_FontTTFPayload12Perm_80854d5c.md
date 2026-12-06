---
title: "[sample] Android_EventBot_FontTTFPayload12Perm_80854d5c（EventBot 12权限金融窃密木马：RC4载荷伪装assets/fonts/default.ttf+15秒循环系统级弹窗）"
category: 密码框诱导
platform: Android
family: EventBot
sha256: 80854d5c3571a7952059893135cca2653449607258a61200112158e7b4181b05
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__80854d5c35.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\EventBot__80854d5c35"
source_pool: Pool03_StaticOnly
package_name: "com.example.eventbot"
year: 2020
target_sdk: 21
permission_count: 12
attack_surface:
  - android_system_alert_webview_tutorial
  - android_financial_keystroke_stealer
coercion_mechanisms:
  - fake_antivirus_mandatory_a11y_alert
  - 15s_infinite_relaunch_and_locktask_overlay
evasion_techniques:
  - only_12_manifest_permissions
  - rc4_jar_hidden_as_assets_fonts_default_ttf
  - leaked_aosp_test_key_signing
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
---

# [sample] Android_EventBot_FontTTFPayload12Perm_80854d5c（EventBot 12权限金融窃密木马：RC4载荷伪装assets/fonts/default.ttf+15秒循环系统级弹窗）

> **一句话画像**：仅申领 **12 项权限**的经典金融监听木马 `EventBot`（`com.example.eventbot` / `Antivirus`，泄露 AOSP 测试密钥签名）：核心载荷 RC4 加密伪装成字体文件 **`assets/fonts/default.ttf`**，点击桌面图标后主界面立即退出，每 15 秒弹出不可取消系统级 WebView 两步截图教程逼开无障碍并获权后全屏遮挡防撤权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `80854d5c3571a7952059893135cca2653449607258a61200112158e7b4181b05` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `EventBot` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.example.eventbot` / `2020` / `SDK 21` / `12 项` |
| 桌面显示名 / 无障碍列表服务名 | `Antivirus` / `Antivirus` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `2,060,441` 字节 |
| 本地 APK 实体路径 | [EventBot__80854d5c35.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__80854d5c35.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__80854d5c35.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/EventBot__80854d5c35/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\EventBot__80854d5c35`) |
| 挂载主事件档案 | [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |

## 2. 实际攻击手法与静态逆向实证

- **字体文件藏加密载荷 + 12 权限极简轮廓**：伪装字体 `.ttf` 实为 RC4 加密 JAR 载荷，与 Wave 22 `Ghimob`（AndroidX 字体资源键藏密文）遥相呼应，揭露资产文件魔数伪装的普遍性。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：包名为无关的 com.example.eventbot 而显示名伪装 Antivirus；无障碍服务 android:label 复用 app_name；核心载荷 RC4 加密藏于 assets/fonts/default.ttf（伪装字体文件）；桌面图标点击后 MainActivity 立即 finish() 不留界面；banner_text 提供“System upda
- **核心申请链摘要**：以“Antivirus 杀毒软件必须开启”为话术，在系统级不可取消的 WebView AlertDialog 中展示两步截图教程，点击唯一按钮直跳无障碍设置，未授权则每 15 秒无限循环重拉，获权后锁定任务并全屏悬浮遮挡防撤权
- **命中的原子行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_system_alert_webview_tutorial, android_financial_keystroke_stealer`
  - 诱导/胁迫机制：`fake_antivirus_mandatory_a11y_alert, 15s_infinite_relaunch_and_locktask_overlay`
  - 规避与对抗特征：`only_12_manifest_permissions, rc4_jar_hidden_as_assets_fonts_default_ttf, leaked_aosp_test_key_signing`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。
