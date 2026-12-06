---
title: "[sample] Android_Copybara_2024CertificatoHYPE_8b6d047c（2024 Copybara意大利数字银行Certificato HYPE：动态换标HTML+3秒Toast循环+inj_dnlader加载器）"
category: 密码框诱导
platform: Android
family: Copybara
sha256: 8b6d047c9a1985c0c15ef0452828e8a77270fe122f51b953d16f0d81c507cce3
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Copybara__8b6d047c9a.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__8b6d047c9a"
source_pool: Pool02_UTG_NoA11y
package_name: "com.orijucaroma.newicon"
year: 2024
target_sdk: 33
permission_count: 44
attack_surface:
  - android_runtime_brand_swapped_html_guide
  - android_banking_certificate_overlay
coercion_mechanisms:
  - fake_italian_hype_bank_certificate_3step_html
  - 3s_toast_nag_loop
evasion_techniques:
  - runtime_replace_chrome_update_with_certificato_hype
  - leaked_aosp_test_key_44_perms_sdk33
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
---

# [sample] Android_Copybara_2024CertificatoHYPE_8b6d047c（2024 Copybara意大利数字银行Certificato HYPE：动态换标HTML+3秒Toast循环+inj_dnlader加载器）

> **一句话画像**：2024 年仿冒意大利热门数字银行 **HYPE** 安全证书（`Certificato HYPE`）的 44 权限 `Copybara` 实样（SDK 33，泄露 AOSP 密钥）：冷启动动态将内置 `Chrome Update` 教程替换为 `Certificato HYPE`，单 `Continue` 按钮直跳设置并每 3 秒弹 Toast 催促，获权后立即启动 `inj_dnlader` 银行覆盖层加载器。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `8b6d047c9a1985c0c15ef0452828e8a77270fe122f51b953d16f0d81c507cce3` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Copybara` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.orijucaroma.newicon` / `2024` / `SDK 33` / `44 项` |
| 桌面显示名 / 无障碍列表服务名 | `Certificato HYPE` / `Certificato HYPE（服务 android:label 与桌面名一致，系统无障碍列表项显示为该名）` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `8,644,754` 字节 |
| 本地 APK 实体路径 | [Copybara__8b6d047c9a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__8b6d047c9a.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Copybara__8b6d047c9a.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Copybara__8b6d047c9a/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__8b6d047c9a`) |
| 挂载主事件档案 | [[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]] |

## 2. 实际攻击手法与静态逆向实证

- **欧洲数字银行安全证书诱饵实证**：与意大利 `My Poste`、`ISP Token` 共同展现 Copybara 模板化收割意系银行生态。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：HTML 模板原文写死 'Chrome Update'/'Google Chrome'，运行时以 Application.getLabelName() 全局替换为 'Certificato HYPE'，一套模板可套任意品牌；a11y 配置 android:settingsActivity 残留第三方包名 'com.com.androidrr.main'；无障碍说明用中英意双
- **核心申请链摘要**：冷启动即在全屏本地 HTML 中伪装成『Chrome 更新/Certificato HYPE 证书』，用三步图文加唯一 Continue 按钮把用户直送系统无障碍设置，未授权则每 3 秒 Toast 循环催促，获权后拉起无障碍主服务与 inj_dnlader 二阶段载荷。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_runtime_brand_swapped_html_guide, android_banking_certificate_overlay`
  - 诱导/胁迫机制：`fake_italian_hype_bank_certificate_3step_html, 3s_toast_nag_loop`
  - 规避与对抗特征：`runtime_replace_chrome_update_with_certificato_hype, leaked_aosp_test_key_44_perms_sdk33`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。
