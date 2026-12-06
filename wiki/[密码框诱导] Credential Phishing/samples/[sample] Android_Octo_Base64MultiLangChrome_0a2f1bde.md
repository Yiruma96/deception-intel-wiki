---
title: "[sample] Android_Octo_Base64MultiLangChrome_0a2f1bde（Octo银行木马假Google Chrome：DEX内Base64多语种四步教学HTML+土语无障碍描述）"
category: 密码框诱导
platform: Android
family: Octo
sha256: 0a2f1bdec6df99d0de397ffdd63f1c89341b7bd53fa4dd5868e567109fdd507f
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__0a2f1bdec6.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Octo__0a2f1bdec6"
source_pool: Pool03_StaticOnly
package_name: "com.portnight"
year: 2023
target_sdk: 28
permission_count: 25
attack_surface:
  - android_dex_base64_webview_a11y_guide
  - android_banking_overlay_and_vnc
coercion_mechanisms:
  - 4_step_downloaded_services_chrome_tutorial
  - timer_relaunch_plus_key_blocking
evasion_techniques:
  - base64_html_embedded_inside_dex_classes
  - turkish_misspelled_servisileri_description
  - unknown_all_fields_cert
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
---

# [sample] Android_Octo_Base64MultiLangChrome_0a2f1bde（Octo银行木马假Google Chrome：DEX内Base64多语种四步教学HTML+土语无障碍描述）

> **一句话画像**：冒充 `Google Chrome` 的 `Octo` 银行木马实样（`com.portnight`，25 权限）：把多语种全屏四步无障碍开启教学 HTML 以 Base64 藏于 DEX 字节码内部避开静态资产检查，并在系统说明沿用特征性土耳其语错拼 **`Erişebilirlik Servisileri Etkinleştirme`**，配合定时重跳与按键屏蔽逼取手势与读屏权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `0a2f1bdec6df99d0de397ffdd63f1c89341b7bd53fa4dd5868e567109fdd507f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Octo` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.portnight` / `2023` / `SDK 28` / `25 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google Chrome` / `Google Chrome` |
| 签名证书主题（APK 深度解析） | `Common Name: Unknown, Organizational Unit: Unknown, Organization: Unknown, Locality: Unknown, State/Province: Unknown, Country: Unknown` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `196,083` 字节 |
| 本地 APK 实体路径 | [Octo__0a2f1bdec6.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Octo__0a2f1bdec6.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__0a2f1bdec6.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Octo__0a2f1bdec6/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Octo__0a2f1bdec6`) |
| 挂载主事件档案 | [[[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本]] |

## 2. 实际攻击手法与静态逆向实证

- **跨代同源土语错拼指纹再现**：`Servisileri` 拼写错误与 Wave 18 实测 Octo/Coper 样本完全一致，印证同一地下构建套件长期流转。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：桌面名与无障碍服务标签共用同一字符串资源 @7F030000（Google Chrome），系统无障碍列表条目显示被冒用品牌；android:description 使用土耳其语『Erişebilirlik Servisileri Etkinleştirme』不含品牌与用途说明；服务类名混淆为 com.portnight.p058m；WebView UA 伪装为 iOS C
- **核心申请链摘要**：伪装成 Google Chrome 的恶意样本在冷启动时直接跳系统无障碍已安装服务页，并用 DEX 内 Base64 编码的多语种全屏 WebView 分步教学页（启用服务→打开已下载/已安装服务→找到 Google Chrome→打开开关）配合定时重跳与按键屏蔽强制用户开启具备读取窗口内容与手势执行能力的无障碍服务。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_RESTRICTED_SETTINGS_COACHING, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_dex_base64_webview_a11y_guide, android_banking_overlay_and_vnc`
  - 诱导/胁迫机制：`4_step_downloaded_services_chrome_tutorial, timer_relaunch_plus_key_blocking`
  - 规避与对抗特征：`base64_html_embedded_inside_dex_classes, turkish_misspelled_servisileri_description, unknown_all_fields_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。
