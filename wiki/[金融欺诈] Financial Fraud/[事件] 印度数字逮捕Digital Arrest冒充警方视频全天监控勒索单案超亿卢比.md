---
title: "[事件] 印度数字逮捕Digital Arrest冒充警方视频全天监控勒索单案超亿卢比"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-41B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "印度"
date: "2026-09"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-41B"
  - "RealWorldCase"
---

# [事件] 印度数字逮捕Digital Arrest冒充警方视频全天监控勒索单案超亿卢比

## 1. 事件摘要与核心载体
印度内政部（MHA）/ I4C 与 CBI 连续披露“数字逮捕（Digital Arrest）”新型视频勒索狂潮：2024 年 NCRP 接报 123,672 起相关案件，I4C 累计封禁逾 1,700 个 Skype ID 与 59,000 个 WhatsApp 账号；2026 年 9 月破获的古吉拉特邦单案中，受害者竟被冒充警方与电信监管局的骗子远程视频监控长达 3 个月并被勒索 11.42 千万卢比。

## 2. 端侧交互行为链（4 阶段）
1. 改号国际来电冒充印度电信监管局（TRAI）、警方或 CBI 谎称包裹涉毒/洗钱 → 2. 强行拉入布置假警局背景的 Skype/WhatsApp 视频连线并出示伪造逮捕令，宣称“数字逮捕”禁止挂断或联络他人 → 3. 持续数小时乃至数月全天视频监视施压，逼迫将存款经 RTGS 转入“监管核查账户” → 4. 赃款经多层空壳公司迅速洗白。

## 3. 权威披露原话与诱骗信号
> I4C proactively identify and blocked more than 1700 Skype IDs and 59,000 Whatsapp accounts used for Digital Arrest.

## 4. 3B Agent 端侧防御与检测要点
法律体系中根本不存在所谓“视频在线数字逮捕”；端侧反诈识别长时间异常视频连线叠加“严禁挂断/转入核查账户”恐吓语义即刻弹窗提醒报警。

## 5. 权威一手信源
- [India PIB / MHA: Digital Arrest Scam Advisory](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2082761)
- [India PIB / CBI: Rs. 11.42 Crore Gujarat Digital Arrest Case](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2315581)
