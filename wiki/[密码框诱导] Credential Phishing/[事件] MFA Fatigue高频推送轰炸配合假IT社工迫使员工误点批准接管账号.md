---
title: "[事件] MFA Fatigue高频推送轰炸配合假IT社工迫使员工误点批准接管账号"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/关键基础设施"
date: "2024-10"
tactics: ["Credential Access", "Initial Access"]
tags:
  - "Hop-40B"
  - "RealWorldCase"
---

# [事件] MFA Fatigue高频推送轰炸配合假IT社工迫使员工误点批准接管账号

## 1. 事件摘要与核心载体
CISA 预警（AA24-290A）披露，针对关键基础设施与大型企业的攻击团伙在通过密码喷洒或泄露库拿到有效账密后，在夜间或会议时段向员工手机连续轰炸大量一键审批 MFA 推送弹窗，配合假 IT 联系迫使受害者因厌烦或误判点击“批准”，随即注册攻击者自有 MFA 设备持久控权。

## 2. 端侧交互行为链（4 阶段）
1. 通过密码喷洒或窃密日志获取目标有效企业账号密码 → 2. 自动化高频发起登录请求，向目标手机密集推送数十次 MFA 批准弹窗 → 3. 受害者不堪打扰误点“批准”或被假 IT 电话催促放行 → 4. 攻击者登入后迅速添加自有认证器实现长期持久化访问。

## 3. 权威披露原话与诱骗信号
> This technique—bombarding users with mobile phone push notifications until the user either approves the request by accident or stops the notifications— is known as “MFA fatigue” or “push bombing”

## 4. 3B Agent 端侧防御与检测要点
全面停用简单一键“批准”推送，强制启用数字匹配（Number Matching）叠加登录地理位置展示，并对短时高频 MFA 拒绝事件自动触发账号锁定与 SOC 告警。

## 5. 权威一手信源
- [CISA Advisory AA24-290A: Brute Force & MFA Fatigue Against Critical Infrastructure](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-290a)
