---
title: "[sample] SharkBot_TypoAccessiblilityOverlay_dd0641f2（真机UTG池02：假杀软Super Cleaner故意错拼Accessiblility/warinings+伪开关手指浮层+atsFull云控）"
category: 高危权限诱导
platform: Android
family: SharkBot
sha256: dd0641f261d75864b164a7f963b45dc43c6c815ad01e5f51c29504c668e6d5ec
first_seen: 2022
parent_event: "[[[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SharkBot__dd0641f261.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SharkBot__dd0641f261"
attack_surface: ["android_accessibility", "android_overlay", "android_ats_auto_transfer"]
coercion_mechanisms: ["remote_atsfull_onresume_grant_now_dialog", "fake_switch_and_finger_overlay_on_settings", "preemptive_accept_android_warnings_coaching"]
evasion_techniques: ["intentional_typos_accessiblility_warinings_orther", "newline_padding_in_a11y_description", "post_grant_global_action_back_exit"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, SharkBot]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] SharkBot_TypoAccessiblilityOverlay_dd0641f2（真机UTG池02：假杀软Super Cleaner故意错拼Accessiblility/warinings+伪开关手指浮层+atsFull云控）

> **一句话核心结论**：Pool-02 实测 **SharkBot** 杀软壳样本（`Antivirus, Super Cleaner`），由远端会话 `atsFull` 标记云控触发 `Grant Now` 不可取消弹窗并压栈**带伪开关与手指指引的半透明浮层**，更在文案中刻意拼错 `Accessiblility`/`warinings`/`orther` 叠加连续空行以逃避关键字规则。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `dd0641f261d75864b164a7f963b45dc43c6c815ad01e5f51c29504c668e6d5ec` |
| 威胁家族 / 平台 / 年份 | **SharkBot** / Android / `2022` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.abbondioendrizzi.antivirus.supercleaner` / `Antivirus, Super Cleaner` |
| 宣称伪装品牌 | 伪装为杀毒+清理工具（自称 Super Cleaner，描述文案中又称 Clean master），并在无障碍说明中宣称仅用于深度清理隐藏垃圾与休眠耗电应用 |
| 系统无障碍列表服务名 | `Antivirus, Super Cleaner（service android:label=@string/app_name，与桌面名一致，进程 :BackgroundService）` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马]] |
| 本地 APK 实体路径 | [SharkBot__dd0641f261.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SharkBot__dd0641f261.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SharkBot__dd0641f261.apk`, `14,112,506` 字节) |
| 本地真机 UTG 实测目录 | [SharkBot__dd0641f261](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SharkBot__dd0641f261) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\SharkBot__dd0641f261`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：伪装成清理/杀毒工具的 SharkBot 家族样本，在每次 onResume 依据远端 SESSION 的 atsFull 标记弹不可取消的 Grant Now 原生弹窗，跳转系统无障碍设置后立刻压上带伪开关与手指指引的半透明高仿遮罩，获权后自动 GLOBAL_ACTION_BACK 退出设置页并由无障碍服务执行远端脚本跨应用自动点击。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍 description 用 ' \n \n' 连续空行把关键声明挤出可视区；2) 说明内预先要求用户'接受 Android 系统警告'以降低对系统警告的警觉；3) 多处拼写错误（Accessiblility、warinings、orther）规避文本匹配；4) 包内并行嵌入 com.security.applock.*（应用锁，含独立 SplashActivi
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_FEATURE_ON_DEMAND`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_GIF_OR_IMAGE_GUIDE`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_UTILITY_CLEANER_DISGUISE`、`LURE_DISMISS_SYSTEM_WARNING`、`LURE_PRIVACY_GUARANTEE_CLAIM`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：云控 `atsFull` 开关直接解释了动态沙箱未触发原因，而“刻意错拼关键词（Typo-Evasion）”进一步凸显 `3B-Agent` 语义理解相比固定正则词表的决定性优势！

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_ats_auto_transfer`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`remote_atsfull_onresume_grant_now_dialog`, `fake_switch_and_finger_overlay_on_settings`, `preemptive_accept_android_warnings_coaching`
- **对抗规避手法（`evasion_techniques`）**：`intentional_typos_accessiblility_warinings_orther`, `newline_padding_in_a11y_description`, `post_grant_global_action_back_exit`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
