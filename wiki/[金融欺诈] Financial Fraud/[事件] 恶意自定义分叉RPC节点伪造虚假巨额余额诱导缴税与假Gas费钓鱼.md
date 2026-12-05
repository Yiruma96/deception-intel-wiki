---
title: "[事件] 恶意自定义分叉RPC节点伪造虚假巨额余额诱导缴税与假Gas费钓鱼"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-46B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/Web3散户"
date: "2025-09"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-46B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 恶意自定义分叉RPC节点伪造虚假巨额余额诱导缴税与假Gas费钓鱼

## 1. 事件摘要与核心载体
Tenderly 与 Scam Sniffer 安全分析揭示新型隐蔽 RPC 钓鱼手法：假客服或交易群诱导受害者在钱包中添加攻击者控制的自定义分叉 RPC 节点，前端借此向受害者展示凭空伪造的巨额代币余额，随后以“提现缴税/补足真实 Gas 费”或诱导签署 `Permit` 授权骗取受害者真币。

## 2. 端侧交互行为链（4 阶段）
1. 在交易群或假客服场景中诱骗受害者在 MetaMask 等钱包添加“高速/专属自定义 RPC 节点” → 2. 恶意分叉节点向钱包前端返回伪造的巨额 USDT/空投余额制造暴富假象 → 3. 受害者尝试转出时被提示需先向指定地址支付“解冻税费/真 Gas 费” → 4. 骗取真币或诱签恶意授权盗空真实链上资产。

## 3. 权威披露原话与诱骗信号
> That custom network shows a fake balance that does not exist on the real blockchain.

## 4. 3B Agent 端侧防御与检测要点
严禁在钱包中随意添加陌生人提供的自定义 RPC URL，核实资产余额应通过主网公开区块浏览器（如 Etherscan）交叉验证。

## 5. 权威一手信源
- [Tenderly: RPC Security & Fake Balance Attacks](https://tenderly.co/rpc-security)
- [FindWeb3 / Scam Sniffer: Web3 UX & Phishing Analysis](https://findweb3.com/blog/web-3-ux-design)
