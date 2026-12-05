---
title: "[事件] 搜索竞价广告克隆Hyperliquid衍生品交易面板诱导连接钱包签恶意授权失窃五十五万"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球去中心化衍生品交易员"
date: "2025-10"
ui_self_check: "受害者点击Google搜索置顶赞助商广告进入1:1克隆的Hyperliquid去中心化合约交易终端界面，按日常开单习惯点击“启用交易/连接钱包”并在弹窗签署恶意授权，单户被盗55万美元USDC。"
tags:
  - "Hop-55B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 搜索竞价广告克隆Hyperliquid衍生品交易面板诱导连接钱包签恶意授权失窃五十五万

## 0. §四.4 界面诱骗一句话自检
> 受害者点击Google搜索置顶赞助商广告进入1:1克隆的Hyperliquid去中心化合约交易终端界面，按日常开单习惯点击“启用交易/连接钱包”并在弹窗签署恶意授权，单户被盗55万美元USDC。

## 1. 事件摘要与核心载体
围绕去中心化永续合约平台 Hyperliquid 的交易热潮，钓鱼团伙购买 Google 搜索关键词广告将用户导向像素级克隆的实时订单簿交易前端；利用链上衍生品平台首次使用本就要求签署免 Gas 代理交易（ApproveAgent）或保证金授权的交互惯性，诱骗交易员在钱包弹窗点击批准，单名受害者瞬间被划走 55 万美元 USDC。

## 2. 端侧交互行为链（4 阶段）
1. 抢注近似域名并购买 Google 搜索“Hyperliquid”关键词置顶赞助广告截流 → 2. 钓鱼站完整复刻去中心化合约实时行情 K 线面板与“一键启用交易”按钮 → 3. 利用交易员熟悉平台“连接即签代理/保证金授权”的交互习惯弹出恶意签名窗 → 4. 签名确认后由后台 Drainer 自动划空账户内 55 万美元 USDC 保证金。

## 3. 权威披露原话与界面诱骗信号
> Attackers used Hyperliquid-related keywords to buy Google Search ads, leading users to a fake website mimicking the platform. One user lost about $550,000 in USDC.

## 4. 3B Agent 端侧防御与检测要点
page-tagger 对搜索引擎带广告参数跳转的衍生品交易面板严格核对官方白名单域名，拦截非官方域发起的代理交易密钥绑定与大额稳定币授权。

## 5. 权威一手信源
- [Pluang Security News: Fake Google Ads Steal $550K from Hyperliquid User](https://pluang.com/en/news-feed/pengguna-hyperliquid-kehilangan-550019-usdc-akibat-iklan-google-palsu)
