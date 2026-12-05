---
title: "[事件] Nitrogen恶意广告仿冒Cisco AnyConnect与WinSCP下载页投递企业木马"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "北美/全球企业IT部门"
date: "2023-07"
ui_self_check: "企业员工在Google或Bing搜索点击置顶赞助广告进入的高仿Cisco AnyConnect或WinSCP官网下载界面，被逼真官方排版欺骗点击下载并运行捆绑Nitrogen初始访问木马的MSI安装包。"
tags:
  - "Hop-53A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Nitrogen恶意广告仿冒Cisco AnyConnect与WinSCP下载页投递企业木马

## 0. §四.4 界面诱骗一句话自检
> 企业员工在Google或Bing搜索点击置顶赞助广告进入的高仿Cisco AnyConnect或WinSCP官网下载界面，被逼真官方排版欺骗点击下载并运行捆绑Nitrogen初始访问木马的MSI安装包。

## 1. 事件摘要与核心载体
Sophos 披露专门围猎企业 IT 用户的 Nitrogen 恶意搜索广告行动：在 Google 与 Bing 竞价仿冒 Cisco AnyConnect VPN、WinSCP 与 AnyDesk 下载站（校验 Referrer 拦截安全研究员直连并重定向搞笑视频躲避排查），诱导员工点击下载运行宏大体积 MSI 安装包，前台安装真软件同时侧加载植入 Cobalt Strike 与勒索前置后门。

## 2. 端侧交互行为链（4 阶段）
1. 在搜索引擎投放 Cisco AnyConnect 与 WinSCP 关键词 PPC 竞价广告并校验搜索 Referrer → 2. 导流至像素级高仿官网（如 winsccp[.]com）诱导点击下载按钮 → 3. 运行 MSI 安装包前台正常部署真实软件，后台释放恶意 DLL 与 Python 环境 → 4. 内存加载 Nitrogen 窃密与 Cobalt Strike 信标横向渗透企业内网。

## 3. 权威披露原话与界面诱骗信号
> The Nitrogen malvertising campaign leverages Google and Bing Pay-per-Click (PPC) advertisements to impersonate legitimate-looking websites and trick users into downloading malicious Windows Installer files.

## 4. 3B Agent 端侧防御与检测要点
企业浏览器屏蔽搜索结果广告位或校验 VPN/运维软件官方域名白名单；端侧监控 MSI 安装进程异常释放内嵌 Python 环境与未签名侧加载库。

## 5. 权威一手信源
- [Sophos: Into the Tank with Nitrogen Malvertising Campaign](https://www.sophos.com/en-us/blog/into-the-tank-with-nitrogen)
