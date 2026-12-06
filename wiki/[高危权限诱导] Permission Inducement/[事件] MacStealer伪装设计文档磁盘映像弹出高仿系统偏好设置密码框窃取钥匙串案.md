---
title: "[事件] MacStealer伪装设计文档磁盘映像弹出高仿系统偏好设置密码框窃取钥匙串案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-03"
hop: "Hop-84A"
ui_self_check: "受害者在挂载磁盘映像运行伪装文档程序后弹出的高仿系统偏好设置警告对话框中，被系统需要访问系统偏好设置的提示话术欺骗，主动输入了本机开机登录密码。"
---

# [事件] MacStealer伪装设计文档磁盘映像弹出高仿系统偏好设置密码框窃取钥匙串案

## 0. §四.4 界面诱骗一句话自检
> 受害者在挂载磁盘映像运行伪装文档程序后弹出的高仿系统偏好设置警告对话框中，被系统需要访问系统偏好设置的提示话术欺骗，主动输入了本机开机登录密码。

## 1. 事件摘要与核心载体
攻击者通过社交频道投递伪装设计稿的恶意磁盘映像，诱导双击执行后调用脚本渲染带警告图标的系统偏好设置密码框，骗取开机密码并窃取钥匙串与加密钱包。

## 2. 端侧交互行为链（4 阶段）
1. 投递伪装商业设计稿与简报的恶意磁盘映像 → 2. 诱导用户挂载双击并弹出高仿系统偏好设置隐藏输入密码框 → 3. 骗取用户输入本机开机密码解锁敏感存储 → 4. 批量导出钥匙串数据库与浏览器加密钱包数据回传

## 3. 权威披露原话与界面诱骗信号
> After a user executes the file, it opens a fake password prompt to gather passwords using the following command line.

## 4. 3B Agent 端侧防御与检测要点
校验密码弹窗发起进程的签名归属，拦截非系统组件调用脚本渲染仿冒认证对话框的行为。

## 5. 权威一手信源
- [MacStealer: Unveiling a Newly Identified MacOS-based Stealer Malware - Uptycs](https://www.uptycs.com/blog/threat-research-report-team/macstealer-command-and-control-c2-malware)
