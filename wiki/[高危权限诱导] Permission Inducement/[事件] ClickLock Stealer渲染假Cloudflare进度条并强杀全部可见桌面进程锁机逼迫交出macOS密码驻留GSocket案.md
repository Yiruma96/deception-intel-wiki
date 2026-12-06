---
title: "[事件] ClickLock Stealer渲染假Cloudflare进度条并强杀全部可见桌面进程锁机逼迫交出macOS密码驻留GSocket案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-07"
hop: "Hop-98B"
ui_self_check: "Mac用户按假冒验证页提示执行修复命令后，屏幕先弹出Cloudflare验证进度条分散注意力，若用户拒绝配合输入系统开机密码，木马直接强行杀死桌面上所有可见应用进程将Mac界面锁死，直至受害者被迫交出密码解锁钥匙串并被植入GSocket加密后门。"
---

# [事件] ClickLock Stealer渲染假Cloudflare进度条并强杀全部可见桌面进程锁机逼迫交出macOS密码驻留GSocket案

## 0. §四.4 界面诱骗一句话自检
> Mac用户按假冒验证页提示执行修复命令后，屏幕先弹出Cloudflare验证进度条分散注意力，若用户拒绝配合输入系统开机密码，木马直接强行杀死桌面上所有可见应用进程将Mac界面锁死，直至受害者被迫交出密码解锁钥匙串并被植入GSocket加密后门。

## 1. 事件摘要与核心载体
Group-IB与Malwarebytes于2026年7月联合披露将终端诱导与“强制锁屏逼密”结合的模块化macOS窃密后门ClickLock Stealer：攻击者通过仿冒Cloudflare验证、Claude AI助手或系统清理工具页面诱导用户运行引导脚本；脚本一方面在屏幕渲染虚假的Cloudflare加载进度图分散受害者注意力，另一方面弹出系统密码索取框——一旦用户迟疑或拒绝按指示操作，木马立即强行终止（Kill）当前桌面上全部可见的用户态应用程序进程并将Mac界面死死锁住，以“不输密码无法恢复正常使用”的高压交互逼迫受害者交出真实macOS账户口令，随即解锁窃取浏览器、密码管理器与桌面钱包，并部署开源穿透套件`GSocket`（Global Socket）建立加密持久化远控后门。

## 2. 端侧交互行为链（4 阶段）
1. 仿冒Cloudflare人机核验或AI工具落地页诱导Mac用户执行验证脚本，前台立即弹出虚假Cloudflare进度条麻痹视线 → 2. 弹出系统密码请求框索要本机开机口令，若检测到用户取消或未按指令配合，立即批量强杀全部可见桌面应用进程锁死屏幕 → 3. 利用界面瘫痪与伪装系统锁死压迫感，逼迫急于恢复工作的受害者妥协输入真实macOS登录密码 → 4. 拿密码解锁提取钥匙串、密码管理器及加密钱包文件外传，同时植入`GSocket`全局加密反向网络隧道维持隐蔽长久驻留

## 3. 权威披露原话与界面诱骗信号
> Group-IB与Malwarebytes于2026年7月报告指出，ClickLock Stealer在展示虚假Cloudflare验证进度画面的同时索要macOS开机密码，一旦受害者不服从指令便强行杀死所有可见进程将Mac锁死直至交出密码，进而在窃取密码库与钱包后植入GSocket持久化加密后门。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层严禁非系统管理进程批量枚举并向用户桌面可见GUI应用发送`SIGKILL/SIGTERM`配合全屏锁死窗逼迫输密的“软勒索索密”行为，并阻断未知二进制创建`GSocket`中继网桥连接。

## 5. 权威一手信源
- [New ClickLock Stealer Kills Visible Processes to Lock Your Mac Until You Hand Over Password & Drops GSocket - Malwarebytes](https://www.malwarebytes.com/blog/news/2026/07/new-clicklock-stealer-locks-your-mac-until-you-hand-over-your-password)
