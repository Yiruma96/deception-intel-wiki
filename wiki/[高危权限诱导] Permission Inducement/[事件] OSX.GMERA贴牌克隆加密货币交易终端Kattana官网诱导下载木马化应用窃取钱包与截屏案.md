---
title: "[事件] OSX.GMERA贴牌克隆加密货币交易终端Kattana官网诱导下载木马化应用窃取钱包与截屏案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-07"
hop: "Hop-88A"
ui_self_check: "加密货币交易员受私信推介从精美的Cointrazer或Licatrade克隆网站下载安装Mac看盘软件，正常使用重命名后的Kattana交易界面时遭后台静默截屏与反弹终端控制。"
---

# [事件] OSX.GMERA贴牌克隆加密货币交易终端Kattana官网诱导下载木马化应用窃取钱包与截屏案

## 0. §四.4 界面诱骗一句话自检
> 加密货币交易员受私信推介从精美的Cointrazer或Licatrade克隆网站下载安装Mac看盘软件，正常使用重命名后的Kattana交易界面时遭后台静默截屏与反弹终端控制。

## 1. 事件摘要与核心载体
ESET与趋势科技追踪OSX.GMERA针对Mac加密货币投资者的贴牌投毒战役：攻击者直接复制正规量化看盘软件Kattana（及Stockfolio）客户端与官网设计，将其重新包装为Cointrazer、Cupatrade、Licatrade与Trezarus四个虚构品牌并通过社交私信一对一推介；受害者下载ZIP解压运行签名或重打包应用使用真实看盘功能时，隐藏LaunchAgent每分钟回传屏幕截图、窃取钱包与浏览器Cookie并建立远程终端会话。

## 2. 端侧交互行为链（4 阶段）
1. 像素级克隆正规加密交易软件Kattana官网并以Licatrade等虚构品牌私信推介给交易员 → 2. 受害者下载解压应用捆绑包并启动呈现完整真实行情图表的贴牌交易桌面端 → 3. 内嵌脚本在用户LaunchAgents写入隐藏配置连接硬编码IP建立反向终端Shell → 4. 后台静默截取桌面屏幕快照并搜刮本地加密货币钱包私钥文件与交易所登录Cookie

## 3. 权威披露原话与界面诱骗信号
> Not only did the GMERA malware authors wrap the legitimate Kattana Mac trading application to steal browser cookies, cryptocurrency wallets, and screen captures, they also rebranded it as Cointrazer, Cupatrade, Licatrade, and Trezarus on copycat websites.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR检测重打包贴牌金融桌面应用在启动QT/Electron主窗口同时注册隐藏LaunchAgent建立远程交互式PTY终端及周期性截屏的窃密行为。

## 5. 权威一手信源
- [Mac cryptocurrency trading application Kattana rebranded and bundled with GMERA malware](https://www.eset.com/blog/en/research/mac-cryptocurrency-trading-application-rebranded-bundled-malware/)
