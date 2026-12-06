---
title: "[事件] 攻击者滥用PandaDoc与Dropbox电子签章通知投递空白诱饵合同跳转克隆登录窗窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2025-03"
hop: "Hop-72A"
ui_self_check: "受害者在PandaDoc电子签章空白预览页被文档渲染异常请点击或复制备用云盘链接审阅合同的话术诱导，通过人机验证后在克隆微软登录窗输入企业邮箱凭据。"
---

# [事件] 攻击者滥用PandaDoc与Dropbox电子签章通知投递空白诱饵合同跳转克隆登录窗窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在PandaDoc电子签章空白预览页被文档渲染异常请点击或复制备用云盘链接审阅合同的话术诱导，通过人机验证后在克隆微软登录窗输入企业邮箱凭据。

## 1. 事件摘要与核心载体
攻击者滥用通过SPF/DKIM校验的PandaDoc真实电子签章通知下发空白诱饵合同，借口页面渲染异常引导审阅者访问备用Dropbox链接，经Turnstile人机验证过滤沙箱后重定向至克隆登录窗窃取企业邮箱凭据。

## 2. 端侧交互行为链（4 阶段）
1. 利用PandaDoc真实发信基础设施投递电子合同待签署通知 → 2. 打开故意留白的签章预览页以渲染失败引导访问备用Dropbox链接 → 3. 经云盘落地页与Turnstile人机验证拦截自动化爬虫沙箱 → 4. 重定向至高仿企业邮箱登录窗骗取审阅者输入账号与密码

## 3. 权威披露原话与界面诱骗信号
> The Dropbox link leads to a Cloudflare Turnstile, which then redirects the target to a Microsoft-branded phishing login page to harvest credentials.

## 4. 3B Agent 端侧防御与检测要点
打破对合法电子签章发信域名的无条件豁免，端侧浏览器监控电子签章预览页二次外跳云盘并最终落向第三方非官方SSO密码框的链路。

## 5. 权威一手信源
- [Threat Actors Leverage PandaDoc and Dropbox to Deliver Decoy File and Phish for Microsoft Credentials - Abnormal AI](https://abnormal.ai/threat-intelligence/digest/pandadoc-dropbox-decoy-phishing-microsoft-credentials)
