---
title: "[事件] SpyLoan高利贷勒索安卓应用群组下载逾两千万索取通讯录相册敲诈"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "拉美/东南亚/非洲"
date: "2024-11"
tactics: ["Collection", "Impact"]
tags:
  - "Hop-42A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] SpyLoan高利贷勒索安卓应用群组下载逾两千万索取通讯录相册敲诈

## 1. 事件摘要与核心载体
ESET（18 款超 1,200 万下载）与 McAfee（2024 年 11 月再曝 15 款超 800 万安装）联合揭露 SpyLoan 掠夺性网贷应用生态：伪装快速小额贷款 App 强索通讯录、短信、相册与位置权限并加密上传，随后以高额隐形利息及隐私群发威胁敲诈借款人。

## 2. 端侧交互行为链（4 阶段）
1. 经社媒与短信投放“免征信秒放款”低息借贷广告 → 2. 诱导安装看似正规的快贷 App → 3. 强制索取通讯录、短信与相册全量隐私权限并回传控制端 → 4. 制造高利贷债务并威胁向亲友群发隐私或合成不雅照逼迫还款。

## 3. 权威披露原话与诱骗信号
> All of these services operate only via mobile apps, since the attackers can't access all sensitive user data that is stored on the victim's smartphone through browsers.

## 4. 3B Agent 端侧防御与检测要点
警惕非持牌快贷应用要求读取全量通讯录与相册权限；端侧 Agent 识别“借贷类应用 + 强制全量通讯录/相册授权”高危隐私勒索模式并强提醒。

## 5. 权威一手信源
- [ESET Research: Beware Predatory Fintech SpyLoan Apps](https://www.welivesecurity.com/en/eset-research/beware-predatory-fintech-loan-sharks-use-android-apps-reach-new-depths/)
- [McAfee Labs: SpyLoan Global Social Engineering Threat](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/spyloan-a-global-threat-exploiting-social-engineering/)
