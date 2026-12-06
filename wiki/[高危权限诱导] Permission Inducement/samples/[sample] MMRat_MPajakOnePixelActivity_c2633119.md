---
title: "[sample] MMRat_MPajakOnePixelActivity_c2633119（2025真机UTG池02：冒充印尼税局org.djp.user+左上角1×1像素不可见Activity隐匿催权+录屏混用）"
category: 高危权限诱导
platform: Android
family: MMRat
sha256: c2633119bf26657d6969beba6d21c2269c172b360336b76e64a7e3ae5e5b76c5
first_seen: 2025
parent_event: "[[[事件] MMRat搭建高仿官方应用商店与政务页面诱导侧载开启无障碍与MediaProjection趁手机闲置唤醒盗刷案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\MMRat__c2633119bf.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\MMRat__c2633119bf"
attack_surface: ["android_accessibility", "android_media_projection", "android_one_pixel_stealth_activity"]
coercion_mechanisms: ["fake_indonesia_djp_tax_mpajak_lure", "one_pixel_invisible_activity_3s_loop", "cloud_keyword_auto_click_settings"]
evasion_techniques: ["1x1_pixel_top_left_stealth_activity", "a11y_mixed_with_mediaprojection_fgs", "missing_a11y_description", "feature_on_demand_anti_sandbox"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, MMRat]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MMRat_MPajakOnePixelActivity_c2633119（2025真机UTG池02：冒充印尼税局org.djp.user+左上角1×1像素不可见Activity隐匿催权+录屏混用）

> **一句话核心结论**：2025 年 Pool-02 实测 **MMRat** 样本（仿印尼税务局包名 `org.djp.user`，`M-Pajak`），罕见把权限申请与 3 秒循环催权藏入位于屏幕左上角的 **1×1 像素不可见 `OnePixelActivity`** 中，同时将无障碍服务与 `foregroundServiceType="mediaProjection"` 混用并借云控关键词自动代点设置页。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `c2633119bf26657d6969beba6d21c2269c172b360336b76e64a7e3ae5e5b76c5` |
| 威胁家族 / 平台 / 年份 | **MMRat** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `partial_dynamic_or_remote` |
| 包名 / 桌面显示名 | `org.djp.user` / `M-Pajak` |
| 宣称伪装品牌 | 印尼税务局 DJP 官方报税应用 M-Pajak（包名 org.djp.user 仿冒 DJP 命名空间） |
| 系统无障碍列表服务名 | `M-Pajak` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] MMRat搭建高仿官方应用商店与政务页面诱导侧载开启无障碍与MediaProjection趁手机闲置唤醒盗刷案]] |
| 本地 APK 实体路径 | [MMRat__c2633119bf.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/MMRat__c2633119bf.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\MMRat__c2633119bf.apk`, `11,177,467` 字节) |
| 本地真机 UTG 实测目录 | [MMRat__c2633119bf](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/MMRat__c2633119bf) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\MMRat__c2633119bf`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：伪装印尼税务局官方报税App（M-Pajak），以1像素隐藏Activity+3秒定时器循环催权，并由无障碍自动化框架读取云控脚本关键字自动跳转/代点系统设置页，最终以无障碍服务接管界面并拦截撤权。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:description 为空（无任何用途说明）；无障碍服务与 foregroundServiceType="mediaProjection" 混用；权限申请在 1x1 像素、置于左上角、主题 OnePixelActivity 的不可见 Activity 中完成，用户看不到任何权限说明界面；服务标签与桌面名同为 M-Pajak，使系统无障碍列表中无
- **命中自动化行为模式标签**：`TRIG_FEATURE_ON_DEMAND`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_WEBVIEW_REMOTE_URL`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`LURE_RESTRICTED_SETTINGS_COACHING`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：“1×1 像素不可见权限申请窗 + 无障碍/录屏混合前台服务”是极高隐蔽性的 2025 东南亚黑产演进技术，直接证明 `HSDR` 必须监控微尺寸/透明窗口发起的高敏权限跳转。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_media_projection`, `android_one_pixel_stealth_activity`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_indonesia_djp_tax_mpajak_lure`, `one_pixel_invisible_activity_3s_loop`, `cloud_keyword_auto_click_settings`
- **对抗规避手法（`evasion_techniques`）**：`1x1_pixel_top_left_stealth_activity`, `a11y_mixed_with_mediaprojection_fgs`, `missing_a11y_description`, `feature_on_demand_anti_sandbox`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
