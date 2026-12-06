---
title: "[事件] CypherRAT分支伪装金融机构应用诱导开启无障碍与通知监听自动点击安装按钮防卸载案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-01"
hop: "Hop-85A"
ui_self_check: "受害者打开仿冒汇丰等银行与Google Play的应用包时，被自定义提示窗诱导开启无障碍与通知访问服务，随后木马自动模拟点击安装更新按钮并阻止进入卸载页。"
---

# [事件] CypherRAT分支伪装金融机构应用诱导开启无障碍与通知监听自动点击安装按钮防卸载案

## 0. §四.4 界面诱骗一句话自检
> 受害者打开仿冒汇丰等银行与Google Play的应用包时，被自定义提示窗诱导开启无障碍与通知访问服务，随后木马自动模拟点击安装更新按钮并阻止进入卸载页。

## 1. 事件摘要与核心载体
商业化安卓间谍远控木马CypherRAT（SpyNote金融定制分支）源码泄露后被广泛伪装成汇丰、德意志银行、Kotak银行及WhatsApp安装包投放，通过首屏伪装安全校验弹窗诱导受害者开启AccessibilityService与通知监听权限，无需用户二次确认即可在后台检索android.widget.Button自动点击安装与更新按钮，并拦截短信验证码与Google Authenticator动态口令。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼渠道投递伪装主流商业银行与官方应用商店图标的定制安卓安装包 → 2. 首屏弹出安全服务初始化提示框诱导用户在系统设置开启无障碍与通知访问权限 → 3. 利用无障碍节点遍历自动点击系统软件包安装器的安装与更新确认按钮完成驻留 → 4. 实时读取屏幕双因素动态码与状态栏银行通知并在用户尝试进入应用详情卸载时强行跳离

## 3. 权威披露原话与界面诱骗信号
> SpyNote, also known as SpyMax and CypherRat, uses Accessibility Services to make it difficult for users to uninstall the application, and without any user input can click on the install and update buttons thanks to accessibility services.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR阻断非系统应用利用无障碍服务自动点击PackageInstaller安装确认按钮及在系统应用卸载页强行模拟返回键的对抗行为。

## 5. 权威一手信源
- [SpyNote: Spyware with RAT capabilities targeting Financial Institutions](https://www.threatfabric.com/blogs/spynote-rat-targeting-financial-institutions)
