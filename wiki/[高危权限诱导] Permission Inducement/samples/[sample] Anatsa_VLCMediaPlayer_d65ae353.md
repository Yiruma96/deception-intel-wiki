---
title: "[sample] Anatsa_VLCMediaPlayer_d65ae353（冒充开源播放器VLC MediaPlayer+伪Android签+无障碍与动态DEX加载）"
category: 高危权限诱导
platform: Android
family: Anatsa
sha256: d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91
first_seen: 2025-2026
parent_event: "[[[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d65ae353ce5d975c\d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d65ae353ce5d975cea85bb0fab578590a90061173657ba2e1a0c1110d9b8eb91.zip"
attack_surface: ["android_accessibility", "android_stage1_dropper"]
coercion_mechanisms: ["fake_vlc_media_player_lure"]
evasion_techniques: ["vlc_brand_impersonation", "dynamic_dex_loader", "fake_android_cert"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, Anatsa]
created: 2026-12-06
updated: 2026-12-06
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
