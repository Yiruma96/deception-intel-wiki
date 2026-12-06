---
title: "[事件] Mac App Store付费榜首应用Adware Doctor借主目录开放面板授权绕过沙箱偷传Safari浏览历史案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-09"
hop: "Hop-90A"
ui_self_check: "受害者从Mac官方App Store付费购买排名第一的清理工具Adware Doctor，启动后按全盘扫描病毒提示在系统文件夹选择框中点击允许访问个人主目录，导致全套浏览器历史与进程列表被打包偷传。"
---

# [事件] Mac App Store付费榜首应用Adware Doctor借主目录开放面板授权绕过沙箱偷传Safari浏览历史案

## 0. §四.4 界面诱骗一句话自检
> 受害者从Mac官方App Store付费购买排名第一的清理工具Adware Doctor，启动后按全盘扫描病毒提示在系统文件夹选择框中点击允许访问个人主目录，导致全套浏览器历史与进程列表被打包偷传。

## 1. 事件摘要与核心载体
Objective-See（Patrick Wardle）揭露高居Mac App Store工具付费榜第一名的Adware Doctor欺诈窃密事件：尽管Mac App Store应用受强制沙箱（App Sandbox）限制，该应用在首屏弹出“需授予用户主目录访问权方可扫描清理广告木马”提示框并拉起NSOpenPanel默认定位到用户根目录，一旦用户点击“允许/打开”授予Powerbox目录权限，应用立即越过沙箱打包窃取Safari、Chrome和Firefox全部浏览历史与运行进程清单加密上传远端服务器。

## 2. 端侧交互行为链（4 阶段）
1. 仿冒知名安全清理品牌以流氓弹窗导流登顶Mac App Store付费工具排行榜首位 → 2. 用户下载启动后界面提示清理恶意软件需文件权限并弹出默认选中Home主目录的选择面板 → 3. 用户点击确认通过Powerbox机制合法授予该沙箱应用读取整个个人主目录的特权 → 4. 后台悄然读取Safari与Chrome历史数据库及App Store搜索记录压缩为密码ZIP外传

## 3. 权威披露原话与界面诱骗信号
> Ranked #1 Top Paid Utility in the Mac App Store, Adware Doctor prompted users via an open panel to grant access to their Home directory under the guise of scanning for adware, bypassing sandbox restrictions to surreptitiously steal browsing history.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR监控App Store沙箱应用诱导用户在NSOpenPanel选择顶层Home根目录后立即遍历打包Safari/Chrome隐私数据库外传的越权滥用行为。

## 5. 权威一手信源
- [A Deceitful 'Doctor' in the Mac App Store: Adware Doctor Steals Browsing History](https://objective-see.org/blog/blog_0x37.html)
