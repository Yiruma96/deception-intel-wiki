---
title: "[事件] RatHat安卓木马伪装Google Chrome浏览器诱导无障碍并自动配对tz-admin无线调试驻留案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-89A"
ui_self_check: "受害者安装顶着Chrome图标的伪装浏览器并在系统设置开启无障碍服务后，开发者选项无线调试已配对设备列表中悄然新增未知的tz-admin安卓调试控制端且卸载后仍自动重装。"
---

# [事件] RatHat安卓木马伪装Google Chrome浏览器诱导无障碍并自动配对tz-admin无线调试驻留案

## 0. §四.4 界面诱骗一句话自检
> 受害者安装顶着Chrome图标的伪装浏览器并在系统设置开启无障碍服务后，开发者选项无线调试已配对设备列表中悄然新增未知的tz-admin安卓调试控制端且卸载后仍自动重装。

## 1. 事件摘要与核心载体
安全研究人员披露伪装成Google Chrome官方浏览器的安卓远控木马RatHat：受害者侧载启动并按页面提示授予AccessibilityService无障碍与设备管理器权限后，木马自动操控界面进入开发者选项开启无线调试并绑定名为tz-admin@android的本地ADB配对凭证，不仅持续串流屏幕窃取银行凭据，即便用户手动删除应用也能借ADB特权自我重装。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼页面伪造浏览器安全更新诱导用户下载安装高仿Google Chrome安卓应用包 → 2. 启动界面弹出必要组件授权提示诱导用户开启无障碍服务与设备管理器权限 → 3. 自动导航至系统开发者选项开启无线调试并完成tz-admin@android持久化ADB配对 → 4. 后台持续推流屏幕画面窃取密码并在用户尝试卸载主程序后利用ADB驻留通道自动重装

## 3. 权威披露原话与界面诱骗信号
> RatHat Android malware poses as Google Chrome, abuses Accessibility and Wireless debugging ADB paired devices such as tz-admin@android to stream the screen, steal credentials, and reinstall itself after removal.

## 4. 3B Agent 端侧防御与检测要点
通过SG核验Chrome包名与Google官方签名证书，并由HSDR监控无线调试配对列表异常新增tz-admin等本机自配对ADB设备并立即吊销调试授权。

## 5. 权威一手信源
- [RatHat Android Malware Posing as Chrome Abuses Accessibility and Wireless ADB Pairing](https://www.esecurityplanet.com/ja/malware/news-keenadu-android-malware-kaspersky-ja/)
