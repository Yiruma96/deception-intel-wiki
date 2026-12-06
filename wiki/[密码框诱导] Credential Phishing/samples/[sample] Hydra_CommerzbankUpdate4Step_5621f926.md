---
title: "[sample] Hydra_CommerzbankUpdate4Step_5621f926（真机UTG池01：假德国商业银行更新4步图文教学+同流程打包索要默认短信与关Play Protect）"
category: 密码框诱导
platform: Android
family: Hydra
sha256: 5621f9263ad2d69b2b2a8bbf1aa3268ba83fd8c3bb2443005072d2c0f2fe11e7
first_seen: 2023
parent_event: "[[[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hydra__5621f9263a.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hydra__5621f9263a"
attack_surface: ["android_accessibility", "android_overlay", "android_default_sms", "android_play_protect_disable"]
coercion_mechanisms: ["fake_commerzbank_update_4step_graphic_guide", "bundled_sms_overlay_playprotect_permission_sweep"]
evasion_techniques: ["missing_a11y_label_and_description", "disabled_alternative_app_name_alias", "packed_encrypted_payload"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现池01, 个案逆向剖析, Android, 密码框诱导, Hydra]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Hydra_CommerzbankUpdate4Step_5621f926（真机UTG池01：假德国商业银行更新4步图文教学+同流程打包索要默认短信与关Play Protect）

> **一句话核心结论**：真机 UTG 实测 Hydra 样本（`com.grand.yoypop`，`Commerzbank Update`），以多语种四步图文教学串联开启零描述 `InjAccessibilityService`、悬浮窗、忽略电池优化、默认短信与关闭 Play Protect 扫描，并预埋 `MainActivity2` 休眠别名。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `5621f9263ad2d69b2b2a8bbf1aa3268ba83fd8c3bb2443005072d2c0f2fe11e7` |
| 威胁家族 / 平台 / 年份 | **Hydra** / Android / `2023` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `com.grand.yoypop` / `Commerzbank Update` |
| 宣称伪装品牌 | Commerzbank（德国商业银行）官方安全/版本更新包 |
| 系统无障碍列表服务名 | `无（Manifest 中 InjAccessibilityService 未声明 android:label 与 android:description，系统无障碍列表仅显示应用名 Commerzbank Update）` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据]] |
| 本地 APK 实体路径 | [Hydra__5621f9263a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hydra__5621f9263a.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hydra__5621f9263a.apk`, `1,125,582` 字节) |
| 本地真机 UTG 实测目录 | [Hydra__5621f9263a](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hydra__5621f9263a) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hydra__5621f9263a`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以“Commerzbank Update”假银行更新为外壳，用多语种四步图文教学页把用户一步步引到系统无障碍“已安装服务”中开启无说明的 InjAccessibilityService，并在同一流程里顺带索取悬浮窗、忽略电池优化、默认短信与关闭 Play Protect 扫描。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍服务标签与 description 均为空，系统设置页不显示任何用途说明；2) 双 activity-alias：MainActivity(enabled) 与 MainActivity2(enabled=false, label=@7F070001 alternative_app_name, 图标 @7F020003) 可切换桌面名与图标；3) WebView
- **命中自动化行为模式标签**：`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：属于典型“一次更新向导打包收割五类高危权限 + 拆盾”的欧洲网银劫持范式。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_default_sms`, `android_play_protect_disable`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_commerzbank_update_4step_graphic_guide`, `bundled_sms_overlay_playprotect_permission_sweep`
- **对抗规避手法（`evasion_techniques`）**：`missing_a11y_label_and_description`, `disabled_alternative_app_name_alias`, `packed_encrypted_payload`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
