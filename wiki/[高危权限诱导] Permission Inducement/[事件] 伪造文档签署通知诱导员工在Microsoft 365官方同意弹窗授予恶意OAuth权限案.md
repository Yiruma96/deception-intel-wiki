---
title: "[事件] 伪造文档签署通知诱导员工在Microsoft 365官方同意弹窗授予恶意OAuth权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-07"
hop: "Hop-77B"
ui_self_check: "企业员工在真实的微软云身份官方OAuth权限请求弹窗界面中，被紧急审阅签署商业文档的通知话术与伪装生产力应用名称诱导，点击接受按钮授予第三方应用邮箱读写权限。"
---

# [事件] 伪造文档签署通知诱导员工在Microsoft 365官方同意弹窗授予恶意OAuth权限案

## 0. §四.4 界面诱骗一句话自检
> 企业员工在真实的微软云身份官方OAuth权限请求弹窗界面中，被紧急审阅签署商业文档的通知话术与伪装生产力应用名称诱导，点击接受按钮授予第三方应用邮箱读写权限。

## 1. 事件摘要与核心载体
攻击者发送伪造的紧急文档审阅邮件，诱导员工在微软官方身份平台的OAuth权限请求弹窗点击接受按钮，无需窃取密码与多因素口令即可持久换取邮箱与云文档访问令牌。

## 2. 端侧交互行为链（4 阶段）
1. 注册伪装成办公文档生产力组件的恶意第三方云应用 → 2. 投递带有紧急审阅签署文档按钮的鱼叉钓鱼邮件 → 3. 跳转官方身份页弹出请求邮件与文件读写权限的授权框 → 4. 员工点击接受后攻击者获取访问令牌静默拉取企业邮件

## 3. 权威披露原话与界面诱骗信号
> The consent screen displays all permissions the app receives; and because the cloud services are legitimate, unsuspecting users accept the terms or hit 'enter,' which grants the malicious app those requested permissions.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应对未验证发布者拉起的官方OAuth高危邮件与文件读写授权弹窗给出醒目风险提示并联动管理员审批。

## 5. 权威一手信源
- [Microsoft delivers comprehensive solution to battle rise in consent phishing emails - Microsoft Security](https://www.microsoft.com/en-us/security/blog/2021/07/14/microsoft-delivers-comprehensive-solution-to-battle-rise-in-consent-phishing-emails/)
- [The Current Landscape of OAuth Attacks - Unit 42](https://unit42.paloaltonetworks.com/current-landscape-oauth-attacks/)
