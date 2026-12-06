---
title: "[事件] 冒用Xero云财务平台发送逾期账单与组织邀请邮件诱导会计人员输入凭据或下载木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "澳大利亚与新西兰"
date: "2026-07"
hop: "Hop-79B"
ui_self_check: "企业财务与会计人员在收到仿冒或滥用官方发件通道投递的Xero逾期账单通知后被诱导点击查阅账单链接并在高仿登录页输入财务账号密码或运行恶意脚本。"
---

# [事件] 冒用Xero云财务平台发送逾期账单与组织邀请邮件诱导会计人员输入凭据或下载木马案

## 0. §四.4 界面诱骗一句话自检
> 企业财务与会计人员在收到仿冒或滥用官方发件通道投递的Xero逾期账单通知后被诱导点击查阅账单链接并在高仿登录页输入财务账号密码或运行恶意脚本。

## 1. 事件摘要与核心载体
攻击者通过近似域名或注册真实试用账号滥用Xero官方邮件服务发送逾期未付账单与组织协作邀请，绕过邮件网关认证检查，诱导企业会计点击外部链接在克隆Xero登录界面提交凭据或下载执行后台窃密木马。

## 2. 端侧交互行为链（4 阶段）
1. 利用近似发件地址或滥用真实账单通知通道投递逾期发票邮件 → 2. 凭借高度还原的Xero品牌账单版式诱导财务人员点击查看详情 → 3. 跳转攻击者控制的仿冒Xero登录页面或自动触发恶意脚本下载 → 4. 窃取企业云端财务系统登录凭据或植入后台木马盗取资金数据

## 3. 权威披露原话与界面诱骗信号
> tells recipients they have an outstanding invoice

## 4. 3B Agent 端侧防御与检测要点
对合法财务平台发出的外链实施跳转目标域名白名单核验，拦截非官方财务域名的克隆登录表单及账单查阅链路触发的脚本下载行为。

## 5. 权威一手信源
- [Xero Central - Security noticeboard](https://central.xero.com/0/article/Security-noticeboard)
- [MailGuard - Cybercriminals launch fake Xero invoice attack delivering malware](https://www.mailguard.com.au/blog/cybercriminals-launch-wide-scale-fake-xero-invoice-attack-delivering-malware)
