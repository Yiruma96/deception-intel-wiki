---
title: "[APT] Lyceum针对中东能源与电信企业发送伪装人事培训及安全规范表格诱导启用宏执行DanBot后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "中东与非洲"
date: "2019-08"
hop: "Hop-76B"
ui_self_check: "能源与电信企业员工在打开来自失陷同行邮箱的伪装安全规范及人事表格界面中，被顶部图片提示文档采用旧版格式需点击启用内容方可解密查看的话术诱导，点击安全栏按钮激活后门。"
---

# [APT] Lyceum针对中东能源与电信企业发送伪装人事培训及安全规范表格诱导启用宏执行DanBot后门案

## 0. §四.4 界面诱骗一句话自检
> 能源与电信企业员工在打开来自失陷同行邮箱的伪装安全规范及人事表格界面中，被顶部图片提示文档采用旧版格式需点击启用内容方可解密查看的话术诱导，点击安全栏按钮激活后门。

## 1. 事件摘要与核心载体
多家安全实验室披露针对中东油气与电信运营商的鱼叉行动，攻击者先攻陷组织内部或合作方邮箱，随后群发贴合行业背景的带宏电子表格诱饵，利用内置引导图诱骗员工点击启用宏按钮释放基于域名解析或网页信道的远控后门。

## 2. 端侧交互行为链（4 阶段）
1. 劫持能源与电信行业真实邮箱向同行发送内部培训或通讯录核对邮件 → 2. 员工打开附带的电子表格看到提示需启用内容才能显示正文的引导图像 → 3. 用户点击顶部安全警告栏启用宏按钮触发内置恶意代码 → 4. 释放持久化后门窃取内网域账号与企业邮件凭证以扩大鱼叉范围

## 3. 权威披露原话与界面诱骗信号
> Using compromised accounts, the threat actors send spearphishing emails with malicious Excel attachments to deliver the DanBot malware

## 4. 3B Agent 端侧防御与检测要点
端侧文档防护模块应结合页面视觉识别拦截仅包含启用宏引导图而无实质业务单元格内容的外部邮件表格。

## 5. 权威一手信源
- [Lyceum Takes Center Stage in Middle East Campaign - Sophos X-Ops](https://www.sophos.com/en-us/blog/lyceum-takes-center-stage-in-middle-east-campaign)
- [Lyceum group reborn: new shark in the Middle East - Kaspersky Securelist](https://securelist.com/lyceum-group-reborn/104586/)
