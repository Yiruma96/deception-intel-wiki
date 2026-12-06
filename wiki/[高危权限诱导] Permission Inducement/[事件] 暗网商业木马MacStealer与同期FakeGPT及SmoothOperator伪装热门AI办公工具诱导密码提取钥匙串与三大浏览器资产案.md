---
title: "[事件] 暗网商业木马MacStealer与同期FakeGPT及SmoothOperator伪装热门AI办公工具诱导密码提取钥匙串与三大浏览器资产案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球macOS与Web3办公用户"
date: "2023-03"
hop: "Hop-105B"
ui_self_check: "Mac用户下载伪装热门生成式AI客户端或系统办公组件的DMG安装器运行并在弹出的伪造系统提示框输入开机密码后，暗网商业木马MacStealer即刻解锁提取macOS Keychain完整库及Brave、Chrome、Firefox三大浏览器的保存密码与加密钱包文件。"
---

# [事件] 暗网商业木马MacStealer与同期FakeGPT及SmoothOperator伪装热门AI办公工具诱导密码提取钥匙串与三大浏览器资产案

## 0. §四.4 界面诱骗一句话自检
> Mac用户下载伪装热门生成式AI客户端或系统办公组件的DMG安装器运行并在弹出的伪造系统提示框输入开机密码后，暗网商业木马MacStealer即刻解锁提取macOS Keychain完整库及Brave、Chrome、Firefox三大浏览器的保存密码与加密钱包文件。

## 1. 事件摘要与核心载体
Intego首席安全分析师Joshua Long梳理了标志着macOS暗网商业MaaS窃密潮全面爆发的三大同期标志性威胁——`MacStealer`、`FakeGPT`与朝鲜关联`SmoothOperator`：其中在暗网论坛公开售卖的`MacStealer`针对运行macOS Catalina及更新版本（覆盖Intel与M1/M2芯片）的终端，通过伪装热门工具或AI客户端诱导用户挂载DMG运行并弹出伪造的系统密码请求提示框；一旦受害者输入开机密码，木马立即用该密码解锁提取`login.keychain-db`钥匙串核心机密，同时横扫`Google Chrome`、`Mozilla Firefox`与隐私浏览器`Brave`的登录数据库、Cookie会话、信用卡记录及多款加密钱包私钥配置文件打包回传Telegram机器人。

## 2. 端侧交互行为链（4 阶段）
1. 借AI工具热潮与办公软件名义诱导Mac用户下载未公证或伪装DMG载体并绕过初始打开提示运行 → 2. 弹出高仿macOS系统权限校验密码输入框，诱骗受害者填入本机系统密码 → 3. 利用捕获的明文口令直接读取解锁macOS Keychain数据库，并批量搜刮Chrome、Firefox与Brave三大浏览器的密码及Cookie库 → 4. 检索归档本地加密货币钱包扩展数据与敏感办公文档，经Telegram Bot API一键打包外传暗网买家

## 3. 权威披露原话与界面诱骗信号
> Intego安全团队披露，暗网商业售卖的MacStealer与同期涌现的FakeGPT及SmoothOperator共同开启了macOS规模化窃密潮，通过伪装应用诱导用户输入系统密码以提取macOS Keychain及Brave、Chrome与Firefox浏览器中的保存密码与钱包资产。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR对未公证DMG内启动后立即拉起密码输入框、紧接着并发访问`~/Library/Keychains/`与Chrome/Brave/Firefox三大浏览器`Login Data`路径并通过`api.telegram.org`外发压缩包的经典商业Stealer四步链实施确定性查杀。

## 5. 权威一手信源
- [MacStealer, FakeGPT & SmoothOperator: Commercial Mac Trojans Stealing Keychain Passwords, Brave/Chrome/Firefox Data & Wallets - Intego](https://www.intego.com/mac-security-blog/macstealer-mac-trojan-malware-steals-passwords-wallets-and-files/)
