---
title: "[事件] OSX DarthMiner伪装热门设计软件破解补丁诱导提权安装流氓根证书与挖矿模块案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-12"
hop: "Hop-84A"
ui_self_check: "受害者在运行伪装成知名设计套件一键破解补丁的自动化程序界面及管理员授权弹窗中，被免费激活正版设计软件的话术诱惑，双击放行脚本并输入密码授予高权限修改系统信任库。"
---

# [事件] OSX DarthMiner伪装热门设计软件破解补丁诱导提权安装流氓根证书与挖矿模块案

## 0. §四.4 界面诱骗一句话自检
> 受害者在运行伪装成知名设计套件一键破解补丁的自动化程序界面及管理员授权弹窗中，被免费激活正版设计软件的话术诱惑，双击放行脚本并输入密码授予高权限修改系统信任库。

## 1. 事件摘要与核心载体
OSX DarthMiner冒充热门设计软件破解补丁诱导双击提权运行，前台打开真实破解器掩护，后台拉取远控后门与挖矿模块并可静默安装流氓根证书劫持流量。

## 2. 端侧交互行为链（4 阶段）
1. 将恶意自动化脚本程序伪装成热门设计软件破解补丁在非官方渠道传播 → 2. 诱导用户双击确认运行脚本并下载打开真实破解工具界面实施障眼法 → 3. 后台检测绕过主机防火墙后连接开源远控服务端并创建启动代理持久化 → 4. 植入门罗币挖矿模块消耗算力并具备向系统信任库安装代理根证书劫持流量的能力

## 3. 权威披露原话与界面诱骗信号
> Interestingly, there's code in that script to download and install a root certificate associated with the mitmproxy software, which is software capable of intercepting all web traffic, including (with the aid of the certificate) encrypted “https” traffic.

## 4. 3B Agent 端侧防御与检测要点
严禁运行非官方破解工具，实时监控自动化脚本向系统钥匙串注入自签名根证书及创建挖矿启动项的行为。

## 5. 权威一手信源
- [Mac malware combines EmPyre backdoor and XMRig miner - Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2018/12/mac-malware-combines-empyre-backdoor-and-xmrig-miner)
- [The Mac Malware of 2018: A Comprehensive Analysis - Jamf](https://www.jamf.com/blog/the-mac-malware-of-2018/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_CoinMiner_FakeAdobeACC_fabe0b41|[sample] macOS_CoinMiner_FakeAdobeACC_fabe0b41（macOS挖矿窃权样本CoinMiner：ad-hoc签名冒用com.adobe.acc.installer欺骗安全审计）]]（`sha256:fabe0b41fb5b` · 本地实样已落盘）
- [[samples/[sample] macOS_DarthMiner_SignedAdobeZii_51678e33|[sample] macOS_DarthMiner_SignedAdobeZii_51678e33（OSX.DarthMiner有效签名Fatih Eroglu伪装盗版激活器Adobe Zii.app：LSUIElement隐身+osascript拉载荷）]]（`sha256:51678e33f687` · 本地实样已落盘）
