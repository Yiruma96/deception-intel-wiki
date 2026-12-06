---
title: "[APT] Lurk金融黑客集团利用伪装财会公文与全屏假蓝屏界面劫持企业网银密钥盗转资金案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "俄罗斯"
date: "2016-06"
hop: "Hop-80B"
ui_self_check: "受害者在财会门户、邮件附件及对公网银界面中，被伪装对账通知与水坑页面欺骗感染木马，并在插入网银硬件密钥时被全屏假蓝屏内存转储提示诱导保持密钥连接不关机，导致巨额资金被盗转。"
---

# [APT] Lurk金融黑客集团利用伪装财会公文与全屏假蓝屏界面劫持企业网银密钥盗转资金案

## 0. §四.4 界面诱骗一句话自检
> 受害者在财会门户、邮件附件及对公网银界面中，被伪装对账通知与水坑页面欺骗感染木马，并在插入网银硬件密钥时被全屏假蓝屏内存转储提示诱导保持密钥连接不关机，导致巨额资金被盗转。

## 1. 事件摘要与核心载体
Lurk集团通过伪装财会通知附件与水坑感染俄企业会计终端，并在插入网银硬件密钥时弹出假蓝屏界面提示勿关机，趁密钥在线自动篡改签发转账盗取巨资。

## 2. 端侧交互行为链（4 阶段）
1. 通过财会门户水坑与伪装对账通知诱使企业会计终端感染Lurk → 2. 木马精准识别本地远程网银客户端并潜伏等待交易时机 → 3. 会计插入网银USB密钥后木马弹出伪造蓝屏界面提示请勿关机 → 4. 趁受害者等待且未拔密钥时后台自动篡改并签发巨额转账单

## 3. 权威披露原话与界面诱骗信号
> The Trojan intercepts this event, after which it demonstrates a fake “blue screen” which informs users that a dump of the physical memory is being created for subsequent analysis, and asks users not to switch the computer off before the operation completes.

## 4. 3B Agent 端侧防御与检测要点
加固企业网银客户端进程完整性保护，实时拦截针对网银会话的代码注入与异常全屏假蓝屏遮挡窗口。

## 5. 权威一手信源
- [Lurk Banker Trojan: Exclusively for Russia - Kaspersky Securelist](https://securelist.com/lurk-banker-trojan-exclusively-for-russia/75040/)
- [The Hunt for Lurk - Kaspersky Securelist](https://securelist.com/the-hunt-for-lurk/75944/)
