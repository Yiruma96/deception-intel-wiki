---
title: "[sample] Android_Brata_4PermRecordLowOverlay_d9bc87ab（BRATA全库最低4权限无障碍银行木马Privacy Titan：5秒自消浮层+35秒循环+伪Google签名）"
category: 密码框诱导
platform: Android
family: Brata
sha256: d9bc87ab45b0c786aa09f964a8101f6df7ea76895e2e8438c13935a356d9116b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Brata__d9bc87ab45.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__d9bc87ab45"
source_pool: Pool03_StaticOnly
package_name: "com.privacytitan.android"
year: 2021
target_sdk: 29
permission_count: 4
attack_surface: ["android_accessibility_service_abuse", "mobile_banking_trojan"]
coercion_mechanisms: ["accessibility_enablement_coercion", "impersonated_update_service"]
evasion_techniques: ["minimal_permission_footprint", "suspected_forged_google_signing"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_Brata_4PermRecordLowOverlay_d9bc87ab（BRATA全库最低4权限无障碍银行木马Privacy Titan：5秒自消浮层+35秒循环+伪Google签名）

> **一句话画像**：刷新本库主动无障碍银行木马权限下限的 **仅 4 项权限** `BRATA` 实样（`com.privacytitan.android` / `Privacy Titan`，无障碍服务却改名葡语 **`Serviço de Atualização`**，伪造 `O=Google Inc.` 证书）：冷启动以 35 秒循环跳转系统无障碍页并在其上叠压 **5 秒后自动消失的自有引导层**，获权后反射隐藏图标并远程盗刷网银。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `d9bc87ab45b0c786aa09f964a8101f6df7ea76895e2e8438c13935a356d9116b` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Brata` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.privacytitan.android` / `2021` / `SDK 29` / `4 项` |
| 桌面显示名 / 无障碍列表服务名 | `Privacy Titan` / `Serviço de Atualização` |
| 签名证书主题（APK 深度解析） | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `partial_dynamic_or_remote` |
| 体积 | `1,262,105` 字节 |
| 本地 APK 实体路径 | [Brata__d9bc87ab45.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Brata__d9bc87ab45.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Brata__d9bc87ab45.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Brata__d9bc87ab45/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__d9bc87ab45`) |
| 挂载主事件档案 | [[[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **全库 4 权限最低值 vs `Helper` 176 权限最高值（44 倍跨度）**：最强定量论据证明评审委员会绝不能采用静态权限数量阈值作为恶意判定指标。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务标签与桌面名/功能宣称完全不一致（更新服务 vs 隐私工具）；service_iletes_cfg.xml 未声明 android:description，系统无障碍列表中不展示任何能力说明，掩盖 canRetrieveWindowContent 与 canPerformGestures 权限；服务 intent-filter priority=999 抢占；类名
- **核心申请链摘要**：以“Privacy Titan/隐私工具”为外壳、无障碍服务伪装成葡语“更新服务”，冷启动弹说明页诱导点击后启动 35 秒定时器：检测到未授权即跳系统无障碍页并在其上压入 5 秒自动消失的自有引导页，循环往复直至授权，授权后反射隐藏桌面图标。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, LURE_FAKE_UPDATE_OR_INSTALL, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_MULTI_ALIAS_CAMOUFLAGE, LURE_PRIVACY_GUARANTEE_CLAIM, BENIGN_EXPLICIT_CANCEL_DEGRADATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_ultra_minimal_4perm_a11y_banker, android_timed_auto_vanishing_settings_overlay`
  - 诱导/胁迫机制：`privacy_titan_vs_portuguese_update_service_mismatch, 35s_timer_loop_plus_5s_auto_dismiss_guide`
  - 规避与对抗特征：`only_4_manifest_permissions_corpus_record, forged_google_inc_cert_reflection_icon_hide, empty_a11y_description`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 含 SG 线索：manifest 显式声明无障碍服务且 dex 命中 AccessibilityService/AccessibilityNodeInfo，叠加疑似伪装 Google 的证书条目与极窄权限面，均为静态可判信号；但无 C2 URL 与任何 UI 资源，SG 只能支撑无障碍滥用类判定而非密码框类判定。
- **落盘二进制精确校验**：`SHA-256 = d9bc87ab45b0c786aa09f964a8101f6df7ea76895e2e8438c13935a356d9116b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Brata__d9bc87ab45.apk)

**实证复核摘要**：该样本为含无障碍服务的 Android 银行木马实样（dex 完整、未加固、无打包器命中），静态可见 4 类权限以外的 7 项 manifest 权限、无障碍服务组件与疑似伪装 Google 签名条目；但无 HTML 资源、无 URL、无任何可验证的密码框或银行覆盖层 UI 证据，且样本未动态运行，行为层结论限于静态边界。基于此将其从『密码框诱导』改归无障碍权限滥用支线。

**本地磁盘实测证据锚点**：
- APK 内含单份 classes.dex（dex_count=1，total_dex_bytes=620196）、471 个条目、无 so 与 HTML 资源、packer_hits 为空；a11y_and_perm_hits 命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、AccessibilityNodeInfo，确证具备无障碍服务实现能力。
- manifest_permissions 共 7 项（含 INTERNET、BIND_ACCESSIBILITY_SERVICE、FOREGROUND_SERVICE、WAKE_LOCK 等），urls 为空，dex 字符串仅命中 password/login，未检出任何可验证的网页登录框或银行覆盖层资源；签名条目为 META-INF/GOOGPLAY.RSA，疑似伪装 Google 签名。

**自查纠偏记录（较旧版报告修正项）**：
- MD 与标题标称仅 4 项权限（permission_count=4），ground_truth manifest_permissions 实测为 7 项。
- 目录分类为『密码框诱导』，但 ground_truth 无 html_assets、无 urls，ui_pwd_hits 仅为字符串级 password/login，未见可验证的密码框或银行覆盖层 UI（批次 flag CRED_NO_OVERLAY 亦指向此点）。
- 父事件与 MD 提及 Firebase 实时操控，但 ground_truth urls 为空，C2 通信未获静态验证。
- MD 声称 solvable_layers 含 page-tagger 与 3B-Agent，但样本无 HTML 资源且未动态运行（Pool03_StaticOnly），这两层缺乏可验证输入。
<!-- CLAUDE_AUDIT_END -->
