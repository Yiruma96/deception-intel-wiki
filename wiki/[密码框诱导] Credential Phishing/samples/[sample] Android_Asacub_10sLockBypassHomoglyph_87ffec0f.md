---
title: "[sample] Android_Asacub_10sLockBypassHomoglyph_87ffec0f（俄罗斯银行木马Asacub 12权限样本：CМС-Пoслание混排同形字+每10.47秒越锁屏强弹故障窗）"
category: 密码框诱导
platform: Android
family: Asacub
sha256: 87ffec0fe0e7a83e6433694d7f24cfde2f70fc45800aa2acb8e816ceba428951
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Asacub__87ffec0fe0.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Asacub__87ffec0fe0"
source_pool: Pool03_StaticOnly
package_name: "ru.tent.paralyzed"
year: 2018
target_sdk: 25
permission_count: 12
attack_surface:
  - android_lockscreen_bypass_overlay
  - android_banking_overlay_stealer
coercion_mechanisms:
  - 10_47s_lockscreen_transparent_error_dialog
  - 3_step_russian_text_a11y_guide
evasion_techniques:
  - only_12_manifest_permissions
  - cyrillic_latin_alternating_homoglyphs
  - self_disabled_launcher_and_empty_a11y_desc
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
---

# [sample] Android_Asacub_10sLockBypassHomoglyph_87ffec0f（俄罗斯银行木马Asacub 12权限样本：CМС-Пoслание混排同形字+每10.47秒越锁屏强弹故障窗）

> **一句话画像**：仅 12 权限的俄罗斯经典银行木马 `Asacub` 变体（`ru.tent.paralyzed`）：桌面名 `CМС - Пoслание` 与服务名 `Cистeмноe приложeниe` 交替混排西里尔与拉丁同形字符绕过词表检测，启动即禁用图标并由后台 Handler **每 10.47 秒在锁屏之上强弹透明伪故障窗**逼迫开启无障碍。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `87ffec0fe0e7a83e6433694d7f24cfde2f70fc45800aa2acb8e816ceba428951` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Asacub` |
| 包名 / 年份 / `targetSdk` / 权限数 | `ru.tent.paralyzed` / `2018` / `SDK 25` / `12 项` |
| 桌面显示名 / 无障碍列表服务名 | `CМС - Пoслание` / `Cистeмноe приложeниe` |
| 签名证书主题（APK 深度解析） | `Common Name: Wtmosy, Organizational Unit: Qeufe, Organization: Xuxw, Locality: Qjzev, State/Province: Sjm, Country: Bqxbi` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `139,860` 字节 |
| 本地 APK 实体路径 | [Asacub__87ffec0fe0.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Asacub__87ffec0fe0.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Asacub__87ffec0fe0.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Asacub__87ffec0fe0/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Asacub__87ffec0fe0`) |
| 挂载主事件档案 | [[[事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密]] |

## 2. 实际攻击手法与静态逆向实证

- **精确 10.47 秒周期越锁屏骚扰实证**：配合同形字与零说明无障碍配置，成为俄语区手机银行覆写木马最具代表性的高强度胁迫范本。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：西里尔/拉丁同形字混排：服务名 Cистeмноe приложeниe 与桌面名 CМС - Пoслание 中 и/е/о/М/С 交替使用西里尔与拉丁字母，绕过肉眼与关键词比对；无障碍配置 @xml/iwrrcpapl 完全省略 android:description，系统列表不显示任何用途说明；LAUNCHER Activity 首次运行后 setComponen
- **核心申请链摘要**：桌面入口一启动即自禁用隐身，后台 Handler 每 10.47 秒在锁屏上拉起透明 Activity，弹出不可取消的伪造“系统故障”弹窗并用三步文字教学把用户送进系统无障碍设置，开启伪装成“系统应用程序”的无障碍服务。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_lockscreen_bypass_overlay, android_banking_overlay_stealer`
  - 诱导/胁迫机制：`10_47s_lockscreen_transparent_error_dialog, 3_step_russian_text_a11y_guide`
  - 规避与对抗特征：`only_12_manifest_permissions, cyrillic_latin_alternating_homoglyphs, self_disabled_launcher_and_empty_a11y_desc`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。
