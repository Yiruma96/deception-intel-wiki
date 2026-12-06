---
title: "[事件] 苹果商店漏审山寨Rabby Wallet应用诱导iOS用户导入助记词盗取百万美元案"
schema_version: "2.3"
entry_type: "事件"
category: "[密码框诱导] Credential Phishing"
region: "全球"
date: "2024-02"
hop: "Hop-74B"
ui_self_check: "受害者在苹果官方App Store搜索下载的山寨Rabby Wallet移动端钱包初始导入界面中，因轻信官方应用商店审核背书而输入了助记词与私钥，导致名下多链加密资产被瞬间划转。"
---

# [事件] 苹果商店漏审山寨Rabby Wallet应用诱导iOS用户导入助记词盗取百万美元案

## 0. §四.4 界面诱骗一句话自检
> 受害者在苹果官方App Store搜索下载的山寨Rabby Wallet移动端钱包初始导入界面中，因轻信官方应用商店审核背书而输入了助记词与私钥，导致名下多链加密资产被瞬间划转。

## 1. 事件摘要与核心载体
Cointelegraph披露：在DeBank旗下正版Rabby钱包iOS端尚处苹果审核积压阶段时，诈骗者抢先在App Store过审上架同名山寨钱包并存活四天，诱骗大批iOS用户下载导入助记词，累计盗走逾160万美元资产。

## 2. 端侧交互行为链（4 阶段）
1. 趁正版iOS客户端审核未通过空窗期抢先在App Store上架同名山寨钱包 → 2. 借助App Store搜索排名前列诱骗加密投资者下载安装伪造客户端 → 3. 启动界面引导用户粘贴或输入现有助记词与私钥完成多链钱包导入 → 4. 恶意后端即时上传密钥并自动化清空受害者以太坊及多链账户全部余额

## 3. 权威披露原话与界面诱骗信号
> The fraudulent app, posing as DeBank's Rabby Wallet, remained on the App Store for four days, siphoning funds from multiple victims before Apple removed it.

## 4. 3B Agent 端侧防御与检测要点
安装加密钱包必须从项目方验证官网唯一跳转链接核对开发者签名主体，端侧应监控新装理财钱包首次启动输入助记词后即向非节点服务器外发载荷的行为。

## 5. 权威一手信源
- [Fake Rabby Wallet scam linked to Dubai crypto CEO and many more victims - Cointelegraph](https://cointelegraph.com/magazine/rabby-scammer-konpyl-crypto-ceo-mountain-victims/)
- [Apple yet to remove fake Rabby Wallet app as users report being drained - TradingView](https://tw.tradingview.com/news/cointelegraph:2620a4c57094b:0-apple-yet-to-remove-fake-rabby-wallet-app-as-users-report-being-drained/)
