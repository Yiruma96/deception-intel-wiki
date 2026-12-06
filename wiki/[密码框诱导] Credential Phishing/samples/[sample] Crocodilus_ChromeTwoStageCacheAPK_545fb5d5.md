---
title: "[sample] Crocodilus_ChromeTwoStageCacheAPK_545fb5d5（2025真机UTG池02：假Chrome两阶段Cache释放内嵌APK+StandUpAlias休眠别名）"
category: 密码框诱导
platform: Android
family: Crocodilus
sha256: 545fb5d571cab5d861d1259d4c31cd292795189aee79041821c9d9221c570e9c
first_seen: 2025
parent_event: "[[[事件] Crocodilus十二小时助记词倒计时恐吓与篡改通讯录伪造银行客服木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Crocodilus__545fb5d571.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Crocodilus__545fb5d571"
attack_surface: ["android_accessibility", "android_stage1_dropper", "android_crypto_seed_phish"]
coercion_mechanisms: ["fake_chrome_two_stage_dropper_lure"]
evasion_techniques: ["embedded_cache_stage2_apk_sizing_catsup", "standup_disabled_activity_alias", "encrypted_stage2_dex"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, Crocodilus]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Crocodilus_ChromeTwoStageCacheAPK_545fb5d5（2025真机UTG池02：假Chrome两阶段Cache释放内嵌APK+StandUpAlias休眠别名）

> **一句话核心结论**：2025 年 Pool-02 实测 **Crocodilus** 两阶段释放器（外层 `stinky.massive` → 缓存释放内嵌 `sizing.catsup.thriving` APK，双层均冒充 `Chrome`），内层注册全权无障碍服务与 `StandUpAlias` 休眠别名，以加密 DEX 藏匿助记词倒计时钓鱼页面。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `545fb5d571cab5d861d1259d4c31cd292795189aee79041821c9d9221c570e9c` |
| 威胁家族 / 平台 / 年份 | **Crocodilus** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `stinky.massive` / `Chrome` |
| 宣称伪装品牌 | Google Chrome（冒充） |
| 系统无障碍列表服务名 | `Chrome（android:label="Chrome"，服务类 sizing.catsup.thriving.eWmumTIktlkbl.QcFhDbuhroJFiB）` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Crocodilus十二小时助记词倒计时恐吓与篡改通讯录伪造银行客服木马]] |
| 本地 APK 实体路径 | [Crocodilus__545fb5d571.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Crocodilus__545fb5d571.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Crocodilus__545fb5d571.apk`, `3,056,452` 字节) |
| 本地真机 UTG 实测目录 | [Crocodilus__545fb5d571](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Crocodilus__545fb5d571) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Crocodilus__545fb5d571`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：以 "Chrome" 为名的两阶段 Dropper：外层把内嵌的 sizing.catsup.thriving APK 写入 cache 并安装拉起，内层再以同样冒名 "Chrome" 的无障碍服务（可读取窗口内容、可执行手势）获取无障碍权限；具体引导页面藏于加密 dex，静态不可见。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 stinky.massive / sizing.catsup.thriving 与 Chrome 毫无关系；多 activity-alias 伪装（sizing.catsup.thriving.StandUpAlias，enabled=false、icon=@drawable/bfqstlpws、label=Chrome、targetActivity=nvSdeTFY
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：实证 2025 Crocodilus 采用“双层同名假 Chrome APK 套娃释放”绕过单层静态审查与 Android 受限设置。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | 协同 |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_stage1_dropper`, `android_crypto_seed_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_chrome_two_stage_dropper_lure`
- **对抗规避手法（`evasion_techniques`）**：`embedded_cache_stage2_apk_sizing_catsup`, `standup_disabled_activity_alias`, `encrypted_stage2_dex`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
