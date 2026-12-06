---
title: "[事件] 假冒Stargate与Orbiter Finance跨链桥搜索及X广告诱导伪造跨链转账盗币五千九百万美元案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "全球"
date: "2023-12"
hop: "Hop-74B"
ui_self_check: "受害者在点击Google或X广告进入的高仿Stargate或Orbiter跨链桥兑换界面中，被低滑点快速跨链及交互积分奖励的话术诱导，点击桥接确认按钮将链上资产直接转入或授权给了黑客控制的盗币合约。"
---

# [事件] 假冒Stargate与Orbiter Finance跨链桥搜索及X广告诱导伪造跨链转账盗币五千九百万美元案

## 0. §四.4 界面诱骗一句话自检
> 受害者在点击Google或X广告进入的高仿Stargate或Orbiter跨链桥兑换界面中，被低滑点快速跨链及交互积分奖励的话术诱导，点击桥接确认按钮将链上资产直接转入或授权给了黑客控制的盗币合约。

## 1. 事件摘要与核心载体
Infosecurity Magazine引述Scam Sniffer报告披露：钓鱼团伙针对Stargate、Orbiter Finance等关键词在Google与X大举投放带审查绕过机制的恶意广告，在九个月内诱骗逾六万名用户在克隆跨链桥前端点击确认，累计盗走约5900万美元加密资产。

## 2. 端侧交互行为链（4 阶段）
1. 利用地域过滤与动态斗篷绕过广告审核投放跨链桥搜索及社媒广告 → 2. 呈现一比一复刻的多链源网络与目标网络跨链兑换报价前端 → 3. 用户输入跨链金额点击兑换时前端静默替换为恶意合约转账或授权 → 4. 受害者在钱包确认交易后跨链本金与账户已授权代币被瞬间洗劫

## 3. 权威披露原话与界面诱骗信号
> Victims are lured to phishing pages featuring the malware by clicking on Google and X ads linked to keywords from the DeFi world such as Zapper, Lido, Stargate, Defillama, Orbiter Finance

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应对搜索与社媒广告打开的跨链页面执行官方路由合约白名单强核验，交互目标偏离官方桥接器合约时立即冻结签名。

## 5. 权威一手信源
- [Crypto Drainer Steals $59m Via Google and X Ads - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/crypto-drainer-steals-59m-google-x/)
