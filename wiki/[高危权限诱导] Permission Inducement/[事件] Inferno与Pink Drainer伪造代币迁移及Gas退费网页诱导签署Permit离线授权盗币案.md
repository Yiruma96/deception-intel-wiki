---
title: "[事件] Inferno与Pink Drainer伪造代币迁移及Gas退费网页诱导签署Permit离线授权盗币案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-05"
hop: "Hop-74B"
ui_self_check: "受害者在伪造的以太坊历史Gas手续费退税申领或代币合约旧换新迁移网页连接钱包后，被零手续费核验退费资格的话术诱导，在钱包签名弹窗中签署了离线的Permit无限额度授权消息。"
---

# [事件] Inferno与Pink Drainer伪造代币迁移及Gas退费网页诱导签署Permit离线授权盗币案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪造的以太坊历史Gas手续费退税申领或代币合约旧换新迁移网页连接钱包后，被零手续费核验退费资格的话术诱导，在钱包签名弹窗中签署了离线的Permit无限额度授权消息。

## 1. 事件摘要与核心载体
Check Point与慢雾披露：Inferno Drainer等盗币即服务套件批量生成“以太坊Gas退费”与“代币合约升级迁移”高仿网页，针对缺乏原生代币支付手续费的受害者自动切换弹出免手续费离线Permit结构化签名框，由黑客代付上链瞬时提空代币。

## 2. 端侧交互行为链（4 阶段）
1. 投放伪造代币合约旧换新迁移或链上历史手续费退还的高仿钓鱼前端 → 2. 连接钱包后脚本自动盘点链上持仓筛选支持离线授权标准的代币资产 → 3. 弹出免链上矿工费的离线Permit签名框伪装成无害退费资格验证签名 → 4. 攻击者收集签名参数后自行代付矿工费调用合约转空代币

## 3. 权威披露原话与界面诱骗信号
> If the victim does not have enough native tokens to pay the gas fee for a regular approve transaction, the attackers can use permit to gain access to the funds without requiring gas payment.

## 4. 3B Agent 端侧防御与检测要点
钱包与端侧智能体需深度解析结构化签名消息中的授权接收方与额度字段，将离线Permit签名等同于链上无限转账授权实施红屏阻断。

## 5. 权威一手信源
- [Return of the Crypto Inferno Drainer - Check Point Research](https://research.checkpoint.com/2025/inferno-drainer-reloaded-deep-dive-into-the-return-of-the-most-sophisticated-crypto-drainer/)
- [Examining Permit Signatures: Is Phishing of Tokens Possible via Off-Chain Signatures? - SlowMist](https://slowmist.medium.com/examining-permit-signatures-is-phishing-of-tokens-possible-via-off-chain-signatures-bfb5723a5e9)
