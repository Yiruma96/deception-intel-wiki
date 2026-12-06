---
title: "[事件] WannaLocker伪装王者荣耀手游刷点券外挂诱导侧载弹出高仿WannaCry红屏界面加密文件勒索案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "中国大陆"
date: "2017-06"
hop: "Hop-89A"
ui_self_check: "游戏玩家在QQ群与游戏论坛下载伪装王者荣耀辅助插件的安卓包侧载启动后，屏幕瞬间变为高仿WannaCry电脑勒索病毒的倒计时红色锁屏界面并要求扫微信支付宝二维码交赎金。"
---

# [事件] WannaLocker伪装王者荣耀手游刷点券外挂诱导侧载弹出高仿WannaCry红屏界面加密文件勒索案

## 0. §四.4 界面诱骗一句话自检
> 游戏玩家在QQ群与游戏论坛下载伪装王者荣耀辅助插件的安卓包侧载启动后，屏幕瞬间变为高仿WannaCry电脑勒索病毒的倒计时红色锁屏界面并要求扫微信支付宝二维码交赎金。

## 1. 事件摘要与核心载体
Avast与国内安全团队披露紧蹭WannaCry热度的安卓文件加密勒索木马WannaLocker：攻击者在游戏论坛将木马伪装成现象级手游《王者荣耀》刷金币皮肤外挂插件诱导玩家开启未知来源侧载并授予存储与管理员权限；启动后不仅替换桌面壁纸并弹出像素级模仿WannaCry的中文倒计时涨价红色锁屏窗口，还使用AES算法加密外部存储大于10KB的全部文件索要微信/支付宝扫码赎金。

## 2. 端侧交互行为链（4 阶段）
1. 在手游玩家论坛与社交群投放伪装《王者荣耀》免费外挂插件的安卓安装包 → 2. 诱导玩家开启未知来源侧载并在启动外挂界面时批准存储读写与设备管理权限 → 3. 后台多线程AES加密机身外部存储个人文件并追加特定加密后缀名 → 4. 弹出高仿WannaCry经典红色倒计时涨价锁屏界面诱导受害者通过微信或支付宝二维码付赎金

## 3. 权威披露原话与界面诱骗信号
> Targeting Chinese Android users via game forums disguised as a plugin for King of Glory, WannaLocker imitates the infamous WannaCry ransomware interface, encrypts external storage files, and demands ransom via QQ, Alipay, and WeChat QR codes.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别手游外挂激活诱导页与高仿WannaCry恐吓锁屏界面，并通过SG + HSDR在进程批量追加自定义加密后缀重命名用户文件瞬间实施阻断回滚。

## 5. 权威一手信源
- [WannaCry WannaBe 'WannaLocker' Ransomware Targeting Android Smartphones via Game Plugin Lure](https://blog.avast.com/wannacry-wannabe-targeting-android-smartphones)
