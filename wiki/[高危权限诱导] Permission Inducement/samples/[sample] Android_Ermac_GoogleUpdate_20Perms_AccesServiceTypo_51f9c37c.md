---
title: "[sample] Android_Ermac_GoogleUpdate_20Perms_AccesServiceTypo_51f9c37c（Ermac银行木马仿Google Update：20权限+泄露AOSP密钥+无障碍类名拼写AccesService+设备管理与动态加载）"
category: 高危权限诱导
platform: Android/APK
family: ERMAC
sha256: 51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40
archive_sha256: a0183042896b2df40d63d7182aede5d31ff669e1e850edeec280bd0b28d0eb46
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\51f9c37c3eec0b6f\51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - android_accessibility_hijack
  - android_device_admin_lock
  - android_dynamic_dex_loader
coercion_mechanisms:
  - fake_google_update_system_lure
evasion_techniques:
  - randomized_40char_package_name
  - typo_accesservice_classname
  - leaked_aosp_test_key_signing
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
---

# [sample] Android_Ermac_GoogleUpdate_20Perms_AccesServiceTypo_51f9c37c（Ermac银行木马仿Google Update：20权限+泄露AOSP密钥+无障碍类名拼写AccesService+设备管理与动态加载）

> **一句话画像**：`ERMAC` 家族典型在野实样（`ayxzygxgagiqhdnjnfduerzbeh.hme.egybgkeziplb`，20 项权限，`a11y=1` + `admin=1`，泄露 AOSP 公钥）：以高信任词 **`Google Update`** 伪装系统补丁诱导安装与开启无障碍（类名带标志性拼写错误 `AccesService` 且标签置空），集齐 `READ/RECEIVE/SEND_SMS`、`MANAGE_OWN_CALLS` 与 `DexClassLoader` 动态加载银行注入载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `ERMAC` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40` / `2023-02-08` / `1,896,652` 字节 |
| 包名 / 显示名 / TargetSDK | `ayxzygxgagiqhdnjnfduerzbeh.hme.egybgkeziplb` / `'Google Update'` / `SDK 28` |
| 权限数 / 无障碍 / 设备管理 / VPN | `20` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| DEX 高危原语命中 | `dynamic_dex_loader` |
| 本地解包实体路径 | [51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/51f9c37c3eec0b6f/51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\51f9c37c3eec0b6f\51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40.apk`) |
| 本地加密归档包（密码 `infected`） | [51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40.zip`) |
| 挂载主事件档案 | [[[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案]] |

## 2. 实际攻击手法与静态逆向实证

- **`ERMAC` 标志性 `AccesService` 类名与 40 字符随机包名指纹**：虽随机生成三段超长乱码包名规避黑名单，但其 `Google Update` 品牌词、泄露 AOSP 密钥与 `AccesService` 组件结构高度稳定。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_device_admin_lock, android_dynamic_dex_loader`
  - 诱导/胁迫机制：`fake_google_update_system_lure`
  - 规避与对抗特征：`randomized_40char_package_name, typo_accesservice_classname, leaked_aosp_test_key_signing`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出「`Google Update` 显示名却配 40 字符乱码包名 + 泄露 AOSP 公钥 + 无障碍+设备管理+短信权限」。
  - **HSDR（高敏行为识别）**：拦截无障碍获权后的自动自授权连击与 `DexClassLoader` 释放银行覆盖载荷。
  - **page-tagger / 3B-Agent**：在假冒 Google Update 首屏阻塞式无障碍引导弹窗处拦截。
