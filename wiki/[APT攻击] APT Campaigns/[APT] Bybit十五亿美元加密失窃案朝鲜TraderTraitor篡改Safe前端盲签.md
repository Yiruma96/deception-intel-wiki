---
title: "[APT] Bybit十五亿美元加密失窃案朝鲜TraderTraitor篡改Safe前端盲签"
schema_version: "2.2"
hop: "Hop-35B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "全球/Bybit交易所"
date: "2025-02"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-35B"
  - "APT"
---

# [APT] Bybit十五亿美元加密失窃案朝鲜TraderTraitor篡改Safe前端盲签

## 1. 事件摘要与核心载体
2025 年 2 月 21 日 Bybit 交易所遭窃约 15 亿美元以太坊，FBI 于 2 月 26 日（I-022625-PSA）正式归因朝鲜 TraderTraitor（Lazarus 关联团伙）。攻击者入侵第三方多签服务 Safe{Wallet} 开发者终端并篡改前端 JS，向交易所多签高管展示伪造的合法收款地址诱导盲签，创下加密史上最大单笔失窃纪录。

## 2. 端侧交互行为链（4 阶段）
1. 入侵第三方多签钱包服务开发者设备并向其 Web 前端植入定向恶意脚本 → 2. 潜伏等待交易所发起常规冷钱包大额调拨流程 → 3. 前端向多签审批人员展示看似正常的合法交易界面诱导硬件盲签 → 4. 实际执行合约逻辑篡改，15 亿美元 ETH 转入恶意地址并迅速跨链分散洗钱。

## 3. 权威披露原话与诱骗信号
> TraderTraitor actors are proceeding rapidly and have converted some of the stolen assets to Bitcoin and other virtual assets dispersed across thousands of addresses on multiple blockchains.

## 4. 3B Agent 端侧防御与检测要点
大额多签调拨严禁仅依赖单一 Web 前端展示结果盲签，必须部署独立离线交易解码校验与硬件屏幕逐字核验合约调用数据。

## 5. 权威一手信源
- [FBI Public Service Announcement: North Korea Responsible for $1.5B Bybit Hack](https://www.fbi.gov/investigate/cyber/alerts/2025/north-korea-responsible-for-1-5-billion-bybit-hack)
- [Wilson Center: The Bybit Heist - What Happened & What Now?](https://www.wilsoncenter.org/article/bybit-heist-what-happened-what-now)
