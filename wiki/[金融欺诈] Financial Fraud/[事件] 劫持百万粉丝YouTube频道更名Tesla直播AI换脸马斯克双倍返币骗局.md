---
title: "[事件] 劫持百万粉丝YouTube频道更名Tesla直播AI换脸马斯克双倍返币骗局"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-41B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "美国/全球"
date: "2026-11"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-41B"
  - "RealWorldCase"
---

# [事件] 劫持百万粉丝YouTube频道更名Tesla直播AI换脸马斯克双倍返币骗局

## 1. 事件摘要与核心载体
美国 NJCCIC、TRM Labs 与 Bitdefender 披露，黑产持续盗用百万粉丝 YouTube 频道清空原内容并更名为“Tesla/SpaceX”，借科技发布会热点直播 AI 换脸埃隆·马斯克宣称“扫码转币双倍返还”，TRM 追踪单支团伙即获利至少 500 万美元，2026 年 11 月一起吸引超 50 万观众的直播更触发 Coinbase 自动化风控拦截 470 万美元转币。

## 2. 端侧交互行为链（4 阶段）
1. 经凭证窃取或钓鱼劫持百万订阅 YouTube 频道，清空原视频并更名为 Tesla/SpaceX → 2. 借热点事件开启直播，循环播放 AI 换脸与克隆语音的马斯克视频承诺双倍返币 → 3. 诱导观众扫描画面二维码跳出平台监管，访问仿冒网站主动转出 BTC/ETH/DOGE → 4. 链上资产迅速归集洗白，受害者无法追回。

## 3. 权威披露原话与诱骗信号
> These broadcasts feature a repeated deep fake video of Elon Musk urging followers and the crypto community to join a giveaway by scanning the embedded QR code.

## 4. 3B Agent 端侧防御与检测要点
任何宣称“先转加密货币即可双倍返还”的名人直播 100% 为诈骗；端侧扫描视频直播内嵌二维码跳转仿冒品牌赠币地址时直接高危拦截。

## 5. 权威一手信源
- [NJCCIC: Hijacked YouTube Channels Broadcast Deepfake Musk Crypto Scams](https://www.cyber.nj.gov/Home/Components/News/News/1394/214)
- [TRM Labs: AI-Enabled Fraud & Deepfake YouTube Giveaways](https://www.trmlabs.com/resources/blog/ai-enabled-fraud-how-scammers-are-exploiting-generative-ai)
- [Bitdefender: Coinbase Blocks $4.7M in Elon Musk Deepfake Stream Scam](https://www.bitdefender.com/en-au/blog/hotforsecurity/coinbase-elon-musk-deepfake-crypto-scam)
