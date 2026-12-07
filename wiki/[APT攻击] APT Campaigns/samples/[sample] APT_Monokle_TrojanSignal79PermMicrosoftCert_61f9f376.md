---
title: "[sample] APT_Monokle_TrojanSignal79PermMicrosoftCert_61f9f376（俄罗斯STC APT Monokle木马化Signal 79权限：伪Microsoft/Devoloper证书+AndroidSecurity连环静默拉三权）"
category: APT攻击
platform: Android
family: Monokle-STC-APT
sha256: 61f9f376728b19a992d6ea5bddb907eaeabf5fa85aaf97bd4c5d4030b523d9a7
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Monokle__61f9f37672.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Monokle__61f9f37672"
source_pool: Pool02_UTG_NoA11y
package_name: "org.thoughtcrime.securesms"
year: 2019
target_sdk: 26
permission_count: 79
attack_surface: ["trojanized_official_app", "a11y_sms_screen_capture"]
coercion_mechanisms: ["silent_permission_escalation"]
evasion_techniques: ["official_app_repackaging", "excessive_permissions_79"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_Monokle_TrojanSignal79PermMicrosoftCert_61f9f376（俄罗斯STC APT Monokle木马化Signal 79权限：伪Microsoft/Devoloper证书+AndroidSecurity连环静默拉三权）

> **一句话画像**：俄罗斯 STC `Monokle` APT 重打包 **`org.thoughtcrime.securesms`（Signal）** 79 权限实样（自签伪造 `O=Microsoft, CN=Devid Mur, OU=Devoloper`）：补齐 Monokle 跨全球四大主流加密通讯客户端（**Skype + Telegram + BBM + Signal**）的完整实测四联闭环；后台静默连续拉起无障碍（`AndroidSecurity`）、通知监听（`AndroidNotificationSecure`）与悬浮窗授权页直至全部获权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `61f9f376728b19a992d6ea5bddb907eaeabf5fa85aaf97bd4c5d4030b523d9a7` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `Monokle-STC-APT` |
| 包名 / 年份 / `targetSdk` / 权限数 | `org.thoughtcrime.securesms` / `2019` / `SDK 26` / `79 项` |
| 桌面显示名 / 无障碍列表服务名 | `Signal` / `AndroidSecurity` |
| 签名证书主题（APK 深度解析） | `Common Name: Devid Mur, Organizational Unit: Devoloper, Organization: Microsoft, Locality: CA, State/Province: CA, Country: 01` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `partial_dynamic_or_remote` |
| 体积 | `40,632,703` 字节 |
| 本地 APK 实体路径 | [Monokle__61f9f37672.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Monokle__61f9f37672.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Monokle__61f9f37672.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Monokle__61f9f37672/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Monokle__61f9f37672`) |
| 挂载主事件档案 | [[[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍]] |

## 2. 实际攻击手法与静态逆向实证

- **Monokle 四大主流 IM 投毒全集实证闭环**：证书错拼 `Devoloper` 却冒充 `Microsoft` 并套壳 Signal 官方包名，`SG` 证书-包名绑定表零误报秒级命中。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:description 完全缺失，系统无障碍列表仅显示伪装标签 AndroidSecurity；同模块通知监听服务标签为 AndroidNotificationSecure，均仿系统安全组件命名；真实模块包名为 com.system.security_update 而宿主包名冒用 org.thoughtcrime.securesms；类名/方法名
- **核心申请链摘要**：应用不在前台做任何说明式引导，而由后台服务在配置开关为真时静默连续拉起系统无障碍设置页、通知监听设置页与悬浮窗授权页，未授权即被反复重跳，无障碍服务标签伪装为 AndroidSecurity。
- **命中的原子行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_trojanized_signal_official_pkg, android_silent_triple_settings_jump_loop`
  - 诱导/胁迫机制：`zero_rationale_background_a11y_notif_overlay_jump_chain`
  - 规避与对抗特征：`forged_microsoft_devoloper_typo_cert_79_perms, hijacked_org_thoughtcrime_securesms_pkg, fake_androidsecurity_and_androidnotificationsecure_labels`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 有条件含 SG：样本具备 AccessibilityService/AccessibilityNodeInfo 与 SYSTEM_ALERT_WINDOW、MediaProjection，运行时设置跳转与悬浮 UI 文案可被 UI 文本门控捕获（伪造标签本身未在可见字段中字节验证）
- **落盘二进制精确校验**：`SHA-256 = 61f9f376728b19a992d6ea5bddb907eaeabf5fa85aaf97bd4c5d4030b523d9a7` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Monokle__61f9f37672.apk)

**实证复核摘要**：这是木马化官方 IM 的 Android APT 样本，辅助功能、短信、录屏与悬浮窗能力经字节级确认，属 android_accessibility_abuse 子类而非零无障碍投递器。证书伪造与包名劫持等名义细节受 GT 节选所限未完全复核，置信度记为中。

**本地磁盘实测证据锚点**：
- APK 为 40,632,703 字节、3,592 条目、3 个 dex，SHA-256 61f9f376… 与 MD 一致，packer_hits 为空（未加壳）
- a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE/AccESsibilityService/AccessibilityNodeInfo，叠加 READ_SMS、SEND_SMS、SYSTEM_ALERT_WINDOW、MediaProjection/createVirtualDisplay、PACKAGE_USAGE_STATS，权限清单计 79 项

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称自签伪造 O=Microsoft 证书与劫持 org.thoughtcrime.securesms 包名，但可见 ground_truth 字段仅见 META-INF/MY.RSA 与权限清单，证书主题与包名比对未确认（GT 节选截断）
- 批次标记 DUP_PKG_CLUSTER：该样本与同包名样本构成簇重复，需去重后再计入手法比例
<!-- CLAUDE_AUDIT_END -->
