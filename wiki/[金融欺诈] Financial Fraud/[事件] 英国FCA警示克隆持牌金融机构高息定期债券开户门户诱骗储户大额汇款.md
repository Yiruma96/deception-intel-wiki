---
title: "[事件] 英国FCA警示克隆持牌金融机构高息定期债券开户门户诱骗储户大额汇款"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "英国"
date: "2026-10"
ui_self_check: "受害储户在盗用真实FCA监管注册号（FRN）的克隆金融机构高息储蓄债券开户门户及手机银行界面，被“受FSCS存款保障的限时高息固定利率债券”界面诱导在线开户并主动汇出大额存款。"
tags:
  - "Hop-55A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 英国FCA警示克隆持牌金融机构高息定期债券开户门户诱骗储户大额汇款

## 0. §四.4 界面诱骗一句话自检
> 受害储户在盗用真实FCA监管注册号（FRN）的克隆金融机构高息储蓄债券开户门户及手机银行界面，被“受FSCS存款保障的限时高息固定利率债券”界面诱导在线开户并主动汇出大额存款。

## 1. 事件摘要与核心载体
英国金融行为监管局（FCA）ScamSmart 专项警示克隆持牌公司（Clone Firm Investment Portals）骗局（单年报案损失逾 7,800 万英镑、人均损逾 4.5 万英镑）：团伙借搜索利率比价广告导流至复刻真实持牌银行名称、地址与 FCA 监管编号（FRN）的假债券认购门户，诱导储户填表开户并按门户生成的傀儡 Sort Code 在手机银行发起大额转账。

## 2. 端侧交互行为链（4 阶段）
1. 投放“高息固定利率储蓄债券（Fixed Rate Bonds）”搜索比价广告引流储户 → 2. 克隆门户页脚盗用真实持牌机构 FCA 监管号（FRN）与 £85,000 存款保障徽章建信 → 3. 在线开户仪表盘提示额度即将售罄须 24 小时内向指定结算户汇款锁息 → 4. 储户复制网页提供的傀儡账户切入手机银行主动发起 Faster Payments 大额转账。

## 3. 权威披露原话与界面诱骗信号
> Clone firms are fake firms set up by scammers using the name, address and 'Firm Reference Number' (FRN) of real companies authorised by the FCA.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体在理财开户网页展示 FCA FRN 编号时交叉校验当前网页主域与 FCA 官方登记簿域名是否一致，发现域名背离且触发复制收款账号切入网银时强预警。

## 5. 权威一手信源
- [UK FCA ScamSmart Warning: Clone Firm Investment Scams](https://www.fca.org.uk/news/press-releases/fca-scamsmart-warning-clone-firm-investment-scams)
- [UK FCA Consumer Guidance: Clone Firms and Individuals](https://www.fca.org.uk/consumers/clone-firms-individuals)
