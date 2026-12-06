---
title: "Android TeaBot 仿 DHL 快递（20 权限无障碍 + 与 Anubis 共用内存 DEX 壳实证对照实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Android"
family: "TeaBot (Anatsa)"
sha256: "a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af"
first_seen: "2021-05-23"
source_pool: "live_malwarebazaar"
parent_event: "[事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a34c1e334e9d76e9\a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af.zip"
attack_surface: ["Android-Accessibility-Abuse", "Android-Overlay-Credential-Phishing", "Android-InMemory-DEX-Loader"]
coercion_mechanisms: ["dhl-parcel-tracking-smishing-lure"]
evasion_techniques: ["inmemory-dex-classloader", "shared-crypter-as-a-service", "virtual-display-hidden-ops", "leaked-aosp-testkey"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Android TeaBot 仿 DHL 快递（20 权限无障碍 + 与 Anubis 共用内存 DEX 壳实证对照实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af` |
| **原始交付文件名 / 归档** | `DHL663.apk` |
| **归属家族 / 赛道** | `TeaBot (Anatsa)` / **密码框诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2021-05-23`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `4,247,039` 字节 |
| **本地落盘路径（永久留存）** | [a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a34c1e334e9d76e9/a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af.apk) |
| **本地归档路径** | [a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a34c1e334e9d76e97b8e8ac6b88bbc45cbed7ab7fc3a62e2f348c940136778af.zip) |
| **父级事件档案** | [[[事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密]] |

## 2. 核心发现摘要

早于 `Anubis DHL`（`b74b65f6`）两日捕获的 **`TeaBot` 仿 `DHL`** 实样（`pkg=subject.exhaust.play`，20 权限，`a11y=1`）。其包名构造（三英文词拼接）、泄露 AOSP 证书、AWS S3 引用与 4 项 DEX 原语（`inmemory_dex_loader`、`dynamic_dex_loader`、`virtual_display`、`webview_js_interface`）与两日后的 `Anubis` 样本**几乎镜像一致**，直接实证欧洲移动银行木马地下生态广泛共享同一家 **Crypter-as-a-Service（商业加密加壳服务）**。

## 3. 逆向与静态结构实证

- 跨家族共享商业加壳服务（CaaS）铁证：`TeaBot`（`a34c1e33`）与 `Anubis`（`b74b65f6`）同采用三词英文包名生成器、`InMemoryDexClassLoader` 内存解密壳与相同 `virtual_display` + `webview_js_interface` 框架。
- 评审委员会架构价值：印证**面向壳特征与统一行为原语（而非单一家族静态签名）的检测策略可以一举通杀共享同一加壳服务的多家族银行木马**。

## 4. 完整诱导与攻击链还原

短信诱导安装假 `DHL.apk` -> 诱开无障碍服务 -> 内存解密 `TeaBot` 核心载荷实施实时按键窃取、Google Authenticator 2FA 抓取与网银 WebView 覆盖。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-Overlay-Credential-Phishing`, `Android-InMemory-DEX-Loader`
- **诱导心理机制**：`dhl-parcel-tracking-smishing-lure`
- **对抗逃逸特征**：`inmemory-dex-classloader`, `shared-crypter-as-a-service`, `virtual-display-hidden-ops`, `leaked-aosp-testkey`
- **分层落地判定**：`SG` 针对 `DHL` 品牌冒用 + 三词随机包名 + `inmemory_dex_loader` + `a11y=1` 通杀壳化银行木马；`HSDR` 与 `page-tagger` 在运行期拦截网银覆盖与 2FA 截屏。
