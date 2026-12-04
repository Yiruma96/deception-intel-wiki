---
title: "[APT] Candiru DevilsTongue SOURGUM 仿冒NGO网站与浏览器零日漏洞链"
schema_version: "2.2"
hop: "Hop-32A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "全球/欧洲/中东"
date: "2021-07"
tactics: ["Initial Access", "Privilege Escalation"]
tags:
  - "Hop-32A"
  - "APT"
---

# [APT] Candiru DevilsTongue SOURGUM 仿冒NGO网站与浏览器零日漏洞链

## 1. 事件摘要与核心载体
商业监控厂商 Candiru（SOURGUM）搭建 750 余个仿冒 NGO、媒体与活动家域名，通过定向投递链接或精准广告引流，结合浏览器与操作系统内核漏洞链植入 DevilsTongue 监控木马。

## 2. 端侧交互行为链（4 阶段）
1. 构造高仿公益组织与新闻机构域名并向目标定向推送链接 → 2. 受害者在浏览器或办公软件中打开页面触发前端漏洞 → 3. 链式提权突破沙箱并落地 DevilsTongue 监控组件 → 4. 静默窃取浏览器凭证、即时通讯记录与本地文件。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字社工对话原文（以仿冒 NGO/媒体页面及定向链接为主）。

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器隔离与强制更新；3B Agent 对新注册高仿 NGO/媒体域名且触发异常子进程拉起的会话立即发出高危告警。

## 5. 权威一手信源
- [Citizen Lab: Candiru / SOURGUM Spyware Pipeline](https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware/)
