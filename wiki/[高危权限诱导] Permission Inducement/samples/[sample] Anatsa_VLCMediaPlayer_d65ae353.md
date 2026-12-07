---
title: "[sample] Anatsa_VLCMediaPlayer_d65ae353（冒充开源播放器VLC MediaPlayer+伪Android签+无障碍与动态DEX加载）"
category: 高危权限诱导
platform: Android
family: Anatsa
sha256: d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d65ae353ce5d975c\\d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, Anatsa]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Anatsa_VLCMediaPlayer_d65ae353（冒充开源播放器VLC MediaPlayer+伪Android签+无障碍与动态DEX加载）

> **一句话核心结论**：冒充知名开源播放器 `VLC MediaPlayer`（包名 `donor.mutual.draft`，SDK 30，23 权限）的 Anatsa 样本，以通用伪造 `CN=Android` 证书签发，Manifest 注册无障碍服务并经 `dynamic_dex_loader` 加载真实远控载荷。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91` |
| 威胁家族 / 平台 | **Anatsa** / Android |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构]] |
| 包名 / 应用名 | `donor.mutual.draft` / `VLC MediaPlayer` |
| SDK 范围 / 权限数 | `minSdk=24 -> targetSdk=30` / 共 `23` 项 |
| 签名证书 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Moun` |
| DEX 敏感 API 命中 | `dynamic_dex_loader` |
| 本地样本实体路径 | [d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d65ae353ce5d975c/d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d65ae353ce5d975c\d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.apk`) |
| 本地加密归档包（密码 `infected`） | [d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **知名开源软件品牌冒名**：非 `org.videolan.vlc` 官方包名与签名却冒用 `VLC MediaPlayer` 名称并索取无障碍服务，结合 `dynamic_dex_loader` 实现静态壳薄、动态载荷重的对抗布局。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 冒充 VLC 品牌-包名-签名强冲突 + 播放器声明无障碍服务 + 动态 DEX 加载 | **直接命中** |
| `HSDR` / `3B-Agent` | 识别音视频播放器索要 Android 全局无障碍权限的明显功能越界 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_vlc_media_player_lure`
- **对抗规避手法（`evasion_techniques`）**：`vlc_brand_impersonation`, `dynamic_dex_loader`, `fake_android_cert`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 831,488 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d65ae353ce5d975c/d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 831,488 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_SMS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 831,488 字节），packer_hits 为空，AndroidManifest 声明 27 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW；内嵌 HTML/JS 资产 15 份。
<!-- CLAUDE_AUDIT_END -->
