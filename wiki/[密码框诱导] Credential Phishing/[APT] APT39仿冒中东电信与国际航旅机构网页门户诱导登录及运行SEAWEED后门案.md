---
title: "[APT] APT39仿冒中东电信与国际航旅机构网页门户诱导登录及运行SEAWEED后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[密码框诱导] Credential Phishing"
region: "中东与全球电信航旅业"
date: "2019-01"
hop: "Hop-78B"
ui_self_check: "电信与航空差旅企业在高度仿冒合作机构与企业网页邮箱的登录门户界面中，受业务通知邮件话术诱导输入域账号密码或下载运行伪装附件，导致邮箱失守与后门驻留。"
---

# [APT] APT39仿冒中东电信与国际航旅机构网页门户诱导登录及运行SEAWEED后门案

## 0. §四.4 界面诱骗一句话自检
> 电信与航空差旅企业在高度仿冒合作机构与企业网页邮箱的登录门户界面中，受业务通知邮件话术诱导输入域账号密码或下载运行伪装附件，导致邮箱失守与后门驻留。

## 1. 事件摘要与核心载体
伊朗关联间谍组织针对电信运营商、国际航司与差旅平台批量注册仿冒网页门户并发送鱼叉邮件，诱导员工在克隆登录框输入企业凭据或下载运行伪装载荷部署后门。

## 2. 端侧交互行为链（4 阶段）
1. 注册仿冒目标关联电信、航司与企业网页邮箱的钓鱼域名 → 2. 投递鱼叉邮件引导目标访问克隆登录门户或下载附件 → 3. 诱骗员工输入域凭据或手动打开伪装业务文档载荷 → 4. 部署定制后门长期窃取通信记录与国际旅客出行数据

## 3. 权威披露原话与界面诱骗信号
> APT39 frequently registers and leverages domains that masquerade as legitimate web services and organizations that are relevant to the intended target.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体实时比对网页邮箱登录框视觉特征与企业真实证书源站，阻断跨域凭据提交与可疑载荷执行。

## 5. 权威一手信源
- [APT39: An Iranian Cyber Espionage Group Focused on Personal Information - Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/apt39-iranian-cyber-espionage-group-focused-on-personal-information)
