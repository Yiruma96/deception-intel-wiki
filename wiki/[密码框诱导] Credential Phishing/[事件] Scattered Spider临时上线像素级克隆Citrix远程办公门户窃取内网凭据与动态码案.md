---
title: "[事件] Scattered Spider临时上线像素级克隆Citrix远程办公门户窃取内网凭据与动态码案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "欧美"
date: "2026-07"
hop: "Hop-77B"
ui_self_check: "企业员工在像素级克隆的Citrix远程办公单点登录与多因素验证网页中，被冒充内部支持人员的紧急系统验证话术诱导，输入内网账号密码及双因素验证码。"
---

# [事件] Scattered Spider临时上线像素级克隆Citrix远程办公门户窃取内网凭据与动态码案

## 0. §四.4 界面诱骗一句话自检
> 企业员工在像素级克隆的Citrix远程办公单点登录与多因素验证网页中，被冒充内部支持人员的紧急系统验证话术诱导，输入内网账号密码及双因素验证码。

## 1. 事件摘要与核心载体
攻击者结合短信与语音社工，在联系员工前临时上线像素级克隆的Citrix远程接入单点登录页，诱骗员工输入域账号密码与双因素动态码以实时劫持企业内网会话。

## 2. 端侧交互行为链（4 阶段）
1. 注册含目标企业名称的仿冒远程接入域名并部署克隆模板 → 2. 致电或发信联系员工谎称远程办公环境需紧急核验 → 3. 诱导员工在克隆Citrix登录框及次级页面提交密码与动态码 → 4. 实时夺取内网会话后下线钓鱼站点逃避追踪

## 3. 权威披露原话与界面诱骗信号
> Impersonated login pages from Microsoft, Citrix, Google and other identity providers such as OneLogin have also been observed to be used.

## 4. 3B Agent 端侧防御与检测要点
在浏览器端推行源绑定硬件通行密钥并校验远程接入网关证书源站，阻断非官方域名的单点登录凭据提交。

## 5. 权威一手信源
- [Connecting Scattered Spider: Defining A Cybercrime Collective Through Shared TTPs - Group-IB](https://www.group-ib.com/blog/connecting-scattered-spider/)
- [UNC3944 Leverages SMS Phishing Campaigns for SIM Swapping and Ransomware - Google Cloud](https://cloud.google.com/blog/topics/threat-intelligence/unc3944-sms-phishing-sim-swapping-ransomware)
