---
title: "[sample] SharkBot_FileVoyagerDropper_900fe34d（SDK32 同源批量上架Play商店的FileVoyager文件管理器Dropper）"
category: 高危权限诱导
platform: Android
family: SharkBot
sha256: 900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot官方商店文件管理器Dropper地理围栏ATS银行木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\900fe34d5394689c\\900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.zip"
attack_surface: ["android_dropper_shell", "android_package_installer"]
coercion_mechanisms: ["fake_file_manager_lure", "play_store_redirect"]
evasion_techniques: ["zero_a11y_manifest", "store_hosted_reskin"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, SharkBot]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot官方商店文件管理器Dropper地理围栏ATS银行木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] SharkBot_FileVoyagerDropper_900fe34d（SDK32 同源批量上架Play商店的FileVoyager文件管理器Dropper）

> **一句话核心结论**：与 `X-File Manager` 高度同源的另一款批量换壳 SharkBot 文件管理器释放器 `FileVoyager`（`com.potsepko9.FileManagerApp`，SDK 32，17 权限零无障碍），实证黑产通过更换个人开发者包名批量向官方商店铺货同构 Dropper。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8` |
| 威胁家族 / 平台 | **SharkBot** / Android |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] SharkBot官方商店文件管理器Dropper地理围栏ATS银行木马]] |
| 包名 / 应用名 | `com.potsepko9.FileManagerApp` / `FileVoyager` |
| SDK 范围 / 权限数 | `minSdk=21 -> targetSdk=32` / 共 `17` 项 |
| 签名证书 | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: Calif` |
| DEX 敏感 API 命中 | `a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, package_installer_session, webview_js_interface` |
| 本地样本实体路径 | [900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/900fe34d5394689c/900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\900fe34d5394689c\900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.apk`) |
| 本地加密归档包（密码 `infected`） | [900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **同构多账号商店铺货铁证**：对比 `25e2a148`（`X-File Manager`）与 `900fe34d`（`FileVoyager`），两者拥有一模一样的 17 项权限、5 项 DEX API 集合、`Additional Settings`/`Advance settings` 拆盾字符串与伪 `Google Inc.` 调试签名，仅替换包名与应用图标进行多点投放。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 同构文件管理器 Dropper 静态图谱（零无障碍但含 `package_installer_session` + `keyguard_pin_check`） | **直接命中** |
| `HSDR` / `3B-Agent` | 在热更新/二阶段 Session 安装弹窗触发瞬间予以阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_stage1_dropper`, `android_package_installer_session`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_file_manager_lure`, `oem_additional_settings_coaching`
- **对抗规避手法（`evasion_techniques`）**：`zero_accessibility_manifest_dropper`, `multi_account_play_store_reskinning`, `package_installer_session_restricted_bypass`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 零无障碍且 html_assets 为空，无实测诱导 UI/页面输入，SG 缺证据，不盲标。
- **落盘二进制精确校验**：`SHA-256 = 900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/900fe34d5394689c/900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.apk)

**实证复核摘要**：FileVoyager 假文件管理器投放器：dex 真实未加固（2 dex，约 9.9MB），权限组合与 Play 商店回链符合 stage-1 下载器画像。零无障碍实测成立，但 MD 的权限计数（17 对实测 16）与 OEM 引导主张需复核。

**本地磁盘实测证据锚点**：
- 实测 SHA256 900fe34d…dfb0c27b 匹配；APK 共 1151 条目、2 个 dex，total_dex_bytes=9,886,288 且 likely_packed_or_zero_dex=false，无 so/html 资产，非壳化。
- manifest_permissions 实列 16 项，含 REQUEST_INSTALL_PACKAGES/PACKAGE_USAGE_STATS/QUERY_ALL_PACKAGES/MANAGE_ACCOUNTS/GET_ACCOUNTS，无无障碍声明；urls 实测为 hxxps://play[.]google[.]com/store。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 17 权限零无障碍，ground_truth manifest_permissions 实列 16 项，计数口径待复核
- MD 的 oem_additional_settings_coaching 与 SDK32 结论未见 ground_truth 对应证据
- MD 列 SG 为可解层，但零无障碍且无实测诱导 UI，SG 证据不足
<!-- CLAUDE_AUDIT_END -->
