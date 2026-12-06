---
title: "[APT] Void Blizzard伪造欧洲防务与北约会议邀请引导目标在克隆登录框输入凭据案"
schema_version: "2.3"
entry_type: "APT"
category: "[密码框诱导] Credential Phishing"
region: "欧洲与北美（北约成员国及乌克兰）"
date: "2025-05"
hop: "Hop-70A"
ui_self_check: "受害者在伪造的欧洲防务安全峰会邀请函文档及随后跳转的高仿Microsoft 365或Proton登录框界面，被参会注册核验身份的话术诱导手动输入账号密码并完成多要素认证，导致企业会话令牌被中间人代理实时劫持。"
---

# [APT] Void Blizzard伪造欧洲防务与北约会议邀请引导目标在克隆登录框输入凭据案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪造的欧洲防务安全峰会邀请函文档及随后跳转的高仿Microsoft 365或Proton登录框界面，被参会注册核验身份的话术诱导手动输入账号密码并完成多要素认证，导致企业会话令牌被中间人代理实时劫持。

## 1. 事件摘要与核心载体
俄罗斯关联APT组织Void Blizzard（Laundry Bear）冒充欧洲防务与安全峰会主办方投递内嵌二维码邀请函的钓鱼邮件，引导防务与政务目标跳转Evilginx搭建的高仿Microsoft Entra或加密邮箱登录框，实时截获密码与会话Cookie。

## 2. 端侧交互行为链（4 阶段）
1. 冒充欧洲防务峰会主办方发送内嵌二维码的PDF会议邀请函邮件 → 2. 终端浏览器跳转呈现高仿Microsoft Entra或加密邮箱单点登录框 → 3. 以查看会议议程核验身份话术诱导用户输入账号密码与多要素验证码 → 4. 反向代理框架实时截取认证令牌并持久导出目标企业云邮箱数据

## 3. 权威披露原话与界面诱骗信号
> In this campaign, the threat actor posed as an organizer from the European Defense and Security Summit and sent emails containing messages with a PDF attachment that lured targets with a fake invitation to the Summit.

## 4. 3B Agent 端侧防御与检测要点
强制启用绑定域名的FIDO2硬件安全密钥阻断Evilginx反向代理会话劫持，并对外部PDF内嵌二维码跳转的新注册域名实施终端隔离。

## 5. 权威一手信源
- [New Russia-affiliated actor Void Blizzard targets critical sectors for espionage | Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2025/05/27/new-russia-affiliated-actor-void-blizzard-targets-critical-sectors-for-espionage/)
- [Russian State-Supported Cyber Actors Conduct Phishing Campaign Targeting Users of Zimbra Collaboration Suite | CISA](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-204a)
