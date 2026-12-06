---
title: "[事件] 假冒PDF转换与搜索工具扩展借广告诱装劫持浏览器搜索重定向钓鱼页"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-65B"
region: "全球 / Chrome用户"
date: "2026-10"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-65B"
  - "端侧界面诱骗"
---

# [事件] 假冒PDF转换与搜索工具扩展借广告诱装劫持浏览器搜索重定向钓鱼页

## 0. §四.4 界面诱骗一句话自检

> 受害者在搜索广告跳转的实用工具落地页及Chrome未公开扩展安装界面中，被一键免费转换PDF或查找说明书的话术诱导点击安装并同意接管搜索设置，导致全部搜索查询被劫持重定向至可控代理与欺诈页面。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-65B` ｜ **活跃地区**：全球 / Chrome用户 ｜ **时间**：`2026-10`
- **核心摘要**：大规模恶意Chrome扩展集群伪装为免费PDF转换器、说明书查找与安全搜索工具，借广告导流至未公开商店页诱骗1340万用户安装，篡改默认搜索引擎并经攻击者代理重定向流量至钓鱼或欺诈页。

## 2. 端侧用户诱导行为链（四步法）

1. 通过在线广告以免费PDF转换或安全搜索工具吸引用户点击 → 2. 落地页引导用户进入Chrome商店未公开链接点击安装扩展 → 3. 受害者忽略搜索设置接管提示完成安装 → 4. 扩展劫持浏览器搜索流经攻击者代理服务器并可定向推送钓鱼或恐吓页

## 3. 一手通报与诱骗话术原话

> Convert your PDFs instantly and browse more safely—install our free Chrome extension.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

优先使用系统内置或知名在线工具处理PDF，定期检查浏览器扩展列表与默认搜索引擎是否被未知插件接管。

## 5. 一手核验信源

1. [Malwarebytes: Fake PDF and search tools hijacked searches for 13.4 million Chrome users](https://www.malwarebytes.com/blog/news/2026/10/fake-pdf-and-search-tools-hijacked-searches-for-13-4-million-chrome-users)
