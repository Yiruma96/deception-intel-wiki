---
title: "[事件] DanaBot僵尸网络分发窃密木马与全球执法清理行动"
schema_version: "2.2"
hop: "Hop-33B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球"
date: "2025-05"
tactics: ["Credential Access", "Impact"]
tags:
  - "Hop-33B"
  - "RealWorldCase"
---

# [事件] DanaBot僵尸网络分发窃密木马与全球执法清理行动

## 1. 事件摘要与核心载体
老牌模块化银行与窃密僵尸网络 DanaBot 长期借钓鱼邮件与恶意广告感染全球数十万终端；2025 年 5 月欧洲刑警组织主导的“终局行动 2.0”一举查封其 300 余台服务器、650 个域名并签发 20 份逮捕令。

## 2. 端侧交互行为链（4 阶段）
1. 通过仿冒发票、破解软件与钓鱼邮件大规模分发 DanaBot 加载器 → 2. 受害者运行后在端侧建立持久化并拉取银行网页注入与窃密模块 → 3. 窃取网银凭证、浏览器 Cookie 与系统敏感信息 → 4. 汇总数据在黑产市场兜售或转交勒索软件团伙利用。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字钓鱼文案（以伪造账单与盗版软件下载为主）。

## 4. 3B Agent 端侧防御与检测要点
及时更新操作系统与浏览器，杜绝运行来历不明的破解安装包；端侧安全软件重点拦截浏览器内存注入与凭证库异常读取。

## 5. 权威一手信源
- [Europol: Operation Endgame Strikes Again (May 2025)](https://www.europol.europa.eu/media-press/newsroom/news/operation-endgame-strikes-again-ransomware-kill-chain-broken-its-source)
- [Zscaler: Operation Endgame 2.0 - DanaBusted](https://www.zscaler.com/jp/blogs/security-research/operation-endgame-2-0-danabusted)
