---
title: "[事件] SIM Swapping运营商换卡社工劫持高管与加密持有者短信验证码"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "欧美/全球"
date: "2025-11"
tactics: ["Credential Access", "Impact"]
tags:
  - "Hop-40B"
  - "RealWorldCase"
---

# [事件] SIM Swapping运营商换卡社工劫持高管与加密持有者短信验证码

## 1. 事件摘要与核心载体
CISA 移动通信最佳实践指南（2025 年 11 月）与 Mandiant 披露，SIM 换卡劫持虽总案量收敛（FBI IC3 2024 年 982 起损失 2,598 万美元、2025 年 971 起损失 1,737 万美元，但英国 Cifas 2024 年暴增 1,055%），单案杠杆极高，UNC3944 等团伙常借此劫持高管手机短信 OTP 突破关键账号。

## 2. 端侧交互行为链（4 阶段）
1. 收集高管或加密持有者个人信息及运营商账号资料 → 2. 冒充受害者诱骗或收买运营商客服将手机号迁移至攻击者 SIM/eSIM → 3. 受害者手机突然无服务断网，所有来电与短信验证码被攻击者接管 → 4. 批量触发云身份、邮箱与金融账户短信重置并瞬间转走资产。

## 3. 权威披露原话与诱骗信号
> Add a PIN and MFA to a mobile carrier account to reduce the risk of SIM-swapping techniques.

## 4. 3B Agent 端侧防御与检测要点
为运营商账号设置高强度独立 PIN 码与携号转网锁，关键企业与金融账号彻底停用短信 OTP 改用硬件密钥或独立认证器。

## 5. 权威一手信源
- [CISA: Mobile Communications Best Practice Guidance v2.0 (PDF)](https://www.cisa.gov/sites/default/files/2025-12/guidance-mobile-communications-best-practices_508c.pdf)
- [Google Cloud / Mandiant: UNC3944 SMS Phishing & SIM Swapping](https://cloud.google.com/blog/topics/threat-intelligence/unc3944-sms-phishing-sim-swapping-ransomware)
