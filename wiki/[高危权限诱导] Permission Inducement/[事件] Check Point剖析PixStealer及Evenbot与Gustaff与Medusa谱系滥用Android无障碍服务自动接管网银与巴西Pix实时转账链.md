---
title: "[事件] Check Point剖析PixStealer及Evenbot与Gustaff与Medusa谱系滥用Android无障碍服务自动接管网银与巴西Pix实时转账链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "巴西与全球"
date: "2021-09"
hop: "Hop-132A"
ui_self_check: "PixStealer延续Evenbot、Gustaff与Medusa等银行木马谱系，一旦诱骗受害者开启Android无障碍服务（AAS），即在后台读取任意屏幕内容并模拟用户自动完成巴西Pix即时转账盗刷。"
---

# [事件] Check Point剖析PixStealer及Evenbot与Gustaff与Medusa谱系滥用Android无障碍服务自动接管网银与巴西Pix实时转账链

## 0. §四.4 界面诱骗一句话自检
> PixStealer延续Evenbot、Gustaff与Medusa等银行木马谱系，一旦诱骗受害者开启Android无障碍服务（AAS），即在后台读取任意屏幕内容并模拟用户自动完成巴西Pix即时转账盗刷。

## 1. 事件摘要与核心载体
Check Point Research发布《PixStealer: a new wave of Android banking Trojans abusing Accessibility Services》，系统追踪针对巴西Pix即时支付生态的Android银行木马浪潮（并关联Evenbot、Gustaff、Medusa等家族）：PixStealer伪装常规金融或支付工具诱导受害者启用Android Accessibility Service（AAS），一旦获权便将原本用于残障辅助的系统能力武器化为全自动交易劫持引擎——实时读取屏幕上所有敏感文本并模拟正常用户操作在受害者银行App内直接发起不可逆的Pix即时转账。

## 2. 端侧交互行为链（4 阶段）
1. 恶意APK伪装金融支付或工具类应用诱导巴西Android用户下载安装 → 2. 弹窗以“自动辅助/快速验证”名义诱骗用户开启Android无障碍服务（AAS） → 3. 监听受害者打开本地网银或Pix支付应用并静默读取账户余额与界面节点 → 4. 借无障碍自动模拟点击与填单，将资金实时转至攻击者控制的Pix收款账户

## 3. 权威披露核心信号与界面诱骗机制
> Check Point指出PixStealer与Evenbot/Gustaff/Medusa均将Android无障碍服务武器化，使恶意应用具备读取用户全部可见内容并代执行Pix即时转账的能力。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需在即时支付类App（Pix/UPI/快捷转账）确认页监测无障碍服务跨包读取金额与自动点击转账按钮的行为，触发即阻断交易。

## 5. 权威一手信源
- [PixStealer: a new wave of Android banking Trojans abusing Accessibility Services - Check Point Research](https://research.checkpoint.com/2021/pixstealer-a-new-wave-of-android-banking-trojans-abusing-accessibility-services/)
