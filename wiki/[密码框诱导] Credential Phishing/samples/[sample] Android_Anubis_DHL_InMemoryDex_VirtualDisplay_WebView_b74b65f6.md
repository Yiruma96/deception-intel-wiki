---
title: "Android Anubis 仿 DHL 快递（19 权限无障碍 + 内存 DEX 加载 + 虚拟显示与 WebView 注入实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Android"
family: "Anubis"
sha256: "b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230"
first_seen: "2021-05-25"
source_pool: "live_malwarebazaar"
parent_event: "[事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b74b65f68641feb4\b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.zip"
attack_surface: ["Android-Accessibility-Abuse", "Android-Overlay-Credential-Phishing", "Android-InMemory-DEX-Loader"]
coercion_mechanisms: ["dhl-parcel-tracking-smishing-lure"]
evasion_techniques: ["inmemory-dex-classloader", "virtual-display-hidden-ops", "webview-js-interface-phishing", "leaked-aosp-testkey"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Android Anubis 仿 DHL 快递（19 权限无障碍 + 内存 DEX 加载 + 虚拟显示与 WebView 注入实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230` |
| **原始交付文件名 / 归档** | `DHL768.apk` |
| **归属家族 / 赛道** | `Anubis` / **密码框诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2021-05-25`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `4,293,343` 字节 |
| **本地落盘路径（永久留存）** | [b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b74b65f68641feb4/b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.apk) |
| **本地归档路径** | [b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.zip) |
| **父级事件档案** | [[[事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密]] |

## 2. 核心发现摘要

经典银行木马 **`Anubis`** 借国际快递巨头 **`DHL`** 短信投递的实样（`pkg=cake.ice.reform`——三词随机英文词典包名，19 权限，`a11y=1`）。该样本同时结合 **`inmemory_dex_loader`、`dynamic_dex_loader`、`virtual_display` 与 `webview_js_interface`** 四大高级原语，在不落地二阶段 DEX 文件的情况下于内存直接解密加载银行覆盖层引擎并支持隐藏虚拟屏后台操控。

## 3. 逆向与静态结构实证

- 内存无文件加载 + 虚拟屏隐蔽操作：DEX 命中 `inmemory_dex_loader`、`dynamic_dex_loader`、`virtual_display` 与 `webview_js_interface`，并含 AWS S3 托管配置引用（`acs.amazonaws.com`）。
- 三词词典随机包名：`cake.ice.reform` 与同周 `TeaBot DHL`（`subject.exhaust.play` `a34c1e33`）呈现高度一致的三英文单词包名生成器指纹与泄露 AOSP 签名。

## 4. 完整诱导与攻击链还原

以“DHL 包裹清关异常”短信诱导侧载安装 `DHL.apk` -> 诱导开启无障碍服务 -> 内存加载银行覆盖层 DEX 在用户网银/支付 App 上弹出高仿 WebView 登录页窃取卡密与 OTP。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-Overlay-Credential-Phishing`, `Android-InMemory-DEX-Loader`
- **诱导心理机制**：`dhl-parcel-tracking-smishing-lure`
- **对抗逃逸特征**：`inmemory-dex-classloader`, `virtual-display-hidden-ops`, `webview-js-interface-phishing`, `leaked-aosp-testkey`
- **分层落地判定**：`SG` 识别 `DHL` 头部物流品牌与随机词典包名 `cake.ice.reform` + AOSP 证书 + `inmemory_dex_loader` + `a11y=1`；`HSDR` 阻断内存加载未知 DEX 并创建隐藏 `VirtualDisplay`；`page-tagger` 识别快递/网银覆盖页。
