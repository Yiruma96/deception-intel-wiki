---
title: "[事件] Necro安卓加载器潜伏热门相机与修改版应用通过隐藏WebView暗扣与点击欺诈案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "全球（俄罗斯 / 巴西 / 越南等）"
date: "2024-09"
hop: "Hop-71B"
ui_self_check: "受害者在热门美颜相机、浏览器或第三方功能解锁版应用的下载安装界面，被免费解锁高级滤镜与去广告功能的宣传话术吸引安装并授予运行权限，导致木马在后台反射创建不可见WebView静默点击广告并自动订购付费增值服务。"
---

# [事件] Necro安卓加载器潜伏热门相机与修改版应用通过隐藏WebView暗扣与点击欺诈案

## 0. §四.4 界面诱骗一句话自检
> 受害者在热门美颜相机、浏览器或第三方功能解锁版应用的下载安装界面，被免费解锁高级滤镜与去广告功能的宣传话术吸引安装并授予运行权限，导致木马在后台反射创建不可见WebView静默点击广告并自动订购付费增值服务。

## 1. 事件摘要与核心载体
卡巴斯基披露新版Necro加载器潜入无他相机与Max浏览器等商店应用及修改版软件，波及超1100万台设备。用户受免费增强功能诱导安装后，木马借PNG图像隐写提取插件并创建不可见WebView注入JS自动点击广告与订购付费服务。

## 2. 端侧交互行为链（4 阶段）
1. 将恶意SDK嵌入热门相机及第三方去广告解锁版应用诱导用户下载安装 → 2. 启动后拉取远程PNG图片通过像素隐写术提取并动态加载二级DEX插件 → 3. 利用Java反射实例化隐藏WebView窗口绕过检测并检查悬浮窗权限 → 4. 在后台不可见WebView打开付费页注入JS脚本自动点击确认订购增值服务

## 3. 权威披露原话与界面诱骗信号
> open arbitrary links in invisible WebView windows and execute any JavaScript code in those, run a tunnel through the victim's device, and potentially subscribe to paid services.

## 4. 3B Agent 端侧防御与检测要点
严禁从非官方渠道下载去广告修改版安装包，移动安全智能体应实时监测应用通过反射创建后台不可见WebView及自动注入付费点击JS脚本的行为。

## 5. 权威一手信源
- [How the Necro Trojan infiltrated Google Play, again | Kaspersky Securelist](https://securelist.com/necro-trojan-is-back-on-google-play/113881/)
- [Necro Trojan attacks 11 million Android devices | Kaspersky](https://www.kaspersky.com/blog/necro-infects-android-users/52201/)
