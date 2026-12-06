---
title: "[sample] APT_Monokle_XposedHookNoManifest_024beb65（Monokle APT极端边界：重打包Skype+Manifest零注册无障碍改用Xposed伪造Settings.Secure）"
category: APT攻击
platform: Android
family: Monokle
sha256: 024beb6513d8fc73839fa4f9e4a2790f1e71528256f2b88f89db1099b70b1096
first_seen: 2019
parent_event: "[[[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Monokle__024beb6513.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Monokle__024beb6513"
attack_surface: ["android_xposed_hook_keylogger", "android_trojanized_skype_app", "android_apt_spyware"]
coercion_mechanisms: ["zero_ui_xposed_settings_secure_spoof"]
evasion_techniques: ["zero_manifest_a11y_declaration", "xposed_hook_forged_enabled_a11y_services", "hijacked_skype_raider_and_msa_sdk"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, APT攻击, Monokle]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_Monokle_XposedHookNoManifest_024beb65（Monokle APT极端边界：重打包Skype+Manifest零注册无障碍改用Xposed伪造Settings.Secure）

> **一句话核心结论**：评审委员会极高价值 APT 极端边界实样：重打包正版 `com.skype.raider`（携带真实微软 MSA 登录 SDK）的 **Monokle** 变种，**完全不在 `AndroidManifest.xml` 中注册无障碍服务**（系统无障碍列表彻底隐身），改由 Xposed 钩子伪造 `Settings.Secure` 返回值实现静默 `RecorderService` 键盘记录。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `024beb6513d8fc73839fa4f9e4a2790f1e71528256f2b88f89db1099b70b1096` |
| 威胁家族 / 平台 / 年份 | **Monokle** / Android / `2019` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.skype.raider` / `Skype` |
| 宣称伪装品牌 | Skype / Microsoft（盗用正版 com.skype.raider 包名、SkypeApplication 与微软 MSA 登录 SDK 外壳） |
| 系统无障碍列表服务名 | `无（未在 Manifest 声明无障碍服务，系统无障碍列表不显示任何条目）；代码内服务 TAG 为 RecorderService，组件名为 com.system.security_update.xposed.keylogger.AccessService` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍]] |
| 本地 APK 实体路径 | [Monokle__024beb6513.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Monokle__024beb6513.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Monokle__024beb6513.apk`, `39,621,945` 字节) |
| 本地真机 UTG 实测目录 | [Monokle__024beb6513](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Monokle__024beb6513) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Monokle__024beb6513`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：该样本不使用任何无障碍引导 UI：无障碍服务 AccessService 未在 Manifest 注册，改由 Xposed 钩子伪造 Settings.Secure 的 enabled_accessibility_services/accessibility_enabled 返回值实现静默启用键盘记录。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：借用正版 Skype 包名与微软在线身份 SDK（com.microsoft.onlineid.*、assets/msa/signup.live.com 页面）构建可信外壳；恶意无障碍服务完全不注册到系统，靠 Xposed 钩子伪造 Settings.Secure 读取结果，绕过系统无障碍列表与用户可见开关；恶意命名空间伪装为 com.system.security_upd
- **命中自动化行为模式标签**：`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_FAKE_IS_ACCESSIBILITY_TOOL`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`COERCE_REFUSAL_LOOP_RELAUNCH`
- **个案关键洞察**：实证“纯 Manifest 清单扫描存在国家级 APT 绕过面”：针对已 Root/Xposed 越狱设备，必须由 `SG`（Skype 签名公私钥绑定校验 + 异常 Xposed 钩子类检测）与 `HSDR` 环境完整性度量兜底。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | 协同 |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | 辅助 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_xposed_hook_keylogger`, `android_trojanized_skype_app`, `android_apt_spyware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`zero_ui_xposed_settings_secure_spoof`
- **对抗规避手法（`evasion_techniques`）**：`zero_manifest_a11y_declaration`, `xposed_hook_forged_enabled_a11y_services`, `hijacked_skype_raider_and_msa_sdk`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
