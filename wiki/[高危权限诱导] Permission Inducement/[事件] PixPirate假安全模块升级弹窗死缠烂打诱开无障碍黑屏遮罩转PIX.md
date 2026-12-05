---
title: "[事件] PixPirate假安全模块升级弹窗死缠烂打诱开无障碍黑屏遮罩转PIX"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "巴西"
date: "2023-03"
ui_self_check: "受害者在假银行安全模块升级弹窗，被持续拦截提示诱导授予无障碍权限，遭黑屏/加载窗掩护删除短信并转出 PIX。"
tags:
  - "Hop-47B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] PixPirate假安全模块升级弹窗死缠烂打诱开无障碍黑屏遮罩转PIX

## 0. §四.4 界面诱骗一句话自检
> 受害者在假银行安全模块升级弹窗，被持续拦截提示诱导授予无障碍权限，遭黑屏/加载窗掩护删除短信并转出 PIX。

## 1. 事件摘要与核心载体
Cleafy 披露 PixPirate 通过 Dropper 侧载后反复弹出无法关闭的假升级提示直至受害者妥协授予无障碍权限，随后利用 Auto.js 读余额并以假加载窗遮挡页面完成 PIX 盗转。

## 2. 端侧交互行为链（4 阶段）
1. Dropper 侧载释放核心载荷 → 2. 虚假弹窗死缠烂打逼迫开启无障碍 → 3. Auto.js 自动化读取银行余额 → 4. 加载窗遮挡屏幕并删短信完成 PIX 盗转。

## 3. 权威披露原话与界面诱骗信号
> keep being requested persistently with fake pop-ups until the victim accepts

## 4. 3B Agent 端侧防御与检测要点
拒权后仍持续死缠弹窗阻止退出是典型恶意诱导信号，端侧 3B Agent 可直接识别并强杀进程。

## 5. 权威一手信源
- [Cleafy Labs: PixPirate Brazilian Banking Trojan](https://www.cleafy.com/cleafy-labs/pixpirate-a-new-brazilian-banking-trojan)
