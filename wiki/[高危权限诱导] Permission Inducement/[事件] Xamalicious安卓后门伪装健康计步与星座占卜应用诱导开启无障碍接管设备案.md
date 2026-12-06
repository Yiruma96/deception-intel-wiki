---
title: "[事件] Xamalicious安卓后门伪装健康计步与星座占卜应用诱导开启无障碍接管设备案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "美洲与欧洲"
date: "2023-12"
hop: "Hop-71B"
ui_self_check: "受害者在健康计步、卡路里计算或星座占卜应用的首次启动弹窗界面，被为确保核心功能正常运作请启用无障碍服务并忽略系统警告的引导话术欺骗，手动开启无障碍权限导致设备被动态注入的二级程序集完全接管。"
---

# [事件] Xamalicious安卓后门伪装健康计步与星座占卜应用诱导开启无障碍接管设备案

## 0. §四.4 界面诱骗一句话自检
> 受害者在健康计步、卡路里计算或星座占卜应用的首次启动弹窗界面，被为确保核心功能正常运作请启用无障碍服务并忽略系统警告的引导话术欺骗，手动开启无障碍权限导致设备被动态注入的二级程序集完全接管。

## 1. 事件摘要与核心载体
McAfee披露基于Xamarin构建的Xamalicious后门潜伏于25款健康计步与星座占卜应用，官方商店安装超32万次。应用启动即弹窗谎称正常运作需开启无障碍服务，获权后内存解密加载二级DLL接管屏幕实施点击欺诈与持久化控机。

## 2. 端侧交互行为链（4 阶段）
1. 利用Xamarin跨平台框架打包伪装成计步器与占卜应用上架应用商店 → 2. 首次启动立即弹出自定义引导框谎称正常运作必须开启系统无障碍服务 → 3. 上报设备与运营商环境筛选真实目标后拉取定制加密二级载荷 → 4. 内存加载恶意程序集滥用无障碍权限在后台静默操控屏幕交互

## 3. 权威披露原话与界面诱骗信号
> Once started it immediately requests the victim to enable accessibility services for correct work and provides directions to activate this permission

## 4. 3B Agent 端侧防御与检测要点
对计步器、占卜等常规工具启动时索要无障碍服务一律阻断，端侧智能体需针对跨平台框架运行时动态加载加密DLL及异常无障碍点击实施拦截。

## 5. 权威一手信源
- [Stealth Backdoor Android/Xamalicious Actively Infecting Devices | McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/stealth-backdoor-android-xamalicious-actively-infecting-devices/)
