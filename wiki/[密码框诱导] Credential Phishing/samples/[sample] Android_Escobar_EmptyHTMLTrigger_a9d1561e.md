---
title: "[sample] Android_Escobar_EmptyHTMLTrigger_a9d1561e（2022 Escobar/Aberebot伪装McAfee：字符串拼接绕静检+空HTML页面信号触发跳转无障碍）"
category: 密码框诱导
platform: Android
family: Escobar
sha256: a9d1561ed0d23a5473d68069337e2f8e7862f7b72b74251eb63ccc883ba9459f
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Escobar__a9d1561ed0.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Escobar__a9d1561ed0"
source_pool: Pool03_StaticOnly
package_name: "com.escobar.pablo"
year: 2022
target_sdk: 30
permission_count: 25
attack_surface:
  - android_webview_fake_a11y_settings
  - android_banking_overlay_stealer
coercion_mechanisms:
  - fake_mcafee_antivirus_setup_lure
  - fake_system_a11y_toggle_html
evasion_techniques:
  - runtime_string_concatenation_evasion
  - empty_html_onpagestarted_jump_signal
  - forged_google_self_signed_cert
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
---

# [sample] Android_Escobar_EmptyHTMLTrigger_a9d1561e（2022 Escobar/Aberebot伪装McAfee：字符串拼接绕静检+空HTML页面信号触发跳转无障碍）

> **一句话画像**：Aberebot 演进家族 `Escobar`（`com.escobar.pablo` / `McAfee`，自签冒充 `CN=Google`）：将引导文案拆分为 `"Please enable Accessibility for " + app_name` 躲避静态整句查杀，本地 HTML 渲染高仿系统无障碍开关，点击后借内容仅 `<html><body></body></html>` 的空页面信号在 `onPageStarted` 触发 `finishAndRemoveTask` 并直跳真设置页。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `a9d1561ed0d23a5473d68069337e2f8e7862f7b72b74251eb63ccc883ba9459f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Escobar` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.escobar.pablo` / `2022` / `SDK 30` / `25 项` |
| 桌面显示名 / 无障碍列表服务名 | `McAfee` / `McAfee（服务未单独声明 android:label，继承应用 label；描述为 McAfee needs to be enabled to work correctly.）` |
| 签名证书主题（APK 深度解析） | `Common Name: Google, Organizational Unit: Google, Organization: Google, Locality: San Francisco, State/Province: US, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `2,147,865` 字节 |
| 本地 APK 实体路径 | [Escobar__a9d1561ed0.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Escobar__a9d1561ed0.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Escobar__a9d1561ed0.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Escobar__a9d1561ed0/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Escobar__a9d1561ed0`) |
| 挂载主事件档案 | [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |

## 2. 实际攻击手法与静态逆向实证

- **空 HTML 触发桥 + 字符串拼接规避**：包名赤裸保留作者彩蛋 `com.escobar.pablo`，证书却伪造为 `O=Google, L=San Francisco`；获权后利用 `GLOBAL_ACTION_BACK/HOME` 驱离设置页并推送银行登录覆盖层。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 引导文案走字符串拼接：activate_accessibility="Please enable Accessibility for " + app_name="McAfee"，单看任一条字符串无法识别完整语义；2) 用内容仅 <html><body></body></html> 的空页面 startaccessibility.html 作为跳转信号，URL 关键字在
- **核心申请链摘要**：冷启动即用本地 HTML 高仿系统无障碍设置页 + 伪开关，点击后经空页面信号在 onPageStarted 中 finishAndRemoveTask 并直跳真实 ACCESSIBILITY_SETTINGS，获权后 GLOBAL_ACTION_BACK/HOME 踢出设置页并定时重新拉起主界面。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_FAKE_SETTINGS_SCREEN, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_SECURITY_ANTIFRAUD, ID_SYSTEM_OR_BRAND_IMPERSONATION, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_webview_fake_a11y_settings, android_banking_overlay_stealer`
  - 诱导/胁迫机制：`fake_mcafee_antivirus_setup_lure, fake_system_a11y_toggle_html`
  - 规避与对抗特征：`runtime_string_concatenation_evasion, empty_html_onpagestarted_jump_signal, forged_google_self_signed_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。
