---
title: "[APT] Carbanak针对银行记账员与客服投递伪装金融监管合规通知的控制面板压缩包接管核心银行内网案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "全球银行业"
date: "2015-02"
hop: "Hop-76B"
ui_self_check: "银行记账员与合规岗员工在收到伪装央行或银行业监管通知的鱼叉邮件并打开压缩附件时，被查阅紧急合规指令的话术诱导，双击伪装成办公文档的控制面板小程序组件导致核心网银后台沦陷。"
---

# [APT] Carbanak针对银行记账员与客服投递伪装金融监管合规通知的控制面板压缩包接管核心银行内网案

## 0. §四.4 界面诱骗一句话自检
> 银行记账员与合规岗员工在收到伪装央行或银行业监管通知的鱼叉邮件并打开压缩附件时，被查阅紧急合规指令的话术诱导，双击伪装成办公文档的控制面板小程序组件导致核心网银后台沦陷。

## 1. 事件摘要与核心载体
卡巴斯基联合国际刑警披露造成全球上百家银行巨额损失的跨国金融攻击行动，攻击者向银行一线员工发送伪装监管公文或客户投诉的带宏文档与控制面板小程序附件，诱使点击运行后横向录制转账主管屏幕并直接操控跨行清算与账目余额。

## 2. 端侧交互行为链（4 阶段）
1. 向银行记账员与前台员工发送伪装央行通知或同行清算查询的鱼叉邮件 → 2. 诱导员工解压附件并双击伪装公文的控制面板组件或启用文档宏 → 3. 部署远控后门并通过内网横向移动定位核心账务与自助设备管理终端 → 4. 持续视频监控银行管理员日常界面操作后模仿人工调高账户余额与远程指令吐钞

## 3. 权威披露原话与界面诱骗信号
> We found spear phishing emails with CPL files attached that, after a successful infection, install the same Carberp-like malware

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应对邮件归档解压出的控制面板扩展组件及外部带宏监管公文实施高危执行拦截。

## 5. 权威一手信源
- [The Great Bank Robbery: the Carbanak APT - Kaspersky Securelist](https://securelist.com/the-great-bank-robbery-the-carbanak-apt/68732/)
