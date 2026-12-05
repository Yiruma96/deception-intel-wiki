---
title: "[事件] 意大利CERT-AgID警示仿冒PagoPA政务支付平台交通罚单催缴网页窃取信用卡"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "意大利"
date: "2025-04"
ui_self_check: "受害者在邮件或短信打开的高仿意大利国家级政务支付平台PagoPA违章罚款缴纳网页界面，被逼真案卷编号与“逾期翻倍处罚”话术诱导，在假安全收银台输入完整信用卡号与验证码。"
tags:
  - "Hop-55A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 意大利CERT-AgID警示仿冒PagoPA政务支付平台交通罚单催缴网页窃取信用卡

## 0. §四.4 界面诱骗一句话自检
> 受害者在邮件或短信打开的高仿意大利国家级政务支付平台PagoPA违章罚款缴纳网页界面，被逼真案卷编号与“逾期翻倍处罚”话术诱导，在假安全收银台输入完整信用卡号与验证码。

## 1. 事件摘要与核心载体
意大利国家计算机应急响应中心（CERT-AgID）2025 年 4 月通报大规模扩张的 PagoPA 主题钓鱼浪潮：攻击者群发带有逼真案卷号、违章金额与紧迫截止期的未缴道路交通罚款催告通知，导流至像素级复刻意大利公共行政支付平台 PagoPA 的恶意收银台，诱骗市民输入信用卡号、有效期、CVV 与动态码盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 经邮件与短信群发带逼真案卷号与紧迫期限的未缴交通违章罚单通知 → 2. 点击在线缴款按钮进入高仿意大利国家级政务支付平台 PagoPA 界面 → 3. 页面展示违章明细与安全支付徽标，催促立即填入信用卡信息完成清缴 → 4. 实时窃取持卡人卡密与 3DS 验证码实施盗刷。

## 3. 权威披露原话与界面诱骗信号
> I messaggi si presentano come solleciti di pagamento relativi a presunte sanzioni stradali non saldate... indurre la vittima a inserire gli estremi della propria carta di credito su un sito web malevolo, spacciato per PagoPA.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器核验意大利政务缴费网关真实域名 `pagopa.gov.it`，拦截外部新注册域名伪装政务违章收银台采集银行卡 CVV 与 OTP。

## 5. 权威一手信源
- [意大利 CERT-AgID: Campagne di Phishing a tema PagoPA False Sanzioni Stradali](https://cert-agid.gov.it/news/campagne-di-phishing-a-tema-pagopa-false-sanzioni-stradali/)
