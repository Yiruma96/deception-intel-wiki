---
title: "[事件] 伪造ServiceNow服务台工单与企业身份续期门户诱导员工输入单点登录与多因素码案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "欧美"
date: "2026-07"
hop: "Hop-77B"
ui_self_check: "企业员工在收到冒充IT服务台的短信及打开带有真人核验盾牌的克隆ServiceNow与单点登录门户界面中，被通行密钥或单点登录配置即将失效需立即更新的话术诱导，完成反向代理登录与多因素认证。"
---

# [事件] 伪造ServiceNow服务台工单与企业身份续期门户诱导员工输入单点登录与多因素码案

## 0. §四.4 界面诱骗一句话自检
> 企业员工在收到冒充IT服务台的短信及打开带有真人核验盾牌的克隆ServiceNow与单点登录门户界面中，被通行密钥或单点登录配置即将失效需立即更新的话术诱导，完成反向代理登录与多因素认证。

## 1. 事件摘要与核心载体
攻击团伙批量注册仿冒ServiceNow与企业服务台域名，结合电话短信催促员工紧急更新单点登录或通行密钥配置，引导通过人机验证挑战页进入多租户克隆门户窃取会话。

## 2. 端侧交互行为链（4 阶段）
1. 注册含ServiceNow或目标企业名的服务台仿冒域名 → 2. 致电或发短信谎称IT工单要求立即更新单点登录配置 → 3. 展示包装真人验证组件的动态品牌化克隆登录门户 → 4. 通过反向代理实时截获企业密码与多因素认证会话

## 3. 权威披露原话与界面诱骗信号
> The threat actors call or message a user's personal phone number, while claiming to be from the organization's IT help desk and urging them to immediately update their passkey, multi-factor authentication (MFA), or single sign-on (SSO) configuration to avoid access disruptions.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体识别私人手机短信跳转的仿冒服务台域名与动态品牌克隆模板，强制源绑定硬件密钥阻断代理劫持。

## 5. 权威一手信源
- [From a Fake IT Ticket to Scattered Spider: Inside a Com-Affiliated Vishing Campaign - Bridewell](https://www.bridewell.com/insights/blogs/detail/from-a-fake-it-ticket-to-scattered-spider-inside-a-com-affiliated-vishing-campaign)
- [Attackers Use Passkey Phishing to Hijack Microsoft Cloud Accounts - The Hacker News](https://thehackernews.com/2026/09/attackers-use-passkey-phishing-to.html)
