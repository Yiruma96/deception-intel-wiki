---
title: "[事件] Daam与VajraSpy网恋话术诱装假聊天App索取通讯录录音与文件权限"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-47B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "巴基斯坦/印度"
date: "2024-02"
ui_self_check: "受害者在网恋话术引导下于第三方/商店页面安装假聊天或新闻 App，被诱导授予通讯录、录音及文件权限窃密。"
tags:
  - "Hop-47B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Daam与VajraSpy网恋话术诱装假聊天App索取通讯录录音与文件权限

## 0. §四.4 界面诱骗一句话自检
> 受害者在网恋话术引导下于第三方/商店页面安装假聊天或新闻 App，被诱导授予通讯录、录音及文件权限窃密。

## 1. 事件摘要与核心载体
ESET 2024 年 2 月披露与透明部落关联的 VajraSpy（曾有 6 款上架 Play 商店超 1,400 次下载），借网恋聊天引导转用“专属加密聊天 App”，安装后立即索取录音、通讯录、短信与文件全权。

## 2. 端侧交互行为链（4 阶段）
1. 交友软件网恋搭讪建立信任 → 2. 以“换更私密聊天软件”诱骗点击下载链接 → 3. 安装假聊天 APK 并授予录音/短信/文件权限 → 4. 持续窃取私密通信与定位回传。

## 3. 权威披露原话与界面诱骗信号
> We strongly recommend against clicking any links to download an application that are sent in a chat conversation.

## 4. 3B Agent 端侧防御与检测要点
警惕网恋对象发来的小众“专属聊天 App”安装链接，端侧对低知名度聊天应用索要全量文件与录音权限告警。

## 5. 权威一手信源
- [ESET Research: VajraSpy Espionage Apps via Romance Scams](https://www.eset.com/us/about/newsroom/research/eset-research-discovers-espionage-apps-on-the-attack-in-pakistan-utilizing-romance-scams/)
