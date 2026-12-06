---
title: "[事件] macOS盗版激活器Activator捆绑七十余款办公软件骗取密码执行spctl全局关停Gatekeeper并强杀通知中心案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-02"
hop: "Hop-97B"
ui_self_check: "Mac用户从种子站下载热门办公设计软件DMG，按说明把无法直接使用的主程序与配套Activator.app一并拖入应用程序目录并运行激活器输入管理员密码后，整机Gatekeeper被全局永久关闭且系统通知中心被强杀以掩盖后台木马启动提示。"
---

# [事件] macOS盗版激活器Activator捆绑七十余款办公软件骗取密码执行spctl全局关停Gatekeeper并强杀通知中心案

## 0. §四.4 界面诱骗一句话自检
> Mac用户从种子站下载热门办公设计软件DMG，按说明把无法直接使用的主程序与配套Activator.app一并拖入应用程序目录并运行激活器输入管理员密码后，整机Gatekeeper被全局永久关闭且系统通知中心被强杀以掩盖后台木马启动提示。

## 1. 事件摘要与核心载体
SentinelOne与Kaspersky联合揭露波及70余款macOS主流商业与生产力软件的大规模种子投毒战役`macOS.Bkdr.Activator`：攻击者在DMG磁盘映像中同时放置故意设为未激活不可用状态的目标软件与一个名为`Activator.app`的Swift/Objective-C激活工具，指示用户将两者一并拖入`/Applications`后运行激活器；`Activator.app`启动即弹窗索要管理员密码，获批后不仅调用`spctl --master-disable`全局彻底关闭macOS Gatekeeper（重新开放“任何来源Anywhere”运行权限），还从Resources释放合法签名Python 3.9环境，运行内嵌Python脚本强杀macOS `Notification Center`进程——精准掐灭系统在新增`/Library/LaunchAgents/launched.<UUID>.plist`持久化后门时弹出的右上角后台项目告警通知。

## 2. 端侧交互行为链（4 阶段）
1. 在BT种子站分发70余款故意锁死功能的商业Mac软件DMG，诱导用户将主程序与同盘`Activator.app`双双拖入`/Applications` → 2. 用户运行`Activator.app`点击激活时弹出管理员密码输入框，骗取root执行特权 → 3. 后台立即执行`spctl --master-disable`全局废除Gatekeeper安全门禁，并静默部署内置签名Python运行环境 → 4. 用Python脚本强行杀死系统`Notification Center`进程以消除macOS新增后台启动项弹窗提醒，静默写入UUID随机命名的LaunchAgent拉取远控与窃币载荷

## 3. 权威披露原话与界面诱骗信号
> SentinelOne逆向报告披露，感染逾70款破解软件的Activator.app引导用户拖入Applications运行并输入管理员密码后，立即调用spctl master-disable全局关闭Gatekeeper防护，同时通过内置Python强杀Notification Center进程以屏蔽系统对新增LaunchAgent持久化项的弹窗告警。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层将非交互终端第三方应用调用`spctl --master-disable`及主动`killall NotificationCenter`列为最高等级拆盾行为直接阻断，并回滚其同步写入`/Library/LaunchAgents/`的随机UUID守护配置。

## 5. 权威一手信源
- [Backdoor Activator Malware Spreads via 70+ Torrented macOS Apps Using spctl Master-Disable & Notification Center Kill - SentinelOne](https://www.sentinelone.com/blog/backdoor-activator-malware-running-rife-through-torrents-of-macos-apps/)
- [macOS.Bkdr.Activator Disables Gatekeeper Across Compromised Productivity Software - SecurityBrief](https://securitybrief.co.uk/story/sentinelone-discovers-new-macos-malware-threatening-software-integrity)
