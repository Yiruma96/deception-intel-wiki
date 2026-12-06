---
title: "[事件] 伪装越狱工具与修复门户诱导苹果终端批准不可移除配置描述文件与流氓WebClip远程接管案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-88A"
ui_self_check: "受害者访问伪装免费越狱、专属内容解锁或公共Wi-Fi认证门户时按提示下载配置描述文件，并在系统设置VPN与设备管理面板输入锁屏密码批准安装受管配置与不可删桌面图标。"
---

# [事件] 伪装越狱工具与修复门户诱导苹果终端批准不可移除配置描述文件与流氓WebClip远程接管案

## 0. §四.4 界面诱骗一句话自检
> 受害者访问伪装免费越狱、专属内容解锁或公共Wi-Fi认证门户时按提示下载配置描述文件，并在系统设置VPN与设备管理面板输入锁屏密码批准安装受管配置与不可删桌面图标。

## 1. 事件摘要与核心载体
Guardio与Trend Micro披露攻击者利用无需漏洞的苹果Configuration Profile机制，通过伪造越狱工具站、问题修复落地页与恶意公共Wi-Fi强制门户，提示用户“必须安装描述文件方可完成修复或联网”，诱导前往“设置 → 通用 → VPN与设备管理”输入设备密码手动批准安装包含全局代理、恶意根证书及不可移除WebClip图标的描述文件。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼修复页、山寨越狱站或恶意Wi-Fi强制门户弹窗要求下载安装系统配置描述文件 → 2. 引导用户打开系统设置VPN与设备管理面板点击刚下载的未知组织描述文件 → 3. 诱导用户忽略未签名根证书与远程管理警告并输入本机锁屏或管理员密码确认安装 → 4. 植入全局HTTP代理解密流量、锁定系统设置并在主屏生成仿原生应用的持久化钓鱼WebClip

## 3. 权威披露原话与界面诱骗信号
> A malicious configuration profile doesn't need to exploit a software vulnerability; it just needs you to approve it via phishing websites, fake jailbreak sites, or spoofed Wi-Fi captive portals that prompt you to install a profile in VPN and Device Management.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别网页与强制门户的mobileconfig安装分步引导图，并在端侧对包含PayloadRemovalDisallowed、代理服务器或自定义Root CA的外部描述文件实施高危告警。

## 5. 权威一手信源
- [Malicious Apple Configuration Profiles: How Phishing and Fake Sites Lure Users to Approve Them](https://guard.io/blog/malicious-iphone-configuration-profiles)
