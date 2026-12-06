---
title: "[事件] Gooligan捆绑第三方商店实用工具诱导侧载日均感染一万三千台终端窃取超百万Google认证令牌案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "亚洲与全球"
date: "2016-11"
hop: "Hop-89B"
ui_self_check: "受害者在第三方应用市场或钓鱼短信链接下载免费清理加速与实用工具侧载安装后，设备在后台被静默提权窃走本机已登录Google账户OAuth令牌并以机主名义每天自动装包刷五星好评。"
---

# [事件] Gooligan捆绑第三方商店实用工具诱导侧载日均感染一万三千台终端窃取超百万Google认证令牌案

## 0. §四.4 界面诱骗一句话自检
> 受害者在第三方应用市场或钓鱼短信链接下载免费清理加速与实用工具侧载安装后，设备在后台被静默提权窃走本机已登录Google账户OAuth令牌并以机主名义每天自动装包刷五星好评。

## 1. 事件摘要与核心载体
Check Point披露突破一百万Google账户失窃大关的安卓恶意战役Gooligan：攻击者将恶意代码注入数十款看似合法的系统增强、清理与美化工具在第三方应用商店及钓鱼链接分发，日均诱导1.3万台设备侧载运行；落地后拉取提权包盗取手机存储的Gmail、Google Drive、Google Photos与G Suite企业账户认证Token绕过两步验证，并每天代表受害者在Google Play静默安装3万款推广应用代写五星好评。

## 2. 端侧交互行为链（4 阶段）
1. 第三方应用市场与钓鱼网页分发数十款伪装免费付费破解版或清理工具的安卓包 → 2. 诱导用户开启未知来源侧载启动伪装工具后连接C2拉取静默Root提权模块 → 3. 注入系统服务直接提取设备AccountManager中保存的Google全系云服务OAuth认证令牌 → 4. 劫持令牌越权访问企业邮箱云盘并操控Google Play每日自动静默安装推广应用代刷高分评价

## 3. 权威披露原话与界面诱骗信号
> Spreading through legitimate-looking apps on third-party stores and phishing links at 13,000 devices per day, Gooligan breached over one million Google accounts by stealing authentication tokens for Gmail, Docs, and Drive while fraudulently installing and rating Play Store apps.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger阻断第三方盗版免费市场侧载引流，并通过SG + HSDR监控非系统进程异常读取系统账户OAuth Token数据库及后台静默调起商店装包刷评。

## 5. 权威一手信源
- [More Than 1 Million Google Accounts Breached by Gooligan Android Malware Campaign](https://www.checkpoint.com/press-releases/1-million-google-accounts-breached-gooligan-new-android-malware-variant/)
