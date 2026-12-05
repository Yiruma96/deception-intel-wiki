---
title: "[事件] 比特币Ordinals铭文假铸造网页利用PSBT可读性盲区诱导盲签零价转走资产"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球比特币铭文与BRC-20用户"
date: "2024-03"
ui_self_check: "受害者在仿冒比特币Ordinals铭文免费铸造或空投申领前端界面，面对UniSat/Xverse钱包弹出的十六进制抽象PSBT签名框误以为是常规Mint点击确认，实则零对价转让了高价铭文UTXO。"
tags:
  - "Hop-55B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 比特币Ordinals铭文假铸造网页利用PSBT可读性盲区诱导盲签零价转走资产

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒比特币Ordinals铭文免费铸造或空投申领前端界面，面对UniSat/Xverse钱包弹出的十六进制抽象PSBT签名框误以为是常规Mint点击确认，实则零对价转让了高价铭文UTXO。

## 1. 事件摘要与核心载体
CertiK 等机构披露围绕比特币 Ordinals 与 BRC-20 生态的 PSBT（部分签名比特币交易）盲签钓鱼攻击：钓鱼站克隆热门铭文免费 Mint 前端，扫描连接地址内的高价值铭文 UTXO 并构造零对价转移输出的恶意 PSBT；因部分钱包弹窗仅展示原始输入输出摘要而未直观警示内嵌稀有铭文流出，导致用户盲签被盗。

## 2. 端侧交互行为链（4 阶段）
1. 克隆知名比特币 Ordinals 铭文限时免费铸造（Free Mint）或空投网页 → 2. 前端检索受害者钱包高价值铭文 UTXO 并拼装指向黑客地址的零价 PSBT → 3. 钱包弹出可读性不足的 PSBT 确认窗口，用户误当普通铸造交互点击批准 → 4. 攻击者补齐签名广播上链，无偿划走稀有铭文与比特币。

## 3. 权威披露原话与界面诱骗信号
> fake websites mimic legitimate dApps and prompt users to blind-sign malicious transactions such as NFT/inscription listings for zero value.

## 4. 3B Agent 端侧防御与检测要点
端侧安全代理结合铭文索引器对钱包 PSBT 弹窗进行人类可读语义解析，检测到高价值铭文 UTXO 零对价流出或异常 `SIGHASH` 标志时强制红屏阻断。

## 5. 权威一手信源
- [CertiK: Ordinals and BRC-20 Overview and Phishing Risk Analysis](https://www.certik.com/blog/ordinals-and-the-brc-20-standard-overview-and-risk-analysis)
