---
title: "[事件] Google搜索恶意广告仿冒AnyDesk TeamViewer与Zoom投递FakeBat加载器"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球"
date: "2024-08"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-42B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Google搜索恶意广告仿冒AnyDesk TeamViewer与Zoom投递FakeBat加载器

## 1. 事件摘要与核心载体
Malwarebytes（一年上报近 500 起 Google 搜索恶意广告）与 Sekoia 披露，黑产滥用被劫持广告账号与多层隐蔽跳转（Cloaking），长期仿冒 AnyDesk、TeamViewer、Zoom 与 Slack 官方下载页，诱导用户安装木马化包经 DLL 侧载落地 FakeBat 与 SecTopRAT。

## 2. 端侧交互行为链（4 阶段）
1. 用户搜索常用远控或会议软件并误点置顶赞助恶意广告 → 2. 多层 Cloaking 过滤安全爬虫后跳转至像素级高仿官网下载页 → 3. 诱导下载并运行伪装安装包（MSIX/EXE） → 4. 借助 DLL 侧载落地 FakeBat 加载器与远控窃密载荷。

## 3. 权威披露原话与诱骗信号
> In the past year alone, we have reported almost five hundred unique malvertising incidents related to Google search ads.

## 4. 3B Agent 端侧防御与检测要点
下载常用办公与远控软件应通过书签、官网直接输入或企业软件中心，避开搜索广告位；端侧校验安装包发布者数字签名与官网域名一致性。

## 5. 权威一手信源
- [Malwarebytes: Fraudulent Search Ads & Malvertisers](https://www.malwarebytes.com/blog/threat-intel/2024/08/fraudulent-slack-ad-shows-malvertisers-patience-and-skills)
- [Sekoia: FakeBat Loader Distribution & Malvertising](https://www.sekoia.com/blog/exposing-fakebat-loader-distribution-methods-and-adversary-infrastructure)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_Dropper_2026Feb_TyposquatGoogleDriver_DMG_04ada746|[sample] macOS_Dropper_2026Feb_TyposquatGoogleDriver_DMG_04ada746（2026-02-09 拼写仿冒谷歌云盘GoogleDriver.dmg实样：663KB无公证DMG借单字母形似词诱骗安装投放木马）]]（`sha256:04ada7461707` · 本地实样已落盘）
