---
title: "[sample] Coper_GoogleChrome_faa77497（2026-02-03 SDK33 仿Chrome加壳全权限银行木马）"
category: 高危权限诱导
platform: Android
family: Coper
sha256: faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641
first_seen: 2026-02-03
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\faa774978f433683\\faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641.zip"
attack_surface: ["native_loader_payload", "multi_abi_packed_apk"]
coercion_mechanisms: ["claimed_permission_lure"]
evasion_techniques: ["native_packer_obfuscation", "manifest_parse_resistance"]
solvable_layers: ["3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, Coper]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Coper_GoogleChrome_faa77497（2026-02-03 SDK33 仿Chrome加壳全权限银行木马）

> **一句话核心结论**：2026-02-03 捕获的 Coper 银行木马（SDK 33，1.18 MB），以 `Android Debug` 证书签发并冒充 `Google Chrome`，申请 41 项高危权限并同时注册无障碍、设备管理器与通知监听组件，DEX 深度加壳致静态行为串归零。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641` |
| 威胁家族 / 平台 | **Coper** / Android |
| 捕获日期（MalwareBazaar） | `2026-02-03` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码]] |
| 包名 / 应用名 | `com.morningriver8` / `Google Chrome` |
| SDK 范围 / 权限数 | `minSdk=23 -> targetSdk=33` / 共 `41` 项 |
| 签名证书 | `Common Name: Android Debug, Organizational Unit: Android, Organization: Unknown, Locality: Unknown, State/Province: Unknown, Country: US` |
| 本地样本实体路径 | [faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/faa774978f433683/faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\faa774978f433683\faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641.apk`) |
| 本地加密归档包（密码 `infected`） | [faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **强品牌身份错配**：应用展示名为 `Google Chrome`，实际包名 `com.morningriver8`，签名证书为调试默认签名 `CN=Android Debug, OU=Android`，与谷歌官方签名完全不符。
- **高敏权限全覆盖**：适配 `targetSdk=33`，声明 41 项权限（涵盖 `FOREGROUND_SERVICE_MEDIA_PROJECTION`、`READ_SMS`、`BROADCAST_SMS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`INSTALL_SHORTCUT` 等），并注册高度混淆短名组件：`com.morningriver8.p095d`（无障碍服务）、`p019q`（设备管理器）与 `p068g`（通知监听）。
- **加壳规避静态 API 扫描**：静态 DEX 扫描敏感行为 API 命中为 0（仅见字符串资源 `a="Google Chrome"`），需依托清单能力画像与动态权限申请链拦截。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `Google Chrome` 品牌-签名强冲突（Debug 证书 + 非谷歌包名）+ 41 项权限三件套 | **直接命中** |
| `HSDR` | 运行期脱壳并跳转无障碍/设备管理器/通知权限设置页时即时捕获 | **直接命中** |
| `3B-Agent` | 识破假 Chrome 要求开启无障碍与通知读取的典型钓鱼引导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_device_admin`, `android_notification_listener`, `android_media_projection`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_chrome_browser_impersonation`, `permission_stacking_triple_components`
- **对抗规避手法（`evasion_techniques`）**：`packed_dex_zero_cleartext_api`, `android_debug_cert`, `obfuscated_short_component_names`, `target_sdk_33_adaptation`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`3B-Agent` — 无可验证 SG：APK 清单解析失败、单 dex 与四架构原生库呈加壳/加载器特征且 html_assets 为空，静态文本与 UI 门控缺少可验证输入。
- **落盘二进制精确校验**：`SHA-256 = faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/faa774978f433683/faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641.apk)

**实证复核摘要**：字节层可确认的是打包结构（单 dex、四架构 libWCNnsN.so、19 条目）与哈希一致性，但清单解析失败使无障碍与权限声明无法验证。依 PERM_NO_A11Y 按严苛口径降级为 android_zero_a11y_dropper，行为定性受 static_metadata_plus_beh_boundary 限制。

**本地磁盘实测证据锚点**：
- SHA-256 实测 faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641 与 MD 一致；APK 共 19 个条目，仅 1 个 classes.dex，含 libWCNnsN.so 的 armeabi-v7a、x86、x86_64、arm64-v8a 四架构原生库，无 HTML 资产。
- APK 解析因不支持的压缩方法失败，权限清单不可读；自动化权限标记 PERM_NO_A11Y，ground_truth 无法证实 MD 所述无障碍组件或密码框诱导。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称注册无障碍、设备管理器与通知监听组件并申请 41 项高危权限，但 ground_truth 的 PERM_NO_A11Y 标记显示权限扫描未命中无障碍；同时 APK 解析报 'That compression method is not supported'，清单无法字节级验证，a11y 缺失本身也可能是解析失败所致。
<!-- CLAUDE_AUDIT_END -->
