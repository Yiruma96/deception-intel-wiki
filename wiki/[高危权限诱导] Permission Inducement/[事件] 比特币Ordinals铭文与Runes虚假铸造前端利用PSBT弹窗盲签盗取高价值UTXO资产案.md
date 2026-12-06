---
title: "[事件] 比特币Ordinals铭文与Runes虚假铸造前端利用PSBT弹窗盲签盗取高价值UTXO资产案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-12"
hop: "Hop-74B"
ui_self_check: "受害者在假冒比特币铭文免费铸造或场外挂单网页唤起的比特币钱包PSBT部分签名交易弹窗中，因界面缺乏铭文资产语义高亮且被抢先铸造热门符文的话术催促，盲目点击确认签名导致高价值铭文资产被转走。"
---

# [事件] 比特币Ordinals铭文与Runes虚假铸造前端利用PSBT弹窗盲签盗取高价值UTXO资产案

## 0. §四.4 界面诱骗一句话自检
> 受害者在假冒比特币铭文免费铸造或场外挂单网页唤起的比特币钱包PSBT部分签名交易弹窗中，因界面缺乏铭文资产语义高亮且被抢先铸造热门符文的话术催促，盲目点击确认签名导致高价值铭文资产被转走。

## 1. 事件摘要与核心载体
CertiK等安全团队披露比特币Ordinals与Runes生态盲签盗币手法：钓鱼前端仿冒热门铭文铸造台，检索受害者钱包中绑定稀缺铭文的未花费输出，将其混入恶意部分签名比特币交易输入并将输出指向黑客地址，诱骗用户一键盲签。

## 2. 端侧交互行为链（4 阶段）
1. 搭建仿冒热门比特币Ordinals铭文或Runes免费铸造的钓鱼前端 → 2. 扫描连接钱包内承载高价值铭文或大额比特币的未花费输出 → 3. 构造恶意部分签名交易将该高价值资产混入输入并将输出指向攻击者地址 → 4. 利用简化钱包弹窗仅显示网络费不解析铭文内容的盲区诱导确认签名

## 3. 权威披露原话与界面诱骗信号
> This ease of production can cause a potential influx of low-quality tokens and scams, making it challenging to distinguish between legitimate projects and fraudulent ones.

## 4. 3B Agent 端侧防御与检测要点
比特币钱包与端侧检测智能体必须对部分签名交易全部输入输出执行铭文索引器实时解码，显式标红即将支出的稀缺资产。

## 5. 权威一手信源
- [Ordinals and the BRC-20 Standard: Overview and Risk Analysis - CertiK](https://www.certik.com/blog/ordinals-and-the-brc-20-standard-overview-and-risk-analysis)
- [NFT & Ordinals PSBT Blind-Signing Wallet Security Playbook - BloFin Academy](https://blofin.com/en/academy/education/security/nft-wallet-security)
