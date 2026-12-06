---
title: "[APT] APT34以版本不兼容提示诱导点击Excel启用宏横幅植入Clayslide后门"
category: "[APT攻击] APT Campaigns"
prefix: "[APT]"
hop: "Hop-66B"
region: "沙特阿拉伯 / 中东"
date: "2018-07"
created: "2026-12-06"
tags:
  - "APT攻击"
  - "Hop-66B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] APT34以版本不兼容提示诱导点击Excel启用宏横幅植入Clayslide后门

## 0. §四.4 界面诱骗一句话自检

> 受害者在打开冒充中东政府合作或行业机构的Excel工作表界面时，被“文档由新版Excel创建需启用内容方可查看”的兼容性提示诱导，点击黄色安全警告栏的“启用内容”按钮触发恶意宏。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66B` ｜ **活跃地区**：沙特阿拉伯 / 中东 ｜ **时间**：`2018-07`
- **核心摘要**：APT34（OilRig）冒充政府合作与行业机构发送Excel诱饵文档，以“版本不兼容”提示诱导点击Office黄色横幅“启用内容”，展示伪装表格并静默植入ALMA或QUADAGENT后门。

## 2. 端侧用户诱导行为链（四步法）

1. 向中东能源与政务机构发送伪装业务合作的Excel宏文档钓鱼邮件 → 2. 受害者打开表格后仅见“版本不兼容，请启用内容”的伪造提示页 → 3. 点击Office顶部黄色警告横幅的“启用内容”按钮执行隐藏VBA宏 → 4. 宏切换显示正常诱饵表并在后台植入ALMA或QUADAGENT后门

## 3. 一手通报与诱骗话术原话

> This file was created with a newer version of Excel. Please click Enable Content to view the document.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

通过组策略默认禁用来自互联网的Office VBA宏执行，并对提示“版本不兼容需启用内容”的文档一律拒点。

## 5. 一手核验信源

1. [Unit 42: OilRig Deploys ALMA Communicator – DNS Tunneling Trojan](https://unit42.paloaltonetworks.com/unit42-oilrig-deploys-alma-communicator-dns-tunneling-trojan/)
2. [Unit 42: OilRig Targets Technology Service Provider and Government Agency with QUADAGENT](https://unit42.paloaltonetworks.com/unit42-oilrig-targets-technology-service-provider-government-agency-quadagent/)
