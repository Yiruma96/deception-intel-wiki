---
title: "[sample] Android_Brata_4PermRecordLowOverlay_d9bc87ab（BRATA全库最低4权限无障碍银行木马Privacy Titan：5秒自消浮层+35秒循环+伪Google签名）"
category: 密码框诱导
platform: Android
family: Brata
sha256: d9bc87ab45b0c786aa09f964a8101f6df7ea76895e2e8438c13935a356d9116b
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Brata__d9bc87ab45.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__d9bc87ab45"
source_pool: Pool03_StaticOnly
package_name: "com.privacytitan.android"
year: 2021
target_sdk: 29
permission_count: 4
attack_surface:
  - android_ultra_minimal_4perm_a11y_banker
  - android_timed_auto_vanishing_settings_overlay
coercion_mechanisms:
  - privacy_titan_vs_portuguese_update_service_mismatch
  - 35s_timer_loop_plus_5s_auto_dismiss_guide
evasion_techniques:
  - only_4_manifest_permissions_corpus_record
  - forged_google_inc_cert_reflection_icon_hide
  - empty_a11y_description
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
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
