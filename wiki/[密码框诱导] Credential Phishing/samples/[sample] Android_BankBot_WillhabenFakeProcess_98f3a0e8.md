---
title: "[sample] Android_BankBot_WillhabenFakeProcess_98f3a0e8（BankBot奥地利分类广告马甲Willhaben：假Google Play停止崩溃框+伪造com.googleplay进程名）"
category: 密码框诱导
platform: Android
family: BankBot
sha256: 98f3a0e89f6d73ddc51b090d27c221f91875d027e399e7dd90dac3d39a85154b
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__98f3a0e89f.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BankBot__98f3a0e89f"
source_pool: Pool02_UTG_NoA11y
package_name: "com.resterent"
year: 2019
target_sdk: 19
permission_count: 19
attack_surface:
  - android_fake_gms_crash_dialog
  - android_process_name_spoofing
coercion_mechanisms:
  - google_play_services_stopped_single_ok_dialog
  - back_disabled_background_thread_relaunch
evasion_techniques:
  - forged_android_process_com_googleplay_adminrequestdialog
  - missing_a11y_description_and_brand_mismatch
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
---

# [sample] Android_BankBot_WillhabenFakeProcess_98f3a0e8（BankBot奥地利分类广告马甲Willhaben：假Google Play停止崩溃框+伪造com.googleplay进程名）

> **一句话画像**：冒充奥地利最大分类广告平台 **`Willhaben`** 的 `BankBot` 实样（`com.resterent`，19 权限）：在 Manifest 刻意将 `AdRequestDialog` 的进程名伪造为 **`android:process="com.googleplay.activities.AdminRequestDialog"`**，持续弹出不可取消、屏蔽返回键的“Google Play Services 已停止”假崩溃框将唯一 OK 按钮直连无障碍设置。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `98f3a0e89f6d73ddc51b090d27c221f91875d027e399e7dd90dac3d39a85154b` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `BankBot` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.resterent` / `2019` / `SDK 19` / `19 项` |
| 桌面显示名 / 无障碍列表服务名 | `Willhaben` / `Google Services` |
| 签名证书主题（APK 深度解析） | `Common Name: jkljfds fsd` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `795,747` 字节 |
| 本地 APK 实体路径 | [BankBot__98f3a0e89f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__98f3a0e89f.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__98f3a0e89f.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/BankBot__98f3a0e89f/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BankBot__98f3a0e89f`) |
| 挂载主事件档案 | [[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]] |

## 2. 实际攻击手法与静态逆向实证

- **组件 `android:process` 级伪造谷歌进程名实证**：除应用名与服务名外，攻击者还会在 Manifest 进程属性层仿冒 `com.googleplay`，`SG` 进程命名空间审计即可直接捕获。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:description 完全缺失（settings 页不显示任何用途说明）；服务标签与桌面名不一致，冒用 Google 品牌；AdRequestDialog 通过 android:process="com.googleplay.activities.AdminRequestDialog" 伪造进程名；设备管理员 receiver 标签为 Play
- **核心申请链摘要**：以 Willhaben 名义安装，用「Google Play Services 已停止」假故障弹窗（不可取消、返回键失效、无跳过）把唯一 OK 按钮直连 android.settings.ACCESSIBILITY_SETTINGS，配合名为 Google Services 的空描述无障碍服务与后台线程周期性重拉，构成无降级路径的强制诱导。
- **命中的原子行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_FAKE_SECURITY_ANTIFRAUD, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_fake_gms_crash_dialog, android_process_name_spoofing`
  - 诱导/胁迫机制：`google_play_services_stopped_single_ok_dialog, back_disabled_background_thread_relaunch`
  - 规避与对抗特征：`forged_android_process_com_googleplay_adminrequestdialog, missing_a11y_description_and_brand_mismatch`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。
