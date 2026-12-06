---
title: "[事件] OSX.Backdoor.Adwind借银行与外贸鱼叉邮件投递伪装单据JAR附件诱导Mac用户双击开启摄像头与按键监控案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球银行与跨国企业"
date: "2016-02"
hop: "Hop-94B"
ui_self_check: "银行或企业员工收到带有汇款单、发票名义JAR附件的商务邮件在Mac上双击打开后，用户LaunchAgents目录悄然生成随机名称plist自启项，未使用视频软件时Mac摄像头指示灯偶发亮起且键盘输入全被记录。"
---

# [事件] OSX.Backdoor.Adwind借银行与外贸鱼叉邮件投递伪装单据JAR附件诱导Mac用户双击开启摄像头与按键监控案

## 0. §四.4 界面诱骗一句话自检
> 银行或企业员工收到带有汇款单、发票名义JAR附件的商务邮件在Mac上双击打开后，用户LaunchAgents目录悄然生成随机名称plist自启项，未使用视频软件时Mac摄像头指示灯偶发亮起且键盘输入全被记录。

## 1. 事件摘要与核心载体
卡巴斯基GReAT团队与Malwarebytes联合剖析感染全球逾40万台终端（含针对新加坡银行员工的定向鱼叉攻击）的商业恶意软件即服务平台Adwind（又名jRAT / AlienSpy / JSocket）：利用Java跨平台特性，攻击者将加密混淆的恶意JAR包伪装成金融汇款单或货运发票发送给Mac办公人员；一旦员工双击打开运行，后门立即在~/Library/LaunchAgents创建随机命名的持久化plist，在后台静默收集键盘敲击、浏览器缓存密码、截取屏幕并远程激活Mac内置摄像头与麦克风录音。

## 2. 端侧交互行为链（4 阶段）
1. 鱼叉钓鱼邮件将跨平台Adwind（jRAT）恶意JAR文件伪装成银行水单或发票发送至Mac员工 → 2. 诱导收件人在装有Java环境的macOS终端双击打开附件触发混淆字节码执行 → 3. 在用户目录~/Library/LaunchAgents生成随机字符串命名的plist实现开机持久化自启 → 4. 开启全局键盘记录、导出保存密码并按远端指令静默调用Mac内置摄像头拍照与麦克风窃听

## 3. 权威披露原话与界面诱骗信号
> 卡巴斯基GReAT与Malwarebytes披露，商业远控平台Adwind（jRAT）通过鱼叉邮件投递恶意Java附件感染包括银行员工在内的Mac终端，写入随机名LaunchAgent后可执行键盘记录、密码窃取及摄像头与麦克风监控。

## 4. 3B Agent 端侧防御与检测要点
结合邮件网关与端侧SG + HSDR对外部邮件落地的可执行`.jar`归档默认阻断直接双击启动，并拦截Java进程注册随机名LaunchAgent及调用AVFoundation/CoreAudio采集音视频。

## 5. 权威一手信源
- [Kaspersky GReAT: Adwind Cross-Platform Java RAT Targeting Banks & macOS Endpoints](https://www.kaspersky.com/blog/adwind-rat/11252/)
- [OSX.Backdoor.Adwind JAR Attachment, LaunchAgent & Webcam Symptoms - Malwarebytes](https://www.malwarebytes.com/blog/detections/osx-backdoor-adwind)
