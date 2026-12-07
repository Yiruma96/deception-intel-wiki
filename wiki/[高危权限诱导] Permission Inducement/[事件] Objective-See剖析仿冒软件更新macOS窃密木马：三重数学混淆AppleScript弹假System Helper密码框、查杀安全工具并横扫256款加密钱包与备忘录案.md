---
title: "[事件] Objective-See剖析仿冒软件更新macOS窃密木马：三重数学混淆AppleScript弹假System Helper密码框、查杀安全工具并横扫256款加密钱包与备忘录案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-04"
hop: "Hop-123B"
ui_self_check: "macOS用户下载仿冒软件更新后触发数学数组混淆AppleScript，桌面弹出“System Helper Installation / Required Application Helper”高仿警告密码框并循环校验钥匙串口令，随即专项查杀安全工具并窃取256款加密钱包扩展、Apple备忘录与Safari钥匙串。"
---

# [事件] Objective-See剖析仿冒软件更新macOS窃密木马：三重数学混淆AppleScript弹假System Helper密码框、查杀安全工具并横扫256款加密钱包与备忘录案

## 0. §四.4 界面诱骗一句话自检
> macOS用户下载仿冒软件更新后触发数学数组混淆AppleScript，桌面弹出“System Helper Installation / Required Application Helper”高仿警告密码框并循环校验钥匙串口令，随即专项查杀安全工具并窃取256款加密钱包扩展、Apple备忘录与Safari钥匙串。

## 1. 事件摘要与核心载体
Objective-See客座安全研究员Pablo Redondo Castro于2026年4月1日详细拆解一起在野仿冒合法软件更新广告的AMOS关联macOS窃密木马：载荷释放器执行两段采用数组拆分与加减偏移函数（ssooouzowk/uyvhofylsr/ljmhoouy）混淆的AppleScript；主脚本弹出高仿原生警告密码框（标题“System Helper Installation”，提示“Application wants to install helper / Please enter device password to continue”）并循环对接系统钥匙串校验直至获取正确口令存入~/.pwd，随后定向查杀包括Objective-See工具在内的常见macOS安全软件，批量搜刮Chrome/Brave/Edge/Opera/Firefox登录密码与Cookie、硬编码256款加密钱包扩展（MetaMask/Phantom/Coinbase/Binance等）、Apple Notes数据库（NoteStore.sqlite与媒体附件）、Safari钥匙串密码及桌面/文档目录文件。

## 2. 端侧交互行为链（4 阶段）
1. 通过互联网广告仿冒合法软件更新诱导macOS用户下载并运行加载器 → 2. 解码三重数学混淆AppleScript并弹出高仿“System Helper Installation”系统密码框循环校验钥匙串写入~/.pwd → 3. 专项查杀Objective-See等本机安全防护工具以扫除运行时监测障碍 → 4. 横扫五大浏览器凭据、256款加密钱包扩展、Apple备忘录数据库与附件、Safari钥匙串及桌面/文档文件打包外传

## 3. 权威披露核心信号与界面诱骗机制
> 该AMOS关联变种以三重数学混淆AppleScript弹出高仿“System Helper Installation”假密码框循环校验钥匙串，查杀安全工具后横扫256款加密钱包与Apple Notes。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger与HSDR拦截由osascript弹出的“System Helper Installation”循环密码框，并监控非授权进程写入~/.pwd、查杀安全工具及批量复制NoteStore.sqlite与浏览器钱包扩展目录。

## 5. 权威一手信源
- [Catching macOS Stealers in the Wild - Objective-See's Blog](https://objective-see.org/blog/blog_0x88.html)
