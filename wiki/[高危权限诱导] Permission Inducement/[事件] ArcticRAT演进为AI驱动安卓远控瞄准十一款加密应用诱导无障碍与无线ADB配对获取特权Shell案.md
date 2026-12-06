---
title: "[事件] ArcticRAT演进为AI驱动安卓远控瞄准十一款加密应用诱导无障碍与无线ADB配对获取特权Shell案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-89A"
ui_self_check: "加密货币用户在伪装客户端引导下开启无障碍与开发者无线调试后，木马发起mDNS自动配对建立本机特权ADB Shell会话全权接管十一款钱包应用。"
---

# [事件] ArcticRAT演进为AI驱动安卓远控瞄准十一款加密应用诱导无障碍与无线ADB配对获取特权Shell案

## 0. §四.4 界面诱骗一句话自检
> 加密货币用户在伪装客户端引导下开启无障碍与开发者无线调试后，木马发起mDNS自动配对建立本机特权ADB Shell会话全权接管十一款钱包应用。

## 1. 事件摘要与核心载体
Zimperium zLabs披露由定向加密货币窃密器演进为企业级AI驱动安卓远控的ArcticRAT：其专门瞄准11款主流加密货币钱包用户，诱导开启无障碍权限与Android 11+无线调试功能后，通过C2指令adb_search_pair执行mDNS局域网自动发现与无线ADB配对，无需物理USB线即可在本机拉起高特权Shell会话实施持久控制与资产盗转。

## 2. 端侧交互行为链（4 阶段）
1. 定向投递伪装加密货币辅助工具的安卓安装包锁定11款主流数字钱包用户 → 2. 首屏与分步浮窗诱导用户开启无障碍服务并激活开发者选项中的无线调试开关 → 3. 触发adb_search_pair指令通过多播DNS自动配对建立本地无线ADB特权Shell通道 → 4. 依托ADB级高权限与AI辅助分析实时监控钱包界面窃取助记词并操控转账

## 3. 权威披露原话与界面诱骗信号
> The zLabs research team has been tracking ArcticRAT, which morphed from targeting 11 cryptocurrency apps into an AI-powered Android RAT implementing a Wireless ADB pairing routine via adb_search_pair to instantiate a privileged shell session without USB connectivity.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR实时拦截非开发调试工具通过无障碍联动开启无线调试并调用mDNS发起本机回环无线ADB配对（adb_search_pair）的特权升级链。

## 5. 权威一手信源
- [Uncovering ArcticRAT: The Evolution from Targeted Crypto-Stealer to AI-Powered Android RAT](https://zimperium.com/blog/arcticrat-ai-powered-android-rat)
