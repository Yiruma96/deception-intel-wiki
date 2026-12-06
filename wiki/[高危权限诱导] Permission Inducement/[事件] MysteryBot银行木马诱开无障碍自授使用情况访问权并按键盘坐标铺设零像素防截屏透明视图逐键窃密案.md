---
title: "[事件] MysteryBot银行木马诱开无障碍自授使用情况访问权并按键盘坐标铺设零像素防截屏透明视图逐键窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧美"
date: "2018-06"
hop: "Hop-93A"
ui_self_check: "受害者在Android 7或8手机上被诱导开启伪装应用的无障碍权限后，应用自动开启使用情况访问权精准卡点投射网银覆盖层，还在软键盘每个按键上方精准铺设零宽高且带FLAG_SECURE标记的隐形触控层窃取密码。"
---

# [事件] MysteryBot银行木马诱开无障碍自授使用情况访问权并按键盘坐标铺设零像素防截屏透明视图逐键窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在Android 7或8手机上被诱导开启伪装应用的无障碍权限后，应用自动开启使用情况访问权精准卡点投射网银覆盖层，还在软键盘每个按键上方精准铺设零宽高且带FLAG_SECURE标记的隐形触控层窃取密码。

## 1. 事件摘要与核心载体
ThreatFabric揭露与LokiBot同源基础设施但专为突破Android 7/8后台进程枚举限制而重构的三合一木马MysteryBot（集网银覆盖、新型键盘记录与单文件加密勒索于一体）：诱导用户授予AccessibilityService无障碍权限后，自动为自身开启PACKAGE_USAGE_STATS应用使用情况统计权限以精准识别前台打开的银行App投放覆盖层；更独创“零像素矩阵键盘记录”——动态计算软键盘每一行每一个按键的屏幕坐标，逐键铺设宽高为0像素且设置FLAG_SECURE（截图不可见）的透明View直接捕获每次敲击。

## 2. 端侧交互行为链（4 阶段）
1. 诱导Android 7/8终端用户侧载伪装应用并在系统设置面板批准开启无障碍辅助服务 → 2. 借助无障碍自动勾选授予PACKAGE_USAGE_STATS权限，绕过新版系统前台银行进程探测限制 → 3. 精确计算软键盘各键位物理坐标，逐键覆盖宽高为零像素且开启FLAG_SECURE防截屏属性的透明视图 → 4. 零视觉异样精准记录用户在任意应用输入的网银口令，并支持呼叫转移与外部存储逐文件加密勒索

## 3. 权威披露原话与界面诱骗信号
> ThreatFabric技术剖析揭示，MysteryBot获取无障碍权限后自授PACKAGE_USAGE_STATS以精准定时触发Android 7/8覆盖攻击，并首创在软键盘每个键位坐标上方放置宽高为零像素且带FLAG_SECURE防截屏属性的隐形视图记录全部按键。

## 4. 3B Agent 端侧防御与检测要点
在系统WindowManager与HSDR层直接拦截第三方应用批量创建零尺寸或极小尺寸悬浮触摸监听窗口（特别是叠加于输入法IME图层上方且携带FLAG_SECURE标志的隐形阵列）。

## 5. 权威一手信源
- [MysteryBot: A New Android Banking Trojan Ready for Android 7 and 8 with Zero-Pixel Keylogger - ThreatFabric](https://www.threatfabric.com/blogs/mysterybot__a_new_android_banking_trojan_ready_for_android_7_and_8)
- [MysteryBot Android Trojan Abuses PACKAGE_USAGE_STATS and Zero-Pixel Views](https://www.scworld.com/news/mysterybot-android-trojan-aims-at-banking-apps)
