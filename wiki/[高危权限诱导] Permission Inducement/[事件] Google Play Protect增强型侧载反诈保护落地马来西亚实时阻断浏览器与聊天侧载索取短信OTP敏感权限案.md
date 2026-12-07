---
title: "[事件] Google Play Protect增强型侧载反诈保护落地马来西亚实时阻断浏览器与聊天侧载索取短信OTP敏感权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "马来西亚与东南亚"
date: "2026-04"
hop: "Hop-119A"
ui_self_check: "针对涉诈团伙诱骗用户经浏览器、即时通讯或文件管理器侧载伪装“WiFi Booster”等APK并索取读取短信与拦截OTP权限的链条，Google联合马来西亚国家网络安全局在当地全量上线Play Protect增强型反诈保护实时阻断安装。"
---

# [事件] Google Play Protect增强型侧载反诈保护落地马来西亚实时阻断浏览器与聊天侧载索取短信OTP敏感权限案

## 0. §四.4 界面诱骗一句话自检
> 针对涉诈团伙诱骗用户经浏览器、即时通讯或文件管理器侧载伪装“WiFi Booster”等APK并索取读取短信与拦截OTP权限的链条，Google联合马来西亚国家网络安全局在当地全量上线Play Protect增强型反诈保护实时阻断安装。

## 1. 事件摘要与核心载体
Google于2026年4月14日联合马来西亚国家网络安全局（NACSA）与国家安全委员会（NSC）宣布面向马来西亚全体Android用户推出Google Play Protect增强型反诈保护（Enhanced Fraud Protection）：当用户尝试从互联网侧载来源（包括Web浏览器、聊天通讯App或本地文件管理器）安装仿冒工具（如官方三步拦截图谱所示的“WiFi Booster”）时，系统在安装阶段实时扫描APK声明的运行时敏感权限——一旦命中金融欺诈高频滥用的读取短信（READ_SMS）或拦截一次性验证码（OTP）等权限，即自动阻断安装并弹出清晰风险提示告知身份盗窃与金融欺诈威胁。

## 2. 端侧交互行为链（4 阶段）
1. 涉诈引流通过网页浏览器、即时通讯软件或文件管理器诱导用户侧载伪装工具APK（如WiFi Booster） → 2. 系统安装器触发Google Play Protect增强型反诈保护对互联网侧载包进行实时权限声明核查 → 3. 检出APK声明读取短信、拦截OTP等金融欺诈高频敏感权限后立即自动阻断安装流程 → 4. 向用户呈现高危风险说明弹窗，阻断后续无障碍或短信窃码权限诱导链启动

## 3. 权威披露核心信号与界面诱骗机制
> Play Protect增强型反诈保护针对浏览器、聊天软件与文件管理器三大互联网侧载入口实施实时权限审查，自动阻断索取短信与OTP权限的高危侧载APK安装。

## 4. 3B Agent 端侧防御与检测要点
端侧SG + HSDR应对经浏览器、社交App与文件管理器触发的安装会话实施来源溯源（Installer Provenance），对声明短信/OTP/无障碍/通知监听的外部侧载包执行前置硬拦截。

## 5. 权威一手信源
- [Google launches enhanced protection in Google Play Protect to better protect Android mobile users from scams - Google Blog Malaysia](https://blog.google/intl/en-my/company-news/technology/google-launches-enhanced-protection-in-google/)
