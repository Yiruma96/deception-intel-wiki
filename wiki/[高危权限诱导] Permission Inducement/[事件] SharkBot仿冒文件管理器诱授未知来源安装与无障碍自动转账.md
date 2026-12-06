---
title: "[事件] SharkBot仿冒文件管理器诱授未知来源安装与无障碍自动转账"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美/全球"
date: "2023-03"
ui_self_check: "受害者在仿冒文件管理器界面，被安装必要组件话术诱授未知来源安装与无障碍权限，遭 ATS 自动转账盗刷。"
tags:
  - "Hop-47A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] SharkBot仿冒文件管理器诱授未知来源安装与无障碍自动转账

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒文件管理器界面，被安装必要组件话术诱授未知来源安装与无障碍权限，遭 ATS 自动转账盗刷。

## 1. 事件摘要与核心载体
卡巴斯基披露 SharkBot 伪装为文件管理器上架并索取安装未知应用权限拉取完整木马，诱导开启无障碍后拦截短信并触发 ATS 自动转账。

## 2. 端侧交互行为链（4 阶段）
1. 安装仿冒文件管理器应用 → 2. 请求未知来源安装权限拉取二阶段包 → 3. 诱导开启无障碍服务 → 4. 拦截短信验证码并自动转账。

## 3. 权威披露原话与界面诱骗信号
> mimicking a file manager that can request permission to install further packages

## 4. 3B Agent 端侧防御与检测要点
警惕文件管理类应用请求“安装未知应用”叠加“无障碍服务”权限组合，端侧直接阻断。

## 5. 权威一手信源
- [Kaspersky: Mobile Banking Trojan Installers Report](https://www.kaspersky.com/about/press-releases/200000-new-mobile-banking-trojan-installers-discovered-double-the-2021)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] SharkBot_XFileManagerOEMCoach_25e2a148]] — SDK 32 Play 商店型 SharkBot 释放器 `X-File Manager`（`com.victorsoftice.llc`，17 权限零无障碍），明文内嵌面向小米/国产与原生系统的 `'Additional Settings'` / `'Advance settings'` 权限入口指引，配合 `package_installer_session` 投放二阶段自动转账木马。
