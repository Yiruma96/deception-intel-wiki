---
title: "[事件] Google搜索广告仿冒Slack办公通讯官网向Mac与Windows双端分流投递加密版Atomic窃密木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-01"
hop: "Hop-88B"
ui_self_check: "企业员工在Google搜索Slack下载桌面版时点击置顶赞助商广告进入像素级克隆官网，Mac用户点击下载挂载磁盘映像后被原生osascript密码弹窗骗取开机密码窃走钥匙串。"
---

# [事件] Google搜索广告仿冒Slack办公通讯官网向Mac与Windows双端分流投递加密版Atomic窃密木马案

## 0. §四.4 界面诱骗一句话自检
> 企业员工在Google搜索Slack下载桌面版时点击置顶赞助商广告进入像素级克隆官网，Mac用户点击下载挂载磁盘映像后被原生osascript密码弹窗骗取开机密码窃走钥匙串。

## 1. 事件摘要与核心载体
Malwarebytes披露FakeBat与新版加密Atomic macOS Stealer（AMOS）联合恶意广告战役：攻击者投放高仿企业协作软件Slack的Google搜索竞价广告，通过追踪模板过滤安全爬虫并将真实Mac与Windows访客引流至高仿Slack下载站；macOS用户点击下载运行载荷加密的新版AMOS磁盘映像后，被循环弹出的系统密码框骗取本机密码并窃取钥匙串、浏览器会话及钱包。

## 2. 端侧交互行为链（4 阶段）
1. 在Google搜索引擎投放仿冒Slack官方品牌的置顶赞助广告并通过多层重定向过滤流量 → 2. 克隆Slack下载落地页根据访客操作系统精准下发Windows端FakeBat或macOS端AMOS磁盘映像 → 3. Mac员工挂载映像按界面引导绕过未公证提示运行经载荷加密免杀的新版窃密程序 → 4. 弹出高仿系统设置密码对话框验证本机密码后批量窃取企业Slack会话Cookie、钥匙串与钱包

## 3. 权威披露原话与界面诱骗信号
> The threat actors are luring victims via a Google search ad impersonating Slack, redirecting them to a decoy website where Mac users receive an updated payload-encrypted version of Atomic Stealer (AMOS) that prompts for the system password.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别搜索竞价广告跳转的非官方域名克隆办公软件下载站，并通过SG + HSDR阻断从下载目录磁盘映像启动的程序调用osascript索取系统密码。

## 5. 权威一手信源
- [Atomic Stealer rings in the new year with updated version via Slack malvertising](https://www.malwarebytes.com/blog/threat-intel/2024/01/atomic-stealer-rings-in-the-new-year-with-updated-version)
