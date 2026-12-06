---
title: "[事件] 滥用Atlassian Jira与Confluence真实通知推送待办任务链接窃取单点登录凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2026-02"
hop: "Hop-77B"
ui_self_check: "研发与管理人员在真实Atlassian项目通知邮件引导打开的文档预览与克隆单点登录框中，被待处理项目任务需登录查阅的话术诱导，输入企业域账号与密码。"
---

# [事件] 滥用Atlassian Jira与Confluence真实通知推送待办任务链接窃取单点登录凭据案

## 0. §四.4 界面诱骗一句话自检
> 研发与管理人员在真实Atlassian项目通知邮件引导打开的文档预览与克隆单点登录框中，被待处理项目任务需登录查阅的话术诱导，输入企业域账号与密码。

## 1. 事件摘要与核心载体
攻击者滥用真实Atlassian实例的邀请与评论功能发送带合法邮件签名的项目任务通知，绕过邮件网关后诱导员工点击外链并在克隆微软及企业单点登录框输入核心凭据。

## 2. 端侧交互行为链（4 阶段）
1. 利用合法项目管理实例内置通知功能向目标发送任务邮件 → 2. 借官方邮件服务器数字签名绕过企业邮件安全网关 → 3. 以待办项目文档预览界面诱导员工点击查阅按钮 → 4. 跳转克隆企业单点登录框窃取研发与管理人员凭据

## 3. 权威披露原话与界面诱骗信号
> However, the link in the email takes the user to a spoofed site that looks exactly like a Microsoft or corporate login page.

## 4. 3B Agent 端侧防御与检测要点
对来自受信协作项目管理通知的二次跳转链接实施实时视觉与域名比对，阻断其向克隆企业单点登录页提交密码。

## 5. 权威一手信源
- [Threat Actors Abuse Atlassian, Bypass Multiple Secure Email Gateways - Cofense](https://cofense.com/blog/threat-actors-abuse-atlassian-bypass-multiple-secure-email-gateways-segs/)
- [Spam campaign abuses Atlassian Jira, targets government and corporate entities - Gurucul](https://gurucul.com/latest-threats/spam-campaign-abuses-atlassian-jira-targets-government-and-corporate-entities/)
