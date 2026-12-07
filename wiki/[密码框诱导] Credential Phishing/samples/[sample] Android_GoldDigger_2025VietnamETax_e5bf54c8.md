---
title: "[sample] Android_GoldDigger_2025VietnamETax_e5bf54c8（2025 GoldDigger越南国家电子税务THUẾ ĐIỆN TỬ：DPT壳+Manifest节点属性污染+CN=Th证书）"
category: 密码框诱导
platform: Android
family: GoldDigger-GoldFactory
sha256: e5bf54c845007cd902c4523bd24c0089662d0bd041ac736bfdf870162ab097b0
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GoldDigger__e5bf54c845.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__e5bf54c845"
source_pool: Pool02_UTG_NoA11y
package_name: "com.dgzk.nrfy.hxn.ikl"
year: 2025
target_sdk: 32
permission_count: 50
attack_surface: ["etax_brand_impersonation", "face_capture_lib"]
coercion_mechanisms: ["vietnam_tax_authority_lure"]
evasion_techniques: ["dpt_packer_shell", "manifest_node_pollution"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
deception_subtype: mobile_banking_overlay
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_GoldDigger_2025VietnamETax_e5bf54c8（2025 GoldDigger越南国家电子税务THUẾ ĐIỆN TỬ：DPT壳+Manifest节点属性污染+CN=Th证书）

> **一句话画像**：2025 年仿冒越南国家税务总局官方应用 **`THUẾ ĐIỆN TỬ`** 的 `GoldDigger` 50 权限实样（`com.dgzk.nrfy.hxn.ikl`，SDK 32，`CN=Th` MD5 证书）：经 DPT 加壳并向 Manifest 每个节点注入畸形伪造属性（`________activit...`）干扰解析，静态暴露无描述同名 `FocusService` 窃取越南银行网银凭据与生物核验。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `e5bf54c845007cd902c4523bd24c0089662d0bd041ac736bfdf870162ab097b0` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `GoldDigger-GoldFactory` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.dgzk.nrfy.hxn.ikl` / `2025` / `SDK 32` / `50 项` |
| 桌面显示名 / 无障碍列表服务名 | `THUẾ ĐIỆN TỬ` / `THUẾ ĐIỆN TỬ` |
| 签名证书主题（APK 深度解析） | `Common Name: Th, Organizational Unit: 20c299364ae9411582991d83ff389974, Organization: 20c299364ae9411582991d83ff389974, Locality: 20c299364ae9411582991d83ff3899` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `41,430,123` 字节 |
| 本地 APK 实体路径 | [GoldDigger__e5bf54c845.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__e5bf54c845.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__e5bf54c845.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GoldDigger__e5bf54c845/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__e5bf54c845`) |
| 挂载主事件档案 | [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **补齐东南亚三国政务税务闭环**：覆盖越南 `THUẾ ĐIỆN TỬ` + 印尼 `M-Pajak`/`CORETAX` + 泰国 `Digital Pension` + 菲律宾 `eGOVph`。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:description 完全为空，系统无障碍列表不向用户展示任何用途说明；服务 label 直接复用应用显示名而非读屏/自动化工具说明；无障碍配置 XML 含 isAccessibilityTool 字段但未作如实声明；Manifest 中每个节点被注入伪造属性（如 ________activity____android_name="false"
- **核心申请链摘要**：以“THUẾ ĐIỆN TỬ（越南电子税务）”为伪装、经 dpt 壳加密真实代码的 GoldDigger 系木马，静态仅暴露一个无 description、与服务标签同名、可读屏并代点的无障碍服务 FocusService，引导流程藏于加密载荷。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_FEATURE_ON_DEMAND, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, ID_SYSTEM_OR_BRAND_IMPERSONATION, COERCE_REFUSAL_LOOP_RELAUNCH, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_egov_tax_banking_trojan, android_manifest_attribute_pollution`
  - 诱导/胁迫机制：`fake_vietnam_thue_dien_tu_etax_app_lure`
  - 规避与对抗特征：`dpt_packer_plus_forged_manifest_node_attributes, goldfactory_cn_th_md5_cert_50_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：libdpt 壳（packer_hits=[libdpt]）使 dex 主体加密，静态仅达 manifest/权限与壳外 so 及字符串边界。
- **落盘二进制精确校验**：`SHA-256 = e5bf54c845007cd902c4523bd24c0089662d0bd041ac736bfdf870162ab097b0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__e5bf54c845.apk)

**实证复核摘要**：GoldDigger 仿冒越南电子税务的 DPT 加壳样本，实测 a11y 服务、悬浮窗、设备管理与短信面，并携带人脸检测 JNI 库，具备银行覆盖与自拍采集能力；DPT 壳使 Manifest 节点污染与证书主题不可静态复核，SG 层表述与证据须按实测重写。

**本地磁盘实测证据锚点**：
- packer_hits=[libdpt]；a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN 及 READ/RECEIVE/SEND_SMS、QUERY_ALL_PACKAGES、READ_CONTACTS、WRITE_SETTINGS
- so 清单另含 libface_detector_v2_jni、libimage_processing_util_jni 与人脸/图像处理 JNI 库及 libgod、libASDFGHJ 伴生库，ui_pwd_hits 仅 login

**自查纠偏记录（较旧版报告修正项）**：
- MD 将 SG 与 page-tagger 列为可解层，但 libdpt 加壳与空 html_assets 使两层均不成立
- MD 的 CN=Th 证书与 Manifest 节点属性污染在 ground_truth 无实测字段，DPT 壳限制静态深度（cert_files 仅见 META-INF/20C29936.RSA）
- MD 节选未提及 libface_detector_v2_jni、libimage_processing_util_jni 等自拍人脸能力库
<!-- CLAUDE_AUDIT_END -->
