---
title: "[sample] Riltok_AviasalesPlayStopped_0497b600（真机UTG池02：假Aviasales循环弹Google Play服务已停止恐吓+伪造com.googleplay进程名）"
category: 密码框诱导
platform: Android
family: Riltok
sha256: 0497b6000a7a23e9e9b97472bc2d3799caf49cbbea1627ad4d87ae6e0b7e2a98
first_seen: 2019
parent_event: "[[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Riltok__0497b6000a.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Riltok__0497b6000a"
attack_surface: ["android_accessibility", "android_device_admin", "android_banking_overlay_phish"]
coercion_mechanisms: ["fake_google_play_services_stopped_loop_dialog", "single_ok_direct_settings_jump_then_home_minimize"]
evasion_techniques: ["spoofed_com_googleplay_process_name", "google_services_a11y_and_play_market_devadmin", "missing_a11y_description", "transparent_launcher_hiding"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, Riltok]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Riltok_AviasalesPlayStopped_0497b600（真机UTG池02：假Aviasales循环弹Google Play服务已停止恐吓+伪造com.googleplay进程名）

> **一句话核心结论**：Pool-02 实测 **Riltok** 银行木马（`com.aviasalea`，`Aviasales`），后台定时器反复拉起不可取消的“Google Play 服务已停止，请在菜单中自行启用”假崩溃框，诱开零描述的 `Google Services` 无障碍与 `Play Market` 设备管理器，甚至将弹窗进程名伪造成 `com.googleplay.acti...`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `0497b6000a7a23e9e9b97472bc2d3799caf49cbbea1627ad4d87ae6e0b7e2a98` |
| 威胁家族 / 平台 / 年份 | **Riltok** / Android / `2019` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.aviasalea` / `Aviasales` |
| 宣称伪装品牌 | Google Play Services / Google Services（无障碍列表），另用 Play Market 作设备管理员名 |
| 系统无障碍列表服务名 | `Google Services` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]] |
| 本地 APK 实体路径 | [Riltok__0497b6000a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Riltok__0497b6000a.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Riltok__0497b6000a.apk`, `1,016,370` 字节) |
| 本地真机 UTG 实测目录 | [Riltok__0497b6000a](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Riltok__0497b6000a) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Riltok__0497b6000a`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：用透明入口隐藏自身，后台定时器反复拉起一个不可取消的『Google Play 服务已停止，请在菜单中自行启用』恐吓弹窗，点击 OK 直接跳系统无障碍列表，用户面对的是伪装成『Google Services』的服务项，获权后立即 HOME 最小化。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 label 借用系统组件名『Google Services』且 res/xml/service_conf.xml 完全省略 android:description，列表项只有伪造名称无任何说明；AdRequestDialog 通过 android:process="com.googleplay.activities.AdminRequestDialog" 伪造进
- **命中自动化行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`CARRIER_WEBVIEW_REMOTE_URL`
- **个案关键洞察**：“机票比价外壳 + 假系统服务崩溃弹窗 + `android:process` 进程名伪造 Google Play”展现极高工程欺骗度。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_device_admin`, `android_banking_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_google_play_services_stopped_loop_dialog`, `single_ok_direct_settings_jump_then_home_minimize`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_com_googleplay_process_name`, `google_services_a11y_and_play_market_devadmin`, `missing_a11y_description`, `transparent_launcher_hiding`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
