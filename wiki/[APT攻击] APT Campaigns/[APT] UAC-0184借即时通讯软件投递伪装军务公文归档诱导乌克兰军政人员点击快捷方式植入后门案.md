---
title: "[APT] UAC-0184借即时通讯软件投递伪装军务公文归档诱导乌克兰军政人员点击快捷方式植入后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "乌克兰"
date: "2024-01"
hop: "Hop-76B"
ui_self_check: "军政人员在即时通讯软件会话界面收到伪装官方军务报销与人事命令的压缩包后，被核对津贴标准与单位公文的话术诱导，双击包内顶着办公文档图标的恶意快捷方式植入窃密后门。"
---

# [APT] UAC-0184借即时通讯软件投递伪装军务公文归档诱导乌克兰军政人员点击快捷方式植入后门案

## 0. §四.4 界面诱骗一句话自检
> 军政人员在即时通讯软件会话界面收到伪装官方军务报销与人事命令的压缩包后，被核对津贴标准与单位公文的话术诱导，双击包内顶着办公文档图标的恶意快捷方式植入窃密后门。

## 1. 事件摘要与核心载体
乌克兰网安机构披露攻击者转向移动端与桌面端互通的即时通讯群组及私聊投毒，发送含伪装办公文档图标快捷方式的压缩包，当目标点击查看诱饵表格时同步在后台静默拉取远控与信息窃密载荷。

## 2. 端侧交互行为链（4 阶段）
1. 在即时通讯软件伪装上级联络人发送军务公文与津贴核算压缩包 → 2. 诱导接收者解压查看顶着文档与表格图标的快捷方式文件 → 3. 双击快捷方式弹出真实掩护诱饵文档降低用户戒心 → 4. 后台静默调用系统组件下载并驻留远程控制与文件搜集木马

## 3. 权威披露原话与界面诱骗信号
> The attack chain involves the use of Viber as an initial intrusion vector to distribute malicious ZIP archives containing multiple Windows shortcut (LNK) files disguised as official Microsoft Word and Excel documents

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应检查即时通讯下载目录内压缩包解压出的快捷方式目标参数，拦截一边展示诱饵办公文档一边拉起后台下载指令的障眼行为。

## 5. 权威一手信源
- [CERT-UA#8719: Цільові кібератаки UAC-0184 із застосуванням месенджера Signal/Viber - CERT-UA](https://cert.gov.ua/article/6276988)
- [Russia-Aligned Hackers Abuse Viber to Target Ukrainian Military and Government - The Hacker News](https://thehackernews.com/2026/01/russia-aligned-hackers-abuse-viber-to.html)
