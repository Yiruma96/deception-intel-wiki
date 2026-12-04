---
title: "[事件] Lottie Player npm令牌失窃供应链投毒注入加密钱包抽干弹窗"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-38A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/Web前端"
date: "2024-10"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-38A"
  - "RealWorldCase"
---

# [事件] Lottie Player npm令牌失窃供应链投毒注入加密钱包抽干弹窗

## 1. 事件摘要与核心载体
Wiz 2024 年 10 月披露，周下载超 9.4 万次的流行前端动画库 `@lottiefiles/lottie-player` 因维护者 npm 发布令牌失窃被推送 3 个投毒版本，经未锁版本 CDN 自动同步至全球站点，向访客弹出伪造 Web3 钱包连接窗导致单笔最高逾 72.3 万美元资产失窃。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者窃取开源维护者 npm 发布令牌 → 2. 短窗口内推送含钱包抽干脚本的 3 个恶意版本 → 3. 未锁定版本的 CDN 自动向全球前端站点同步投毒脚本 → 4. 终端访客浏览正常网站时突现假 Web3 钱包连接弹窗被诱导签名盗币。

## 3. 权威披露原话与诱骗信号
> Upon investigation, it was determined that malicious actors had gained unauthorized access to a token owned by one of the library's maintainers (Aidosmf).

## 4. 3B Agent 端侧防御与检测要点
前端依赖必须严格锁定版本号与哈希并启用 SRI；端侧钱包 Agent 识别“非 Web3 业务域名突然弹出第三方钱包连接与高危签名窗”立即阻断。

## 5. 权威一手信源
- [Wiz Blog: Supply Chain Attack Targets JavaScript's Lottie-Player](https://www.wiz.io/blog/lottie-player-supply-chain-attack)
