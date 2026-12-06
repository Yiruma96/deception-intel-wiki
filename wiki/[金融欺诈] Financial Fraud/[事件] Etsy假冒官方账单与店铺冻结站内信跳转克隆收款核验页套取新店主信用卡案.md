---
title: "[事件] Etsy假冒官方账单与店铺冻结站内信跳转克隆收款核验页套取新店主信用卡案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "欧美 / 全球"
date: "2025-02"
hop: "Hop-70B"
ui_self_check: "Etsy新店主在缺少官方徽章的站内信或紧急账单邮件跳转的克隆验证网页中，被账户存在未结账单或首单收款待核验否则关店的话术催促，填写全名、账单地址与信用卡安全码导致卡片被盗刷。"
---

# [事件] Etsy假冒官方账单与店铺冻结站内信跳转克隆收款核验页套取新店主信用卡案

## 0. §四.4 界面诱骗一句话自检
> Etsy新店主在缺少官方徽章的站内信或紧急账单邮件跳转的克隆验证网页中，被账户存在未结账单或首单收款待核验否则关店的话术催促，填写全名、账单地址与信用卡安全码导致卡片被盗刷。

## 1. 事件摘要与核心载体
Malwarebytes披露针对Etsy卖家的虚假账单与店铺核验钓鱼战役，攻击者向新开店铺发送无官方From Etsy徽章的紧迫站内信或邮件，导向挂载Cloudflare验证的克隆核验页，诱骗卖家填入信用卡详情实施盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 冒充Etsy支持团队向新店主发送首单冻结或紧急账单核验消息 → 2. 诱导点击外部链接通过验证跳转至高仿Etsy账户核验表单 → 3. 页面以防止关店为由索要店主姓名、地址与信用卡完整卡密 → 4. 后台窃取卡片数据发起未授权大额消费或在黑市转售

## 3. 权威披露原话与界面诱骗信号
> Etsy never requires you to provide credit card information for identity verification outside of its standard, secure payment setup.

## 4. 3B Agent 端侧防御与检测要点
校验Etsy站内信是否具备官方From Etsy系统徽章，端侧浏览器对形似品牌前缀的新顶级域卡片采集页实施实时阻断。

## 5. 权威一手信源
- [Fake Etsy invoice scam tricks sellers into sharing credit card information - Malwarebytes](https://www.malwarebytes.com/blog/news/2025/02/fake-etsy-invoice-scam-tricks-sellers-into-sharing-credit-card-information)
- [How to Help Protect Yourself from Phishing Scams - Etsy Help](https://help.etsy.com/hc/en-us/articles/360000343128-How-to-Help-Protect-Yourself-from-Phishing-Scams)
