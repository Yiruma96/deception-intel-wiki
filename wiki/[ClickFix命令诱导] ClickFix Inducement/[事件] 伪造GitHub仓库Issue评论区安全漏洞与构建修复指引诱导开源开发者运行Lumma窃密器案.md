---
title: "[事件] 伪造GitHub仓库Issue评论区安全漏洞与构建修复指引诱导开源开发者运行Lumma窃密器案"
schema_version: "2.3"
entry_type: "事件"
category: "[ClickFix命令诱导] ClickFix Inducement"
region: "全球"
date: "2024-08"
hop: "Hop-73B"
ui_self_check: "开源开发者在GitHub仓库Issue问题讨论区界面中，被伪装成自动化安全扫描或社区维护者的紧急漏洞与构建报错修复方案评论欺骗，按指引下载输入解压口令并在终端运行伪装修复程序导致凭据被盗。"
---

# [事件] 伪造GitHub仓库Issue评论区安全漏洞与构建修复指引诱导开源开发者运行Lumma窃密器案

## 0. §四.4 界面诱骗一句话自检
> 开源开发者在GitHub仓库Issue问题讨论区界面中，被伪装成自动化安全扫描或社区维护者的紧急漏洞与构建报错修复方案评论欺骗，按指引下载输入解压口令并在终端运行伪装修复程序导致凭据被盗。

## 1. 事件摘要与核心载体
BleepingComputer与趋势科技披露大规模滥用GitHub评论区的社交工程行动：攻击者操控僵尸账号在数万个开源项目Issue下刷屏发布伪造漏洞告警或编译修复链接，诱导开发者下载带密码压缩包运行伪装修复工具，植入Lumma Stealer窃取SSH密钥与凭据。

## 2. 端侧交互行为链（4 阶段）
1. 操控大批量账号在GitHub开源仓库Issue评论区刷屏投递虚假漏洞与修复方案 → 2. 开发者收到工单邮件通知后误信同行或官方口吻提供的诊断补丁链接 → 3. 按评论提示输入密码解压补丁包并在开发终端启动伪装修复工具 → 4. Lumma Stealer静默运行打包外传浏览器会话、代码令牌与本地加密钱包

## 3. 权威披露原话与界面诱骗信号
> GitHub is being abused to distribute the Lumma Stealer information-stealing malware as fake fixes posted in project comments.

## 4. 3B Agent 端侧防御与检测要点
开发终端应开启针对来自外部外链加密压缩包内未签名二进制与批处理脚本的沙箱阻断，拦截非浏览器进程读取密码数据库与私钥目录。

## 5. 权威一手信源
- [GitHub comments abused to push password stealing malware masked as fixes - BleepingComputer](https://www.bleepingcomputer.com/news/security/github-comments-abused-to-push-password-stealing-malware-masked-as-fixes/)
- [Lumma Stealer's GitHub-Based Delivery Explored via MDR - Trend Micro](https://www.trendmicro.com/en_us/research/25/a/lumma-stealers-github-based-delivery-via-mdr.html)
