---
title: "[sample] SpyMax_FlayvrTargetSDK22_97e63e60（劫持Flayvr相册包名+极端降级targetSdk=22绕过全部Android 6+运行时权限弹窗）"
category: 高危权限诱导
platform: Android
family: SpyMax
sha256: 97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335
first_seen: 2025-2026
parent_event: "[[[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\97e63e6063345318\97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.zip"
attack_surface: ["android_accessibility", "android_targetsdk_permission_bypass"]
coercion_mechanisms: ["fake_images_gallery_app_lure"]
evasion_techniques: ["extreme_target_sdk_22_runtime_perm_bypass", "hijacked_flayvr_gallery_package", "dynamic_dex_loader"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, SpyMax]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] SpyMax_FlayvrTargetSDK22_97e63e60（劫持Flayvr相册包名+极端降级targetSdk=22绕过全部Android 6+运行时权限弹窗）

> **一句话核心结论**：采用极端 **`targetSdk=22`（Android 5.1）** 降级规避手法的 SpyMax 样本，劫持合法相册应用包名 `com.flayvr.flayvr`（桌面显示 `Images`），借旧版兼容模式在安装瞬间一次性静默获授 29 项敏感权限，免去所有 Android 6+ 运行时授权弹窗，同时注册无障碍服务。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335` |
| 威胁家族 / 平台 | **SpyMax** / Android |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马]] |
| 包名 / 应用名 | `com.flayvr.flayvr` / `Images` |
| SDK 范围 / 权限数 | `minSdk=21 -> targetSdk=22` / 共 `29` 项 |
| 签名证书 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Moun` |
| DEX 敏感 API 命中 | `dynamic_dex_loader` |
| 本地样本实体路径 | [97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/97e63e6063345318/97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\97e63e6063345318\97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.apk`) |
| 本地加密归档包（密码 `infected`） | [97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **历史 API 降级规避运行期弹窗**：刻意将 `targetSdk` 锁死在 22（Android 6.0 引入动态权限前的最后版本），配合 29 项权限与 `accessibility_services` + `dynamic_dex_loader`，针对旧机型或未开启低版本拦截的侧载通道实现极低交互摩擦感染。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `targetSdk=22` 极端降级 + 劫持 `com.flayvr.flayvr` 包名 + 通用伪造证书 + 无障碍服务 | **直接命中** |
| `HSDR` | 拦截低版本兼容模式侧载应用激活无障碍与后台窃密行为 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_targetsdk_permission_bypass`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_images_gallery_app_lure`
- **对抗规避手法（`evasion_techniques`）**：`extreme_target_sdk_22_runtime_perm_bypass`, `hijacked_flayvr_gallery_package`, `dynamic_dex_loader`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
