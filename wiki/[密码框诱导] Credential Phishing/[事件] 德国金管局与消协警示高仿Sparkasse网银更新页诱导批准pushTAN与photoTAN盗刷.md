---
title: "[事件] 德国金管局与消协警示高仿Sparkasse网银更新页诱导批准pushTAN与photoTAN盗刷"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "德国"
date: "2026-10"
ui_self_check: "受害储户在高仿Sparkasse或Volksbank网银安全延期网页及手机pushTAN应用界面，被“TAN认证即将停用须立即在线重认证”话术诱导输入PIN码并在手机端点击Freigabe放行新设备绑定。"
tags:
  - "Hop-55A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 德国金管局与消协警示高仿Sparkasse网银更新页诱导批准pushTAN与photoTAN盗刷

## 0. §四.4 界面诱骗一句话自检
> 受害储户在高仿Sparkasse或Volksbank网银安全延期网页及手机pushTAN应用界面，被“TAN认证即将停用须立即在线重认证”话术诱导输入PIN码并在手机端点击Freigabe放行新设备绑定。

## 1. 事件摘要与核心载体
德国联邦金融监管局（BaFin）、BSI 与德国消费者中心密集通报针对储蓄银行（Sparkasse）及合作银行储户的 TAN 劫持浪潮：群发“S-pushTAN / photoTAN 即将停用”短信或二维码信函导流高仿分行登录页，骗得网银 PIN 后后台触发新设备注册或 SEPA 实时转账，同步诱导储户在手机端点击 pushTAN 确认。

## 2. 端侧交互行为链（4 阶段）
1. 发送伪造 Sparkasse/Volksbank 紧急通知声称 pushTAN 或 photoTAN 当日失效冻结 → 2. 跳转高仿红/蓝品牌分行检索与 Online-Banking PIN 登录表单 → 3. 页面显示“正在同步证书，请在手机 pushTAN 应用点击 Freigabe 或扫描 PhotoTAN 续期” → 4. 储户盲目点击批准使攻击者完成新终端接管与实时大额转账。

## 3. 权威披露原话与界面诱骗信号
> Darin fordern Kriminelle die Empfängerinnen und Empfänger auf, ihre PIN und TAN fürs Onlinebanking preiszugeben.

## 4. 3B Agent 端侧防御与检测要点
SG 监测“非银行域名输入网银 PIN → 短时内切入 S-pushTAN/SecureGo 令牌 App 点击确认”跨进程链，解析推送文本含“新设备注册”时强弹窗警告。

## 5. 权威一手信源
- [德国金管局 BaFin: Datendiebstahl durch Phishing Schutzhinweise](https://www.bafin.de/DE/verbraucherinnen-verbraucher/themen-finanzprodukte/finanzbetrug-erkennen/datendiebstahl/datendiebstahl.html)
- [德国消费者中心 Verbraucherzentrale: Sparkasse pushTAN & photoTAN Fake-SMS](https://www.verbraucherzentrale.de/wissen/digitale-welt/mobilfunk-und-festnetz/fakesms-zu-onlinebanking-steuerbescheiden-und-gerichtsverfahren-67038)
