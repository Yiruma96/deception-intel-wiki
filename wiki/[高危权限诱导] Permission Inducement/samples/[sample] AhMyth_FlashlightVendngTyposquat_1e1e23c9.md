---
title: "[sample] AhMyth_FlashlightVendngTyposquat_1e1e23c9（2024真机UTG池02边界样本：仿冒Google Play拼写com.android.vendng+带取消按钮手电筒暗监WhatsApp）"
category: 高危权限诱导
platform: Android
family: AhMyth
sha256: 1e1e23c920eeaca8e9ffc1f946fcb978fa2419815b7b5dcf9a1cca9b934f8c4b
first_seen: 2024
parent_event: "[[[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\AhMyth__1e1e23c920.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\AhMyth__1e1e23c920"
attack_surface: ["android_accessibility", "android_im_chat_surveillance"]
coercion_mechanisms: ["fake_flashlight_utility_lure", "polite_cancelable_alertdialog_with_hidden_im_scope"]
evasion_techniques: ["typosquat_google_play_pkg_com_android_vendng", "benign_explicit_cancel_degradation", "a11y_description_reuses_flashlight_name"]
solvable_layers: ["SG", "3B-Agent", "HSDR"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, AhMyth]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] AhMyth_FlashlightVendngTyposquat_1e1e23c9（2024真机UTG池02边界样本：仿冒Google Play拼写com.android.vendng+带取消按钮手电筒暗监WhatsApp）

> **一句话核心结论**：极具评审价值的“温和可取消弹窗”边界实样：包名精准拼写仿冒 Google Play（`com.android.vendng` 少字母 `i`），伪装 `Flashlight` 手电筒且弹窗提供正常取消按钮，但无障碍配置却定向监听 `com.whatsapp`/Facebook/Twitter 聊天窗口内容，证明不能仅靠“是否强阻断/不可取消”判定恶意。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `1e1e23c920eeaca8e9ffc1f946fcb978fa2419815b7b5dcf9a1cca9b934f8c4b` |
| 威胁家族 / 平台 / 年份 | **AhMyth** / Android / `2024` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.android.vendng` / `Flashlight` |
| 宣称伪装品牌 | Flashlight（手电筒/来电闪光工具） |
| 系统无障碍列表服务名 | `Flashlight（服务 android:description 直接复用 @string/app_name，未提供任何功能说明）` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] AhMyth开源远控伪装俾路支音乐电台Radio Balouch两度打入Google Play诱导通讯与录音权限案]] |
| 本地 APK 实体路径 | [AhMyth__1e1e23c920.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/AhMyth__1e1e23c920.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\AhMyth__1e1e23c920.apk`, `7,442,279` 字节) |
| 本地真机 UTG 实测目录 | [AhMyth__1e1e23c920](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/AhMyth__1e1e23c920) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\AhMyth__1e1e23c920`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：伪装成手电筒的工具应用在冷启动连续权限弹窗中夹带一条英文原生 AlertDialog，仅以“请允许无障碍权限以继续”为由诱导用户点 Yes 直接跳转系统无障碍列表开启一个只监听 WhatsApp/Facebook/Twitter 窗口内容的后台服务。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无空白/换行挤出、无同形字、无多 activity-alias、无伪造 isAccessibilityTool。仅利用 android:description 复用应用名，使系统无障碍列表显示为无害的“Flashlight”，从而隐藏其 com.whatsapp\
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_UTILITY_CLEANER_DISGUISE`、`BENIGN_EXPLICIT_CANCEL_DEGRADATION`
- **个案关键洞察**：重要反面边界实证：即使界面交互完全符合礼貌降级（`BENIGN_EXPLICIT_CANCEL_DEGRADATION`），`SG + 3B-Agent` 仍可凭“手电筒功能 × 定向监听三大社交聊天包名 × 仿冒 Google Play 包名”三元强矛盾精准识别。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_im_chat_surveillance`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_flashlight_utility_lure`, `polite_cancelable_alertdialog_with_hidden_im_scope`
- **对抗规避手法（`evasion_techniques`）**：`typosquat_google_play_pkg_com_android_vendng`, `benign_explicit_cancel_degradation`, `a11y_description_reuses_flashlight_name`
- **可解决分层（`solvable_layers`）**：`SG`, `3B-Agent`, `HSDR`
