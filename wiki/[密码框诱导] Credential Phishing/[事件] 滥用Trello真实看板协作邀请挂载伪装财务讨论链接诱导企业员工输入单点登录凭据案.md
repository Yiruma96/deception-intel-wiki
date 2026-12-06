---
title: "[事件] 滥用Trello真实看板协作邀请挂载伪装财务讨论链接诱导企业员工输入单点登录凭据案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2026-03"
hop: "Hop-79B"
ui_self_check: "企业员工在通过官方邮件进入的Trello财务与运营影响讨论共享看板卡片界面上被伪装的内部协作附件链接诱导点击跳转至克隆登录页并泄露企业账号凭据。"
---

# [事件] 滥用Trello真实看板协作邀请挂载伪装财务讨论链接诱导企业员工输入单点登录凭据案

## 0. §四.4 界面诱骗一句话自检
> 企业员工在通过官方邮件进入的Trello财务与运营影响讨论共享看板卡片界面上被伪装的内部协作附件链接诱导点击跳转至克隆登录页并泄露企业账号凭据。

## 1. 事件摘要与核心载体
攻击者注册合法Trello账号创建名为财务与运营影响讨论的共享项目看板，利用官方邮件基础设施向目标员工发送真实协作邀请绕过安全网关，诱导受害者点击看板卡片内嵌钓鱼链接进入克隆单点登录框窃取企业凭据。

## 2. 端侧交互行为链（4 阶段）
1. 冒用内部同事显示名称创建Trello财务讨论看板并触发官方邀请邮件 → 2. 真实平台发件信誉绕过邮件安全网关诱导员工打开协作看板 → 3. 员工点击看板卡片内嵌的伪装共享文档按钮触发外部重定向 → 4. 进入高仿企业单点登录界面捕获企业邮箱密码与会话访问权限

## 3. 权威披露原话与界面诱骗信号
> create shared Trello boards and send invitations to targets

## 4. 3B Agent 端侧防御与检测要点
对第三方协作看板卡片内嵌外链实施实时沙箱跳转追踪与克隆单点登录框视觉检测，并对未授权外部看板邀请通知执行策略隔离。

## 5. 权威一手信源
- [ctrl cyber - Trello Phishing Campaign Credential Harvesting via Board Invitation](https://ctrl.co/security-advisory/trello-phishing-campaign/)
- [eSentry - Trello Phishing Campaign Credential Harvesting via Board Invitation Abuse](https://www.esentry.io/articles/critical-trello-phishing-campaign---credential-harvesting-via-board-invitation-abuse)
