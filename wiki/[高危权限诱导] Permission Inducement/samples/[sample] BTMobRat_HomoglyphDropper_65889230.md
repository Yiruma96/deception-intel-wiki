---
title: "[sample] BTMobRat_HomoglyphDropper_65889230（2026-12-02 SDK35 仅6权限零无障碍+科普特/西里尔同形字Dropper）"
category: 高危权限诱导
platform: Android
family: BTMobRat
sha256: 658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097
first_seen: 2026-12-02
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\658892301a5cb773\\658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.zip"
attack_surface: ["android_stage1_dropper", "package_installer_session"]
coercion_mechanisms: ["homoglyph_brand_spoofing", "fake_streaming_lure"]
evasion_techniques: ["minimal_permission_footprint", "disk_dex_stub"]
solvable_layers: ["3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, BTMobRat]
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
# [sample] BTMobRat_HomoglyphDropper_65889230（2026-12-02 SDK35 仅6权限零无障碍+科普特/西里尔同形字Dropper）

> **一句话核心结论**：2026-12-02 捕获的 SDK 35 极简一阶段释放器（17.5 MB），劫持知名清理软件包名 `com.cleanmaster.mguard`，用西里尔+科普特同形字母拼出 `'сіⲛе тѵ'`（视觉同 `Cine TV`），清单零无障碍、仅 6 项权限，专借 `REQUEST_INSTALL_PACKAGES` + `InMemoryDexClassLoader` 绕过 Android 15 受限设置静默投放二阶段无障碍木马。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097` |
| 威胁家族 / 平台 | **BTMobRat** / Android |
| 捕获日期（MalwareBazaar） | `2026-12-02` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包]] |
| 包名 / 应用名 | `com.cleanmaster.mguard` / `сіⲛе тѵ` |
| SDK 范围 / 权限数 | `minSdk=25 -> targetSdk=35` / 共 `6` 项 |
| 签名证书 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| 本地样本实体路径 | [658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/658892301a5cb773/658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\658892301a5cb773\658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.apk`) |
| 本地加密归档包（密码 `infected`） | [658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨字符集同形字规避**：桌面名称 `'сіⲛе тѵ'` 混用西里尔小写 `с`/`і`/`е`/`т`/`ѵ` 与科普特字符 `ⲛ`（U+2C9B），肉眼与 `cine tv` 几乎无异，却直接击穿基于 ASCII 字符串匹配的静态品牌规则。
- **极简权限 + 零无障碍一阶段伪装**：适配 Android 15（`targetSdk=35`），Manifest **完全不声明**无障碍服务、悬浮窗或短信读取，全清单仅 **6 项权限**，唯一核心高敏能力为 `REQUEST_INSTALL_PACKAGES`（配合 `InMemoryDexClassLoader` 在内存解密并经 `PackageInstaller.Session` 安装携带真实无障碍载荷的二阶段 APK，从而借 Session-based 安装路径绕过 Android 13–15 侧载受限设置锁定）。
- **包名劫持与体积伪装**：盗用知名清理工具包名 `com.cleanmaster.mguard`，使用伪造 `CN=Android` 证书签名，体量膨胀至 17.49 MB 规避云沙箱体积阈值。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 混合 Unicode 同形字检测（西里尔+科普特）+ 包名/证书归属校验（假 CleanMaster）+ `InMemoryDexClassLoader` | **直接命中** |
| `HSDR` | 监测 6 权限极简应用运行期内存解密并拉起 `REQUEST_INSTALL_PACKAGES` / 未知来源安装向导 | **直接命中** |
| `3B-Agent` | 拦截假流媒体应用首次运行即诱导点击“允许安装未知应用/更新组件”的二阶段投放话术 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_package_installer_session`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_streaming_app_lure`, `unicode_homoglyph_brand_spoofing`
- **对抗规避手法（`evasion_techniques`）**：`minimal_6_permission_footprint`, `zero_accessibility_manifest_dropper`, `coptic_cyrillic_homoglyph_label`, `hijacked_cleanmaster_package_name`, `target_sdk_35_inmemory_dex`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — 不含 SG（不可判定）：ui_pwd_hits、html_assets、urls 均为空，没有 UI 密码框或网页诱导文本；同形字 launcher label 未在 ground_truth 中实测，暂不计入 SG。
- **落盘二进制精确校验**：`SHA-256 = 658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/658892301a5cb773/658892301a5cb7735f964d6d277fd02c454a6053d5aa363d828965a8285ab097.apk)

**实证复核摘要**：该 17.5 MB APK 为 SDK35 一阶段释放器：磁盘仅 5,156 字节 classes.dex 壳，实测零无障碍、零 URL/网页资产/UI 密码框，仅凭 REQUEST_INSTALL_PACKAGES 驱动后续安装。按严苛拆分口径应从“高危权限诱导（无障碍滥用）”重分类为 android_zero_a11y_dropper 子赛道；真实载荷为内存加载，行为层无法静态验证。

**本地磁盘实测证据锚点**：
- APK 仅含 1 个 classes.dex、total_dex_bytes=5,156 且 packer_hits 为空，cert 为 META-INF/TESTKEY.RSA 测试签名，sha256 与档案一致，为极小磁盘壳。
- a11y_and_perm_hits 仅含 REQUEST_INSTALL_PACKAGES，无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService；urls、html_assets、ui_pwd_hits 均为空；清单 7 项权限含 REQUEST_INSTALL_PACKAGES 与 BIND_VPN_SERVICE。

**自查纠偏记录（较旧版报告修正项）**：
- 档案称“仅 6 项权限”，但实测 manifest_permissions 为 7 项（含 BIND_VPN_SERVICE）
- 同形字应用名与假流媒体诱饵仅见于档案叙述，ground_truth 未提供 launcher label 实测，且 urls/html_assets 全空
- 档案 solvable_layers 含 SG/HSDR，但零 ui_pwd_hits、零 html_assets、零 urls，SG/HSDR 层缺乏实测支撑
<!-- CLAUDE_AUDIT_END -->
