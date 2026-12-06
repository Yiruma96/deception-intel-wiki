---
title: "[事件] Scattered Lapsus$ Hunters针对企业客服台架设克隆Zendesk单点登录门户窃取后台会话案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "美国与英国"
date: "2025-11"
hop: "Hop-72A"
ui_self_check: "企业客服与支持工程师在镶嵌本企业品牌名的仿冒Zendesk单点登录门户界面中，被紧急工单处理与系统密码核验话术诱导，输入企业SSO凭据与多因素认证码。"
---

# [事件] Scattered Lapsus$ Hunters针对企业客服台架设克隆Zendesk单点登录门户窃取后台会话案

## 0. §四.4 界面诱骗一句话自检
> 企业客服与支持工程师在镶嵌本企业品牌名的仿冒Zendesk单点登录门户界面中，被紧急工单处理与系统密码核验话术诱导，输入企业SSO凭据与多因素认证码。

## 1. 事件摘要与核心载体
ReliaQuest披露Scattered Lapsus$ Hunters团伙批量抢注40余个拼接目标企业名与Zendesk关键词的近似域名，部署Evilginx反向代理SSO登录框，通过提交内嵌钓鱼链接的虚假工单诱导客服人员登录，窃取客服后台高权限会话。

## 2. 端侧交互行为链（4 阶段）
1. 批量抢注拼接目标企业品牌的近似Zendesk域名并隐藏在云代理后方 → 2. 向目标客服台提交伪装紧急系统问题或权限核验的工单与链接 → 3. 诱导客服代表点击工单外链进入高仿企业Zendesk单点登录门户 → 4. 借反向代理窃取高权限会话令牌导出全量客户PII并横向渗透

## 3. 权威披露原话与界面诱骗信号
> organizations should treat these platforms as critical infrastructure and implement robust security measures to counter multipronged attacks.

## 4. 3B Agent 端侧防御与检测要点
严格隔离客服工单渲染沙箱禁止直接点击未知外部链接，并为Zendesk等客户支持平台强制绑定FIDO2硬件密钥。

## 5. 权威一手信源
- [Is Zendesk Scattered Lapsus$ Hunters' Latest Campaign Target? - ReliaQuest](https://reliaquest.com/blog/zendesk-scattered-lapsus-hunters-latest-target/)
- [Scattered Lapsus$ Hunters Take Aim At Zendesk Users - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/scattered-lapsus-hunters-zendesk/)
