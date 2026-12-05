---
title: "[事件] Sova安卓木马仿冒银行登录覆盖层窃取凭证Cookie与拦截2FA"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "土耳其/EMEA"
date: "2024-02"
ui_self_check: "受害者在仿冒银行登录及覆盖层界面，被常规登录提示诱授无障碍权限，遭窃取银行凭证、Cookie 与 2FA 拦截。"
tags:
  - "Hop-47A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Sova安卓木马仿冒银行登录覆盖层窃取凭证Cookie与拦截2FA

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒银行登录及覆盖层界面，被常规登录提示诱授无障碍权限，遭窃取银行凭证、Cookie 与 2FA 拦截。

## 1. 事件摘要与核心载体
卡巴斯基统计 Sova 变种（如 Sova.i 在土耳其占比高达 98.83%）通过仿冒应用诱导开启无障碍与通知权限，随后在用户打开网银时注入覆盖层窃密与截码。

## 2. 端侧交互行为链（4 阶段）
1. 诱骗安装仿冒常用应用 APK → 2. 索取无障碍与通知读取权限 → 3. 监测网银启动并弹出 Sova 覆盖层 → 4. 窃取账密、Cookie 与 2FA 验证码。

## 3. 权威披露原话与界面诱骗信号
> Users in Turkey experienced... BrowBot, GodFather, and Sova

## 4. 3B Agent 端侧防御与检测要点
端侧禁止非金融应用读取通知栏验证码并在银行前台弹出覆盖窗口。

## 5. 权威一手信源
- [Kaspersky Securelist: Mobile Malware Report 2023/2024](https://securelist.com/mobile-malware-report-2023/111964/)
