---
title: "[事件] 滥用DocuSign官方Envelopes API群发高仿大额发票穿透邮件网关"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "美国/全球企业"
date: "2024-11"
tactics: ["Defense Evasion", "Initial Access"]
tags:
  - "Hop-40B"
  - "RealWorldCase"
---

# [事件] 滥用DocuSign官方Envelopes API群发高仿大额发票穿透邮件网关

## 1. 事件摘要与核心载体
Wallarm 披露并获 HHS HC3 预警，攻击者直接注册付费 DocuSign 真实账户，定制冒充 Norton、PayPal 等知名品牌的发票模板，调用官方 `Envelopes API` 经 DocuSign 真实发信基础设施批量群发，不含恶意附件或钓鱼外链，完美通过 SPF/DKIM 与网关检测诱导财务电子签章付款。

## 2. 端侧交互行为链（4 阶段）
1. 注册合法付费 DocuSign 账户并定制高仿知名品牌发票与采购合同模板 → 2. 调用官方 Envelopes API 借真实 DocuSign 服务器群发邮件穿透全部反垃圾网关 → 3. 诱导企业财务或员工在真实官方页面完成电子签章确认 → 4. 利用已签单据催促电汇或引导回拨假客服实施进一步诈骗。

## 3. 权威披露原话与诱骗信号
> the threat actor uses the DocuSign Envelopes API to create and mass-distribute fake invoices that appear to have been sent by companies such as Norton and PayPal.

## 4. 3B Agent 端侧防御与检测要点
即使来自真实 DocuSign 官方域名的电子签发票亦不可盲目签署付款，须核对内部采购单号并与供应商通过既有渠道二次确认。

## 5. 权威一手信源
- [SC Media: DocuSign's API Used to Lure Victims into E-Signing Fake Invoices](https://www.scworld.com/news/docusigns-api-used-to-lure-victims-into-e-signing-fake-invoices)
- [The HIPAA Journal: Phishing Campaign Abuses DocuSign API](https://www.hipaajournal.com/phishing-docusign-fake-invoices/)
