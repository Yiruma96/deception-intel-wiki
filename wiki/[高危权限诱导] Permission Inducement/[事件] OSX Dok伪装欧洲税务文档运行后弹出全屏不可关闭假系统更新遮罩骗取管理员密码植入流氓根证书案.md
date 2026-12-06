---
title: "[事件] OSX Dok伪装欧洲税务文档运行后弹出全屏不可关闭假系统更新遮罩骗取管理员密码植入流氓根证书案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲"
date: "2017-04"
hop: "Hop-82B"
ui_self_check: "受害者在点击伪装税务申报核查附件运行程序后，被全屏置顶且无法关闭的假系统安全更新锁屏遮罩话术诱导点击立即更新并输入管理员密码，导致系统被静默安装流氓根证书与全局代理。"
---

# [事件] OSX Dok伪装欧洲税务文档运行后弹出全屏不可关闭假系统更新遮罩骗取管理员密码植入流氓根证书案

## 0. §四.4 界面诱骗一句话自检
> 受害者在点击伪装税务申报核查附件运行程序后，被全屏置顶且无法关闭的假系统安全更新锁屏遮罩话术诱导点击立即更新并输入管理员密码，导致系统被静默安装流氓根证书与全局代理。

## 1. 事件摘要与核心载体
OSX Dok利用税务异常钓鱼邮件投递伪装文档程序，运行后绘制全屏霸屏的假冒苹果应用商店安全更新界面锁死桌面操作，迫使用户输入管理员密码注入受信任流氓根证书。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼邮件以税务申报不符为饵诱导打开伪装文档压缩包 → 2. 程序启动后弹出无法退出的全屏假系统安全更新遮罩层 → 3. 受害者为恢复电脑使用被迫点击更新并输入管理员密码 → 4. 木马利用高权限向系统钥匙串植入流氓根证书并配置全局代理

## 3. 权威披露原话与界面诱骗信号
> By abusing the victim's new-found trust in this bogus certificate, the attacker can impersonate any website, and the victim will be none the wiser

## 4. 3B Agent 端侧防御与检测要点
安全智能体应检测非系统进程绘制全屏置顶锁屏窗口的视觉劫持行为，并对紧随密码输入发生的根证书信任注入与代理篡改实施拦截。

## 5. 权威一手信源
- [OSX Malware is Catching Up, and it wants to Read Your HTTPS Traffic - Check Point Research](https://blog.checkpoint.com/research/osx-malware-catching-wants-read-https-traffic/)
- [Mac Malware of 2017 - Objective-See](https://objective-see.org/blog/blog_0x25.html)
