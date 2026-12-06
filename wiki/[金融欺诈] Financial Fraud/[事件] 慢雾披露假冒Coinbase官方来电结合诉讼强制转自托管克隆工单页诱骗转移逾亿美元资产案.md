---
title: "[事件] 慢雾披露假冒Coinbase官方来电结合诉讼强制转自托管克隆工单页诱骗转移逾亿美元资产案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "美国 / 全球"
date: "2025-06"
hop: "Hop-74B"
ui_self_check: "受害者在接到伪造Coinbase官方号码来电并点击同步发来的克隆工单恢复链接或自托管迁移网页界面中，被因监管诉讼必须在四月一日前将交易所资产迁移至指定自托管钱包的紧急话术欺骗，亲手将账户资金转入骗子预置助记词控制的钱包。"
---

# [事件] 慢雾披露假冒Coinbase官方来电结合诉讼强制转自托管克隆工单页诱骗转移逾亿美元资产案

## 0. §四.4 界面诱骗一句话自检
> 受害者在接到伪造Coinbase官方号码来电并点击同步发来的克隆工单恢复链接或自托管迁移网页界面中，被因监管诉讼必须在四月一日前将交易所资产迁移至指定自托管钱包的紧急话术欺骗，亲手将账户资金转入骗子预置助记词控制的钱包。

## 1. 事件摘要与核心载体
慢雾报告披露造成超1亿美元损失的连环社工大案：犯罪网络获取客户隐私后，用改号系统冒充Coinbase官方致电美国用户，配合伪造支持工单邮件与“因诉讼强制迁移自托管”克隆引导页，诱骗用户主动提币至受控钱包。

## 2. 端侧交互行为链（4 阶段）
1. 获取泄露的交易所客户姓名电话数据并伪造Coinbase官方来电 → 2. 同步发送带虚假工单编号的邮件谎称账户涉险或因监管诉讼强制迁移自托管 → 3. 诱导用户点击克隆工单页创建由攻击者预置密钥控制的所谓官方自托管钱包 → 4. 受害者在交易所界面亲手发起提币转入该受控自托管地址瞬间被洗劫一空

## 3. 权威披露原话与界面诱骗信号
> Some phishing emails even falsely claim that Coinbase is migrating to a self-custody model due to litigation, requiring asset migration before April 1, creating a sense of urgency.

## 4. 3B Agent 端侧防御与检测要点
中心化交易所绝不会因合规或风控要求用户通过邮件专属链接生成指定自托管钱包迁出资产，端侧应在通话叠加交易所大额提币至新地址时触发强阻断。

## 5. 权威一手信源
- [2025 Mid-year Blockchain Security and AML Report (Coinbase Chain Phishing >$100M) - SlowMist](https://www.slowmist.com/report/SlowMist-first-half-of-the-2025-report(EN).pdf)
