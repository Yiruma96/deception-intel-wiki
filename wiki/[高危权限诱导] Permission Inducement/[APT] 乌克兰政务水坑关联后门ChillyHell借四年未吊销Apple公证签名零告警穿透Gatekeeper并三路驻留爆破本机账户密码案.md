---
title: "[APT] 乌克兰政务水坑关联后门ChillyHell借四年未吊销Apple公证签名零告警穿透Gatekeeper并三路驻留爆破本机账户密码案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "乌克兰及跨国政企目标"
date: "2025-09"
hop: "Hop-104B"
ui_self_check: "受害者受网页或云盘链接诱导下载运行伪装办公绘图软件eDrawMaxBeta2023或applet.app的Mac程序时，因样本早在2021年便成功通过苹果官方Notarization公证且证书四年未被吊销，macOS Gatekeeper全程零危险拦截直接放行，后台植入伪装com.apple.qtop的守护项并下载密码爆破器破解本机所有账户口令。"
---

# [APT] 乌克兰政务水坑关联后门ChillyHell借四年未吊销Apple公证签名零告警穿透Gatekeeper并三路驻留爆破本机账户密码案

## 0. §四.4 界面诱骗一句话自检
> 受害者受网页或云盘链接诱导下载运行伪装办公绘图软件eDrawMaxBeta2023或applet.app的Mac程序时，因样本早在2021年便成功通过苹果官方Notarization公证且证书四年未被吊销，macOS Gatekeeper全程零危险拦截直接放行，后台植入伪装com.apple.qtop的守护项并下载密码爆破器破解本机所有账户口令。

## 1. 事件摘要与核心载体
Jamf Threat Labs结合Mandiant早期涉乌政务车险水坑（`UNC4487`）线索深度拆解重出江湖的模块化macOS后门`ChillyHell`：该样本（伪装为`eDrawMaxBeta2023.app`内置编译SSH服务端，或托管于Dropbox伪装为`applet.app`）早在2021年即持有真实Apple开发者签名（如`TEAMID: F645668Q3H`）并**成功通过苹果官方Notarization公证**，直至2025年9月Jamf通报苹果前其公证通行证持续有效长达四年且VirusTotal零检出；受害者受网页“需安装此组件”话术诱导双击运行时Gatekeeper视同完全合法软件放行；后门随即支持普通用户态`~/Library/LaunchAgents/com.apple.qtop.plist`、提权态`/Library/LaunchDaemons/com.apple.qtop.plist`（落盘`/usr/local/bin/qtop`）与Shell配置文件三路持久化，罕见内置文件时间戳元数据篡改（Timestomping）能力，并枚举本机所有用户名从C2拉取专用工具本地暴力破解账户密码。

## 2. 端侧交互行为链（4 阶段）
1. 通过被攻陷的政务必用网站或公共云盘诱导Mac目标下载伪装`eDrawMaxBeta2023.app`或`applet.app`的恶意应用包 → 2. 凭借真实Developer ID签名与长达四年未失效的Apple官方Notarization公证票据，双击启动时零异常告警直接通过Gatekeeper → 3. 按当前权限等级自动部署`com.apple.qtop.plist`（LaunchAgent / LaunchDaemon）或终端会话钩子三路驻留，并篡改文件时间戳对抗取证 → 4. 枚举本机系统账户清单并从C2拉取密码破解模块在本地爆破用户口令以横向提权与窃密

## 3. 权威披露原话与界面诱骗信号
> Jamf Threat Labs与Dark Reading披露，关联乌克兰官员攻击行动的模块化macOS后门ChillyHell伪装成eDrawMaxBeta2023与applet.app，自2021年起成功通过Apple官方公证（Notarization）长达四年零检出，以com.apple.qtop伪系统名三路持久化并拉取爆破模块破解本机账户密码。

## 4. 3B Agent 端侧防御与检测要点
此案印证“通过Apple公证绝非无毒保证”：端侧HSDR严禁盲信Notarization签名白名单，须拦截任何第三方Team ID签名进程释放`com.apple.*`命名空间的LaunchAgent/LaunchDaemon、调用`utimes`/`setattrlist`回拨文件时间戳及高频尝试PAM本地账户口令认证的行为。

## 5. 权威一手信源
- [ChillyHell: A Deep Dive into a Notarized Modular macOS Backdoor Targeting Officials - Jamf Threat Labs](https://www.jamf.com/blog/chillyhell-a-modular-macos-backdoor/)
- [Dormant Notarized macOS Backdoor ChillyHell Resurfaces with Three Persistence Modes & Password Brute-Forcing - Dark Reading](https://www.darkreading.com/endpoint-security/dormant-macos-backdoor-chillyhell-resurfaces)
