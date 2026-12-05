---
title: "[事件] 假看盘与快捷交易Chrome扩展Aggr及Crypto Copilot寄生界面窃会话与夹带转账"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球加密与Solana交易员"
date: "2024-06"
ui_self_check: "受害者受KOL推广安装伪装看盘或快捷交易的Aggr与Crypto Copilot扩展后，在交易所网页或点击X内嵌Swap按钮弹出的钱包确认窗中，遭静默窃取Cookie或在单笔兑换中暗夹额外SOL转账指令。"
tags:
  - "Hop-55B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 假看盘与快捷交易Chrome扩展Aggr及Crypto Copilot寄生界面窃会话与夹带转账

## 0. §四.4 界面诱骗一句话自检
> 受害者受KOL推广安装伪装看盘或快捷交易的Aggr与Crypto Copilot扩展后，在交易所网页或点击X内嵌Swap按钮弹出的钱包确认窗中，遭静默窃取Cookie或在单笔兑换中暗夹额外SOL转账指令。

## 1. 事件摘要与核心载体
慢雾（SlowMist）与 Socket 先后披露两起寄生交易界面的官方商店恶意扩展案：一是付费推广的高仿行情插件 Aggr 静默劫持币安等网页 Cookie 盗走单户百万美元；二是 Crypto Copilot 在 X 页面注入快捷兑换 UI，用户点击 Swap 时在底层 Raydium 交易中拼接隐藏转账指令，而钱包摘要弹窗仅显示主兑换详情致用户盲签受损。

## 2. 端侧交互行为链（4 阶段）
1. 在 Chrome 官方商店上架刷好评或买通大 V 推广的辅助看盘与快捷交易扩展 → 2. 扩展寄生于交易所网页或 X 信息流渲染逼真行情面板与一键兑换按钮 → 3. 后台窃取高权限会话 Cookie，或在构造 Swap 交易时暗中追加指向黑客的转账子指令 → 4. 钱包确认窗仅汇总展示主兑换未展开子指令，用户点击批准即同步被暗扣或盗号。

## 3. 权威披露原话与界面诱骗信号
> The UI shows only the swap details. Wallet confirmation screens typically summarize the transaction without surfacing individual instructions. Users sign what appears to be a single swap.

## 4. 3B Agent 端侧防御与检测要点
端侧审计浏览器扩展对交易所域名的 Cookie 读取与脚本注入，并在钱包确认界面强制逐条拆解展示复合交易中的每一笔独立资产流出指令。

## 5. 权威一手信源
- [SlowMist: How Malicious Chrome Extension Aggr Stole a Million Dollars](https://slowmist.medium.com/unraveling-how-a-malicious-extension-stole-a-million-dollars-e847a83cc50e)
- [Socket: Crypto Copilot Extension Injects Hidden SOL Transfers Into Swaps](https://socket.dev/blog/malicious-chrome-extension-injects-hidden-sol-fees-into-solana-swaps)
