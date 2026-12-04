---
title: "[事件] 仿冒Ledger实体邮政信件附二维码诱骗输入24词助记词诈骗"
schema_version: "2.2"
hop: "Hop-35B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "欧美/全球"
date: "2025-04"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-35B"
  - "RealWorldCase"
---

# [事件] 仿冒Ledger实体邮政信件附二维码诱骗输入24词助记词诈骗

## 1. 事件摘要与核心载体
2025 年 4 月起 Ledger 官方证实，黑产利用历史泄露的客户姓名与家庭住址批量寄送印有仿冒品牌徽标的实体邮政信件，谎称因“强制安全升级”须在限期内扫描纸质二维码访问钓鱼站点并输入 24 词助记词，实现线上线下结合的精准收割。

## 2. 端侧交互行为链（4 阶段）
1. 利用历史泄露数据向硬件钱包持有者寄送高仿官方抬头的实体信件 → 2. 以“强制钱包验证、逾期限制资产访问”制造高度紧迫恐慌 → 3. 诱导受害者用手机扫描信件二维码跳转至高仿域名钓鱼网页 → 4. 诱骗输入 24 词助记词，攻击者随即远程导入钱包盗空全部加密资产。

## 3. 权威披露原话与诱骗信号
> We will never ask you to expose or enter your Secret Recovery Phrase in any form—whether online or by phone.

## 4. 3B Agent 端侧防御与检测要点
任何硬件钱包厂商绝不会通过信件、邮件或网页索要 24 词助记词；端侧扫描二维码进入仿冒钱包域名并出现 12/24 词助记词输入框时立即强阻断。

## 5. 权威一手信源
- [Ledger Support: Physical Mail Phishing Scam](https://support.ledger.com/article/physical-mail-phishing-scam)
- [The Block: Ledger Confirms Physical Scam Letters Requesting Seed Phrase](https://www.theblock.co/news/ecosystems/2025-04-30-ledger-confirms-physical-scam-letters-requesting-seed-phrase-352479)
