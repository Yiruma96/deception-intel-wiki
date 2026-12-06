---
title: "[事件] Xbot伪装二十二款安卓应用劫持活动栈仿冒Google Play绑卡页并利用设备管理器远程锁屏案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "澳大利亚与俄罗斯"
date: "2016-02"
hop: "Hop-89A"
ui_self_check: "受害者侧载伪装热门工具应用并批准设备管理器与短信权限后，打开Google Play或澳洲主流手机银行瞬间被无缝劫持替换为逼真的信用卡CVV与动态口令钓鱼界面。"
---

# [事件] Xbot伪装二十二款安卓应用劫持活动栈仿冒Google Play绑卡页并利用设备管理器远程锁屏案

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载伪装热门工具应用并批准设备管理器与短信权限后，打开Google Play或澳洲主流手机银行瞬间被无缝劫持替换为逼真的信用卡CVV与动态口令钓鱼界面。

## 1. 事件摘要与核心载体
Palo Alto Unit 42披露涵盖22款伪装安卓应用的Xbot复合型银行勒索木马：应用诱导用户侧载并授予BIND_DEVICE_ADMIN设备管理器与短信读取权限，一方面利用Activity劫持机制在受害者打开Google Play商店或澳大利亚、俄罗斯7家主流银行客户端时瞬间置顶显示克隆绑卡与网银登录页窃取卡密和mTAN短信，另一方面可远程锁定屏幕并加密SD卡勒索100美元PayPal充值卡。

## 2. 端侧交互行为链（4 阶段）
1. 通过非官方渠道分发22款伪装实用工具与多媒体播放器的Xbot安卓应用包 → 2. 启动首屏诱导用户点击激活设备管理器权限并批准短信拦截与存储读写授权 → 3. 监测前台应用启动实施Activity劫持无缝叠加高仿Google Play绑卡页与7家银行登录框 → 4. 实时解析截获银行mTAN交易验证码短信并可按远控指令远程重置锁屏密码加密SD卡敲诈

## 3. 权威披露原话与界面诱骗信号
> Discovered across 22 Android apps, Xbot uses activity hijacking to mimic Google Play's payment interface and seven banks' login pages, intercepts SMS mTANs, and abuses Device Admin privileges to remotely lock devices and encrypt SD card files.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR阻断非系统应用高频轮询顶层任务栈实施Activity覆盖劫持以及结合BIND_DEVICE_ADMIN远程锁死屏幕加密外部存储的复合攻击。

## 5. 权威一手信源
- [New Android Trojan 'Xbot' Phishes Credit Cards and Bank Accounts, Encrypts Devices for Ransom](https://unit42.paloaltonetworks.com/new-android-trojan-xbot-phishes-credit-cards-and-bank-accounts-encrypts-devices-for-ransom/)
