---
title: "[事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "日本/全球"
date: "2026-10"
ui_self_check: "受害者在仿 DHL 等物流/支付核验页，被“配送异常/身份更新”话术诱导输入账密与信用卡安全码。"
tags:
  - "Hop-48B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿 DHL 等物流/支付核验页，被“配送异常/身份更新”话术诱导输入账密与信用卡安全码。

## 1. 事件摘要与核心载体
Proofpoint 2026 年 10 月披露长期瞄准日本的中文背景钓鱼套件 CoGUI（累计发起 1,081 场活动、启用 13,586 个域名），广泛仿冒 DHL、Amazon、Yamato 等 66 个品牌核验页窃取信用卡与安全码。

## 2. 端侧交互行为链（4 阶段）
1. 收到仿冒物流配送异常或账单邮件 → 2. 通过 CAPTCHA 验证过滤爬虫 → 3. 进入高仿 DHL/电商登录与核验表单 → 4. 提交信用卡号、有效期与安全码遭盗刷。

## 3. 权威披露原话与界面诱骗信号
> なりすまされたブランドの例には、Amazon、PayPay...DHL、ヤマト運輸があります。

## 4. 3B Agent 端侧防御与检测要点
对物流配送异常通知直接通过官方 App 查询运单，端侧对非官方域名索要信用卡 CVV 安全码页面拦截。

## 5. 权威一手信源
- [Proofpoint: Disruption Targets Major Chinese Phishing Kits (CoGUI)](https://www.proofpoint.com/jp/blog/threat-protection/disruption-targets-major-chinese-phishing-kits-japanese-focus)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202611_TelegramStealer_DHL_FramelessSpinnerUI_DefenderExcl_NgrokHeader_HTA_b9f0cb6a|Windows 2026-11 TelegramStealer（首次入库家族）德国 DHL 快递无边框转圈 UI 诱骗 DHL_Sendungsdokument.hta（Defender 排除 + curl ngrok 头实样）]]（`2026-11-28` | `Windows` | `b9f0cb6ad1d3`）
- [[samples/[sample] Windows_202512_MetaStealer_UPSBrandSpoof_ReadmePdfLNK_77422ac5|Windows 2025-12 MetaStealer 仿冒 UPS 物流域名双扩展名 LNK README.pdf.lnk（upsinfo2025.com + Edge 图标实样）]]（`77422ac543b9` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Android_TeaBot_DHL_InMemoryDex_VirtualDisplay_WebView_a34c1e33|Android TeaBot 仿 DHL 快递（20 权限无障碍 + 与 Anubis 共用内存 DEX 壳实证对照实样）]]（`a34c1e334e9d`，`Android`，永久落盘验证）
- [[samples/[sample] Android_Anubis_DHL_InMemoryDex_VirtualDisplay_WebView_b74b65f6|Android Anubis 仿 DHL 快递（19 权限无障碍 + 内存 DEX 加载 + 虚拟显示与 WebView 注入实样）]]（`b74b65f68641`，`Android`，永久落盘验证）
