---
title: "[事件] Vultur安卓远控借短信电话混合社工投递木马化McAfee安全应用"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧洲/全球"
date: "2024-03"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-37A"
  - "RealWorldCase"
---

# [事件] Vultur安卓远控借短信电话混合社工投递木马化McAfee安全应用

## 1. 事件摘要与核心载体
NCC Group（Fox-IT）2024 年 3 月披露 Vultur 新活动采用“短信恐吓 + 电话诱导 + 二次短信投递木马化 McAfee Security”混合社工链，借助 Brunhilda 释放器展开三层载荷，并支持 41 条云消息远控指令实现点击滑动、屏蔽正版 App、禁用锁屏与黑屏操控。

## 2. 端侧交互行为链（4 阶段）
1. 受害者收到虚构大额未授权交易的恐吓短信并按提示致电假客服 → 2. 通话期间收到第二条短信，被诱导侧载篡改版 McAfee Security 应用 → 3. 弹出伪造“系统不安全、防护已关闭”警告与教程诱开无障碍权限，后台自动展开多层载荷 → 4. 攻击者远程禁用锁屏、黑屏遮罩并接管银行应用盗刷。

## 3. 权威披露原话与诱骗信号
> First, the victim receives an SMS message that instructs them to call a number if they did not authorise a transaction involving a large amount of money.

## 4. 3B Agent 端侧防御与检测要点
绝不通过陌生短信链接下载所谓“杀毒/安全防护升级版”；端侧校验安全软件官方签名并阻断通话中侧载应用连续自授无障碍与未知来源安装权限。

## 5. 权威一手信源
- [NCC Group (Fox-IT): Android Malware Vultur Expands Its Wingspan](https://www.nccgroup.com/research/android-malware-vultur-expands-its-wingspan/)
