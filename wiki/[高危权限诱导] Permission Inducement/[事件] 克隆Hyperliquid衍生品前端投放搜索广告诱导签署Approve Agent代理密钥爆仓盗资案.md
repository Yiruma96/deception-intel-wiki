---
title: "[事件] 克隆Hyperliquid衍生品前端投放搜索广告诱导签署Approve Agent代理密钥爆仓盗资案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-07"
hop: "Hop-74B"
ui_self_check: "合约交易员在搜索引擎赞助广告导向的克隆Hyperliquid衍生品交易前端点击启用一键交易按钮后，在钱包签名框中被免重复弹窗快速下单的话术诱导，签署了授权黑客控制代理钱包的结构化指令。"
---

# [事件] 克隆Hyperliquid衍生品前端投放搜索广告诱导签署Approve Agent代理密钥爆仓盗资案

## 0. §四.4 界面诱骗一句话自检
> 合约交易员在搜索引擎赞助广告导向的克隆Hyperliquid衍生品交易前端点击启用一键交易按钮后，在钱包签名框中被免重复弹窗快速下单的话术诱导，签署了授权黑客控制代理钱包的结构化指令。

## 1. 事件摘要与核心载体
CryptoSlate与OneKey安全报告剖析针对去中心化永续合约平台Hyperliquid的高危钓鱼：攻击者投放搜索竞价广告将交易员引流至克隆交易面板，诱导签署代理交易密钥授权，通过小币种反向全仓对倒瞬时耗尽账户保证金。

## 2. 端侧交互行为链（4 阶段）
1. 针对去中心化合约平台品牌词投放置顶搜索赞助广告 → 2. 克隆完整开仓面板提示连接钱包启用免弹窗一键交易会话密钥 → 3. 诱导用户在钱包中签署授权攻击者控制代理地址的结构化消息 → 4. 攻击者利用代理下单权限在低流动性合约反向全仓对倒抽干受害者保证金

## 3. 权威披露原话与界面诱骗信号
> A stolen agent with valid authority could open unwanted positions, change exposure, or cause adverse execution. The resulting losses could exhaust the affected account's collateral through trading and liquidation

## 4. 3B Agent 端侧防御与检测要点
端侧智能体需拦截搜索广告跳转的克隆交易终端，并对会话代理密钥注册签名弹出授予全仓交易代理权最高级别风险警示。

## 5. 权威一手信源
- [Lighter's exploit raises questions for Hyperliquid's market (Agent Key Risks) - CryptoSlate](https://cryptoslate.com/lighters-exploit-raises-uncomfortable-questions-for-hyperliquids-5-7-billion-market/)
- [5 Common Hyperliquid Security Issues & Solutions - OneKey Security](https://onekey.so/blog/ecosystem/5-common-hyperliquid-security-issues-onekey-solutions-9dcbb7/)
