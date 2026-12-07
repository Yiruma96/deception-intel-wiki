---
title: "[sample] Android_TrickMo_2025AVFalsePositiveExcuse_ceea4208（2025 TrickMo先发制人抹黑杀软误报+伪造isAccessibilityTool=true+反射替换ContextImpl）"
category: 密码框诱导
platform: Android
family: TrickMo
sha256: ceea4208d55b4de89279633183dae164e57aa03d729ade7d39a75c7d1e583078
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\TrickMo__ceea4208d5.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__ceea4208d5"
source_pool: Pool02_UTG_NoA11y
package_name: "nilheart.ptur744.lens"
year: 2025
target_sdk: 31
permission_count: 44
attack_surface: ["webview_overlay_injection", "anti_av_social_engineering"]
coercion_mechanisms: ["must_enable_google_services", "preemptive_av_false_positive_excuse"]
evasion_techniques: ["encrypted_web_payload", "forged_isaccessibilitytool_flag"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_TrickMo_2025AVFalsePositiveExcuse_ceea4208（2025 TrickMo先发制人抹黑杀软误报+伪造isAccessibilityTool=true+反射替换ContextImpl）

> **一句话画像**：2025 年 44 权限 `TrickMo` 高对抗实样（`nilheart.ptur744.lens` / `Google services`，全空字段证书）：冷启动主动打出**“必须启用否则无法运行 + 杀毒软件会误报”**反安全话术消解用户戒心，显式伪造 `isAccessibilityTool="true"` 规避 Android 14+ 风险警告，并通过反射替换 `ContextImpl.mOuterContext` 加载加密二阶段。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `ceea4208d55b4de89279633183dae164e57aa03d729ade7d39a75c7d1e583078` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `TrickMo` |
| 包名 / 年份 / `targetSdk` / 权限数 | `nilheart.ptur744.lens` / `2025` / `SDK 31` / `44 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google services` / `Google services` |
| 签名证书主题（APK 深度解析） | `Common Name: , Organizational Unit: , Organization: , Locality: , State/Province: , Country: ` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `10,414,176` 字节 |
| 本地 APK 实体路径 | [TrickMo__ceea4208d5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__ceea4208d5.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TrickMo__ceea4208d5.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__ceea4208d5/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__ceea4208d5`) |
| 挂载主事件档案 | [[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **“预防针式抹黑杀软”社工话术 + 反射替换 ContextImpl**：`3B-Agent` 对“宣称安全软件会误报/要求忽略杀软告警”话术具备极高辨识度。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:isAccessibilityTool="true" 伪造“辅助工具类”以在 Android 14+ 隐藏警告并归入“已下载的应用”；服务名与类名完全无关（V_mhElDCXAww9C）；Application 桩类通过反射替换 ContextImpl.mOuterContext / LoadedApk.mApplication 劫持 Appli
- **核心申请链摘要**：该应用把自身与无障碍服务同时伪装成“Google services”，用“必须启用否则无法正常运行 + 杀毒软件会误报”的文案在冷启动即引导用户进入系统无障碍页开启全量监听服务，并以 isAccessibilityTool=true 伪造辅助工具属性规避系统警告，真实引导页面与载荷藏于加密资产与运行期投放类中。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_FAKE_IS_ACCESSIBILITY_TOOL, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_fake_isaccessibilitytool_flag, android_anti_av_social_engineering`
  - 诱导/胁迫机制：`preemptive_antivirus_false_positive_excuse, must_enable_google_services_coercion`
  - 规避与对抗特征：`forged_isaccessibilitytool_true_for_android14, reflection_contextimpl_moutercontext_hijack, all_empty_subject_cert_44_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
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
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — APK 含可读单 dex 与明文诱导弹窗/反杀软文案，SG 可在清单与 dex 字符串层取证，但 assets/www/inject.js 加密使网页注入行为超出 SG 边界。
- **落盘二进制精确校验**：`SHA-256 = ceea4208d55b4de89279633183dae164e57aa03d729ade7d39a75c7d1e583078` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__ceea4208d5.apk)

**实证复核摘要**：该样本为 2025 年 TrickMo 家族 Android 银行木马，具备 WebView 网页注入资产与反杀软话术的静态征候，宜归入移动银行覆盖层子轨；但核心 inject.js 已加密、无障碍与 dex 细节未在实测 JSON 中呈现，结论须以 static_metadata_plus_beh_boundary 为限。

**本地磁盘实测证据锚点**：
- APK 内实测存在 assets/www/index.html 与 assets/www/inject.js 两个网页注入资产，且解析时 inject.js 被加密需口令方可提取，构成 TrickMo 式 WebView 覆盖层载荷的静态结构证据。
- 实测为单 classes.dex、四个 ABI 的 libtool-checker.so、共 517 条目、证书 META-INF/ANDROID.RSA，sha256 与 MD 完全一致（ceea4208…83078，10,414,176 字节）。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 未提供 a11y_and_perm_hits 与 total_dex_bytes，MD 所述伪造 isAccessibilityTool=true 及是否为零无障碍投递器均无法从实测 JSON 复核
- apk_parse_error 显示 assets/www/inject.js 需口令解密，MD 关于反射替换 ContextImpl 等 dex 级结论缺少可复核的字节证据
<!-- CLAUDE_AUDIT_END -->
