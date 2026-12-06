---
title: "[事件] OSX.Flashback借被黑站点弹出伪造Adobe Flash升级安装向导骗取管理员密码感染六十万Mac案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2012-04"
hop: "Hop-86A"
ui_self_check: "受害者浏览网页时弹出Flash插件过旧提示并下载挂载高仿Adobe安装向导包，按安装界面提示输入系统管理员密码后遭全局浏览器动态库劫持。"
---

# [事件] OSX.Flashback借被黑站点弹出伪造Adobe Flash升级安装向导骗取管理员密码感染六十万Mac案

## 0. §四.4 界面诱骗一句话自检
> 受害者浏览网页时弹出Flash插件过旧提示并下载挂载高仿Adobe安装向导包，按安装界面提示输入系统管理员密码后遭全局浏览器动态库劫持。

## 1. 事件摘要与核心载体
OSX.Flashback木马早期及主流变种通过被入侵网站弹出伪造Adobe Flash Player升级提示诱导macOS用户下载磁盘映像安装向导，并在安装过程中弹出系统管理员密码授权框；若用户输入密码则向全局应用注入DYLD动态库，若拒绝输密亦降级注入当前用户态Safari与Chrome进程劫持搜索与银行会话，累计感染全球逾60万台Mac终端。

## 2. 端侧交互行为链（4 阶段）
1. 被黑网站检测Mac访客弹出Flash插件缺失升级提示诱导下载伪造安装向导磁盘映像 → 2. 用户挂载映像双击高仿Adobe Flash安装器图标进入分步安装向导界面 → 3. 安装向导弹出系统管理员密码验证框诱导输入本机凭据（拒绝则自动降级用户态驻留） → 4. 利用DYLD_INSERT_LIBRARIES向Safari等浏览器注入恶意动态库劫持加密网页流量与凭据

## 3. 权威披露原话与界面诱骗信号
> Intego discovered the first variant of the now-infamous OSX/Flashback Trojan, delivered in the form of a fake Adobe Flash Player installer, which was widely reported to have infected 600,000 Macs.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别网页伪造多媒体插件升级落地页，并通过SG + HSDR拦截第三方安装向导篡改浏览器Info.plist或环境变量注入DYLD动态库的行为。

## 5. 权威一手信源
- [Adobe Flash Player is dead, yet 10% of Macs are infected with fake Flash malware](https://www.intego.com/mac-security-blog/adobe-flash-player-is-dead-yet-10-of-macs-infected-with-fake-flash-malware/)
