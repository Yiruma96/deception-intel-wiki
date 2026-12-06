---
title: "Android 16（SDK 36）2026-12 乌兹别克婚礼照 Tօ ’ ʏdan arxivi(10).jpeg 一阶段投放器（=d2bm+jw= 加密 ARSC + 深圳青戈科技签名实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Android"
family: "Evangelion-Dropper-Uzbek"
sha256: "a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69"
first_seen: "2026-12-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a96be0f707bcca28\a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.zip"
parent_page: "[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
attack_surface: ["Android-PackageInstaller-Session-Dropper", "Android-Encrypted-ARSC-Lure", "Android-Homoglyph-Social-Engineering"]
coercion_mechanisms: ["uzbek-wedding-photo-jpeg-disguise", "encrypted-update-prompt-lure", "fake-chrome-hidden-identity"]
evasion_techniques: ["android16-sdk36-targeting", "per-build-polymorphic-arsc-encryption", "armenian-smallcaps-homoglyph-app-name", "forged-chinese-tech-company-self-signed-cert"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Android 16（SDK 36）2026-12 乌兹别克婚礼照 Tօ ’ ʏdan arxivi(10).jpeg 一阶段投放器（=d2bm+jw= 加密 ARSC + 深圳青戈科技签名实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69` |
| **归档 SHA-256（MalwareBazaar）** | `a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69` |
| **原始文件名 / 类型** | `Toydan_arxivi_10_EVANGELION_Dropper_a96be0f707bc.apk` / `apk`（`1,508,092` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `Evangelion-Dropper-Uzbek` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `apk, banker, dropper, EVANGELION, signed, stealer` |
| **本地解包实样路径** | [a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a96be0f707bcca28/a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a96be0f707bcca28\a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.apk`) |
| **本地原始加密归档路径** | [a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.zip`) |
| **挂载父页面** | [[[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证]] |

## 2. 实样深度逆向摘要

2026-12-06 与第 42 波二阶段（`9d0e8b4d`）精准配对的 **Android 16（`targetSdk=36`）`Evangelion` 一阶段投放器**（`pkg=run.our.world`，25 项权限，`a11y=0`，`vpn=1`，`launchers=2`）。样本桌面名同样采用亚美尼亚字母 `օ` + 小型大写 `ʏ` 混排的 `Tօ ’ ʏdan arxivi(10).jpeg` 并内置 `hidden_app_name = Chrome`，但 **ARSC 全部更新诱导文案（`available_update`、`update`、`update_app_size`、`update_btn_done`）均采用独立每次构建生成的 `=d2bm+jw=` 前缀密文加密**，且采用伪造中国企业主体 **`CN=Shenzhen Qingge Technology, L=Shenzhen, ST=Guangdong, C=CN`（2026–2125）** 自签名。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`run.our.world` / `Tօ ’ ʏdan arxivi(10).jpeg`（`targetSdk=36`, `minSdk=26`）
- **权限与关键组件**：总计 **25 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=1`、`HCE_NFC=0`、`Launchers=2`
- **DEX 高敏行为命中**：`package_installer_session, vpn_service_prepare`
- **签名证书主体**：`Common Name: Shenzhen Qingge Technology, Organizational Unit: IT, Organization: Shenzhen Qingge Technology, Locality: Shenzhen, State/Province: Guangdong, Country: CN`（SHA-256: `F3 1C 76 82 14 EB 89 28 14 B3 FF 18 05 32 78 BC FE FB F9 30 2E 6A D5 19 CC A9 C9 DE AE 1E 7D BF`）
- 多态一包一密 ARSC 加密实证：对比第 42 波二阶段（前缀 `*lue*77m_`）与本波 `To'ydan arxivi (8)`（前缀 `#l88Y7*5r6#`），本样本改用 `=d2bm+jw=` 前缀加密 `available_update`/`update_btn_done`，彻底击穿静态明文文案正则。
- 双入口图标换标机制：`launchers=2` 配合 `hidden_app_name = Chrome` 用于安装后隐藏照片图标、切换为系统浏览器假图标。
- 伪造国内科技公司签名主体：`CN=Shenzhen Qingge Technology, O=Shenzhen Qingge Technology, L=Shenzhen, C=CN`（有效期 99 年至 2125）。

## 4. 真实诱导与攻击链还原

经 Telegram 发送伪装婚礼相册的 `.jpeg` 同形字 APK -> 适配 Android 16 且零无障碍绕过受限设置 -> 运行期解密 `=d2bm+jw=` 更新弹窗文案 -> 借 `PackageInstaller$Session` 释放二阶段（`9d0e8b4d`）并换标为 `Chrome`。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对“高熵统一前缀密文 ARSC + 假 `.jpeg` 扩展名 + `hidden_app_name=Chrome` + `package_installer_session`”建立结构特征检测；`page-tagger` 在运行期 UI 渲染解密后弹窗时直接捕获诱导语义。
