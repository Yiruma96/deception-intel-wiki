---
title: "[sample] Android_Brata_4PermAppSealingGreatVault_f9dc40a7（BRATA 4权限商业加密壳GreatVault：AppSealing全包加密+中性协助服务无描述全权无障碍）"
category: 密码框诱导
platform: Android
family: Brata
sha256: f9dc40a7dd2a875344721834e7d80bf7dbfa1bf08f29b7209deb0decad77e992
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Brata__f9dc40a7dd.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__f9dc40a7dd"
source_pool: Pool03_StaticOnly
package_name: "com.greatvault.mobile"
year: 2021
target_sdk: 29
permission_count: 4
attack_surface: ["android_accessibility_abuse", "minimal_permission_dropper"]
coercion_mechanisms: ["accessibility_permission_lure", "foreground_service_persistence"]
evasion_techniques: ["commercial_packer_artifacts", "minimal_permission_footprint"]
solvable_layers: ["SG"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_Brata_4PermAppSealingGreatVault_f9dc40a7（BRATA 4权限商业加密壳GreatVault：AppSealing全包加密+中性协助服务无描述全权无障碍）

> **一句话画像**：第三份 **4 权限** `BRATA` 实样（`com.greatvault.mobile` / `GreatVault`，伪造 `O=Google Inc.` 证书）：套用商业手游安全加固产品 **AppSealing** 彻底加密诱导页与跳转逻辑，静态仅露中性服务名 `Serviço de Assistência / Assistance Service` 及空描述全权无障碍配置。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `f9dc40a7dd2a875344721834e7d80bf7dbfa1bf08f29b7209deb0decad77e992` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Brata` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.greatvault.mobile` / `2021` / `SDK 29` / `4 项` |
| 桌面显示名 / 无障碍列表服务名 | `GreatVault` / `Serviço de Assistência（葡语默认）/ Assistance Service（英文）` |
| 签名证书主题（APK 深度解析） | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `packed_or_encrypted` |
| 体积 | `4,254,607` 字节 |
| 本地 APK 实体路径 | [Brata__f9dc40a7dd.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Brata__f9dc40a7dd.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Brata__f9dc40a7dd.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Brata__f9dc40a7dd/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Brata__f9dc40a7dd`) |
| 挂载主事件档案 | [[[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **合法商业手游防破解壳（AppSealing）被黑产滥用实证**：与爱加密（`Joker`）、360 加固（`SpyMax`）、DPT（`GoldDigger`）共同呈现移动木马商业加壳全景。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务未声明 android:description（系统列表中无任何能力说明）；服务名为中性的「协助/辅助服务」，与 GreatVault 保险库语义及实际全局读屏+手势能力均不匹配；6 个 Activity 与全部字符串资源使用无意义混淆名（Ucaphy/Heaski/Axicam/Grovea/Relitz/Abrimu、murial/tikily/wwilla、
- **核心申请链摘要**：保险库外观的 GreatVault 静默注册名为「协助服务」、无任何能力说明却具备全局读屏+手势注入的无障碍服务，其分步图文引导页与跳转逻辑全部封在 AppSealing 加密载荷中，需运行期 UTG 捕获。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_GIF_OR_IMAGE_GUIDE, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_ultra_minimal_4perm_appsealing_banker`
  - 诱导/胁迫机制：`fake_vault_app_neutral_assistance_service_lure`
  - 规避与对抗特征：`only_4_manifest_permissions_appsealing_commercial_packer, forged_google_inc_cert_empty_a11y_desc`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG` — 样本含 SG 证据：静态权限面即暴露 BIND_ACCESSIBILITY_SERVICE/AccessibilityService 全权无障碍绑定，SG 可据此拦截，但不足以支撑密码框诱导判定。
- **落盘二进制精确校验**：`SHA-256 = f9dc40a7dd2a875344721834e7d80bf7dbfa1bf08f29b7209deb0decad77e992` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Brata__f9dc40a7dd.apk)

**实证复核摘要**：静态实测显示该 APK 绑定全权无障碍服务且权限面极小（5 项），无任何 URL、HTML 资源或 UI 密码框字符串，按严苛口径应从 [密码框诱导] 转判为后台静默窃密/投递子轨。MD 所述 AppSealing 加固在 ground_truth 中无 packer 命中，但存在 libcovault-appsec.so 与密封 dex 旁证，静态可见性限于清单与文件级，结论不排除运行时具备覆盖层能力。

**本地磁盘实测证据锚点**：
- SHA-256 f9dc40a7…e992 与 MD 一致；APK 共 471 个条目、3 个 dex（classes.dex、assets/aws_classes.dex、assets/sealed1.dex），dex 总量 614,008 字节，packer_hits 为空；另含 libcovault-appsec.so 双架构与 META-INF/GOOGPLAY.RSA。
- 清单声明 5 项权限（INTERNET、WAKE_LOCK、FOREGROUND_SERVICE、ACCESS_NETWORK_STATE、BIND_ACCESSIBILITY_SERVICE），a11y_and_perm_hits 命中 BIND_ACCESSIBILITY_SERVICE/AccessibilityService；而 ui_pwd_hits、html_assets、urls 均为空。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称采用 AppSealing 商业加固全包加密，但 ground_truth 中 packer_hits 为空且 likely_packed_or_zero_dex=false；仅 libcovault-appsec.so 与 assets/sealed1.dex 可作旁证，加固判定口径不一致。
- MD frontmatter permission_count=4 与 ground_truth 的 manifest_permissions 5 项不一致（多出 FOREGROUND_SERVICE）。
- MD 归入 [密码框诱导]，但 ui_pwd_hits 与 html_assets 均为空，CRED_NO_OVERLAY 标记成立，缺乏 UI 密码框/覆盖层的静态证据。
<!-- CLAUDE_AUDIT_END -->
