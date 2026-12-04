---
title: "[事件] ToxicPanda跨欧拉美安卓银行木马端侧设备欺诈劫持"
schema_version: "2.2"
hop: "Hop-33A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧洲/拉美"
date: "2024-10"
tactics: ["Privilege Escalation", "Impact"]
tags:
  - "Hop-33A"
  - "RealWorldCase"
---

# [事件] ToxicPanda跨欧拉美安卓银行木马端侧设备欺诈劫持

## 1. 事件摘要与核心载体
Cleafy 2024 年 10 月披露疑似中文背景团伙运营的安卓银行木马 ToxicPanda，主要面向意大利、葡萄牙、西班牙及拉美 16 家银行，已感染约 1,500 至 4,500 台终端，侧重利用端侧设备欺诈（ODF）直接在本机完成转账以绕过银行风控。

## 2. 端侧交互行为链（4 阶段）
1. 借助仿冒热门浏览器或安全软件的虚假下载页诱导受害者侧载安装 → 2. 以安全校准名义获取无障碍服务权限与设备控制权 → 3. 截获短信验证码并通过远控通道在受害者本人设备上操作网银 → 4. 利用本机设备指纹与可信 IP 绕过银行反欺诈引擎完成资金转出。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字诱导原文（以假冒 Chrome/银行安全组件更新为主）。

## 4. 3B Agent 端侧防御与检测要点
仅从官方应用商店更新浏览器与银行应用；端侧 Agent 重点识别“银行应用处于前台 + 远控/无障碍自动化输入”组合并阻断交易。

## 5. 权威一手信源
- [Cleafy Labs: ToxicPanda Banking Trojan Hits Europe and LatAm](https://www.cleafy.com/cleafy-labs/toxicpanda-a-new-banking-trojan-from-asia-hit-europe-and-latam)
