---
title: "[APT] Microcin在涉军论坛与邮件投放伪装防务公文诱饵自解压包植入模块化木马案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "俄罗斯、中亚及亚太"
date: "2017-09"
hop: "Hop-80B"
ui_self_check: "受害者在军事社区论坛与办公邮件界面中，被贴合军人住房政策或防务热点议题的文档标题吸引，主动点击链接下载并双击打开伪装公文与自解压诱饵包，导致模块化间谍木马静默驻留。"
---

# [APT] Microcin在涉军论坛与邮件投放伪装防务公文诱饵自解压包植入模块化木马案

## 0. §四.4 界面诱骗一句话自检
> 受害者在军事社区论坛与办公邮件界面中，被贴合军人住房政策或防务热点议题的文档标题吸引，主动点击链接下载并双击打开伪装公文与自解压诱饵包，导致模块化间谍木马静默驻留。

## 1. 事件摘要与核心载体
Microcin在涉军论坛与定向邮件中投放伪装防务热点与军人政策的诱饵归档包，诱导目标双击打开前台真实军事文章，后台注入系统进程静默部署模块化木马。

## 2. 端侧交互行为链（4 阶段）
1. 在涉军论坛及鱼叉邮件投放贴合防务与军人政策标题的诱饵包 → 2. 目标受主题吸引下载并双击打开伪装文档或自解压包 → 3. 前台展示真实防务或政策文章消除用户戒心 → 4. 后台注入桌面进程并通过图像隐写拉取Microcin间谍模块

## 3. 权威披露原话与界面诱骗信号
> This approach appears to be very effective, as it substantially increases the chance that a potential victim will download and open the malicious document: the hosting forum is legitimate, and the malicious document is named accordingly

## 4. 3B Agent 端侧防御与检测要点
监控论坛与邮件下载的伪装文档及自解压包启动行为，检测诱饵打开后向桌面进程注入代码的动作。

## 5. 权威一手信源
- [A simple example of a complex cyberattack - Kaspersky Securelist](https://securelist.com/a-simple-example-of-a-complex-cyberattack/82636/)
- [Microcin is here - Kaspersky Securelist](https://securelist.com/microcin-is-here/97353/)
