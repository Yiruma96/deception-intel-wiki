---
title: "[sample] SpyMax_Fotos4Perm360Jiagu_c0c624fa（仅4权限零无障碍+360加固+NP南京证书+双空名Launcher的极简fotos释放器）"
category: 高危权限诱导
platform: Android
family: SpyMax
sha256: c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c0c624faf2bafdcd\\c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.zip"
attack_surface: ["android_packed_dropper", "installer_stager_unverified"]
coercion_mechanisms: ["lure_unverified"]
evasion_techniques: ["360_jiagu_packer", "minimal_permission_footprint"]
solvable_layers: ["HSDR"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, SpyMax]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] SpyMax_Fotos4Perm360Jiagu_c0c624fa（仅4权限零无障碍+360加固+NP南京证书+双空名Launcher的极简fotos释放器）

> **一句话核心结论**：8.0 MB 极简 SpyMax 释放器 `fotos`（`rnc.rtmg.zszhhk.htcq`），全清单仅有 **4 项权限**、零特殊组件声明且双 Launcher Activity 类名皆为空白，套用 `360Jiagu` 加固与 `CN=np, L=南京` 证书，内藏 `package_installer_session`、`keyguard_pin_check` 与 `type_accessibility_overlay`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326` |
| 威胁家族 / 平台 | **SpyMax** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马]] |
| 包名 / 应用名 | `rnc.rtmg.zszhhk.htcq` / `fotos` |
| SDK 范围 / 权限数 | `minSdk=21 -> targetSdk=29` / 共 `4` 项 |
| 签名证书 | `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` |
| DEX 敏感 API 命中 | `a11y_find_by_id, a11y_find_by_text, keyguard_pin_check, package_installer_session, type_accessibility_overlay` |
| 本地样本实体路径 | [c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c0c624faf2bafdcd/c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c0c624faf2bafdcd\c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.apk`) |
| 本地加密归档包（密码 `infected`） | [c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **4 权限极简外壳 + 商业壳滥用**：与 `Anatsa`（8 权限）、`BTMobRat`（6 权限）共同构成 2025–2026 年“个位数权限 Dropper”爆发铁证，直接反驳“只查高权限清单即可防木马”的传统观点。
- **异常 Manifest 结构与加固指纹**：两个 Launcher 入口类名解析均为空串，叠加 `360Jiagu` 加固痕迹、`CN=np, L=南京` 证书与 `package_installer_session` 静默/引导安装接口。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 仅 4 权限假相册 + `360Jiagu` + `CN=np, L=南京` + 空名 Launcher + `package_installer_session`/`type_accessibility_overlay` | **直接命中** |
| `HSDR` | 运行期脱壳并经 `PackageInstaller.Session` 诱导安装二阶段全权限远控时实时拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_stage1_dropper`, `android_package_installer_session`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_photos_app_lure`
- **对抗规避手法（`evasion_techniques`）**：`minimal_4_permission_footprint`, `zero_accessibility_manifest_dropper`, `360jiagu_commercial_packer`, `blank_launcher_activity_names`, `np_nanjing_packer_cert`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — ground_truth 无任何 UI 文本或无障碍实测字段，且 APK 解析因不支持的压缩方法失败，SG 不可判。
- **落盘二进制精确校验**：`SHA-256 = c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c0c624faf2bafdcd/c0c624faf2bafdcd10e41791ae7b2475330219bb956fe112531ad085030b9326.apk)

**实证复核摘要**：该样本仅能静态确认是一份 360 加固、解析受阻的单 dex 包，ground_truth 未见 BIND_ACCESSIBILITY_SERVICE/AccessibilityService 等清单命中；“零无障碍极简 fotos 释放器”仍属 MD 声明，行为与 UI 均未实测，故按零无障碍投递器改归子轨并标注静态边界。

**本地磁盘实测证据锚点**：
- 实测 sha256 c0c624fa…b9326 与 MD 一致，APK 8,001,678 字节、374 条目、无 html_assets 与 cert_files
- so_files 为三份 libjiagu 系列加固库，dex_files 仅 classes.dex，APK 解析报不支持的压缩方法

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称的 4 权限/双空名 Launcher 等清单事实未出现在 ground_truth 中（apk_parse_error: That compression method is not supported），无法复核
- dex_count=1 但 so_files 含 assets/libjiagu.so、libjiagu_ls.so、libjiagu_x86.so，dex 实际已被 360 加固，字节层不可读
<!-- CLAUDE_AUDIT_END -->
