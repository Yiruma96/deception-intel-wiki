---
title: "[APT] Buhtrap冒充央行与税务仲裁机构诱骗企业会计双击伪装财务公文木马案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "俄罗斯与乌克兰"
date: "2015-04"
hop: "Hop-80B"
ui_self_check: "受害者在财务办公邮箱与资源管理器界面中，被冒充央行金融响应中心、联邦税务局或账单传票的核查话术诱导，点击链接下载并双击伪装成财务合同与发票的可执行程序，导致对公网银资金被盗转。"
---

# [APT] Buhtrap冒充央行与税务仲裁机构诱骗企业会计双击伪装财务公文木马案

## 0. §四.4 界面诱骗一句话自检
> 受害者在财务办公邮箱与资源管理器界面中，被冒充央行金融响应中心、联邦税务局或账单传票的核查话术诱导，点击链接下载并双击伪装成财务合同与发票的可执行程序，导致对公网银资金被盗转。

## 1. 事件摘要与核心载体
Buhtrap冒充俄央行与税务仲裁机构向企业总会计师发核查传票链接，诱导下载双击伪装财务公文的木马程序，侧加载监控模块盗转对公网银资金。

## 2. 端侧交互行为链（4 阶段）
1. 冒充央行或税务机构向企业会计发送财务核查邮件与下载链接 → 2. 会计下载并双击伪装发票或服务合同的可执行程序 → 3. 展示掩护公文同时利用合法输入法程序侧加载监控模块 → 4. 窃取网银智能卡凭据并远程操控客户端盗转大额对公资金

## 3. 权威披露原话与界面诱骗信号
> We can imagine the fraudsters operating in this way: they first compromise a single computer in a business by sending a spam and luring the person into opening the attachment.

## 4. 3B Agent 端侧防御与检测要点
对财务网银终端实施应用白名单管控，拦截邮件下载的自解压程序释放并侧加载未授权动态库。

## 5. 权威一手信源
- [Operation Buhtrap, the trap for Russian accountants - ESET Research](https://www.welivesecurity.com/2015/04/09/operation-buhtrap/)
- [Buhtrap: The Evolution of Targeted Attacks Against Financial Institutions - Group-IB](https://www.group-ib.com/resources/research-hub/buhtrap/)
