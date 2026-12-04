---
title: "[APT] Midnight Blizzard APT29密码喷洒突破旧测试租户与大规模签名RDP钓鱼"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-38B"
category: "[密码框诱导] Credential Phishing"
is_apt: true
region: "欧美/100+机构"
date: "2024-10"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-38B"
  - "APT"
---

# [APT] Midnight Blizzard APT29密码喷洒突破旧测试租户与大规模签名RDP钓鱼

## 1. 事件摘要与核心载体
微软 2024 年 1 月与 10 月连续披露俄罗斯 SVR 关联组织 Midnight Blizzard（APT29）：先通过密码喷洒突破无 MFA 的旧测试租户借高权 OAuth 应用读取高管邮件，随后转向冒充微软向超 100 家政企与科研机构群发已签名 `.rdp` 配置文件鱼叉邮件，借资源重定向窃取本地文件与凭证。

## 2. 端侧交互行为链（4 阶段）
1. 密码喷洒突破遗留无 MFA 测试账号，或冒充云厂商发送含已签名 `.rdp` 文件的鱼叉邮件 → 2. 诱导受害者连接攻击者控制的远程桌面服务器 → 3. 借助高权 OAuth 应用或 RDP 驱动器/剪贴板重定向访问邮箱与本机文件 → 4. 持续外泄高管邮件与机密附件。

## 3. 权威披露原话与诱骗信号
> The spear-phishing emails in this campaign were sent to thousands of targets in over 100 organizations and contained a signed Remote Desktop Protocol (RDP) configuration file that connected to an actor-controlled server.

## 4. 3B Agent 端侧防御与检测要点
彻底清理无 MFA 的遗留测试租户，并在企业终端通过组策略阻断外部不可信 `.rdp` 文件直接发起本地磁盘与剪贴板映射重定向。

## 5. 权威一手信源
- [MSRC Blog: Midnight Blizzard Corporate Email Attack](https://www.microsoft.com/en-us/msrc/blog/2024/01/microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard)
- [Microsoft Security Blog: Midnight Blizzard RDP Spear-Phishing](https://www.microsoft.com/en-us/security/blog/2024/10/29/midnight-blizzard-conducts-large-scale-spear-phishing-campaign-using-rdp-files/)
