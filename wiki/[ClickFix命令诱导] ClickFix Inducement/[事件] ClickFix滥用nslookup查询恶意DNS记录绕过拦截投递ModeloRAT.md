---
title: "[事件] ClickFix滥用nslookup查询恶意DNS记录绕过拦截投递ModeloRAT"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-63B"
region: "全球（欧美为主）"
date: "2026-02"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-63B"
  - "端侧界面诱骗"
---

# [事件] ClickFix滥用nslookup查询恶意DNS记录绕过拦截投递ModeloRAT

## 0. §四.4 界面诱骗一句话自检

> 受害者在假人机验证或故障排查网页，被诱导在Windows运行框粘贴看似网络排障的nslookup命令，利用DNS响应夹带恶意指令最终植入ModeloRAT远控木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63B` ｜ **活跃地区**：全球（欧美为主） ｜ **时间**：`2026-02`
- **核心摘要**：2026年2月Malwarebytes披露新型ClickFix战役，攻击者为规避PowerShell与mshta拦截，诱骗用户在运行框执行nslookup向恶意DNS取回负载指针，经Python与VBS链路植入ModeloRAT。

## 2. 端侧用户诱导行为链（四步法）

1. 访问假CAPTCHA或网络排障诱饵页 → 2. 诱导Win+R粘贴执行内置nslookup查询指令 → 3. 从受控DNS响应解析恶意负载下载地址 → 4. 下载ZIP包运行Python侦察脚本并释放ModeloRAT

## 3. 一手通报与诱骗话术原话

> Follow the troubleshooting instructions and paste the verification command into the Windows Run dialog.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

对普通终端用户限制非常规外部DNS服务器查询并监控nslookup命令行参数，同时加强对运行框粘贴执行的告警拦截。

## 5. 一手核验信源

1. [ClickFix added nslookup commands to its arsenal for downloading RATs - Malwarebytes](https://www.malwarebytes.com/blog/news/2026/02/clickfix-added-nslookup-commands-to-its-arsenal-for-downloading-rats)
