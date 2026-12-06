---
title: "[APT] Ferocious Kitten投递波斯语社会议题Word诱饵画面诱导点击启用内容植入MarkiRAT监控案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "伊朗"
date: "2021-06"
hop: "Hop-70A"
ui_self_check: "伊朗境内波斯语使用者在打开冠以社会声援标题的Word文档界面时，被页面内嵌的需启用宏内容方可正常显示全文提示图诱导点击顶部黄色安全栏启用内容按钮，导致MarkiRAT木马落地并劫持Telegram与Chrome启动项。"
---

# [APT] Ferocious Kitten投递波斯语社会议题Word诱饵画面诱导点击启用内容植入MarkiRAT监控案

## 0. §四.4 界面诱骗一句话自检
> 伊朗境内波斯语使用者在打开冠以社会声援标题的Word文档界面时，被页面内嵌的需启用宏内容方可正常显示全文提示图诱导点击顶部黄色安全栏启用内容按钮，导致MarkiRAT木马落地并劫持Telegram与Chrome启动项。

## 1. 事件摘要与核心载体
卡巴斯基披露Ferocious Kitten针对波斯语目标投递冠以社会热点与自由声援主题的Word文档，文档首页展示诱导开启宏的提示画面，一旦受害者点击启用内容，恶意宏即释放MarkiRAT记录键盘剪贴板并篡改Telegram与Chrome快捷方式实现持久化。

## 2. 端侧交互行为链（4 阶段）
1. 定向传播冠以波斯语社会热点标题的恶意Word文档诱饵 → 2. 打开文档后界面呈现定制提示图诱导用户点击黄色安全栏启用内容 → 3. 恶意VBA宏静默释放执行MarkiRAT窃听键盘输入与剪贴板数据 → 4. 劫持终端桌面Telegram与Chrome浏览器启动链实现长期隐蔽驻留

## 3. 权威披露原话与界面诱骗信号
> contains malicious macros that are accompanied by an odd decoy message attempting to convince the victim to enable its content

## 4. 3B Agent 端侧防御与检测要点
禁用外部来源Office文档的VBA宏执行权限，同时端侧安全组件需监控针对Telegram与浏览器桌面快捷方式目标参数的篡改劫持行为。

## 5. 权威一手信源
- [Ferocious Kitten: 6 years of covert surveillance in Iran - Kaspersky Securelist](https://securelist.com/ferocious-kitten-6-years-of-covert-surveillance-in-iran/102806/)
