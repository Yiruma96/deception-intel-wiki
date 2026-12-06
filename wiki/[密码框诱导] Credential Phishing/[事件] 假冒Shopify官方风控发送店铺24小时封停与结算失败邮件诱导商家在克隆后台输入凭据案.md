---
title: "[事件] 假冒Shopify官方风控发送店铺24小时封停与结算失败邮件诱导商家在克隆后台输入凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2024-10"
hop: "Hop-79B"
ui_self_check: "跨境电商卖家在收到伪造的24小时内永久封停店铺或货款结算失败紧急通知后在高仿Shopify商户管理登录页面被诱导提交店铺主账号密码及收款银行信息。"
---

# [事件] 假冒Shopify官方风控发送店铺24小时封停与结算失败邮件诱导商家在克隆后台输入凭据案

## 0. §四.4 界面诱骗一句话自检
> 跨境电商卖家在收到伪造的24小时内永久封停店铺或货款结算失败紧急通知后在高仿Shopify商户管理登录页面被诱导提交店铺主账号密码及收款银行信息。

## 1. 事件摘要与核心载体
攻击者冒充Shopify官方合规与财务团队向跨境商家发送店铺即将封停、版权违规或货款入账失败的限时24小时紧急邮件，诱导卖家点击核验链接进入克隆商户登录页输入店铺地址、主账号密码与结算账户信息。

## 2. 端侧交互行为链（4 阶段）
1. 冒充平台官方风控发送店铺冻结或结算失败的24小时倒计时邮件 → 2. 制造经营中断恐慌诱导商家点击立即核验按钮跳转外部站点 → 3. 展示像素级克隆的Shopify商户后台登录框与结算核对页 → 4. 窃取商家主账号登录凭据及银行结算信息后重定向至真官网

## 3. 权威披露原话与界面诱骗信号
> led to a fake Shopify-branded login page

## 4. 3B Agent 端侧防御与检测要点
在端侧浏览器实时校验电商管理后台登录表单的证书归属与官方域名后缀，启用防钓鱼硬件安全密钥阻断主账号密码与结算信息外泄。

## 5. 权威一手信源
- [Shopify Help Center - Protecting against phishing vishing and smishing](https://help.shopify.com/en/manual/privacy-and-security/account-security/phishing)
- [MailGuard - Phishing email purporting to be from Shopify](https://www.mailguard.com.au/blog/scam-alert-phishing-email-purporting-to-be-from-shopify-claims-your-payout-couldnt-be-deposited)
