---
title: "[sample] MaliBot_AmazonPixelLauncher_3eb7efa7（真机UTG池02：假Amazon App借卡车游戏壳解密819KB载荷+声明PixelLauncher桌面权限）"
category: 密码框诱导
platform: Android
family: MaliBot
sha256: 3eb7efa71648ae819f1bff89399717805129487081e8261dd65bf596f2467054
first_seen: 2022
parent_event: "[[[事件] MaliBot伪装加密货币挖矿工具诱开无障碍并弹银行覆盖层窃密]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\MaliBot__3eb7efa716.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\MaliBot__3eb7efa716"
attack_surface: ["android_accessibility", "android_home_launcher_hijack", "android_banking_overlay_phish"]
coercion_mechanisms: ["fake_amazon_app_lure", "update_settings_transparent_a11y_request"]
evasion_techniques: ["truck_game_application_stub_shell", "819kb_encrypted_payload", "plagiarized_accessibility_scan_desc", "pixel_launcher_home_category_declaration"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, MaliBot]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MaliBot_AmazonPixelLauncher_3eb7efa7（真机UTG池02：假Amazon App借卡车游戏壳解密819KB载荷+声明PixelLauncher桌面权限）

> **一句话核心结论**：Pool-02 实测 **MaliBot** 银行/MFA 窃密样本（`Amazon App`），外层沿用卡车停车游戏 Application 存根解密 819 KB 加密载荷，不仅盗用“Android 无障碍问题扫描服务”话术诱权，还罕见夹带 `Launcher3` 资源并将 `PixelLauncher` 声明为 `HOME` 桌面接管入口。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `3eb7efa71648ae819f1bff89399717805129487081e8261dd65bf596f2467054` |
| 威胁家族 / 平台 / 年份 | **MaliBot** / Android / `2022` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `com.slhytrowb.wfxaicaiw` / `Amazon App` |
| 宣称伪装品牌 | Amazon（亚马逊）官方应用；无障碍服务自述为「Android 无障碍问题扫描服务」 |
| 系统无障碍列表服务名 | `Amazon App（@string/app_name，系统无障碍列表显示）` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] MaliBot伪装加密货币挖矿工具诱开无障碍并弹银行覆盖层窃密]] |
| 本地 APK 实体路径 | [MaliBot__3eb7efa716.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/MaliBot__3eb7efa716.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\MaliBot__3eb7efa716.apk`, `5,403,087` 字节) |
| 本地真机 UTG 实测目录 | [MaliBot__3eb7efa716](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/MaliBot__3eb7efa716) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\MaliBot__3eb7efa716`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：以「Amazon App」为名、沿用卡车停车游戏 Application 类名的套壳应用，运行期解密 819KB 载荷接管全部业务，并用透明 AccessibilityRequestActivity 与「Update settings / Enable accessibility access」分步文案，诱导用户把全量读取与手势模拟权限授予伪装成「无障碍问题扫描」的服务。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.slhytrowb.wfxaicaiw 与品牌无关；Application 类名沿用无关的卡车停车小游戏 com.car.parking.master.puzzle.truck.games.k 作为壳存根；残留 Launcher3 全套资源并将 PixelLauncher 声明为 HOME 桌面；混入 WeTV/Tencent 视频 Logo 与 assets
- **命中自动化行为模式标签**：`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_WEBVIEW_LOCAL_HTML`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_UTILITY_CLEANER_DISGUISE`、`LURE_RESTRICTED_SETTINGS_COACHING`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：兼具“假知名电商名 + 小游戏壳代码 + HOME 桌面劫持声明 + 抄袭无障碍扫描说明”四重极强静态矛盾特征。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_home_launcher_hijack`, `android_banking_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_amazon_app_lure`, `update_settings_transparent_a11y_request`
- **对抗规避手法（`evasion_techniques`）**：`truck_game_application_stub_shell`, `819kb_encrypted_payload`, `plagiarized_accessibility_scan_desc`, `pixel_launcher_home_category_declaration`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
