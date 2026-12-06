---
title: "[事件] Ursnif针对意大利与欧洲财务人员投递带密银行汇款单据诱导输密启用宏植入网银木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "意大利与欧洲"
date: "2021-09"
hop: "Hop-75B"
ui_self_check: "企业财务人员在打开附带邮件正文密码的银行汇款回单与商业发票文档界面中，被文档受保护需输入密码并点击启用内容方可查看账单明细的提示诱导，触发恶意宏植入网银窃密木马。"
---

# [事件] Ursnif针对意大利与欧洲财务人员投递带密银行汇款单据诱导输密启用宏植入网银木马案

## 0. §四.4 界面诱骗一句话自检
> 企业财务人员在打开附带邮件正文密码的银行汇款回单与商业发票文档界面中，被文档受保护需输入密码并点击启用内容方可查看账单明细的提示诱导，触发恶意宏植入网银窃密木马。

## 1. 事件摘要与核心载体
威胁情报机构披露针对意大利及欧洲金融与制造企业的网银木马定向投递行动，攻击者伪造本地银行转账通知与发票邮件并附上解压或文档打开密码，绕过网关扫描后诱导财务人员手动启用宏部署网银窃密载荷。

## 2. 端侧交互行为链（4 阶段）
1. 冒充合作商或本地银行发送含文档密码的汇款确认单邮件 → 2. 财务人员打开附件并在密码弹窗中输入邮件正文提供的口令 → 3. 文档界面展示模糊账单提示条诱导点击启用编辑与启用内容 → 4. 后台拉取执行网银木马并在浏览器网银会话中窃取企业资金凭据

## 3. 权威披露原话与界面诱骗信号
> Once opened it requests password (indicated on the email content) and contacts the URL contained within.

## 4. 3B Agent 端侧防御与检测要点
端侧安全代理应关联监控邮件正文提取密码打开受保护办公文档并随后启用宏脚本的跨应用交互序列，阻断后续异常网络拉取。

## 5. 权威一手信源
- [TA544 Targets Italian Organizations with Ursnif Malware - Proofpoint](https://www.proofpoint.com/us/blog/security-briefs/ta544-targets-italian-organizations-ursnif-malware)
- [Malware Spotlight: Ursnif Banking Trojan - Trend Micro](https://success.trendmicro.com/en-US/solution/ka-0011290)
