---
title: "Android 16（SDK 36）2026-12 乌兹别克婚礼照 To'ydan arxivi (8).jpeg 一阶段投放器（#l88Y7*5r6# 超长密文 ARSC + AOSP 测试钥实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Android"
family: "Evangelion-Dropper-Uzbek"
sha256: "6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a"
first_seen: "2026-12-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6929dc1f530b29ea\6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a.zip"
parent_page: "[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
attack_surface: ["Android-PackageInstaller-Session-Dropper", "Android-Encrypted-ARSC-Lure"]
coercion_mechanisms: ["uzbek-wedding-photo-jpeg-disguise", "encrypted-license-update-dialog-lure"]
evasion_techniques: ["android16-sdk36-targeting", "per-build-polymorphic-arsc-encryption", "leaked-aosp-test-key-signing", "sdk36-zero-a11y-17perm-dropper"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Android 16（SDK 36）2026-12 乌兹别克婚礼照 To'ydan arxivi (8).jpeg 一阶段投放器（#l88Y7*5r6# 超长密文 ARSC + AOSP 测试钥实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a` |
| **归档 SHA-256（MalwareBazaar）** | `6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a` |
| **原始文件名 / 类型** | `Toydan_arxivi_8_EVANGELION_Dropper_6929dc1f530b.apk` / `apk`（`1,084,644` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `Evangelion-Dropper-Uzbek` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `apk, banker, dropper, EVANGELION, signed, stealer` |
| **本地解包实样路径** | [6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6929dc1f530b29ea/6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6929dc1f530b29ea\6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a.apk`) |
| **本地原始加密归档路径** | [6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a.zip`) |
| **挂载父页面** | [[[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证]] |

## 2. 实样深度逆向摘要

2026-12-06 同系列捕获的 **Android 16（`targetSdk=36`）`Evangelion` 投放器变种**（`pkg=com.yo.iron`，17 项权限，`a11y=0`，`vpn=1`，`launchers=2`）。样本将长达数千字符的俄语/乌兹别克语假许可协议更新正文（`update_license_body`）全部使用独立随机前缀 **`#l88Y7*5r6#`** 加密存入 ARSC，并使用经典泄露的 **AOSP 测试密钥（`CN=Android, E=android@android.com, 2008–2035`）** 签名，与 `a96be0f7` 并列构成“同家族每次构建动态轮换 ARSC 加密前缀 + 轮换伪造签名主体”的铁证。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.yo.iron` / `To'ydan arxivi (8).jpeg`（`targetSdk=36`, `minSdk=26`）
- **权限与关键组件**：总计 **17 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=1`、`HCE_NFC=0`、`Launchers=2`
- **DEX 高敏行为命中**：`package_installer_session, vpn_service_prepare`
- **签名证书主体**：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`（SHA-256: `C8 A2 E9 BC CF 59 7C 2F B6 DC 66 BE E2 93 FC 13 F2 FC 47 EC 77 BC 6B 2B 0D 52 C1 1F 51 19 2A B8`）
- 超长加密许可协议反检测：`update_license_body` 含默认语系与 `uz` 两份长达数 KB 的 `#l88Y7*5r6#` 前缀密文，专门对抗静态诱骗话术分类器。
- Android 16 零无障碍精简投放：`targetSdk=36`、17 权限、`a11y=0`，DEX 精准聚焦 `package_installer_session` 与 `vpn_service_prepare`。
- 泄露 AOSP 测试钥签发：证书指纹 `C8 A2 E9 BC ... 19 2A B8`（`2008-04-15` 至 `2035-09-01`）。

## 4. 真实诱导与攻击链还原

借乌兹别克婚礼照 `To'ydan arxivi (8).jpeg` 社工投递 -> 以 17 权限零无障碍顺利安装至 Android 16 -> 运行期解密 `#l88Y7*5r6#` 假许可协议弹窗诱点确认 -> 经 `PackageInstaller$Session` 释放二阶段监听木马。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 对“AOSP 测试钥 + 假媒体扩展名 + 高熵自定义前缀 ARSC 密文 + `package_installer_session`”组合零误报判黑；`page-tagger` + `3B-Agent` 对运行期解密渲染出的真实弹窗语义兜底拦截。
