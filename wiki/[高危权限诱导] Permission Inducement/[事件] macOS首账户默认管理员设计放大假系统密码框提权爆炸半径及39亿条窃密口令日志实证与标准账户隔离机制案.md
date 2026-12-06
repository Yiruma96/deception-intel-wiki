---
title: "[事件] macOS首账户默认管理员设计放大假系统密码框提权爆炸半径及39亿条窃密口令日志实证与标准账户隔离机制案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球个人与办公Mac（年度430万台主机感染窃密木马基线）"
date: "2025-02"
hop: "Hop-105B"
ui_self_check: "由于macOS开箱创建的第一个用户账户默认即为拥有sudo与系统级安装特权的管理员（Administrator）账户，绝大多数单人使用的Mac机主日常均以管理员身份裸奔登录——一旦在Google赞助广告下载的伪装应用或假系统设置密码框中输入日常登录口令，木马瞬间同步拿到整机root最高权限。"
---

# [事件] macOS首账户默认管理员设计放大假系统密码框提权爆炸半径及39亿条窃密口令日志实证与标准账户隔离机制案

## 0. §四.4 界面诱骗一句话自检
> 由于macOS开箱创建的第一个用户账户默认即为拥有sudo与系统级安装特权的管理员（Administrator）账户，绝大多数单人使用的Mac机主日常均以管理员身份裸奔登录——一旦在Google赞助广告下载的伪装应用或假系统设置密码框中输入日常登录口令，木马瞬间同步拿到整机root最高权限。

## 1. 事件摘要与核心载体
老牌Mac安全厂商Intego结合全球年度网络犯罪报告（单年至少430万台计算机感染窃密木马、多达**39亿条密码源自窃密木马日志**，其中Google搜索置顶赞助广告甚至App Store内混入的假密码管理器成为Mac端重灾区）与macOS账户权限架构分析，深刻指出了放大Mac端密码框诱骗危害的底层人因与系统默认配置缺陷：在macOS出厂初始化向导中，**用户创建的第一个账户默认即被赋予完整系统管理员（Administrator）权限**，且超过九成个人Mac用户从不创建第二个降权标准账户（Standard User）作为日常使用账户；这导致攻击者通过搜索广告投递伪装应用弹出`osascript`假密码框骗取“当前开机登录密码”时，无需任何提权漏洞便自动获得了属于`admin`/`wheel`组的`sudo`最高特权，可任意修改`Security & Privacy`、`Sharing`与`LaunchDaemons`。

## 2. 端侧交互行为链（4 阶段）
1. 黑产购买Google搜索置顶赞助广告冒充常用Mac软件（甚至混入伪装密码管理器），诱导默认使用首账户（管理员身份）登录的机主下载运行 → 2. 木马弹出仿冒System Settings鉴定框诱导用户输入“本机登录密码” → 3. 因macOS首账户默认即具备完整Administrator与`sudoers`特权，单一登录口令瞬间解锁钥匙串并直接转化为整机root级控制权 → 4. 攻击者无阻拦篡改安全与共享设置、植入系统级守护进程，并将搜刮的浏览器与钥匙串凭据汇入全球数十亿规模的Stealer日志黑市

## 3. 权威披露原话与界面诱骗信号
> Intego安全分析指出，全球窃密木马单年已窃取多达39亿条密码且Google赞助广告成为Mac端主要感染源；由于macOS默认将首个用户账户设为拥有安装与修改安全设置特权的Administrator账户，用户日常以管理员身份登录一旦被假弹窗骗取口令将直接导致全盘高危失陷。

## 4. 3B Agent 端侧防御与检测要点
在端侧3B Agent基线配置向导中推行“管理员与日常账户读写分离”架构：引导单人Mac用户创建独立管理员账户后将日常登录账户降级为标准用户（Standard Account），使针对当前登录用户名发起的`osascript`/`sudo`密码欺骗因当前UID不在`sudoers`组而天然丧失root提权能力。

## 5. 权威一手信源
- [10 Mac Security & Privacy Features: Default First-Account Administrator Risks & Standard Account Isolation - Intego](https://www.intego.com/mac-security-blog/8-mac-security-and-privacy-features-to-set-up-right-away/)
- [Report: 3.9 Billion Passwords Stolen by Infostealer Malware & Google Sponsored Ad Mac Trojans - Intego](https://www.intego.com/mac-security-blog/report-3-9-billion-passwords-stolen-by-infostealer-malware/)
