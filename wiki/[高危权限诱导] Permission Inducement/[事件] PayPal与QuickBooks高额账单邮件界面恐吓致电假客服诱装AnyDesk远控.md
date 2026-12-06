---
title: "[事件] PayPal与QuickBooks高额账单邮件界面恐吓致电假客服诱装AnyDesk远控"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-51B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美/全球"
date: "2025-06"
ui_self_check: "受害者在收件箱官方/高仿发票界面，被“高额自动续费”恐吓话术诱导主动拨打假客服电话并安装 AnyDesk 授控。"
tags:
  - "Hop-51B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] PayPal与QuickBooks高额账单邮件界面恐吓致电假客服诱装AnyDesk远控

## 0. §四.4 界面诱骗一句话自检
> 受害者在收件箱官方/高仿发票界面，被“高额自动续费”恐吓话术诱导主动拨打假客服电话并安装 AnyDesk 授控。

## 1. 事件摘要与核心载体
Sekoia 剖析回调钓鱼（TOAD）生态指出黑产高频冒充或滥用 PayPal、QuickBooks、Norton 与 Geek Squad 发票模板发送高额扣款账单，诱骗收件人主动致电假客服热线并在通话指导下安装 AnyDesk 交出电脑控制权。

## 2. 端侧交互行为链（4 阶段）
1. 收件箱收到高额未授权扣款/续费账单邮件 → 2. 因恐慌主动拨打账单内附的假客服电话 → 3. 按假客服口头指引下载安装 AnyDesk 远控 → 4. 交出远程控制权遭操作网银盗刷。

## 3. 权威披露原话与界面诱骗信号
> attackers most often impersonate well-known consumer and enterprise brands, among them Microsoft, Norton LifeLock, PayPal, DocuSign, Best Buy's Geek Squad, and accounting software such as QuickBooks.

## 4. 3B Agent 端侧防御与检测要点
端侧邮件与通话安全策略对陌生账单引导下载 AnyDesk/ScreenConnect 等第三方 RMM 工具强阻断。

## 5. 权威一手信源
- [Sekoia: Callback Phishing (PayPal / QuickBooks / AnyDesk)](https://www.sekoia.com/glossary/callback-phishing)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] WinPS1_AnyDeskBackdoor_2025Aug_OfficialRMMTelegramExfil_6f9d22b4|[sample] WinPS1_AnyDeskBackdoor_2025Aug_OfficialRMMTelegramExfil_6f9d22b4（2025-08 武器化合法远控AnydeskBackdoor.ps1：直下官方AnyDesk.exe配置无人值守后门并经Telegram Bot外传ID与密码）]]（`sha256:6f9d22b46c85` · 本地实样已落盘）
