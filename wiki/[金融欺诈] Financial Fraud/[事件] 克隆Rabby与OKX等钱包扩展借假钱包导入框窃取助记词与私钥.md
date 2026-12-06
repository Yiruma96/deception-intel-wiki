---
title: "[事件] 克隆Rabby与OKX等钱包扩展借假钱包导入框窃取助记词与私钥"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-65B"
region: "全球 / Web3浏览器用户"
date: "2026-10"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-65B"
  - "端侧界面诱骗"
---

# [事件] 克隆Rabby与OKX等钱包扩展借假钱包导入框窃取助记词与私钥

## 0. §四.4 界面诱骗一句话自检

> 受害者在浏览器扩展商店误装仿冒Rabby、OKX或以太坊钱包的克隆扩展后，在扩展弹出的假钱包导入与恢复输入框中被引导填入助记词和私钥，导致钱包控制权彻底丧失。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-65B` ｜ **活跃地区**：全球 / Web3浏览器用户 ｜ **时间**：`2026-10`
- **核心摘要**：攻击者在Firefox及Chrome扩展商店批量上架16款仿冒Rabby、OKX及名为Safery的假加密钱包扩展，借高仿导入与恢复钱包界面诱骗用户输入助记词与私钥，再经云端或链上微交易隐蔽回传盗币。

## 2. 端侧用户诱导行为链（四步法）

1. 在浏览器官方扩展商店上架名称与图标高仿知名钱包的克隆插件 → 2. 受害者搜索安装后打开扩展并点击导入已有钱包 → 3. 假钱包恢复界面诱导用户输入12或24词助记词及私钥 → 4. 扩展截取助记词并外传至攻击者控制的Worker或链上地址洗劫资产

## 3. 一手通报与诱骗话术原话

> Import your existing wallet by entering your secret recovery phrase or private key.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

仅通过钱包项目官网直达链接核对开发者与安装量后安装扩展，绝不在来源未经核实的浏览器插件弹窗中输入助记词。

## 5. 一手核验信源

1. [The Hacker News: 16 Malicious Firefox Extensions Pose as Rabby and OKX Wallets to Steal Recovery Phrases](https://thehackernews.com/2026/10/16-malicious-firefox-extensions-pose-as.html)
2. [The Hacker News (citing Socket & Koi Security): Fake Chrome Extension Safery Steals Ethereum Wallet Seed Phrases](https://thehackernews.com/2025/11/fake-chrome-extension-safery-steals.html)
