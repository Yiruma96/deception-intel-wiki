---
title: "[事件] 高息流动性挖矿钓鱼诱导签署无限approve与Permit2授权盗币"
schema_version: "2.2"
hop: "Hop-35B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/东南亚窝点"
date: "2025-07"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-35B"
  - "RealWorldCase"
---

# [事件] 高息流动性挖矿钓鱼诱导签署无限approve与Permit2授权盗币

## 1. 事件摘要与核心载体
Scam Sniffer 与慢雾报告显示，2024 年 Drainer 盗币总计 4.94 亿美元、2025 年为 8,385 万美元；授权类签名（`Approve`/`Permit2`）占 2025 上半年大额钓鱼损失的 56%（单案高达 143 万美元）。骗子常借交友杀猪盘引流至假冒“日息 1%–3% 无损流动性挖矿”站点，诱骗签署无限代币授权后择机划空钱包。

## 2. 端侧交互行为链（4 阶段）
1. 经社媒交友或加密群组引流至高息“无损流动性挖矿”钓鱼 DApp → 2. 诱导连接钱包并签署针对恶意合约的无限额 `approve` 或 `Permit2` 授权 → 3. 初期返还小额收益或伪造后台高额利息诱骗受害者不断追加 USDT → 4. 待余额达到高点时调用已获授权一次性转空钱包内全部资产。

## 3. 权威披露原话与诱骗信号
> Mining scams typically operate under the pretense that funds must be "locked in a pool" for a certain period to generate returns.

## 4. 3B Agent 端侧防御与检测要点
钱包端侧严格限制并高亮预警无限额代币授权与离线 `Permit2` 签名，定期清理闲置合约授权；3B Agent 识别“无损高息挖矿 + 钱包授权弹窗”高危组合。

## 5. 权威一手信源
- [SlowMist: 2024 Blockchain Security and AML Annual Report (PDF)](https://www.slowmist.com/report/2024-Blockchain-Security-and-AML-Annual-Report(EN).pdf)
- [SlowMist: 2025 Mid-year Blockchain Security Report (EN PDF)](https://www.slowmist.com/report/SlowMist-first-half-of-the-2025-report(EN).pdf)
