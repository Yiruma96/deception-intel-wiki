---
title: "[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美/加拿大/韩国"
date: "2025-07"
tactics: ["Initial Access", "Privilege Escalation"]
tags:
  - "Hop-42A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构

## 1. 事件摘要与核心载体
ThreatFabric 与 Zscaler 2024–2025 年持续追踪 Anatsa（TeaBot）多波次重返 Google Play：先上架完全无害的 PDF 阅读器或清理工具积累数万下载量，随后通过热更新植入恶意滴管下载 Anatsa 核心载荷，滥用无障碍对逾 831 家银行与加密平台实施覆盖窃密与 DTO 盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 上架功能正常的 PDF 阅读器或手机清理工具通过商店审核并养量至数万下载 → 2. 推送恶意热更新将应用转化为滴管下载器 → 3. 诱导授予未知来源安装与无障碍服务权限落地 Anatsa 主载荷 → 4. 按设备应用列表拉取目标库实施覆盖钓鱼与端侧自动转账。

## 3. 权威披露原话与诱骗信号
> Once the application gains a substantial user base – often in the thousands or tens of thousands of downloads – an update is deployed, embedding malicious code into the app.

## 4. 3B Agent 端侧防御与检测要点
对文档阅读与清理类工具在版本更新后突然新增未知来源安装或无障碍权限请求的行为实施增量风险重评与高危拦截。

## 5. 权威一手信源
- [ThreatFabric: Anatsa Targets North America via Play Droppers](https://www.threatfabric.com/blogs/anatsa-targets-north-america-uses-proven-mobile-campaign-process)
- [Zscaler: Tracking Latest Updates of Anatsa](https://www.zscaler.com/jp/blogs/security-research/android-document-readers-and-deception-tracking-latest-updates-anatsa)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_TeaBot_PDF_AI_TextRecogniser_AMapPadding_A11y_9f2d916b|Android TeaBot 伪装工具应用 PDF AI: TEXT RECOGNISER（17 权限无障碍 + 高德定位 SDK 降噪伪装实样）]]（`9f2d916b1e0e`，`Android`，永久落盘验证）

- [`[sample] Anatsa_AndroidCoreOS_e6e4ae66.md`](./samples/%5Bsample%5D%20Anatsa_AndroidCoreOS_e6e4ae66.md) — 2024-01 实测样本（AOSP + NP Manager 南京双签名 + `res/xml/asclllservizio.xml` 空白描述 + 31 份淘宝/支付宝/芒果 TV 中文噪声配置文件）
- [[[sample] Anatsa_PDF8PermDropper_7231546e]] — 19.6 MB Play 商店型 Anatsa 一阶段释放器（`PDF Reader & Editor`，`moh.filemanagerrespdf`），Manifest 仅 **8 项权限、零无障碍与特殊组件**，表面具备真实 PDF 转换与加密码说明，DEX 却内埋 `dynamic_dex_loader`、`flag_secure_check`、`keyguard_pin_check` 与 `type_accessibility_overlay` 准备拉起二阶段银行木马。
- [[[sample] Anatsa_QRScannerBlackscreen_ddabe599]] — 伪装成 `QR Code Scanner: Add-on Recognizer`（`com.rmowa.wpamz`）的 Anatsa 变体，压低 `targetSdk=28` 并采用 `CN=np, L=南京, 江苏` 加固测试签，在仅 17 项权限内直接集成无障碍、`screen_brightness_zero` 黑屏、`mediaprojection_capture` 录屏与 `keyguard_pin_check`。
- [[[sample] Anatsa_VLCMediaPlayer_d65ae353]] — 冒充知名开源播放器 `VLC MediaPlayer`（包名 `donor.mutual.draft`，SDK 30，23 权限）的 Anatsa 样本，以通用伪造 `CN=Android` 证书签发，Manifest 注册无障碍服务并经 `dynamic_dex_loader` 加载真实远控载荷。
