---
title: "[sample] Android_Cerberus_40LangFakeSettings_3ef8349d（Cerberus银行变种GTA V/Google update：40余国高仿系统无障碍HTML+1秒死循环重跳+仿Gmail钓鱼）"
category: 密码框诱导
platform: Android
family: Cerberus
sha256: 3ef8349d4b717d73d31366dfbe941470e749222331edd0b9484955a212080ad8
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\cebruser__3ef8349d4b.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\cebruser__3ef8349d4b"
source_pool: Pool03_StaticOnly
package_name: "com.sakkkwyl.ncceberwpdhfq"
year: 2020
target_sdk: 29
permission_count: 16
attack_surface:
  - android_webview_fake_a11y_settings
  - android_credential_phishing_overlay
coercion_mechanisms:
  - 40_language_fake_talkback_settings_html
  - 1_second_infinite_relaunch_loop
evasion_techniques:
  - app_name_gta_v_vs_service_google_update_mismatch
  - empty_a11y_description
  - js_bridge_direct_settings_jump
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] BlackRock 覆盖337款社交约会与金融应用Android木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
---

# [sample] Android_Cerberus_40LangFakeSettings_3ef8349d（Cerberus银行变种GTA V/Google update：40余国高仿系统无障碍HTML+1秒死循环重跳+仿Gmail钓鱼）

> **一句话画像**：以 `GTA V` 为壳、无障碍服务伪装为 **`Google update`** 的 Cerberus 银行木马实样（16 权限）：冷启动内嵌 **40 余种语言的高仿系统无障碍列表 HTML**（含伪 TalkBack / Switch Access / `DOWNLOADED SERVICES` / `OFF`），通过 JS 桥直跳设置页并由后台每 1 秒无限重拉，包内同步预置仿 Gmail 与金融登录覆盖模板。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `3ef8349d4b717d73d31366dfbe941470e749222331edd0b9484955a212080ad8` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Cerberus` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.sakkkwyl.ncceberwpdhfq` / `2020` / `SDK 29` / `16 项` |
| 桌面显示名 / 无障碍列表服务名 | `GTA V` / `Google update` |
| 签名证书主题（APK 深度解析） | `Common Name: xwnviqsy, Organization: unbzfwuiwylrb, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `475,560` 字节 |
| 本地 APK 实体路径 | [cebruser__3ef8349d4b.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/cebruser__3ef8349d4b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\cebruser__3ef8349d4b.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/cebruser__3ef8349d4b/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\cebruser__3ef8349d4b`) |
| 挂载主事件档案 | [[[事件] BlackRock 覆盖337款社交约会与金融应用Android木马]] |

## 2. 实际攻击手法与静态逆向实证

- **多语言克隆系统设置页实证**：无障碍服务 `android:description` 故意留空，但引导页完整复刻系统无障碍设置视觉层次，强匹配 `page-tagger` 伪系统设置画面检测与 `SG` 三方身份错配规则。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务标签「Google update」与真实功能无关；android:description 为空，系统无障碍列表不显示任何用途说明；引导页为多语言高仿系统无障碍界面（含 TalkBack / Switch Access / DOWNLOADED SERVICES / OFF 等伪系统条目）；包内另有仿 Gmail 登录页用于凭证窃取；无障碍服务类名、Activity
- **核心申请链摘要**：以「GTA V」为名、无障碍服务伪装成「Google update」，冷启动检测未启用即拉起内嵌高仿系统无障碍界面（40+语言）的 WebView 引导页，按钮经 JS 桥直跳系统无障碍设置，并由后台服务每 1 秒无限重跳、无任何取消路径。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_FAKE_SETTINGS_SCREEN, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_RESTRICTED_SETTINGS_COACHING, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_webview_fake_a11y_settings, android_credential_phishing_overlay`
  - 诱导/胁迫机制：`40_language_fake_talkback_settings_html, 1_second_infinite_relaunch_loop`
  - 规避与对抗特征：`app_name_gta_v_vs_service_google_update_mismatch, empty_a11y_description, js_bridge_direct_settings_jump`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。
