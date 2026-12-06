---
title: "[事件] ElectroRAT虚构三家加密交易与扑克软件公司诱导六千五百名用户安装木马化Mac客户端截屏记录助记词案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-01"
hop: "Hop-91B"
ui_self_check: "加密货币玩家受论坛推广帖吸引访问精美的Jamm、eTrade或DaoPoker官网下载安装macOS桌面客户端后，前台展示逼真交易或德州扑克界面，后台Go语言远控模块却全程记录键盘输入并高频截屏盗空钱包。"
---

# [事件] ElectroRAT虚构三家加密交易与扑克软件公司诱导六千五百名用户安装木马化Mac客户端截屏记录助记词案

## 0. §四.4 界面诱骗一句话自检
> 加密货币玩家受论坛推广帖吸引访问精美的Jamm、eTrade或DaoPoker官网下载安装macOS桌面客户端后，前台展示逼真交易或德州扑克界面，后台Go语言远控模块却全程记录键盘输入并高频截屏盗空钱包。

## 1. 事件摘要与核心载体
Intezer披露筹备长达一年、累计感染逾6,500名加密货币用户的跨平台社工战役Operation ElectroRAT：攻击者从零虚构并开发了Jamm、eTrade（加密资产交易管理工具）与DaoPoker（区块链扑克游戏）三款完整图形界面应用及配套官方网站、社媒水军账号在Bitcointalk等社区大力推广；当macOS用户下载安装运行逼真的前台应用并批准辅助与访问权限后，内嵌Go语言编写的ElectroRAT通过Pastebin获取C2地址，持续监控键鼠输入、截取屏幕助记词并全盘搜刮私钥文件掏空多链钱包。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者虚构Jamm、eTrade与DaoPoker三款区块链应用品牌搭建官网并在加密论坛雇水军造势引流 → 2. 诱导macOS等平台投资者下载运行拥有真实UI交互的交易管理或扑克游戏客户端降低戒心 → 3. 后台Go语言远控进程查询Pastebin隐蔽死信箱解析C2服务器并写入开机自启动项 → 4. 实时捕获键盘密码与屏幕截图、全盘扫描多链钱包私钥文件并执行远程控制台指令清空资产

## 3. 权威披露原话与界面诱骗信号
> Infecting at least 6,500 cryptocurrency users, Operation ElectroRAT built fake companies and functional-looking macOS apps named Jamm, eTrade, and DaoPoker from scratch to lure victims into running an intrusive Go-based RAT capable of keylogging, taking screenshots, and draining wallets.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR监测新装第三方加密货币辅助工具与游戏客户端连接Pastebin等公共文本站获取C2配置并并发调用全局键盘监听与高频屏幕抓图的窃密行为。

## 5. 权威一手信源
- [Operation ElectroRAT: Attacker Creates Fake Crypto Apps Jamm and DaoPoker to Drain Wallets](https://threatpost.com/electrorat-drains-cryptocurrency-wallet-funds-of-thousands/162705/)
- [MBC Malware Behavior Catalog: ElectroRAT macOS Keylogging and Screenshot Analysis](https://github.com/MBCProject/mbc-markdown/blob/main/xample-malware/electrorat.md)
