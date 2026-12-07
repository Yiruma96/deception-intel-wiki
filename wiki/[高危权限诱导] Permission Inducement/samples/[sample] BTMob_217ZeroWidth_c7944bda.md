---
title: "[sample] BTMob_217ZeroWidth_c7944bda（14.5MB仅11权限零无障碍+应用名塞入217个零宽字符伪装航班提醒alerta de voos）"
category: 高危权限诱导
platform: Android
family: BTMob
sha256: c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c7944bdac5ce3255\\c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.zip"
attack_surface: ["android_stage1_dropper", "native_stager_library"]
coercion_mechanisms: ["fake_flight_alert_lure", "app_label_obfuscation"]
evasion_techniques: ["encrypted_androidmanifest", "native_stager_lib"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, BTMob]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] BTMob_217ZeroWidth_c7944bda（14.5MB仅11权限零无障碍+应用名塞入217个零宽字符伪装航班提醒alerta de voos）

> **一句话核心结论**：14.5 MB 葡语“航班提醒” BTMob 样本（`com.iit.nonfinding`），在仅 14 个可见字母的应用名 `alerta de voos` 字符缝隙中暴力插入 **217 个零宽字符（`U+200B`/`U+200C`）**，全清单仅 11 权限且无无障碍声明，却在 DEX 中残留 `type_accessibility_overlay` 与 `a11y_find_by_id`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772` |
| 威胁家族 / 平台 | **BTMob** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包]] |
| 包名 / 应用名 | `com.iit.nonfinding` / `a​​​​​​​​​​​​​​​​​l​​​​​​​​​​​​​​e​​​​​​​​​​​​​​​​​​​​r​​​​​​​​​​​​​t​​​​a​​​​​​​​​​​ ​​​​​​​​​​​​​‌​​​​​​​​​​​​​d​​​​e​​​​​​​​​​ ​​​​​​​​​​​​​v​​​​​​​​​​​​​​​​​​​​​o​​​​​​​​​​​​​​​​​​o​​​​​​​​​​​​​​​​​​s​​​​​​​​​​​​​​​​​​​​​​​​​​​` |
| SDK 范围 / 权限数 | `minSdk=26 -> targetSdk=28` / 共 `11` 项 |
| 签名证书 | `Common Name: bnqGEJCb985y0` |
| DEX 敏感 API 命中 | `a11y_find_by_id, a11y_find_by_text, type_accessibility_overlay` |
| 本地样本实体路径 | [c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c7944bdac5ce3255/c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c7944bdac5ce3255\c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.apk`) |
| 本地加密归档包（密码 `infected`） | [c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **217 个零宽字符创纪录混淆**：实测 `app_name_obfuscation` 检出 `zero_width_count: 217`（平均每 1 个可见字母间塞入 15.5 个零宽空格/零宽非连接符），肉眼正常显示 `alerta de voos`，而所有未做 Unicode 格式字符剥离的品牌黑名单与字符串匹配规则全面失效。
- **极简清单 + Native 加密库**：仅 11 项权限、Manifest 零特殊组件声明，携带 14.5 MB 载荷与异常命名原生库 `libpalliatively.so` 以及 `"Password…"`/`"Xia Express Settings"` 提示串，在 DEX 中仍命中 `a11y_find_by_id`、`a11y_find_by_text` 与 `type_accessibility_overlay`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `zero_width_count = 217` 属于近 100% 确定性恶意特征（良性应用绝不会在应用名插入两百余零宽字符） | **直接命中** |
| `HSDR` / `3B-Agent` | 拦截其运行期解密加载二阶段后触发权限诱导或密码输入覆盖 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_flight_alert_app_lure`, `extreme_zero_width_label_obfuscation`
- **对抗规避手法（`evasion_techniques`）**：`217_zero_width_chars_in_app_name`, `minimal_11_permission_footprint`, `zero_accessibility_manifest_declaration`, `native_libpalliatively_so`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — Manifest 加密导致应用名、权限与文案均不可静态解析，GT 无任何 UI 文本证据，无 SG 可判面。
- **落盘二进制精确校验**：`SHA-256 = c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c7944bdac5ce3255/c7944bdac5ce3255a56e77c6f2a83917f4b8a909646396669d408f207e751772.apk)

**实证复核摘要**：实测 APK 以加密 Manifest 与原生 so 构成静态不可读边界，GT 仅能在压缩结构与载荷形态层面确证其为投递器；'零无障碍声明/217 零宽字符'等结论需以动态观测背书，并显式注明 Manifest 加密带来的静态限制。

**本地磁盘实测证据锚点**：
- AndroidManifest.xml 被加密，解析器报 'File AndroidManifest.xml is encrypted, password required for extraction'，清单级元数据静态不可读
- 包内含 lib/arm64-v8a、lib/armeabi-v7a 的 libpalliatively.so，无任何 cert_files，14,557,807 字节单 DEX，呈原生载荷+加密清单的投递器形态

**自查纠偏记录（较旧版报告修正项）**：
- Manifest 加密（'password required for extraction'）使 MD 所述 '仅 11 权限/零无障碍声明/217 个零宽字符应用名' 无法由 GT 复核，零无障碍判定依赖 MD 自述与批注 PERM_NO_A11Y
- a11y_and_perm_hits 缺失系解析中断所致，而非扫描确认无命中，需在文档注明该静态限制
<!-- CLAUDE_AUDIT_END -->
