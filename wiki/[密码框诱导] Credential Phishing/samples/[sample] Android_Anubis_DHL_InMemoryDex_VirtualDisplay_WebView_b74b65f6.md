---
title: "Android Anubis 仿 DHL 快递（19 权限无障碍 + 内存 DEX 加载 + 虚拟显示与 WebView 注入实样）"
type: sample_analysis
track: 密码框诱导
platform: Android
family: "Anubis"
sha256: b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230
first_seen: "2021-05-25"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b74b65f68641feb4\\b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.zip"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 4,764,364 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b74b65f68641feb4/b74b65f68641feb46d22fddb595fff57cba53f5e3d4d780f4b1bf9b2682a9230.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 4,764,364 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, QUERY_ALL_PACKAGES, READ_SMS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 4,764,364 字节），packer_hits 为空，AndroidManifest 声明 26 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, QUERY_ALL_PACKAGES, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW；内嵌 HTML/JS 资产 15 份。
<!-- CLAUDE_AUDIT_END -->
