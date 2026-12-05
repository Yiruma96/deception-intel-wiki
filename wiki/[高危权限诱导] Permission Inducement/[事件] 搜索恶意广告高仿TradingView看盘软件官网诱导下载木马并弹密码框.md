---
title: "[事件] 搜索恶意广告高仿TradingView看盘软件官网诱导下载木马并弹密码框"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球加密与金融交易员"
date: "2025-03"
ui_self_check: "受害者在Google搜索广告导流的像素级高仿TradingView官网及社区下载落地页界面，被“免费获取TradingView桌面版/解锁高级行情及绕过拦截指引”话术欺骗，下载运行伪装安装包并循环输入macOS系统密码。"
tags:
  - "Hop-53A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 搜索恶意广告高仿TradingView看盘软件官网诱导下载木马并弹密码框

## 0. §四.4 界面诱骗一句话自检
> 受害者在Google搜索广告导流的像素级高仿TradingView官网及社区下载落地页界面，被“免费获取TradingView桌面版/解锁高级行情及绕过拦截指引”话术欺骗，下载运行伪装安装包并循环输入macOS系统密码。

## 1. 事件摘要与核心载体
Malwarebytes 披露针对交易员的仿冒 TradingView 恶意广告与社区投毒行动：利用同形异义字符竞价广告导流至像素级复刻三端下载按钮的假官网（如 trabingviews[.]com），向 Windows 投递 Lumma Stealer 与 NetSupport RAT，向 macOS 投递自签名 AMOS 并无限循环弹出假系统密码框窃取钥匙串与钱包。

## 2. 端侧交互行为链（4 阶段）
1. 在 Google 搜索置顶同形异义域名赞助商链接或在交易社区发布桌面端下载帖 → 2. 高仿落地页展示 Win/Mac/Linux 三端下载按钮及绕过 Gatekeeper 图文提示 → 3. 运行伪装 DMG 或安装包，macOS 端无限循环弹出系统密码输入框逼迫用户输入密码 → 4. 后台执行 Lumma Stealer 或 AMOS 盗空浏览器凭据、钥匙串与桌面加密钱包。

## 3. 权威披露原话与界面诱骗信号
> The decoy site looks quite authentic and shows three download buttons... Once executed, it will keep prompting for the user password in a never ending loop until victims finally relent.

## 4. 3B Agent 端侧防御与检测要点
检测搜索广告跳转的同形异义仿冒看盘域名；端侧智能体监控未公证 DMG 引导右键打开及 `osascript` 死循环弹窗索取系统开机密码的异常 UI 行为。

## 5. 权威一手信源
- [Malwarebytes: Atomic macOS Stealer Delivered via TradingView Malvertising](https://www.malwarebytes.com/blog/threat-intel/2023/09/atomic-macos-stealer-delivered-via-malvertising)
- [Malwarebytes: AMOS and Lumma Stealers Spread to TradingView Users](https://www.malwarebytes.com/blog/scams/2025/03/amos-and-lumma-stealers-actively-spread-to-reddit-users)
