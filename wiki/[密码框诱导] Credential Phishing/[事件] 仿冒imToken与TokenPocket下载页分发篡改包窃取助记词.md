---
title: "[事件] 仿冒imToken与TokenPocket下载页分发篡改包窃取助记词"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-61B"
region: "中国大陆 / 亚太"
date: "2023-04"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-61B"
  - "端侧界面诱骗"
---

# [事件] 仿冒imToken与TokenPocket下载页分发篡改包窃取助记词

## 0. §四.4 界面诱骗一句话自检

> 受害者从百度竞价广告或第三方镜像站的高仿钱包下载页安装篡改版APK/IPA后，在假钱包助记词导入界面被诱导输入12词助记词，致资产遭洗劫。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61B` ｜ **活跃地区**：中国大陆 / 亚太 ｜ **时间**：`2023-04`
- **核心摘要**：诈骗分子在百度购买imToken等钱包广告位并渗透第三方镜像站，借高仿下载页分发篡改安装包，诱导用户导入助记词后后台窃取，致受害者单案损失逾50万USDT。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者在搜索引擎竞价与第三方APK镜像站上架仿冒imToken等钱包下载页 → 2. 受害者误信排名靠前的假官网并下载篡改版安装包 → 3. 假钱包界面诱导创建或导入12词助记词 → 4. 木马将助记词秘密回传攻击者服务器并洗劫资产

## 3. 一手通报与诱骗话术原话

> He searched imToken on Baidu and clicked a link to a fake website, which led to the download of a fake wallet APP and the loss.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应禁止从搜索引擎广告及非官方第三方站点安装金融钱包应用，并在安装阶段核验应用签名证书与官方包名哈希。

## 5. 一手核验信源

1. [SlowMist: Investigation and Analysis of Third-party Sources of Fake Web3 Wallets - SlowMist](https://slowmist.medium.com/slowmist-investigation-and-analysis-of-third-party-sources-of-fake-web3-wallets-dfaaf820b804)
2. [Wallet Security Newsletter #1: Fake websites and wallets - imToken](https://token.im/blog/en-us/articles/4402167159449-Wallet-Security-Newsletter-1-Fake-websites-and-wallets-)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] iOS_SeaFlower_MetaMask_ZeroDylib_DirectJSBundlePatch_IPA_7f855542|iOS SeaFlower 藏海花木马化 MetaMask v3.0.1 IPA（零注入动态库 + 直接篡改 19.98MB main.jsbundle 源码级后门 + 个人超级签实样）]]（`7f8555421a9b`，`iOS`，永久落盘验证）
- [[samples/[sample] iOS_SeaFlower_Trojanized_TokenPocket_IPA_SuperSign_DylibHook_46002ac5|iOS SeaFlower 藏海花木马化 TokenPocket 钱包 IPA（38MB 完整包 + 超级签 SuperSign GNY64NUGXC + libpocketDylib 助记词窃取实样）]]（`46002ac5a0ca`，`iOS`，永久落盘验证）
