---
title: "[sample] Android_Cerberus_GooglePlayUpdateHTML_4254670e（Cerberus 16权限假Google Play/Google Update：本地高仿系统无障碍列表HTML+每秒JS桥无限重跳）"
category: 高危权限诱导
platform: Android
family: Cerberus
sha256: 4254670ea5f353263570792a8ff4a1e6ea35999c2454fa1ec040786d7be33b69
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\cebruser__4254670ea5.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\cebruser__4254670ea5"
source_pool: Pool03_StaticOnly
package_name: "com.wjnjrmigikmpher.efaunxm"
year: 2020
target_sdk: 29
permission_count: 16
attack_surface:
  - android_webview_fake_a11y_settings
  - android_1s_polling_refusal_loop
coercion_mechanisms:
  - fake_system_a11y_list_html_google_update_lure
evasion_techniques:
  - only_16_perms_empty_description_google_update
  - randomized_pkg_and_classes_js_bridge
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Cerberus安卓银行木马伪装Flash播放器隐藏图标并循环诱导开启无障碍服务与设备管理器.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
---

# [sample] Android_Cerberus_GooglePlayUpdateHTML_4254670e（Cerberus 16权限假Google Play/Google Update：本地高仿系统无障碍列表HTML+每秒JS桥无限重跳）

> **一句话画像**：16 权限 `Cerberus` 实样（桌面名 `Google Play`、服务名 `Google Update`）：内嵌本地高仿系统无障碍列表 HTML，唯一交互借 JS 桥直跳真设置页并由后台每秒轮询无限重跳，无障碍 XML 仅声明全事件读屏而彻底省略 `description`/`summary`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `4254670ea5f353263570792a8ff4a1e6ea35999c2454fa1ec040786d7be33b69` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Cerberus` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.wjnjrmigikmpher.efaunxm` / `2020` / `SDK 29` / `16 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google Play` / `Google Update` |
| 签名证书主题（APK 深度解析） | `Common Name: qys, Organization: xamumhylgcrlzvwj, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `369,712` 字节 |
| 本地 APK 实体路径 | [cebruser__4254670ea5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/cebruser__4254670ea5.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\cebruser__4254670ea5.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/cebruser__4254670ea5/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\cebruser__4254670ea5`) |
| 挂载主事件档案 | [[[事件] Cerberus安卓银行木马伪装Flash播放器隐藏图标并循环诱导开启无障碍服务与设备管理器]] |

## 2. 实际攻击手法与静态逆向实证

- **低权限高仿系统设置页模板实证**：16 权限即可驱动完整伪系统设置引导 + 1 秒不可逃逸循环。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：服务无 android:description / android:summary（res/xml/tttannftd.xml 仅声明事件与 canRetrieveWindowContent，系统列表仅显示“Google Update”四字，无用途说明）；类名/包名全随机化（com.wjnjrmigikmpher.efaunxm、hfstolkr、ascvgkhzwyroo
- **核心申请链摘要**：以“Google Play/Google Update”身份内嵌本地 HTML 高仿系统无障碍服务列表页，页面唯一动作经 JS 桥跳转真实 ACCESSIBILITY_SETTINGS，并由后台服务每秒轮询反复重跳直至用户开启无障碍。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_FAKE_SETTINGS_SCREEN, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_webview_fake_a11y_settings, android_1s_polling_refusal_loop`
  - 诱导/胁迫机制：`fake_system_a11y_list_html_google_update_lure`
  - 规避与对抗特征：`only_16_perms_empty_description_google_update, randomized_pkg_and_classes_js_bridge`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。
