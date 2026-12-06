---
title: "[事件] CloudChat搭建虚假安全社交与视频会议官网分发macOS磁盘映像窃取加密钱包并实时监控剪贴板案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-11"
hop: "Hop-90A"
ui_self_check: "受害者受邀访问宣称提供安全社交生活服务的CloudChat精美官网下载挂载Mac客户端磁盘映像，手动放行启动后后台持续监控剪贴板加密货币地址并通过Telegram与FTP双通道偷传钱包。"
---

# [事件] CloudChat搭建虚假安全社交与视频会议官网分发macOS磁盘映像窃取加密钱包并实时监控剪贴板案

## 0. §四.4 界面诱骗一句话自检
> 受害者受邀访问宣称提供安全社交生活服务的CloudChat精美官网下载挂载Mac客户端磁盘映像，手动放行启动后后台持续监控剪贴板加密货币地址并通过Telegram与FTP双通道偷传钱包。

## 1. 事件摘要与核心载体
Kandji与Objective-See披露伪装成安全社交与视频通话软件的macOS窃密木马CloudChat：攻击者架设精美的官方网站（宣称“为您提供安全的社交生活服务”）诱导目标下载带密码或磁盘映像封装的Mac桌面端；受害者安装运行后，木马专门锁定多款桌面与浏览器扩展加密货币钱包私钥，同时挂钩系统剪贴板监控复制粘贴数据，并通过Telegram机器人与FTP服务器双通道外泄赃物。

## 2. 端侧交互行为链（4 阶段）
1. 社交私信引流目标访问宣称安全加密社交与会议服务的CloudChat仿冒官方网站 → 2. 诱导Mac用户点击下载客户端磁盘映像并按页面指引绕过未公证提示启动程序 → 3. 扫描提取Chrome扩展钱包、桌面冷热钱包密钥库与浏览器登录凭据 → 4. 驻留监听系统剪贴板敏感助记词与转账地址并经Telegram API与FTP服务器双重回传

## 3. 权威披露原话与界面诱骗信号
> Available on a dedicated website claiming CloudChat provides you with a safe social life service, this fake video meeting and social app for macOS steals cryptocurrency wallets, monitors the clipboard, and exfiltrates data via Telegram and FTP.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别新注册域名搭建的无企业资质音视频会议官网，并由HSDR阻断未公证社交客户端遍历浏览器IndexedDB钱包扩展目录与FTP/Telegram外传。

## 5. 权威一手信源
- [The Mac Malware of 2024: CloudChat Fake Video Meeting App Stealer](https://objective-see.org/blog/blog_0x7D.html)
