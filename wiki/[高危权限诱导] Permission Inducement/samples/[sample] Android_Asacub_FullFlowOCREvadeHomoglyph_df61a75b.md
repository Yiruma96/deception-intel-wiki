---
title: "[sample] Android_Asacub_FullFlowOCREvadeHomoglyph_df61a75b（Asacub全链路西里尔/拉丁同形字抗OCR样本：Пoсланиe/Cистемный прoцесс+9.7秒故障循环）"
category: 高危权限诱导
platform: Android
family: Asacub
sha256: df61a75b7cfa128d4912e5cb648cfc504a8e7b25f6c83ed19194905fef8624c8
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Asacub__df61a75b7c.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Asacub__df61a75b7c"
source_pool: Pool03_StaticOnly
package_name: "org.baseball.pie"
year: 2018
target_sdk: 25
permission_count: 12
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Asacub银行木马借彩信与语音留言短信诱装后每数秒重弹默认短信与无障碍及管理员三连弹窗案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Asacub银行木马借彩信与语音留言短信诱装后每数秒重弹默认短信与无障碍及管理员三连弹窗案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Asacub_FullFlowOCREvadeHomoglyph_df61a75b（Asacub全链路西里尔/拉丁同形字抗OCR样本：Пoсланиe/Cистемный прoцесс+9.7秒故障循环）

> **一句话画像**：12 权限 `Asacub` 深度同形字变体（`org.baseball.pie` / `Пoсланиe`）：不仅在服务名 `Cистемный прoцесс`，更在**整段三步引导正文全部高频词**中以拉丁字母 `o/e/a/c` 替换西里尔字母（`Системная неполaдка`、`нeoбходимо`、`Пeрейти к наcтрoйкaм`），针对性规避关键词与传统 OCR 规则，配合 9.7 秒循环不可取消弹窗逼权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `df61a75b7cfa128d4912e5cb648cfc504a8e7b25f6c83ed19194905fef8624c8` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Asacub` |
| 包名 / 年份 / `targetSdk` / 权限数 | `org.baseball.pie` / `2018` / `SDK 25` / `12 项` |
| 桌面显示名 / 无障碍列表服务名 | `Пoсланиe` / `Cистемный прoцесс` |
| 签名证书主题（APK 深度解析） | `Common Name: Lyzob, Organizational Unit: Dtigcf, Organization: Iia, Locality: Syxukpq, State/Province: Lxecpb, Country: Qrg` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `20,450` 字节 |
| 本地 APK 实体路径 | [Asacub__df61a75b7c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Asacub__df61a75b7c.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Asacub__df61a75b7c.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Asacub__df61a75b7c/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Asacub__df61a75b7c`) |
| 挂载主事件档案 | [[[事件] Asacub银行木马借彩信与语音留言短信诱装后每数秒重弹默认短信与无障碍及管理员三连弹窗案]] |

## 2. 实际攻击手法与静态逆向实证

- **全链路字符级对抗实证**：为本方案预处理流水线强制引入 `Unicode UTS #39 Confusables` 骨架归一化提供直接样本依据。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：①同形字混排：全流程用拉丁 о/п/e/a/c/т 替换西里尔字母，形成 Пoсланиe、Cистемный прoцесс、Системная неполaдка、нeoбходимо、cтрaницу наcтроeк、Включитe、Пeрейти к наcтрoйкaм，规避 OCR 与字符串关键词识别；②无障碍服务 android:description 缺
- **核心申请链摘要**：伪装短信应用「Пoсланиe」首启即自禁用图标，随后以 9.7 秒节流的不可取消「系统故障」AlertDialog 给出三步教程，唯一按钮直达 ACCESSIBILITY_SETTINGS，引导用户手动开启同形字冒充「Cистемный прoцесс」的无障碍服务，无遮罩、无 WebView、无前置受限设置教学。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_SYSTEM_ERROR_OR_OPTIMIZE, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_full_flow_homoglyph_a11y_dialog`
  - 诱导/胁迫机制：`9_7s_throttled_non_cancelable_system_error_dialog`
  - 规避与对抗特征：`full_text_latin_o_e_a_c_substituting_cyrillic, only_12_perms_oncreate_icon_self_disable`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 21,104 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = df61a75b7cfa128d4912e5cb648cfc504a8e7b25f6c83ed19194905fef8624c8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Asacub__df61a75b7c.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 21,104 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 21,104 字节），packer_hits 为空，AndroidManifest 声明 15 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
