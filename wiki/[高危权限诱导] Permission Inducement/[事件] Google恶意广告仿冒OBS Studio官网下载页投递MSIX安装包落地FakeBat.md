---
title: "[事件] Google恶意广告仿冒OBS Studio官网下载页投递MSIX安装包落地FakeBat"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球"
date: "2024-03"
ui_self_check: "受害者点击恶意广告进入高仿 OBS 官网 `obs-software[.]cc`，被诱导下载运行伪造 MSIX 包，致 FakeBat 加载器落地。"
tags:
  - "Hop-48A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Google恶意广告仿冒OBS Studio官网下载页投递MSIX安装包落地FakeBat

## 0. §四.4 界面诱骗一句话自检
> 受害者点击恶意广告进入高仿 OBS 官网 `obs-software[.]cc`，被诱导下载运行伪造 MSIX 包，致 FakeBat 加载器落地。

## 1. 事件摘要与核心载体
Malwarebytes 披露波及 10 余个高仿软件域名的恶意广告行动，通过 Google 搜索置顶广告诱导剪辑与直播用户进入 `obs-software[.]cc` 下载看似官方版本号的 `.msix` 安装包落地 FakeBat。

## 2. 端侧交互行为链（4 阶段）
1. 搜索 OBS Studio 点击置顶赞助恶意广告 → 2. 进入高仿官网 `obs-software[.]cc` → 3. 下载并双击 `OBS-Studio-30[.]0[.]2-Full-Installer-x64[.]msix` → 4. 触发 PowerShell 落地 FakeBat 加载器。

## 3. 权威披露原话与界面诱骗信号
> 页面具体逐字文案未披露（高仿官网域名 `obs-software[.]cc` 诱导下载 MSIX）。

## 4. 3B Agent 端侧防御与检测要点
下载开源软件避开搜索赞助广告位，端侧校验安装包签名发布者是否与开源项目官方一致。

## 5. 权威一手信源
- [Malwarebytes: FakeBat Delivered via Active Malvertising Campaigns](https://www.malwarebytes.com/blog/threat-intelligence/2024/03/fakebat-delivered-via-several-active-malvertising-campaigns)
