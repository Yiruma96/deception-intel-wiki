---
title: "[事件] 区块浏览器Etherscan横幅赞助广告位遭投放Angel Drainer高仿钓鱼站诱导签名盗币案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-04"
hop: "Hop-74B"
ui_self_check: "受害者在权威以太坊区块浏览器Etherscan查询链上交易时点击页面上方横幅赞助广告，进入高仿质押与空投申领网页后因误信区块浏览器背书而连接钱包并签署了Angel Drainer恶意盗币授权交易。"
---

# [事件] 区块浏览器Etherscan横幅赞助广告位遭投放Angel Drainer高仿钓鱼站诱导签名盗币案

## 0. §四.4 界面诱骗一句话自检
> 受害者在权威以太坊区块浏览器Etherscan查询链上交易时点击页面上方横幅赞助广告，进入高仿质押与空投申领网页后因误信区块浏览器背书而连接钱包并签署了Angel Drainer恶意盗币授权交易。

## 1. 事件摘要与核心载体
Cointelegraph与慢雾披露：钓鱼组织利用第三方加密广告聚合网络审核疏漏，将挂载Angel Drainer的高仿质押与空投横幅广告直接展示在Etherscan等权威区块浏览器页面，精准收割正在查账的链上持币用户。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼团伙向第三方加密广告聚合网络提交伪装合规的推广素材 → 2. 恶意横幅广告通过聚合分发直接渲染在Etherscan区块浏览器查账页顶部 → 3. 正在核对交易的链上用户因信任区块浏览器而点击广告跳转高仿空投站 → 4. 页面唤起钱包连接并诱导签署恶意授权致使账户内多币种资产被抽干

## 3. 权威披露原话与界面诱骗信号
> Etherscan aggregates ads from platforms like Coinzilla and Persona, where insufficient filtering could lead to exposure to phishing attempts.

## 4. 3B Agent 端侧防御与检测要点
端侧防护绝不能因父页面为高信誉区块浏览器而豁免子广告位跳转检测，需对所有广告聚合器外跳新域名实施独立账龄核验与交易预演。

## 5. 权威一手信源
- [Etherscan ads behind massive phishing campaign - Cointelegraph via TradingView](https://es.tradingview.com/news/cointelegraph:89a2c6607094b:0-etherscan-ads-behind-massive-phishing-campaign/)
