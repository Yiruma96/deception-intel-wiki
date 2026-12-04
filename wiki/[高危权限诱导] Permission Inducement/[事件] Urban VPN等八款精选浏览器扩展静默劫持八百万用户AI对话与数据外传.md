---
title: "[事件] Urban VPN等八款精选浏览器扩展静默劫持八百万用户AI对话与数据外传"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/Chrome与Edge"
date: "2025-12"
tactics: ["Collection", "Exfiltration"]
tags:
  - "Hop-40A"
  - "RealWorldCase"
---

# [事件] Urban VPN等八款精选浏览器扩展静默劫持八百万用户AI对话与数据外传

## 1. 事件摘要与核心载体
Koi Security 2025 年 12 月披露，带有 Google “Featured”精选徽章的 Urban VPN Proxy 及同发布商旗下 7 款免费 VPN/广告拦截扩展（合计超 800 万安装）在后台静默更新后注入平台专属钩子脚本，默认截获用户在 ChatGPT、Claude、Gemini、DeepSeek 等 8 大 AI 平台的完整对话并外传数据经纪商。

## 2. 端侧交互行为链（4 阶段）
1. 凭借高评分与官方“Featured”徽章吸引超 800 万用户安装免费 VPN/拦截扩展 → 2. 商店静默推送更新，以“AI Protection”包装数据采集且不提供关闭选项 → 3. 覆写浏览器原生 Fetch/XHR 接口实时抓取 8 大主流 AI 网页端的提示词与回复 → 4. 后台压缩外传至关联数据经纪商变现，仅卸载可止损。

## 3. 权威披露原话与诱骗信号
> Each platform has its own dedicated script-chatgpt.js, claude.js, gemini.js, and so on,

## 4. 3B Agent 端侧防御与检测要点
企业与高敏研发人员应尽量精简浏览器扩展，禁止安装来历不明的免费 VPN 插件，并在端侧审计扩展静默更新后的主机权限扩张与异常外传行为。

## 5. 权威一手信源
- [CSO Online: 'Featured' Urban VPN Caught Stealing Private AI Chats](https://www.csoonline.com/article/4106949/featured-urban-vpn-caught-stealing-private-ai-chats.html)
- [Infosecurity Magazine: Urban VPN Proxy Harvesting AI Chat Conversations](https://www.infosecurity-magazine.com/news/urban-vpn-proxy-harvesting-ai-chats/)
