---
title: "[事件] 肯尼亚M-Pesa与非洲移动支付假错转短信及客服USSD撤回诈骗"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-43A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "肯尼亚/东非"
date: "2026-05"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-43A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 肯尼亚M-Pesa与非洲移动支付假错转短信及客服USSD撤回诈骗

## 1. 事件摘要与核心载体
Safaricom 2026 财年报告指出，社会工程诈骗已成为 M-Pesa 移动支付生态头号威胁（反诈专项追回 9.53 亿肯尼亚先令异常佣金）。骗子发送伪造入账短信后冒充客服致电，诱导受害者拨打特定 USSD 代码或赴代理点办理“错转撤回”套取 PIN 码盗空钱包。

## 2. 端侧交互行为链（4 阶段）
1. 向目标发送高仿 M-Pesa 入账通知的虚假短信，谎称错转资金 → 2. 立即冒充个人或 Safaricom 客服致电催促配合办理交易撤回 → 3. 诱导按指示拨打特定 USSD 指令或前往代理点输入移动支付 PIN 码 → 4. 实质触发资金转出或劫持代理点额度完成盗刷。

## 3. 权威披露原话与诱骗信号
> Customer care will never call you and instruct you to visit the nearest agent for a reversal transaction.

## 4. 3B Agent 端侧防御与检测要点
移动支付撤回仅应通过官方短号与正规账户余额核验处理，绝不按陌生来电指令拨打未知 USSD 代码或泄露 PIN。

## 5. 权威一手信源
- [Safaricom Fraud Awareness: Fake Reversal Instructions](https://www.safaricom.co.ke/fraud-awareness/m-pesa-fraud/fake-reversal-instructions)
- [Kenyan Wallstreet: Safaricom M-Pesa Fraud Crackdown](https://kenyanwallstreet.com/safaricom-recovers-k-sh953-million-amid-m-pesa-fraud-crackdown)
