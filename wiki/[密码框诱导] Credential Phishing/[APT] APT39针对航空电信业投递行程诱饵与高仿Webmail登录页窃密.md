---
title: "[APT] APT39针对航空电信业投递行程诱饵与高仿Webmail登录页窃密"
category: "[密码框诱导] Credential Phishing"
prefix: "[APT]"
hop: "Hop-62A"
region: "中东及全球电信与航空旅游业"
date: "2020-09"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-62A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] APT39针对航空电信业投递行程诱饵与高仿Webmail登录页窃密

## 0. §四.4 界面诱骗一句话自检

> 航空与电信员工在伪造行程或业务通知鱼叉邮件引导下，于仿冒企业Webmail登录框输入邮箱账号密码或打开恶意诱饵文档，导致凭据与客户出行数据外泄。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62A` ｜ **活跃地区**：中东及全球电信与航空旅游业 ｜ **时间**：`2020-09`
- **核心摘要**：APT39（Chafer）长期瞄准中东及全球电信、航空与旅游企业，通过伪造旅行行程与业务通知的鱼叉邮件投递恶意文档或导流至仿冒Webmail登录框，窃取员工账号凭据与客户出行记录以实施定向监控。

## 2. 端侧用户诱导行为链（四步法）

1. 向航空与电信员工发送伪造行程或业务通知的鱼叉邮件 → 2. 受害者点击仿冒企业Webmail登录框或打开诱饵附件 → 3. 输入邮箱账号密码或触发恶意载荷运行 → 4. 攻击者窃取凭据与客户出行数据并横向渗透内网

## 3. 一手通报与诱骗话术原话

> APT39's key mission is to track or monitor targets of interest, collect personal information, including travel itineraries, and gather customer data from telecommunications firms.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应为企业Webmail与差旅系统登录页绑定受信任域名白名单校验，并在检测到非官方域名呈现企业登录框时阻断密码提交。

## 5. 一手核验信源

1. [Mandiant / Google Cloud Blog: APT39: An Iranian Cyber Espionage Group Focused on Personal Information](https://cloud.google.com/blog/topics/threat-intelligence/apt39-iranian-cyber-espionage-group-focused-on-personal-information)
2. [FBI Cybersecurity Advisory Press Release: Iranian Malware APT39 / Chafer](https://www.fbi.gov/contact-us/field-offices/boston/news/press-releases/fbi-releases-cybersecurity-advisory-on-previously-undisclosed-iranian-malware-used-to-monitor-dissidents-and-travel-and-telecommunications-companies)
