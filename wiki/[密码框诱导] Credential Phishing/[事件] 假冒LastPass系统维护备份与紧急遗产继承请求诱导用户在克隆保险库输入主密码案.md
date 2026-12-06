---
title: "[事件] 假冒LastPass系统维护备份与紧急遗产继承请求诱导用户在克隆保险库输入主密码案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2026-01"
hop: "Hop-72A"
ui_self_check: "受害者在收到伪造LastPass官方维护备份提醒或虚假死亡证明遗产继承开启通知邮件并配合假客服来电催促后，点击取消或备份链接并在高仿LastPass登录界面中输入核心主密码，导致全量托管凭据与加密资产失窃。"
---

# [事件] 假冒LastPass系统维护备份与紧急遗产继承请求诱导用户在克隆保险库输入主密码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在收到伪造LastPass官方维护备份提醒或虚假死亡证明遗产继承开启通知邮件并配合假客服来电催促后，点击取消或备份链接并在高仿LastPass登录界面中输入核心主密码，导致全量托管凭据与加密资产失窃。

## 1. 事件摘要与核心载体
LastPass威胁情报团队连续通报多轮高危社交工程钓鱼：攻击者伪造“24小时内维护需备份密码库”或“家属上传死亡证明发起遗产访问请求（若您未去世请立即取消）”紧急邮件并叠加假客服语音电话施压，诱导用户在克隆网页输入Master Password。

## 2. 端侧交互行为链（4 阶段）
1. 发送伪造系统维护限时备份或紧急遗产继承申请开启的恐慌性钓鱼邮件 → 2. 配合假冒LastPass安全专员致电施压催促点击邮件内专属链接处理 → 3. 跳转托管于云存储重定向的高仿LastPass恢复与备份登录面板 → 4. 诱骗用户输入核心主密码（Master Password）一次性解密盗走全库凭据与钱包

## 3. 权威披露原话与界面诱骗信号
> These phishing emails are being sent from several email addresses with various subject lines claiming that LastPass is about to conduct maintenance and urging users to backup their vaults in the next 24 hours.

## 4. 3B Agent 端侧防御与检测要点
密码管理器官方绝不会索要主密码或要求通过外部链接备份密码库，端侧浏览器插件应实时识别并硬阻断在非官方域名输入与主密码哈希匹配的口令。

## 5. 权威一手信源
- [New Phishing Campaign Targeting LastPass Customers (Jan 2026) - LastPass Blog](https://blog.lastpass.com/posts/new-phishing-campaign-targeting-lastpass-customers)
- [Possible CryptoChameleon Social Engineering Campaign Targeting LastPass Customers - LastPass Blog](https://blog.lastpass.com/posts/possible-cryptochameleon-social-engineering-campaign-targeting-lastpass-customers-and-more)
