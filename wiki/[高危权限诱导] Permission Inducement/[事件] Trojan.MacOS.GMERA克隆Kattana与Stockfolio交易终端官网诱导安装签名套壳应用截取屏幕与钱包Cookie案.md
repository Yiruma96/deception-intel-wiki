---
title: "[事件] Trojan.MacOS.GMERA克隆Kattana与Stockfolio交易终端官网诱导安装签名套壳应用截取屏幕与钱包Cookie案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-07"
hop: "Hop-91B"
ui_self_check: "数字资产交易员收到私信推介访问像素级克隆Kattana界面的Cointrazer或Licatrade网站，下载带Apple开发者签名的Mac交易客户端正常看盘时，后台每分钟定时截取桌面屏幕并打包浏览器Cookie与钱包文件外传。"
---

# [事件] Trojan.MacOS.GMERA克隆Kattana与Stockfolio交易终端官网诱导安装签名套壳应用截取屏幕与钱包Cookie案

## 0. §四.4 界面诱骗一句话自检
> 数字资产交易员收到私信推介访问像素级克隆Kattana界面的Cointrazer或Licatrade网站，下载带Apple开发者签名的Mac交易客户端正常看盘时，后台每分钟定时截取桌面屏幕并打包浏览器Cookie与钱包文件外传。

## 1. 事件摘要与核心载体
趋势科技与ESET联合披露针对Mac股票与加密货币交易员的套壳木马战役Trojan.MacOS.GMERA：攻击者不仅伪造拼写近似的股票软件Stockfoli.app，更像素级克隆正版Kattana多交易所终端官网，换皮推出Cointrazer、Cupatrade、Licatrade与Trezarus四个虚假品牌并通过社交私信定向引流；下载的ZIP内含包裹正版交易客户端且附带有效Apple开发者签名的套壳App（直接通过Gatekeeper校验），交易员正常使用前台看盘界面时，后台隐蔽脚本建立反向终端会话并持续截屏、窃取浏览器Cookie及本地钱包。

## 2. 端侧交互行为链（4 阶段）
1. 克隆正版Kattana加密货币交易终端官网打造Cointrazer等假品牌站并通过私信定向邀约试用 → 2. 诱导交易员下载携带有效Apple Developer ID签名的套壳ZIP应用包零告警通过Gatekeeper → 3. 启动正版交易终端前台界面供用户正常看盘操作，同时加载隐藏加密脚本注册LaunchAgent驻留 → 4. 后台定时抓取屏幕截图（screencapture）、搜集浏览器Cookie与钱包私钥并建立远程交互式Shell

## 3. 权威披露原话与界面诱骗信号
> Rebranding the legitimate Kattana Mac trading application as Cointrazer, Cupatrade, Licatrade, and Trezarus on copycat websites with a valid developer signature, GMERA runs the real app up front while stealing browser cookies, cryptocurrency wallets, and screen captures over a remote terminal session.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR监控带开发者签名的金融看盘类App在后台隐藏目录释放Shell脚本、周期性调用screencapture静默截屏及维持硬编码IP反向交互Shell的套壳行为。

## 5. 权威一手信源
- [Mac Cryptocurrency Trading Application Rebranded and Bundled with GMERA Malware - ESET Research](https://www.eset.com/blog/en/research/mac-cryptocurrency-trading-application-rebranded-bundled-malware/)
- [Trojan.MacOS.GMERA Spoofs Stockfolio Trading App to Steal User Information - Trend Micro](https://www.trendmicro.com/en/research/19/i/mac-malware-that-spoofs-trading-app-steals-user-information-uploads-it-to-website.html)
