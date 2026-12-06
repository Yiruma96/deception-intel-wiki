---
title: "[APT] Lazarus组织AppleJeus行动搭建高仿量化交易官网提供签名安装向导诱输密码植入Fallchill后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-08"
hop: "Hop-86A"
ui_self_check: "加密货币交易所员工从精美的Celas Trade Pro官网下载带签名的macOS安装向导包，按Installer向导输入管理员密码完成安装并看到正常看盘界面。"
---

# [APT] Lazarus组织AppleJeus行动搭建高仿量化交易官网提供签名安装向导诱输密码植入Fallchill后门案

## 0. §四.4 界面诱骗一句话自检
> 加密货币交易所员工从精美的Celas Trade Pro官网下载带签名的macOS安装向导包，按Installer向导输入管理员密码完成安装并看到正常看盘界面。

## 1. 事件摘要与核心载体
卡巴斯基披露朝鲜Lazarus组织发起Operation AppleJeus，虚构加密货币量化交易公司Celas LLC并搭建专业官网，向交易所从业者推介带有效开发者证书签名的Celas Trade Pro苹果安装向导；受害者在原生Installer向导界面授权安装并启动正常QT交易看盘窗口后，隐藏点文件plist自动带CheckUpdate参数拉起伪装更新器植入Fallchill全权远控后门。

## 2. 端侧交互行为链（4 阶段）
1. 搭建逼真加密货币自动交易软件Celas Trade Pro官网并定向联系交易所员工试用 → 2. 目标下载带有效证书签名的macOS磁盘映像安装向导并在Installer界面输入密码完成安装 → 3. 前台正常启动跨平台QT编写的加密货币行情看盘界面掩护隐藏点文件LaunchAgent注册 → 4. 后台以CheckUpdate正常参数伪装拉起Updater更新进程连接C2下载执行Fallchill后门

## 3. 权威披露原话与界面诱骗信号
> Once the Celas Trade Pro app is installed on macOS, it starts the Updater application on the system load via a file named .com.celastradepro.plist, which starts with a dot symbol to make it unlisted in the Finder app, delivering the Fallchill backdoor.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR对金融与Web3桌面客户端安装包的postinstall脚本及点号隐藏LaunchAgents带参拉起二进制下载器的链路实施严格行为审计。

## 5. 权威一手信源
- [Operation AppleJeus: Lazarus hits cryptocurrency exchange with fake installer and macOS malware](https://securelist.com/operation-applejeus/87553/)
