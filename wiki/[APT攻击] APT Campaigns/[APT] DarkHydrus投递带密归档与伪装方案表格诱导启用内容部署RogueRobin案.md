---
title: "[APT] DarkHydrus投递带密归档与伪装方案表格诱导启用内容部署RogueRobin案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "中东地区"
date: "2019-01"
hop: "Hop-80B"
ui_self_check: "受害者在阿拉伯语邮件与电子表格界面中，被审阅项目文件及正文附带密码的话术诱导，手动输入密码解压归档并点击启用外部查询或宏内容，导致基于域名解析隧道的后门静默驻留。"
---

# [APT] DarkHydrus投递带密归档与伪装方案表格诱导启用内容部署RogueRobin案

## 0. §四.4 界面诱骗一句话自检
> 受害者在阿拉伯语邮件与电子表格界面中，被审阅项目文件及正文附带密码的话术诱导，手动输入密码解压归档并点击启用外部查询或宏内容，导致基于域名解析隧道的后门静默驻留。

## 1. 事件摘要与核心载体
DarkHydrus向中东政企与高校发带密归档及伪装方案的带宏表格，诱导输密解压并点击启用内容，部署基于域名隧道的RogueRobin后门。

## 2. 端侧交互行为链（4 阶段）
1. 鱼叉邮件附带加密归档并在正文中提供数字解压密码 → 2. 目标员工手动输入密码提取伪装项目表格或查询文件 → 3. 员工在表格安全提示栏点击启用内容或确认外部连接 → 4. 后台执行脚本植入域名解析隧道后门RogueRobin

## 3. 权威披露原话与界面诱骗信号
> The body of the message, seen in Figure 1 was written in Arabic and asks the recipient to review the document within the archive. The message also includes the password 123456 that is required to open the RAR archive.

## 4. 3B Agent 端侧防御与检测要点
审计加密归档解压后电子表格启用宏与外部查询行为，结合高频异常域名解析流量识别隐蔽隧道。

## 5. 权威一手信源
- [New Threat Actor Group DarkHydrus Targets Middle East Government - Unit 42](https://unit42.paloaltonetworks.com/unit42-new-threat-actor-group-darkhydrus-targets-middle-east-government/)
- [DarkHydrus delivers new Trojan that can use Google Drive for C2 communications - Unit 42](https://unit42.paloaltonetworks.com/darkhydrus-delivers-new-trojan-that-can-use-google-drive-for-c2-communications/)
