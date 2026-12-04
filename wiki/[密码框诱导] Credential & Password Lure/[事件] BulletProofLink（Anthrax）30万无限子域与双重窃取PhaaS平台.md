---
title: "[事件] BulletProofLink（Anthrax）30万无限子域与双重窃取PhaaS平台"
category: "密码框诱导"
hop: "Hop 24B"
active_period: "2018–2024（代码持续复用）"
region: "全球企业邮箱用户"
target_os: "Web / Microsoft 365 / DocuSign"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24B"
---

# [事件] BulletProofLink（Anthrax）30万无限子域与双重窃取PhaaS平台

> **归属类别**：`[密码框诱导] Credential & Password Lure` ｜ **活跃周期**：2018–2024（代码持续复用） ｜ **主要波及地区**：全球企业邮箱用户 ｜ **目标端侧**：Web / Microsoft 365 / DocuSign ｜ **关联组织/家族**：BulletProofLink / Anthrax 运营商

## 一、事件核心摘要

微软披露的一站式托管 PhaaS 平台 BulletProofLink 提供逾 100 套高仿模板，单次行动即可滥用 300,000+ 个“无限子域（Infinite Subdomains）”并配合零字号字体混淆邮件，更盛行运营商截留副本的“双重窃取（Double Theft）”变现模式。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 零字号混淆邮件投递：发送含零字号不可见干扰字符与 Base64 编码受害者邮箱的唯一子域链接。
- 2. 通配符 DNS 跳板重定向：经被入侵域名的海量随机子域跳转至托管的高仿 Outlook/OneDrive 登录页。
- 3. 提交凭据至 PHP 端点：受害者输入账密后提交至 `email-list/finish-unv2.php` 等后端处理脚本。
- 4. 双重窃取二次变现：运营商除交付给付费客户外，还秘密留存一份凭据副本打包二次售卖。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 规模：单次行动 300,000+ 无限子域、100+ 模板；后端路径特征：`email-list/finish-unv2.php`。

## 四、一手权威报告逐字原话

> We also demonstrate how phishing-as-a-service operations drive the proliferation of phishing techniques like “double theft”, a method in which stolen credentials are sent to both the phishing-as-a-service operator as well as their customers, resulting in monetization on several fronts.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG: 检测高频随机通配符子域重定向与含零字号混淆 HTML 邮件正文。

## 六、一手权威信源

- [Catching the big fish: Analyzing a large-scale phishing-as-a-service operation - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2021/09/21/catching-the-big-fish-analyzing-a-large-scale-phishing-as-a-service-operation/)
