---
title: "[事件] Firefox与App Store曝数十款高仿Rabby OKX与假加密钱包扩展窃取助记词"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-46B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/浏览器与iOS"
date: "2026-10"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-46B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Firefox与App Store曝数十款高仿Rabby OKX与假加密钱包扩展窃取助记词

## 1. 事件摘要与核心载体
Socket（在 Firefox 扩展商店查获 16 款仿冒 Rabby/OKX 钱包扩展）与卡巴斯基（在 App Store 披露 26 款仿冒加密钱包应用，同期 Trust Wallet 生态另现 700 万美元失窃）警示：黑产借刷榜与高仿图标上架假钱包，诱导受害者导入助记词后静默外传异地恢复盗币。

## 2. 端侧交互行为链（4 阶段）
1. 复刻 Rabby、OKX、Trust Wallet 或 Phantom 图标名称上架浏览器扩展商店或应用商店 → 2. 借助刷评刷榜占据搜索前列诱导用户误装 → 3. 启动界面要求导入现有 12/24 词助记词恢复资产 → 4. 后台瞬间将助记词加密外传，攻击者异地导入钱包清空全部余额。

## 3. 权威披露原话与诱骗信号
> An exposed recovery phrase lets an attacker restore a wallet elsewhere and transfer its assets

## 4. 3B Agent 端侧防御与检测要点
安装浏览器钱包扩展务必从钱包官网直达链接跳转并核验官方开发者与百万级真实安装量，绝不在搜索结果首位盲装陌生克隆插件。

## 5. 权威一手信源
- [The Defiant (citing Socket): 16 Fake Rabby & OKX Extensions on Firefox](https://thedefiant.io/news/security/socket-finds-16-fake-rabby-and-okx-wallet-extensions-on-firefox)
- [Kaspersky Blog: Fake Crypto Wallet Apps on iOS & macOS](https://www.kaspersky.com/blog/ios-macos-fake-crypto-apps/55665/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_ChatZum_SignedBrowserPlugin_458a9ac0|[sample] macOS_ChatZum_SignedBrowserPlugin_458a9ac0（OSX.ChatZum有效签名Eyal Fishler浏览器插件劫持器：借正规安装器注入恶意插件窃取浏览会话）]]（`sha256:458a9ac08611` · 本地实样已落盘）
- [[samples/[sample] macOS_CoinThief_ExchangeExtStealer_7f32fdca|[sample] macOS_CoinThief_ExchangeExtStealer_7f32fdca（OSX.CoinThief比特币窃密木马：注入恶意浏览器扩展劫持交易所登录表单与钱包）]]（`sha256:7f32fdcaefee` · 本地实样已落盘）
