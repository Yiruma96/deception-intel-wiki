---
title: "[事件] OSX Calisto伪装知名杀毒软件安装向导骗取管理员密码开启远程登录案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-07"
hop: "Hop-84A"
ui_self_check: "受害者在逼真的安全防护软件许可协议与安装向导界面中，被安装杀毒软件需要修改系统配置的常规提示话术欺骗，主动输入了系统管理员账号与密码。"
---

# [事件] OSX Calisto伪装知名杀毒软件安装向导骗取管理员密码开启远程登录案

## 0. §四.4 界面诱骗一句话自检
> 受害者在逼真的安全防护软件许可协议与安装向导界面中，被安装杀毒软件需要修改系统配置的常规提示话术欺骗，主动输入了系统管理员账号与密码。

## 1. 事件摘要与核心载体
OSX Calisto伪装知名安全厂商杀毒软件磁盘映像，展示逼真许可协议与安装向导骗取管理员密码，随后弹出虚假安装报错掩护后台开启远程登录并导出钥匙串凭据。

## 2. 端侧交互行为链（4 阶段）
1. 分发高仿知名安全厂商杀毒软件界面的未签名磁盘映像安装包 → 2. 展示逼真软件许可协议并诱导用户在安装向导中输入管理员密码 → 3. 弹出虚假安装错误提示引导用户下载正版以掩盖驻留行为 → 4. 利用所获高权限开启系统远程登录与屏幕共享并导出钥匙串凭据

## 3. 权威披露原话与界面诱骗信号
> Next, the “antivirus” asks for the user's login and password, which is completely normal when installing a program able to make changes to the system on macOS.

## 4. 3B Agent 端侧防御与检测要点
强制校验安全软件安装包的官方数字签名，监测安装进程异常修改辅助功能权限库与开启远程登录行为。

## 5. 权威一手信源
- [Calisto Trojan for macOS: the first member of the Proton malware family? - Kaspersky Securelist](https://securelist.com/calisto-trojan-for-macos/86543/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] OSX_Calisto_TCCSQLInjection_81c127c3]] — 真实 Objective-See `Calisto.zip` 实测核心二进制（`81c127c3ccea`，5.19 MB），静态直接提取出篡改系统隐私数据库的铁证 SQL：`TCC.db "INSERT or REPLACE INTO access VALUES('kTCCServiceAccessibility','com.intego.M..."`，实证攻击者借假杀毒安装器骗取管理员口令后直接改写 `TCC.db` 自授辅助功能权限并外传钥匙串至 `40[.]87[.]56[.]192`。
