---
title: "[APT] OSX WindTail伪装政府会议公文图标诱导点击打开确认框持久化窃密案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中东"
date: "2018-12"
hop: "Hop-84A"
ui_self_check: "受害者在浏览器触发自定义协议唤起应用及系统文件隔离首次运行确认弹窗中，被会议议程等办公文档名称与逼真表格图标欺骗，点击允许并打开运行了伪装成公文的恶意应用程序。"
---

# [APT] OSX WindTail伪装政府会议公文图标诱导点击打开确认框持久化窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在浏览器触发自定义协议唤起应用及系统文件隔离首次运行确认弹窗中，被会议议程等办公文档名称与逼真表格图标欺骗，点击允许并打开运行了伪装成公文的恶意应用程序。

## 1. 事件摘要与核心载体
中东定向组织投递带办公表格图标的应用程序压缩包，借网页自定义协议与公文标题诱导高官点击系统打开确认框放行，隐藏程序坞图标写入登录项并持续窃取敏感公文。

## 2. 端侧交互行为链（4 阶段）
1. 鱼叉邮件诱导访问网页自动下载解压带办公表格图标的应用程序压缩包 → 2. 网页触发自定义协议弹窗并结合系统文件隔离确认框诱导目标点击允许打开 → 3. 程序隐藏程序坞图标静默自拷贝至用户库目录并注册系统登录启动项 → 4. 后台解密受控指令地址并检索上传本地办公文档与数据库文件

## 3. 权威披露原话与界面诱骗信号
> File Quarantine is responsible for the popup that is displayed anytime you execute an application that is downloaded from the internet

## 4. 3B Agent 端侧防御与检测要点
禁用浏览器下载后自动解压机制，审计注册自定义协议且使用办公文档图标伪装的可执行应用包。

## 5. 权威一手信源
- [Analyzing WindShift's Implant: WindTail - Objective-See](https://objective-see.org/blog/blog_0x3B.html)
- [Remote Mac Exploitation Via Custom URL Schemes - Objective-See](https://objective-see.org/blog/blog_0x38.html)
