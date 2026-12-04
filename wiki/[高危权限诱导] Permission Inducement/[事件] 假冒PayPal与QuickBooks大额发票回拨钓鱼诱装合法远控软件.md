---
title: "[事件] 假冒PayPal与QuickBooks大额发票回拨钓鱼诱装合法远控软件"
schema_version: "2.2"
hop: "Hop-36A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "北美/全球"
date: "2025-03"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-36A"
  - "RealWorldCase"
---

# [事件] 假冒PayPal与QuickBooks大额发票回拨钓鱼诱装合法远控软件

## 1. 事件摘要与核心载体
Proofpoint 2025 年 3 月报告指出，以大额假发票为诱饵的电话回拨攻击（TOAD）正大规模转向投递合法远程监控与管理软件（RMM，如 AnyDesk、ScreenConnect、Atera）。攻击者滥用 PayPal/QuickBooks 发票模板制造高额扣款恐慌，诱骗受害者主动回拨假客服热线并安装远控交出终端控制权。

## 2. 端侧交互行为链（4 阶段）
1. 经官方发票系统滥用或仿冒邮件投递高额续费/扣款账单并醒目附上“争议取消专线” → 2. 利用扣款恐慌促使用户主动回拨诈骗呼叫中心电话 → 3. 假客服在通话中口头一步步引导下载并运行 AnyDesk/ScreenConnect 等合法远控工具 → 4. 接管终端实施网银盗转、凭证窃取或企业内网勒索渗透。

## 3. 权威披露原话与诱骗信号
> Threat actors conducting telephone-oriented attack delivery (TOAD) attacks frequently use RMM tools. In these attacks, a threat actor will send an email with a phone number included either in the body text or an attached PDF, typically using invoice lures.

## 4. 3B Agent 端侧防御与检测要点
切勿拨打陌生发票邮件内提供的客服电话，应直接登录官方平台核对账单；端侧对非企业白名单内的第三方 RMM 远控软件安装实施强阻断。

## 5. 权威一手信源
- [Proofpoint: RMM Tooling Increasingly an Attacker's First Choice (TOAD)](https://www.proofpoint.com/us/blog/threat-insight/remote-monitoring-and-management-rmm-tooling-increasingly-attackers-first-choice)
