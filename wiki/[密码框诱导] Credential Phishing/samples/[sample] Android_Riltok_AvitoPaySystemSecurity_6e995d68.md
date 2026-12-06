---
title: "[sample] Android_Riltok_AvitoPaySystemSecurity_6e995d68（Riltok俄语分类广告支付木马Avito Pay：冷启动秒藏图标+循环俄语系统严重故障弹窗逼开系统安全服务）"
category: 密码框诱导
platform: Android
family: Riltok
sha256: 6e995d68c724f121d43ec2ff59bc4e536192360afa3beaec5646f01094f0b745
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Riltok__6e995d68c7.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Riltok__6e995d68c7"
source_pool: Pool03_StaticOnly
package_name: "com.realtalk"
year: 2019
target_sdk: 19
permission_count: 19
attack_surface:
  - android_classifieds_payment_overlay_banker
  - android_critical_error_timer_loop
coercion_mechanisms:
  - russian_critical_system_error_single_ok_dialog
evasion_techniques:
  - oncreate_launcher_icon_self_disable
  - empty_a11y_description_system_security_spoof
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
---

# [sample] Android_Riltok_AvitoPaySystemSecurity_6e995d68（Riltok俄语分类广告支付木马Avito Pay：冷启动秒藏图标+循环俄语系统严重故障弹窗逼开系统安全服务）

> **一句话画像**：伪装俄罗斯最大二手交易支付应用 **`Avito Pay`** 的 19 权限 `Riltok` 实样（`com.realtalk`）：`MainActivity.onCreate` 首启即调用 `setComponentEnabledSetting` 隐藏桌面图标，由后台定时器每隔数秒弹出单按钮俄语“系统严重故障”框强迫开启名为 **`Безопасность системы`（系统安全）** 的无描述无障碍服务窃取银行卡。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `6e995d68c724f121d43ec2ff59bc4e536192360afa3beaec5646f01094f0b745` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Riltok` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.realtalk` / `2019` / `SDK 19` / `19 项` |
| 桌面显示名 / 无障碍列表服务名 | `Avito Pay` / `Безопасность системы` |
| 签名证书主题（APK 深度解析） | `Common Name: leonso nikson, Organizational Unit: nnoo company` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `1,313,608` 字节 |
| 本地 APK 实体路径 | [Riltok__6e995d68c7.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Riltok__6e995d68c7.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Riltok__6e995d68c7.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Riltok__6e995d68c7/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Riltok__6e995d68c7`) |
| 挂载主事件档案 | [[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]] |

## 2. 实际攻击手法与静态逆向实证

- **二手交易担保支付诱饵 + 秒藏图标防定位卸载**：受害者甚至在桌面找不到刚安装的应用图标，只能被动面对反复弹出的假故障窗。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务标签伪装为系统安全组件而应用名为 Avito Pay；android:description 与 service_conf.xml 均无说明文案，系统无障碍列表中无用途披露；MainActivity 在 onCreate 中 setComponentEnabledSetting 禁用自身 LAUNCHER 组件（隐藏桌面入口）；AdRequestDialog 的 
- **核心申请链摘要**：应用冷启动即自禁用桌面图标并启动后台服务，用 Timer 每隔数秒弹出一个只含 OK 按钮的俄语『系统严重故障』原生弹窗，谎称需手动开启名为『Безопасность системы』的无障碍服务，点 OK 即跳转无障碍设置页，未开启则无限重弹。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_PRIVACY_GUARANTEE_CLAIM, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_classifieds_payment_overlay_banker, android_critical_error_timer_loop`
  - 诱导/胁迫机制：`russian_critical_system_error_single_ok_dialog`
  - 规避与对抗特征：`oncreate_launcher_icon_self_disable, empty_a11y_description_system_security_spoof`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。
