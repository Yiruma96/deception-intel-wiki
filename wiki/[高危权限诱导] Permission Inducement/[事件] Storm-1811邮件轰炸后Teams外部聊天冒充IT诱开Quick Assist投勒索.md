---
title: "[事件] Storm-1811邮件轰炸后Teams外部聊天冒充IT诱开Quick Assist投勒索"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-51B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美企业"
date: "2025-01"
ui_self_check: "员工在 Outlook 遭邮件轰炸后于 Teams 外部聊天界面，被假 IT 以清理垃圾邮件诱导开启 Quick Assist 并授控。"
tags:
  - "Hop-51B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Storm-1811邮件轰炸后Teams外部聊天冒充IT诱开Quick Assist投勒索

## 0. §四.4 界面诱骗一句话自检
> 员工在 Outlook 遭邮件轰炸后于 Teams 外部聊天界面，被假 IT 以清理垃圾邮件诱导开启 Quick Assist 并授控。

## 1. 事件摘要与核心载体
Sophos MDR 2025 年 1 月披露 15+ 起关联 Black Basta 勒索的企业入侵：攻击者先用数千封垃圾邮件瘫痪收件箱，再经外部 Teams 冒充 IT 主动致电诱骗开启微软 Quick Assist 交出屏幕控制权。

## 2. 端侧交互行为链（4 阶段）
1. 自动化向员工邮箱轰炸数千封订阅垃圾邮件 → 2. 经外部 Teams 发起语音通话冒充公司 IT 提出协助清理 → 3. 引导按 `Ctrl+Win+Q` 打开 Quick Assist 输入协助码 → 4. 交出桌面控制权被植入勒索载荷。

## 3. 权威披露原话与界面诱骗信号
> Using Microsoft remote control tools—either Quick Assist or directly through Teams screen sharing—to take control of the targeted individual's computer and install malware

## 4. 3B Agent 端侧防御与检测要点
限制 Teams 接收未知外部租户语音通话，端侧对“收件箱突发垃圾邮件风暴 + 外部聊天请求 Quick Assist”立即拦截。

## 5. 权威一手信源
- [Sophos: Email Bombing & Microsoft Teams Vishing Ransomware](https://www.sophos.com/en-us/blog/sophos-mdr-tracks-two-ransomware-campaigns-using-email-bombing-microsoft-teams-vishing)
