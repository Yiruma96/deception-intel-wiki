---
title: "[事件] 欧美假冒Coinbase与Ledger泄露告警诱导导入预生成助记词盗币案"
category: "密码框诱导"
hop: "Hop 26A"
active_period: "2024-12 – 2026"
region: "欧美及全球加密资产持有者"
target_os: "FreePBX 改号电话 / Telegram 钓鱼群发 / 硬件钱包实体信件 / 自托管钱包"
schema_version: v2.1
status: verified
sources_count: 3
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 26A"
---

# [事件] 欧美假冒Coinbase与Ledger泄露告警诱导导入预生成助记词盗币案

> **归属类别**：`[密码框诱导] Credential & Password Lure` ｜ **活跃周期**：2024-12 – 2026 ｜ **主要波及地区**：欧美及全球加密资产持有者 ｜ **目标端侧**：FreePBX 改号电话 / Telegram 钓鱼群发 / 硬件钱包实体信件 / 自托管钱包 ｜ **关联组织/家族**：加密客服社工团伙（含买通外包内鬼）

## 一、事件核心摘要

FBI IC3 2025 年录得涉加密技术/客服支持诈骗 17,355 起、损失 $12 亿美元；慢雾与 Coinbase 2025 年 5 月披露攻击者贿赂海外外包客服窃取用户资料并索要 $2,000 万赎金，同时精准外呼诱导用户将资产转入“攻击者预先生成助记词”的所谓安全钱包，单案被盗可达数百枚 BTC。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 内鬼泄露数据精准触达：利用窃取的实名、余额与交易记录发起改号外呼、邮件或附二维码实体信件告警。
- 2. 制造异常提现/迁移恐慌：发送伪造工单号，以“unauthorized access”“migrating all users to self-custody wallets”施压。
- 3. 诱导导入预生成助记词：指导安装自托管钱包并导入攻击者提前生成的 12/24 词助记词（或套取原有硬件钱包助记词）。
- 4. 资产入袋秒级清空：一旦受害者将交易所资产转入该所谓“官方安全钱包”，攻击者立即跨链转空。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- IC3 2025 涉加密客服诈骗：17,355 起、$12 亿；Coinbase 勒索要求：$2,000 万；典型告警词：`unauthorized access`、`suspicious withdrawals`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 识别任何冒充交易所/硬件钱包客服要求“导入对方提供的助记词”或“迁移至安全钱包”指令，直接触发红牌阻断。

## 五、一手权威信源

- [SlowMist 慢雾: Social Engineering Scams Target Coinbase Users (2025-05-21)](https://slowmist.medium.com/customer-support-in-the-dark-forest-social-engineering-scams-target-coinbase-users-53e29888c439)
- [Coinbase Official Blog: Protecting Our Customers — Standing Up to Extortionists (2025-05-15)](https://www.coinbase.com/en-gb/blog/protecting-our-customers-standing-up-to-extortionists)
- [Ledger Support: Scams Targeting Crypto Holders (2026-08-28)](https://support.ledger.com/article/scams-targeting-crypto-holders)
