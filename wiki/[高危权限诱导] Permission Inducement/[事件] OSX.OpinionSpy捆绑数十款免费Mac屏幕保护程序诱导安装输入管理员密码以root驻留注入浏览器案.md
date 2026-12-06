---
title: "[事件] OSX.OpinionSpy捆绑数十款免费Mac屏幕保护程序诱导安装输入管理员密码以root驻留注入浏览器案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2010-06"
hop: "Hop-90B"
ui_self_check: "受害者从软件下载站获取免费Mac精美屏幕保护程序或音频转换器并在安装向导中输入本机管理员密码后，即使事后删除屏保原文件，无界面root守护进程仍常驻扫描全盘并向Safari注入代码窃密。"
---

# [事件] OSX.OpinionSpy捆绑数十款免费Mac屏幕保护程序诱导安装输入管理员密码以root驻留注入浏览器案

## 0. §四.4 界面诱骗一句话自检
> 受害者从软件下载站获取免费Mac精美屏幕保护程序或音频转换器并在安装向导中输入本机管理员密码后，即使事后删除屏保原文件，无界面root守护进程仍常驻扫描全盘并向Safari注入代码窃密。

## 1. 事件摘要与核心载体
Intego披露捆绑在数十款免费Mac应用与热门屏幕保护程序安装器中的高危间谍软件OSX/OpinionSpy：利用冗长隐晦的条款作掩护，在安装精美屏保时弹出管理员密码框骗取root最高权限写入系统级launchd；驻留后不仅开启8254端口HTTP后门、扫描本地及局域网共享卷全部文档、嗅探网卡数据包，更在内存中直接向运行态Safari、Firefox与iChat注入代码窃取账密与信用卡信息，且删除原屏保无法清除该后门。

## 2. 端侧交互行为链（4 阶段）
1. 热门免费软件站分发捆绑隐藏下载脚本的数十款Mac精美屏幕保护程序安装向导 → 2. 屏保安装过程弹出系统认证框诱导用户输入管理员密码授予root级安装权限 → 3. 后台静默下载无界面间谍组件注册系统级launchd守护服务脱离原屏保独立存活 → 4. 内存态动态注入Safari、Firefox与iChat进程窃取浏览凭据并嗅探局域网流量加密外传

## 3. 权威披露原话与界面诱骗信号
> Installed by a long list of free Mac screensavers that request an administrator's password on installation, OSX/OpinionSpy runs headless as root via launchd, scans local and network volumes, and injects code into running Safari, Firefox, and iChat processes.

## 4. 3B Agent 端侧防御与检测要点
通过SG对纯展示型屏幕保护程序（.saver）安装向导索取root管理员密码注册系统级LaunchDaemons的行为给出越权预警，并由HSDR严防跨进程浏览器内存注入。

## 5. 权威一手信源
- [Intego Security Alert: OSX/OpinionSpy Spyware Installed by Freely Distributed Mac Screensavers](https://www.intego.com/mac-security-blog/intego-security-alert-osxopinionspy-spyware-installed-by-freely-distributed-mac-applications/)
- [Mac Spyware Piggybacking on Free Screensavers Requests Root Password and Injects into Safari](https://www.theguardian.com/technology/blog/2010/jun/02/apple-spyware-intego-discovery)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_OpinionSpy_TrojanScreensaver_44822284|[sample] macOS_OpinionSpy_TrojanScreensaver_44822284（OSX.OpinionSpy捆绑7art_Crystal_Clock屏保安装器：IzPack Java向导骗输管理员密码root驻留监控）]]（`sha256:448222840285` · 本地实样已落盘）
