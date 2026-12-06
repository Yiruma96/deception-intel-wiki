---
title: "[事件] CookieMiner伪装合法Mac软件诱导运行同步窃取浏览器交易所Cookie与本地iTunes备份短信验证码击穿MFA案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-01"
hop: "Hop-91B"
ui_self_check: "加密货币交易者在Mac上被诱导运行伪装软件后，不仅Safari与Chrome中保存的币安、Coinbase登录Cookie和钥匙串密码被盗，连iPhone同步在本机iTunes备份目录中的2FA验证短信也被一并提走。"
---

# [事件] CookieMiner伪装合法Mac软件诱导运行同步窃取浏览器交易所Cookie与本地iTunes备份短信验证码击穿MFA案

## 0. §四.4 界面诱骗一句话自检
> 加密货币交易者在Mac上被诱导运行伪装软件后，不仅Safari与Chrome中保存的币安、Coinbase登录Cookie和钥匙串密码被盗，连iPhone同步在本机iTunes备份目录中的2FA验证短信也被一并提走。

## 1. 事件摘要与核心载体
Palo Alto Networks Unit 42揭露专门针对Mac加密货币投资者的组合窃密木马CookieMiner：伪装正常Mac软件诱导用户运行驻留后，木马精准提取Chrome与Safari浏览器中关联Binance、Coinbase、Bitstamp等主流交易所的身份认证Cookie与已存登录密码及信用卡数据，并进一步搜刮Mac本地iTunes手机备份文件夹中的iPhone短信与iMessage记录，使攻击者集齐“账号密码 + 免异地风控会话Cookie + 手机短信验证码”三要素直接绕过多因素认证洗劫资产。

## 2. 端侧交互行为链（4 阶段）
1. 面向Mac数字货币交易群体伪装正常工具软件诱导下载运行并注册EmPyre后门连接 → 2. 提取Chrome与Safari本地数据库中主流加密交易所的持久化登录态Cookie与保存密码 → 3. 导出钥匙串凭据并遍历Mac本地MobileSync/Backup目录窃取关联iPhone备份的短信记录 → 4. 组合会话Cookie、登录口令与备份短信验证码无缝绕过交易所异地登录风控与双因素核验盗币

## 3. 权威披露原话与界面诱骗信号
> Targeting Mac cryptocurrency users, CookieMiner steals Chrome and Safari authentication cookies for exchanges like Binance and Coinbase, saved passwords, wallet keys, and iPhone text messages from local Mac iTunes backups to bypass multi-factor authentication.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR严密监控非苹果同步与非浏览器进程越权并发读取Safari/Chrome Cookie库、Keychain以及~/Library/Application Support/MobileSync/Backup手机备份目录。

## 5. 权威一手信源
- [Mac Malware CookieMiner Steals Cryptocurrency Exchanges' Cookies and iTunes SMS Backups - Unit 42](https://unit42.paloaltonetworks.com/mac-malware-steals-cryptocurrency-exchanges-cookies/)
