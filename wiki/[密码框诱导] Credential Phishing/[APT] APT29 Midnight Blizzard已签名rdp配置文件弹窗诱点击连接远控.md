---
title: "[APT] APT29 Midnight Blizzard已签名rdp配置文件弹窗诱点击连接远控"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-51A"
category: "[密码框诱导] Credential Phishing"
is_apt: true
region: "欧美/100+机构"
date: "2024-10"
ui_self_check: "受害者在仿冒微软/AWS 邮件及 RDP 连接弹窗中，被“零信任合规检查”话术诱导点击连接至攻击者服务器。"
tags:
  - "Hop-51A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] APT29 Midnight Blizzard已签名rdp配置文件弹窗诱点击连接远控

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒微软/AWS 邮件及 RDP 连接弹窗中，被“零信任合规检查”话术诱导点击连接至攻击者服务器。

## 1. 事件摘要与核心载体
微软 2024 年 10 月披露 APT29 向逾 100 家政府与国防机构发送冒充微软的鱼叉邮件，附件为合法签名的 `.rdp` 配置文件，双击弹出 Windows 远程桌面连接框点击“连接”即把本地磁盘与凭证映射给攻击者。

## 2. 端侧交互行为链（4 阶段）
1. 收到冒充微软零信任检查的鱼叉邮件 → 2. 双击附件中已签名的 `.rdp` 配置文件 → 3. 在系统 RDP 弹窗点击“连接” → 4. 本地磁盘驱动器与剪贴板凭证直接暴露给远端服务器。

## 3. 权威披露原话与界面诱骗信号
> contained a signed Remote Desktop Protocol (RDP) configuration file that connected to an actor-controlled server

## 4. 3B Agent 端侧防御与检测要点
通过企业终端策略严格禁止运行外部邮件来源的 `.rdp` 文件或禁用 RDP 本地磁盘/凭据自动映射。

## 5. 权威一手信源
- [Microsoft Security Blog: Midnight Blizzard RDP Spear-Phishing](https://www.microsoft.com/en-us/security/blog/2024/10/29/midnight-blizzard-conducts-large-scale-spear-phishing-campaign-using-rdp-files/)
