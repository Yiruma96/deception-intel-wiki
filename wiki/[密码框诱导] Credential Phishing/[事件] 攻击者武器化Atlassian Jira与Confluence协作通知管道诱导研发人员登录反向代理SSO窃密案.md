---
title: "[事件] 攻击者武器化Atlassian Jira与Confluence协作通知管道诱导研发人员登录反向代理SSO窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2026-04"
hop: "Hop-72A"
ui_self_check: "研发人员在打开Jira真实通知邮件导向的机密工单或Confluence共享文档过渡页时，被仅限授权人员查看需验证企业身份的话术诱导，在反向代理单点登录页输入企业密码与多因素验证码。"
---

# [事件] 攻击者武器化Atlassian Jira与Confluence协作通知管道诱导研发人员登录反向代理SSO窃密案

## 0. §四.4 界面诱骗一句话自检
> 研发人员在打开Jira真实通知邮件导向的机密工单或Confluence共享文档过渡页时，被仅限授权人员查看需验证企业身份的话术诱导，在反向代理单点登录页输入企业密码与多因素验证码。

## 1. 事件摘要与核心载体
Cisco Talos与Abnormal披露攻击者注册免费Atlassian实例武器化Jira与Confluence官方邮件通知管道，向目标研发人员发送工单提及或文档审批提醒，诱导点击过渡页内的身份核验按钮跳转AiTM反向代理面板窃取企业SSO会话。

## 2. 端侧交互行为链（4 阶段）
1. 注册合法SaaS实例利用Jira官方邮件管道下发工单提及与文档审批通知 → 2. 诱导研发人员打开写有受保护机密文档提示的Confluence过渡页 → 3. 点击验证身份按钮跳转中间人反向代理单点登录面板 → 4. 实时中继输入的企业SSO密码与多因素认证码劫持研发会话

## 3. 权威披露原话与界面诱骗信号
> These emails are transmitted using the legitimate mail delivery infrastructure associated with GitHub and Jira, minimizing the likelihood that they will be blocked in transit

## 4. 3B Agent 端侧防御与检测要点
禁用跨IdP弱验证登录并为研发人员强制配置FIDO2硬件密钥，端侧浏览器对SaaS协作页面外跳未知域名的SSO登录窗实施强阻断。

## 5. 权威一手信源
- [The Trojan horse of cybercrime: Weaponizing SaaS notification pipelines - Cisco Talos](https://blog.talosintelligence.com/weaponizing-saas-notification-pipelines/)
- [Credential Phishing Attack Hosted on Atlassian Confluence - Abnormal AI](https://abnormal.ai/blog/attack-phishing-atlassian-confluence)
