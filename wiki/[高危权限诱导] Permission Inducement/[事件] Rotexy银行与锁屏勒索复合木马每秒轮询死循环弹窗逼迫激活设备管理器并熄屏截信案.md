---
title: "[事件] Rotexy银行与锁屏勒索复合木马每秒轮询死循环弹窗逼迫激活设备管理器并熄屏截信案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄罗斯与独联体"
date: "2018-11"
hop: "Hop-85B"
ui_self_check: "受害者运行伪装交易支付工具后被每秒重弹的系统设备管理器激活页面锁死操作，点击激活后桌面图标消失且收到银行短信时屏幕被自动静音熄灭。"
---

# [事件] Rotexy银行与锁屏勒索复合木马每秒轮询死循环弹窗逼迫激活设备管理器并熄屏截信案

## 0. §四.4 界面诱骗一句话自检
> 受害者运行伪装交易支付工具后被每秒重弹的系统设备管理器激活页面锁死操作，点击激活后桌面图标消失且收到银行短信时屏幕被自动静音熄灭。

## 1. 事件摘要与核心载体
Rotexy复合型安卓木马在三个月内发起超7万次攻击，启动后拉起SuperService守护进程每秒轮询检测BIND_DEVICE_ADMIN状态，若未获批则以无限死循环重弹系统设备管理员激活窗迫使用户妥协；获权后隐藏图标，在拦截网银短信时调用静音与强制熄屏掩盖提醒，并渲染校验银行卡尾号的全屏HTML勒索锁屏页。

## 2. 端侧交互行为链（4 阶段）
1. 借分类交易短信链接诱导用户下载运行伪装成交易支付工具的安卓安装包 → 2. 后台SuperService每秒检测管理员权限并以无限循环系统弹窗逼迫点击激活设备管理器 → 3. 获权后隐藏图标并在用户试图进入设置撤销管理器时高频触发强制锁屏熄屏阻挠 → 4. 收到银行验证码短信时自动设备静音熄屏截获内容并渲染全屏HTML锁屏页敲诈赎金

## 3. 权威披露原话与界面诱骗信号
> In a three-month period from August to October 2018, it launched over 70,000 attacks, launching SuperService which tracks if the Trojan has device administrator privileges and if unavailable starts requesting them from the user in an infinite loop.

## 4. 3B Agent 端侧防御与检测要点
针对1秒级高频循环拉起BIND_DEVICE_ADMIN激活意图及在系统安全设置页触发lockNow强制熄屏的应用实施端侧熔断隔离。

## 5. 权威一手信源
- [The Rotexy mobile Trojan – banker and ransomware](https://securelist.com/the-rotexy-mobile-trojan-banker-and-ransomware/88893/)
