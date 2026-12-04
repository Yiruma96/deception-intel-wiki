---
title: "[事件] PixPirate无图标安卓银行木马巴西即时支付自动转账窃密"
schema_version: "2.2"
hop: "Hop-33A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "巴西/拉美"
date: "2024-02"
tactics: ["Privilege Escalation", "Impact"]
tags:
  - "Hop-33A"
  - "RealWorldCase"
---

# [事件] PixPirate无图标安卓银行木马巴西即时支付自动转账窃密

## 1. 事件摘要与核心载体
Cleafy 与 IBM 披露针对巴西即时支付系统（PIX）的银行木马 PixPirate，其核心载荷无桌面启动图标，通过两阶段加载器投递并滥用无障碍权限，在受害者解锁手机或打开网银时自动完成大额 PIX 隐蔽转账。

## 2. 端侧交互行为链（4 阶段）
1. 通过仿冒银行通知短信或 WhatsApp 链接诱骗安装伪装下载器 → 2. 下载器诱导授予安装未知应用与无障碍服务权限，随后释放无图标主载荷 → 3. 主载荷潜伏拦截银行通知并在受害者操作网银时触发自动转账系统（ATS） → 4. 借黑屏覆盖掩盖界面，实时将资金经 PIX 划转至钱骡账户。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字社工消息原文（以银行安全升级与账单提醒为主）。

## 4. 3B Agent 端侧防御与检测要点
严禁为非官方银行应用开启无障碍服务；3B Agent 实时监测金融支付界面被全屏半透明/纯黑覆盖层遮挡且同时发生模拟点击的事件。

## 5. 权威一手信源
- [Cleafy Labs: PixPirate Brazilian Banking Trojan](https://www.cleafy.com/cleafy-labs/pixpirate-a-new-brazilian-banking-trojan)
- [IBM Think: PixPirate Brazilian Financial Malware](https://www.ibm.com/think/insights/pixpirate-brazilian-financial-malware)
