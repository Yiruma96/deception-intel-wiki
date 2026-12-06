---
title: "[sample] Coper_ChromeServisileriTypo_fd1b4b38（2025真机UTG池02：假Chrome无界面直跳+土耳其语拼错Servisileri跨家族同源指纹）"
category: 高危权限诱导
platform: Android
family: Coper
sha256: fd1b4b38899ce7f0c377df7e37a4d15c8e6d6f17c35873804bf93390bbc2c131
first_seen: 2025
parent_event: "[[[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Coper__fd1b4b3889.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Coper__fd1b4b3889"
attack_surface: ["android_accessibility", "android_webview_remote_guide", "android_sms_interception"]
coercion_mechanisms: ["transparent_headless_setclassname_settings_jump", "fullscreen_webview_js_bridge_jump"]
evasion_techniques: ["chrome_brand_impersonation", "turkish_misspelling_servisileri_shared_builder", "exclude_from_recents_launcher"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, Coper]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Coper_ChromeServisileriTypo_fd1b4b38（2025真机UTG池02：假Chrome无界面直跳+土耳其语拼错Servisileri跨家族同源指纹）

> **一句话核心结论**：2025 年 Pool-02 实测 Coper 样本（`com.nameown12`，`Chrome`），冷启动经透明无界面入口调用 `setClassName` 直跳无障碍页并辅以 WebView JS 桥，其土耳其语无障碍描述拼写错误 `Servisileri` 与同池 Octo 样本一字不差，实证两大家族复用同一套土耳其语加壳构建器。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `fd1b4b38899ce7f0c377df7e37a4d15c8e6d6f17c35873804bf93390bbc2c131` |
| 威胁家族 / 平台 / 年份 | **Coper** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `partial_dynamic_or_remote` |
| 包名 / 桌面显示名 | `com.nameown12` / `Chrome` |
| 宣称伪装品牌 | Google Chrome 浏览器 |
| 系统无障碍列表服务名 | `Chrome` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码]] |
| 本地 APK 实体路径 | [Coper__fd1b4b3889.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Coper__fd1b4b3889.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Coper__fd1b4b3889.apk`, `349,508` 字节) |
| 本地真机 UTG 实测目录 | [Coper__fd1b4b3889](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Coper__fd1b4b3889) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Coper__fd1b4b3889`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冒充 Chrome 的短信木马以透明无界面 Activity 冷启动即 setClassName 直跳系统无障碍设置，辅以全屏 WebView JS 桥按钮触发跳转，无障碍描述用土耳其语伪装，获权后由加密指令驱动读屏、模拟点击与 GLOBAL_ACTION 导航。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：桌面图标名与无障碍服务标签共用 @string/a="Chrome" 冒充官方浏览器；无障碍描述改为土耳其语且错拼（Servisileri），面向土耳其语用户弱化警惕；启动器 Activity 设 excludeFromRecents 不留在最近任务；大量单字母混淆类名与随机命名 Activity/Service（tdwjlrqtqhhauqf、zreuctkootj 等）
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_WEBVIEW_REMOTE_URL`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：跨家族拼写指纹（`Servisileri`）为黑产供应链图谱归因提供罕见的直接代码级证据。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_webview_remote_guide`, `android_sms_interception`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`transparent_headless_setclassname_settings_jump`, `fullscreen_webview_js_bridge_jump`
- **对抗规避手法（`evasion_techniques`）**：`chrome_brand_impersonation`, `turkish_misspelling_servisileri_shared_builder`, `exclude_from_recents_launcher`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
