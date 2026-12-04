---
title: "[事件] Polyfill.io域名收购供应链劫持向超十万网站注入恶意重定向脚本"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-38A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/10万+网站"
date: "2024-06"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-38A"
  - "RealWorldCase"
---

# [事件] Polyfill.io域名收购供应链劫持向超十万网站注入恶意重定向脚本

## 1. 事件摘要与核心载体
Sansec 2024 年 6 月披露，广受全球网站依赖的 `cdn.polyfill.io` 域名与开源账号被商业收购后遭恶意利用，按访客设备与时段向超 10 万个下游网站的移动端用户动态注入恶意 JavaScript，无感重定向至博彩与诈骗站点。

## 2. 端侧交互行为链（4 阶段）
1. 商业收购高信任度开源 CDN 域名与配套仓库控制权 → 2. 服务端按访客设备指纹动态返回投毒脚本以规避安全爬虫 → 3. 超 10 万个未迁移的下游网站自动向访客浏览器加载恶意 JS → 4. 终端访客被劫持重定向至钓鱼或诈骗落地页。

## 3. 权威披露原话与诱骗信号
> The new Chinese owner of the popular Polyfill JS project injects malware into more than 100 thousand sites.

## 4. 3B Agent 端侧防御与检测要点
前端站点应停止引用不可控第三方动态 CDN 并强制启用子资源完整性校验（SRI）；端侧浏览器对跨站脚本引发的非预期强制重定向进行拦截。

## 5. 权威一手信源
- [Sansec: Polyfill Supply Chain Attack Hits 100K+ Sites](https://sansec.io/research/polyfill-supply-chain-attack)
