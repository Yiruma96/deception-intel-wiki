---
title: "[事件] Solana Web3.js npm发布账号遭钓鱼攻陷植入私钥外传后门"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-38A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/Web3开发者"
date: "2024-12"
tactics: ["Credential Access", "Impact"]
tags:
  - "Hop-38A"
  - "RealWorldCase"
---

# [事件] Solana Web3.js npm发布账号遭钓鱼攻陷植入私钥外传后门

## 1. 事件摘要与核心载体
Wiz 与 ReversingLabs 2024 年 12 月披露，周下载 45 万次的 `@solana/web3.js` 因维护者遭遇高仿 npm 登录钓鱼失陷，在约 5 小时投毒窗口内被发布含私钥窃取后门的 `1.95.6`/`1.95.7` 版本，直接造成超 19 万美元链上加密资产被盗。

## 2. 端侧交互行为链（4 阶段）
1. 针对核心维护者发起仿冒 npm 登录与 2FA 鱼叉钓鱼 → 2. 接管发布权限并在密钥处理函数植入后门推送两个恶意版本 → 3. 下游交易机器人与开发者在窗口期内自动安装受污染依赖 → 4. 运行期截获私钥材料并伪装 HTTP 头部外传清空钱包。

## 3. 权威披露原话与诱骗信号
> The attack involved a malicious backdoor injected via a compromised npm publish account. Once deployed, the backdoor captured and exfiltrated private keys to a hardcoded Solana wallet address, ultimately leading to the theft of over $190,000 in cryptocurrency.

## 4. 3B Agent 端侧防御与检测要点
生产环境依赖严格采用锁文件与延迟升级策略，核心开源发布强制启用 FIDO2 硬件安全密钥与多维护者联合签发。

## 5. 权威一手信源
- [Wiz Threat Landscape: Solana web3.js Supply Chain Attack](https://threats.wiz.io/all-incidents/solana-web3js-supply-chain-attack)
