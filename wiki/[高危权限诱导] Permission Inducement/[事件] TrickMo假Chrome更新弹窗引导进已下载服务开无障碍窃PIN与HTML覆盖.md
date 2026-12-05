---
title: "[事件] TrickMo假Chrome更新弹窗引导进已下载服务开无障碍窃PIN与HTML覆盖"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "德奥瑞/英美"
date: "2024-09"
ui_self_check: "受害者在假 Chrome 更新 \"Google Services\" 弹窗界面，被引导进入 \"Downloaded Services\" 开无障碍，遭窃 PIN、HTML 覆盖与盗刷。"
tags:
  - "Hop-47A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] TrickMo假Chrome更新弹窗引导进已下载服务开无障碍窃PIN与HTML覆盖

## 0. §四.4 界面诱骗一句话自检
> 受害者在假 Chrome 更新 "Google Services" 弹窗界面，被引导进入 "Downloaded Services" 开无障碍，遭窃 PIN、HTML 覆盖与盗刷。

## 1. 事件摘要与核心载体
Cleafy 2024 年 9 月披露 TrickMo 新活动（C2 泄露 12GB 受害者凭证与证件照），通过假 Chrome 更新引导用户进入设置“已下载服务”手动开启无障碍，随后窃取锁屏 PIN 并投放 HTML 覆盖。

## 2. 端侧交互行为链（4 阶段）
1. 侧载假 Chrome 更新应用 → 2. 弹窗引导进入 Settings -> Downloaded Services → 3. 无障碍辅助完成自授权 → 4. 假锁屏窃 PIN 叠加 HTML 覆盖与 VNC 盗刷。

## 3. 权威披露原话与界面诱骗信号
> instructing them to navigate to 'Settings' and 'Downloaded Services'.

## 4. 3B Agent 端侧防御与检测要点
3B Agent 重点拦截应用内图文引导“前往设置→已下载服务开启无障碍”的高危话术。

## 5. 权威一手信源
- [Cleafy Labs: A New TrickMo Saga & Data Leak](https://www.cleafy.com/cleafy-labs/a-new-trickmo-saga-from-banking-trojan-to-victims-data-leak)
