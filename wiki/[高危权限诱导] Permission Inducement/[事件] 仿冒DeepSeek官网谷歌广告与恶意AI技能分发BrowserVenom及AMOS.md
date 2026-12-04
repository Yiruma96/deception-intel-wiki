---
title: "[事件] 仿冒DeepSeek官网谷歌广告与恶意AI技能分发BrowserVenom及AMOS"
schema_version: "2.2"
hop: "Hop-35A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球"
date: "2026-02"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-35A"
  - "RealWorldCase"
---

# [事件] 仿冒DeepSeek官网谷歌广告与恶意AI技能分发BrowserVenom及AMOS

## 1. 事件摘要与核心载体
卡巴斯基、Malwarebytes 与 Trend Micro 2025–2026 年连续披露，黑产借热门 AI 工具热潮投放 Google 搜索赞助广告仿冒 DeepSeek 官网分发 BrowserVenom 代理劫持木马，并进一步演进为投毒开源 AI 代理技能文件诱导运行 AMOS 窃密木马窃取钥匙串与加密钱包。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者购买搜索置顶广告仿冒 DeepSeek 等热门 AI 官网，或在社区上传恶意 AI 技能 → 2. 假官网借系统指纹与伪造人机校验过滤沙箱，或借 AI 代理弹出伪造环境配置密码框 → 3. 诱导用户下载运行假 AI 客户端或在伪造弹窗中输入系统密码 → 4. 落地 BrowserVenom 劫持浏览器流量，或运行 AMOS 窃取凭证与钱包资产。

## 3. 权威披露原话与诱骗信号
> The malware is delivered via a phishing site that masquerades as the official DeepSeek homepage. The website was promoted in the search results via Google Ads. The attacks ultimately aim to install BrowserVenom, an implant that reconfigures all browsing instances to force traffic through a proxy controlled by the threat actors.

## 4. 3B Agent 端侧防御与检测要点
下载热门 AI 工具务必核验官方域名并避开搜索赞助广告；端侧 Agent 阻断仿冒 AI 客户端修改全局浏览器代理设置及非官方技能索取系统管理员密码的行为。

## 5. 权威一手信源
- [Kaspersky Securelist: BrowserVenom Mimicks DeepSeek](https://securelist.com/browservenom-mimicks-deepseek-to-use-malicious-proxy/115728/)
- [Malwarebytes: Fake Sponsored Google Ads Targeting DeepSeek Users](https://www.malwarebytes.com/blog/news/2025/03/deepseek-users-targeted-with-fake-sponsored-google-ads-that-deliver-malware)
- [Trend Micro: Malicious OpenClaw Skills Distribute AMOS](https://www.trendmicro.com/en/research/26/b/openclaw-skills-used-to-distribute-atomic-macos-stealer.html)
