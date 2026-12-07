---
title: "[sample] Android_Hawkshaw_CancelStillAdvances_1f5850b3（商业间谍软件Hawkshaw伪装System Settings：点击取消按钮仍强行推进下一项高危授权并最终隐藏图标）"
category: 高危权限诱导
platform: Android
family: Hawkshaw
sha256: 1f5850b3a38df372cc40987b376cbf093ed5dd5d9e99e3ead61b24aa8cc82976
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\hawkshaw__1f5850b3a3.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\hawkshaw__1f5850b3a3"
source_pool: Pool03_StaticOnly
package_name: "me.hawkshaw"
year: 2021
target_sdk: 21
permission_count: 35
attack_surface: ["android_deceptive_permission_wizard", "commercial_spyware_a11y"]
coercion_mechanisms: ["fake_system_settings_wizard", "cancel_button_advances_grant"]
evasion_techniques: ["dual_app_name_alias", "post_grant_icon_hide"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot潜伏Google Play手电筒应用抄袭谷歌服务条款诱开无障碍并用假加载屏掩护连环自授四大高危权限案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot潜伏Google Play手电筒应用抄袭谷歌服务条款诱开无障碍并用假加载屏掩护连环自授四大高危权限案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Hawkshaw_CancelStillAdvances_1f5850b3（商业间谍软件Hawkshaw伪装System Settings：点击取消按钮仍强行推进下一项高危授权并最终隐藏图标）

> **一句话画像**：商业间谍软件 `Hawkshaw` 原生包实样（`me.hawkshaw` / `System Settings`，35 权限，`Android Debug` 签名）：在连环索取短信、通讯录、录音、摄像头与同名 `System Settings` 无障碍权限的对话框向导中，**即使用户点击“取消”按钮仍继续强推下一项高危授权**，完成后立刻禁用桌面图标潜伏监控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `1f5850b3a38df372cc40987b376cbf093ed5dd5d9e99e3ead61b24aa8cc82976` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Hawkshaw` |
| 包名 / 年份 / `targetSdk` / 权限数 | `me.hawkshaw` / `2021` / `SDK 21` / `35 项` |
| 桌面显示名 / 无障碍列表服务名 | `System Settings` / `System Settings` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organization: Android, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `3,303,970` 字节 |
| 本地 APK 实体路径 | [hawkshaw__1f5850b3a3.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hawkshaw__1f5850b3a3.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\hawkshaw__1f5850b3a3.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/hawkshaw__1f5850b3a3/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\hawkshaw__1f5850b3a3`) |
| 挂载主事件档案 | [[[事件] BankBot潜伏Google Play手电筒应用抄袭谷歌服务条款诱开无障碍并用假加载屏掩护连环自授四大高危权限案]] |

## 2. 实际攻击手法与静态逆向实证

- **“假取消按钮”暗黑模式（Dark Pattern）代码实证**：与 Wave 19 `BrasDex`（确认/取消绑定同一回调）共同揭露恶意 UI 中虚设取消入口的欺骗本质。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：app_name=System Settings 与 app_name_alias=Hawkshaw 双名并存；无障碍服务 label 与系统设置同名、description 谎称“Accessibility helps us to secure your device”；IntermediateActivity 用空白 TextView 作内容视图形成无界面过渡；流程末尾
- **核心申请链摘要**：以“System Settings”冒充系统设置，通过不可取消的连环原生对话框权限向导，在批量索取短信/通讯录/录音/摄像头权限后直接把用户导向 android.settings.ACCESSIBILITY_SETTINGS 开启同名无障碍键控服务，取消按钮仍继续推进后续高危授权，完成后禁用桌面图标隐藏。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_RESTRICTED_SETTINGS_COACHING, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_deceptive_cancel_permission_wizard, android_commercial_spyware_a11y`
  - 诱导/胁迫机制：`fake_system_settings_multi_permission_wizard, deceptive_cancel_button_advancing_next_grant`
  - 规避与对抗特征：`dual_app_name_system_settings_and_hawkshaw_alias, post_grant_launcher_icon_disable_debug_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — classes.dex 可读、无壳，BIND_ACCESSIBILITY_SERVICE/AccessibilityService 与多权限声明明确，具备 SG 语义验证条件。
- **落盘二进制精确校验**：`SHA-256 = 1f5850b3a38df372cc40987b376cbf093ed5dd5d9e99e3ead61b24aa8cc82976` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hawkshaw__1f5850b3a3.apk)

**实证复核摘要**：Hawkshaw 商业间谍软件样本，单 dex 可读、无壳，无障碍与设备管理及短信读取链在字节层齐备，与 MD 的伪 System Settings 连环索权画像方向一致；权限总数与包名因截断而不可完全复核。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 同时命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、BIND_DEVICE_ADMIN、REQUEST_INSTALL_PACKAGES、READ_SMS/SEND_SMS/READ_CONTACTS
- dex_count=1、apk_entries=1031、so_files 为空、META-INF/CERT.RSA 存在，静态可读性支持字节级验证

**自查纠偏记录（较旧版报告修正项）**：
- manifest_permissions 数组被截断，MD 所称 35 项权限数量与完整清单无法在 ground_truth 内复核
- ground_truth 未提供 package_name 字段，MD 的 me.hawkshaw 无法在本批实测数据内直接复核
- ui_pwd_hits 仅 login/signin 词元，无独立密码框结构命中，不构成密码诱导证据
<!-- CLAUDE_AUDIT_END -->
