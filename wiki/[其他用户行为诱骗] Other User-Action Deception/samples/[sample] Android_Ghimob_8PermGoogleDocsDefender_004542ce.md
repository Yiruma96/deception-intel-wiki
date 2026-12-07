---
title: "[sample] Android_Ghimob_8PermGoogleDocsDefender_004542ce（巴西银行木马Ghimob 8权限假Habilitar GoogleDocs：伪造settingsActivity指向GoogleDefender+30分钟通知拉回）"
category: 密码框诱导
platform: Android
family: Ghimob
sha256: 004542ceec2edc55d28350f3990143af4e5006592bbd72d5449d444e93a63fb8
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Ghimob__004542ceec.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Ghimob__004542ceec"
source_pool: Pool03_StaticOnly
package_name: "com.intelsyss.plugins"
year: 2020
target_sdk: 27
permission_count: 8
attack_surface: ["android_a11y_banker", "fake_googledocs_activation_loop"]
coercion_mechanisms: ["fake_google_docs_activation", "30min_notification_reengage_loop"]
evasion_techniques: ["forged_settingsactivity_redirect", "encrypted_lure_strings"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_Ghimob_8PermGoogleDocsDefender_004542ce（巴西银行木马Ghimob 8权限假Habilitar GoogleDocs：伪造settingsActivity指向GoogleDefender+30分钟通知拉回）

> **一句话画像**：仅 **8 权限**的 `Ghimob` 实样（`com.intelsyss.plugins` / `Habilitar GoogleDocs`，`Android Debug` 签名）：将 `settingsActivity` 指向伪造系统安全类名 **`com.git.GoogleDefender.m1x`**，每次切回即强跳无障碍服务详情页并辅以 30 分钟常驻通知拉回，获权立即 `BACK/HOME` 退出设置并藏匿桌面图标。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `004542ceec2edc55d28350f3990143af4e5006592bbd72d5449d444e93a63fb8` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Ghimob` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.intelsyss.plugins` / `2020` / `SDK 27` / `8 项` |
| 桌面显示名 / 无障碍列表服务名 | `Habilitar GoogleDocs` / `服务项 com.intelsyss.plugins.a2y；配置中未提供 android:description，系统无障碍列表以应用 label“Habilitar Google` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organization: Android, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `1,034,597` 字节 |
| 本地 APK 实体路径 | [Ghimob__004542ceec.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__004542ceec.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ghimob__004542ceec.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Ghimob__004542ceec/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Ghimob__004542ceec`) |
| 挂载主事件档案 | [[[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **`settingsActivity` 伪造 `GoogleDefender` + 8 权限精简轮廓**：静态无描述、零冗余权限，专靠 `SG` 品牌/包名/Debug 证书冲突与 `HSDR` 循环跳转拦截。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：1) 包名 com.intelsyss.plugins 与应用名“Habilitar GoogleDocs”完全无关，借用 Google 品牌；2) serviceconfig.xml 的 settingsActivity 指向 com.git.GoogleDefender.m1x，在系统无障碍界面呈现为第三方“Google Defender”组件而非真实入口 m1x；3)
- **核心申请链摘要**：伪装成“启用 GoogleDocs”的银行木马，每次回到应用即不可取消地强制跳入系统无障碍服务详情页，拒绝返回则立即重跳、每 30 分钟通知拉回，获权后立即用全局 BACK/HOME 关闭设置页并禁用桌面图标隐藏自身。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_minimal_8perm_a11y_banker, android_fake_googledocs_activation_loop`
  - 诱导/胁迫机制：`onresume_non_cancelable_a11y_detail_jump, 30min_notification_re_engagement_loop`
  - 规避与对抗特征：`only_8_manifest_permissions, forged_settingsactivity_com_git_googledefender, post_grant_back_home_and_icon_disable`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 无可见密码框；SG 仅对运行期解密呈现的假 GoogleDocs 无障碍开启指引有效，静态匹配能力有限。
- **落盘二进制精确校验**：`SHA-256 = 004542ceec2edc55d28350f3990143af4e5006592bbd72d5449d444e93a63fb8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__004542ceec.apk)

**实证复核摘要**：Ghimob 同族变体：伪造 settingsActivity 指向 GoogleDefender、以 30 分钟通知拉回维持引导，本质为无障碍权限诱导的银行后台窃密。因静态无覆盖层与真实密码框证据，按严苛口径归入 silent_infostealer_dropper 并建议重分类子轨。

**本地磁盘实测证据锚点**：
- manifest 含 BIND_ACCESSIBILITY_SERVICE，a11y_and_perm_hits 含 AccessibilityService、dispatchGesture、AccessibilityNodeInfo
- manifest_permissions 含 DISABLE_KEYGUARD、GET_ACCOUNTS、RECEIVE_BOOT_COMPLETED；ui_pwd_hits 仅 password/login/credential/webview 通用串

**自查纠偏记录（较旧版报告修正项）**：
- MD 记 permission_count=8，实测 manifest_permissions 为 11 项
- “Habilitar GoogleDocs”为权限引导文案而非登录/密码框，且无 SYSTEM_ALERT_WINDOW 与覆盖 HTML 资产
- cert_files 为空，与常规签名 APK 不符
<!-- CLAUDE_AUDIT_END -->
