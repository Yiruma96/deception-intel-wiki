---
title: "[事件] CookieMiner伪装加密交易辅助软件诱导运行窃取交易所会话与手机备份短信案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-01"
hop: "Hop-84A"
ui_self_check: "受害者在下载运行加密货币交易辅助脚本工具及随后的系统钥匙串访问授权框中，被自动化行情交易辅助功能吸引，主动执行程序并输入密码授权读取浏览器安全存储。"
---

# [事件] CookieMiner伪装加密交易辅助软件诱导运行窃取交易所会话与手机备份短信案

## 0. §四.4 界面诱骗一句话自检
> 受害者在下载运行加密货币交易辅助脚本工具及随后的系统钥匙串访问授权框中，被自动化行情交易辅助功能吸引，主动执行程序并输入密码授权读取浏览器安全存储。

## 1. 事件摘要与核心载体
CookieMiner针对加密投资者伪装交易辅助软件诱导运行并骗取钥匙串授权，窃取浏览器交易所会话与保存密码，同时提取本地手机备份短信绕过多因素认证盗币。

## 2. 端侧交互行为链（4 阶段）
1. 面向加密货币交易群体分发伪装交易辅助用途的恶意脚本与程序包 → 2. 诱导投资者运行程序并输入密码放行读取钥匙串与浏览器加密存储 → 3. 批量导出主流交易所网页认证会话、浏览器保存密码与本地钱包私钥路径 → 4. 窃取电脑端手机同步备份内的短信记录以拼凑绕过多因素认证并植入挖矿进程

## 3. 权威披露原话与界面诱骗信号
> CookieMiner tries to navigate past the authentication process by stealing a combination of the login credentials, text messages, and web cookies.

## 4. 3B Agent 端侧防御与检测要点
基于强制访问控制保护浏览器会话库与本地移动设备备份目录，阻断非授权脚本读取钥匙串与外传凭据。

## 5. 权威一手信源
- [Mac Malware Steals Cryptocurrency Exchanges' Cookies - Palo Alto Networks Unit 42](https://unit42.paloaltonetworks.com/mac-malware-steals-cryptocurrency-exchanges-cookies/)
