---
title: "[APT] APT33仿冒航空航天招聘门户发送恶意HTA职位诱饵植入后门"
category: "[APT攻击] APT Campaigns"
prefix: "[APT]"
hop: "Hop-62A"
region: "中东与欧美航空航天及能源业"
date: "2017-09"
created: "2026-12-06"
tags:
  - "APT攻击"
  - "Hop-62A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] APT33仿冒航空航天招聘门户发送恶意HTA职位诱饵植入后门

## 0. §四.4 界面诱骗一句话自检

> 航空航天与能源业从业者在仿冒知名航企的高薪招聘邮件引导下，下载并打开伪装为职位详情页的恶意HTA文件界面，触发后台静默拉取定制后门。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62A` ｜ **活跃地区**：中东与欧美航空航天及能源业 ｜ **时间**：`2017-09`
- **核心摘要**：APT33（Peach Sandstorm）冒充波音等知名航空航天与能源企业发送定向招聘邮件，诱骗目标从业者点击并运行伪装为职位详情页的恶意HTA文件，在展示真实招聘链接的同时静默植入定制后门。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充航空航天企业向目标员工发送高薪招聘钓鱼邮件 → 2. 受害者点击邮件链接下载并打开伪装职位说明的HTA文件 → 3. 界面呈现正常岗位信息与外部招聘链接以消除戒心 → 4. 后台隐藏脚本自动拉取并运行定制后门窃密

## 3. 一手通报与诱骗话术原话

> These emails included recruitment themed lures and contained links to malicious HTML application (.hta) files.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应默认禁用或强告警拦截经由邮件与浏览器下载的HTA脚本执行，并对仿冒头部企业相似域名发来的招聘附件进行沙箱隔离。

## 5. 一手核验信源

1. [Mandiant / Google Cloud Blog: APT33 Insights into Iranian Cyber Espionage](https://cloud.google.com/blog/topics/threat-intelligence/apt33-insights-into-iranian-cyber-espionage)
