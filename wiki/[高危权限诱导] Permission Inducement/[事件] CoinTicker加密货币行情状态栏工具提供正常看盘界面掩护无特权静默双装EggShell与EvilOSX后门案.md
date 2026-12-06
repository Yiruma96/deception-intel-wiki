---
title: "[事件] CoinTicker加密货币行情状态栏工具提供正常看盘界面掩护无特权静默双装EggShell与EvilOSX后门案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-10"
hop: "Hop-91B"
ui_self_check: "Mac用户从仿冒域名下载安装菜单栏实时币价小工具CoinTicker，顶部状态栏正常刷新比特币与以太坊价格且全程未索要root密码，但后台已在普通用户权限下静默植入两款开源远控后门。"
---

# [事件] CoinTicker加密货币行情状态栏工具提供正常看盘界面掩护无特权静默双装EggShell与EvilOSX后门案

## 0. §四.4 界面诱骗一句话自检
> Mac用户从仿冒域名下载安装菜单栏实时币价小工具CoinTicker，顶部状态栏正常刷新比特币与以太坊价格且全程未索要root密码，但后台已在普通用户权限下静默植入两款开源远控后门。

## 1. 事件摘要与核心载体
Malwarebytes（Thomas Reed）披露针对Mac数字货币人群的隐蔽木马CoinTicker（OSX.EvilEgg）：应用通过近似域名coin-sticker.com分发，安装启动后在macOS顶部菜单栏完全正常地实时展示BTC、ETH等主流币种行情，且全程不弹任何管理员提权窗口以避免引起警觉；但在普通用户权限下，主程序后台静默调用curl与openssl从GitHub拉取解密隐藏Python脚本，同时部署定制版EvilOSX与EggShell双开源后门并写入LaunchAgent驻留，实现录音拍照、浏览器密码提取与反向Shell控制。

## 2. 端侧交互行为链（4 阶段）
1. 通过近似拼写域名分发界面精巧的macOS菜单栏实时加密货币价格看盘工具CoinTicker → 2. 用户打开应用在顶部菜单栏正常查看币价行情且因全程零管理员密码弹窗而毫无防备 → 3. 后台在普通用户权限下静默调用curl下载加密载荷并用openssl解密出隐藏Python控制脚本 → 4. 同时拉起EggShell与定制EvilOSX双反向Shell后门并写入隐藏LaunchAgent实现持久化窃密

## 3. 权威披露原话与界面诱骗信号
> CoinTicker appears to be a legitimate macOS menu-bar app displaying Bitcoin and Ethereum prices while requiring no root permissions, yet covertly runs curl and openssl in the background to install both the EggShell and EvilOSX backdoors with persistent user LaunchAgents.

## 4. 3B Agent 端侧防御与检测要点
通过端侧HSDR监测菜单栏小工具类App在启动期调用shell管道执行curl + openssl解密落地隐藏脚本并建立/dev/tcp反向交互Shell的无提权驻留链。

## 5. 权威一手信源
- [Mac Cryptocurrency Ticker App CoinTicker Installs EggShell and EvilOSX Backdoors - Malwarebytes](https://www.malwarebytes.com/blog/news/2018/10/mac-cryptocurrency-ticker-app-installs-backdoors)
- [CoinTicker (EvilEgg) Analysis - Check Point macOS Malware Encyclopedia](https://macos.checkpoint.com/families/CoinTicker/)
