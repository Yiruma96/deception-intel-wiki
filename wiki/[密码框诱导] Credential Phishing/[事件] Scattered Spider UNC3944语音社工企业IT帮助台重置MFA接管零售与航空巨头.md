---
title: "[事件] Scattered Spider UNC3944语音社工企业IT帮助台重置MFA接管零售与航空巨头"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "英美/零售航空"
date: "2025-07"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-40B"
  - "RealWorldCase"
---

# [事件] Scattered Spider UNC3944语音社工企业IT帮助台重置MFA接管零售与航空巨头

## 1. 事件摘要与核心载体
CISA（AA23-320A 2025 年 7 月更新）与 Google GTIG 披露，Scattered Spider（UNC3944）继 MGM 后于 2025 年 4 月起连续攻陷英国 Marks & Spencer（预估利润损失超 3 亿英镑）、Co-op 等巨头并扩散至北美保险与航空业，核心手法为冒充员工致电 IT 帮助台诱骗重置密码与 MFA 令牌接管高权 SSO。

## 2. 端侧交互行为链（4 阶段）
1. 结合公开职场信息与黑市凭证构建目标员工完整画像 → 2. 冒充该员工致电内部或外包 IT 帮助台，绕过薄弱身份核验诱骗重置密码与 MFA → 3. 绑定攻击者设备接管 Okta/Entra ID 高权账号并窃取域凭证 → 4. 横向切入虚拟化平台窃密并部署勒索软件。

## 3. 权威披露原话与诱骗信号
> Scattered Spider threat actors use voice communications to convince IT help desk personnel to reset passwords and/or MFA tokens.

## 4. 3B Agent 端侧防御与检测要点
IT 帮助台执行密码与 MFA 重置必须强制视频核验实体工牌及主管带外二次审批，严禁仅凭姓名、工号或短信验证码放行。

## 5. 权威一手信源
- [CISA Advisory AA23-320A: Scattered Spider (Updated Jul 2025)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-320a)
- [Google GTIG: Defending Against UNC3944](https://cloud.google.com/blog/topics/threat-intelligence/unc3944-proactive-hardening-recommendations)
