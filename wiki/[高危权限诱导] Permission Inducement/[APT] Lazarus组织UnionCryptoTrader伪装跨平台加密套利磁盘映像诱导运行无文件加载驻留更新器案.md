---
title: "[APT] Lazarus组织UnionCryptoTrader伪装跨平台加密套利磁盘映像诱导运行无文件加载驻留更新器案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-01"
hop: "Hop-88B"
ui_self_check: "加密货币从业者受高收益智能套利宣传吸引挂载UnionCryptoTrader磁盘映像拖入Applications启动，看到套利登录界面并输入系统提权密码后/Library目录被植入root级常驻后门。"
---

# [APT] Lazarus组织UnionCryptoTrader伪装跨平台加密套利磁盘映像诱导运行无文件加载驻留更新器案

## 0. §四.4 界面诱骗一句话自检
> 加密货币从业者受高收益智能套利宣传吸引挂载UnionCryptoTrader磁盘映像拖入Applications启动，看到套利登录界面并输入系统提权密码后/Library目录被植入root级常驻后门。

## 1. 事件摘要与核心载体
Objective-See与SentinelOne披露朝鲜Lazarus组织针对Web3群体的UnionCryptoTrader（又名JMTTrader演进版）攻击行动：通过精美官方网站推介支持多交易所自动搬砖的macOS桌面端磁盘映像，诱导用户拖入/Applications启动并批准提权，在/Library/UnionCrypto目录下部署以root权限常驻的unioncryptoupdater守护程序，执行纯内存态加载与远控指令下发以盗取交易所API密钥和钱包。

## 2. 端侧交互行为链（4 阶段）
1. 搭建宣称AI跨交易所智能套利的UnionCryptoTrader专业网站诱骗加密投资者下载DMG → 2. 用户挂载磁盘映像将应用拖入/Applications目录双击打开套利客户端界面 → 3. 安装或更新流程诱导授予管理员root权限将unioncryptoupdater写入系统/Library目录 → 4. 守护进程以root身份开机常驻连接C2拉取内存态后门窃取本地私钥与交易平台凭据

## 3. 权威披露原话与界面诱骗信号
> Attributed to Lazarus, UnionCryptoTrader masquerades as a cryptocurrency trading application installed into /Applications/UnionCryptoTrader.app while persisting a root daemon at /Library/UnionCrypto/unioncryptoupdater to execute second-stage payloads.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别虚构加密货币量化套利官网，并通过SG + HSDR审计新装交易客户端向系统级/Library目录注册无历史信誉root守护进程的行为。

## 5. 权威一手信源
- [The Mac Malware of 2019: Lazarus UnionCryptoTrader Analysis](https://objective-see.org/blog/blog_0x53.html)
