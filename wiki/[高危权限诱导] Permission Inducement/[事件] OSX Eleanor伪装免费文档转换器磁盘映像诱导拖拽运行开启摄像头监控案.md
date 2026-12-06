---
title: "[事件] OSX Eleanor伪装免费文档转换器磁盘映像诱导拖拽运行开启摄像头监控案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-07"
hop: "Hop-84A"
ui_self_check: "受害者在第三方软件下载站获取磁盘映像后的拖拽安装界面与首次运行确认框中，被免费将文档一键拖拽转换为办公格式的实用功能话术吸引，手动放行未签名应用程序运行。"
---

# [事件] OSX Eleanor伪装免费文档转换器磁盘映像诱导拖拽运行开启摄像头监控案

## 0. §四.4 界面诱骗一句话自检
> 受害者在第三方软件下载站获取磁盘映像后的拖拽安装界面与首次运行确认框中，被免费将文档一键拖拽转换为办公格式的实用功能话术吸引，手动放行未签名应用程序运行。

## 1. 事件摘要与核心载体
OSX Eleanor后门伪装免费文档转换工具磁盘映像，诱导用户拖拽运行未签名程序后在后台注册匿名隐藏网页服务，实现远程控制全盘文件并静默开启摄像头抓拍。

## 2. 端侧交互行为链（4 阶段）
1. 在软件下载站点上架伪装免费文档拖拽转换工具的磁盘映像 → 2. 诱导用户下载挂载并点击确认运行未签名的虚假转换程序 → 3. 后台静默写入多个启动代理并架设匿名网络隐藏管理面板 → 4. 远程攻击者登录控制面板执行任意命令、管理全盘文件并调用摄像头抓拍

## 3. 权威披露原话与界面诱骗信号
> The backdoor is embedded into a fake file converter application that is accessible online on reputable sites offering Mac applications and software.

## 4. 3B Agent 端侧防御与检测要点
限制未签名下载应用静默注册后台启动服务与本地网络监听端口，并对异常摄像头调用实时告警。

## 5. 权威一手信源
- [New Backdoor Allows Full Access to Mac Systems, Bitdefender Warns - Bitdefender Labs](https://www.bitdefender.com/en-us/blog/labs/new-mac-backdoor-nukes-os-x-systems)
