---
title: "[事件] Stargazers Ghost Network三千虚假GitHub刷星账号分发窃密木马网络"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-38A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/开发者与普通用户"
date: "2024-07"
tactics: ["Resource Development", "Initial Access"]
tags:
  - "Hop-38A"
  - "RealWorldCase"
---

# [事件] Stargazers Ghost Network三千虚假GitHub刷星账号分发窃密木马网络

## 1. 事件摘要与核心载体
Check Point Research 2024 年 7 月披露由逾 3,000 个虚假 GitHub“幽灵账号”组成的分发即服务网络（DaaS），通过自动化协同刷 Star、Fork 与订阅人为伪造开源项目高信誉，诱导开发者与普通用户下载携带 Lumma、RedLine、Rhadamanthys 等窃密木马的发行包。

## 2. 端侧交互行为链（4 阶段）
1. 在暗网售卖 GitHub 分发服务并创建热门工具/破解类专题钓鱼仓库 → 2. 调度数千幽灵账号批量刷星、Fork 与评论制造高可信假象 → 3. 诱导目标下载加密压缩包或恶意发行版执行 → 4. 端侧释放多款窃密木马盗取浏览器凭据与加密资产。

## 3. 权威披露原话与诱骗信号
> The network consists of multiple accounts that distribute malicious links and malware and perform other actions such as starring, forking, and subscribing to malicious repositories to make them appear legitimate.

## 4. 3B Agent 端侧防御与检测要点
评估开源仓库可信度不能仅看 Star 数量，应核验提交历史、贡献者真实性与源码可读性；端侧对从 GitHub 下载加密压缩包解压运行的二进制文件加强沙箱审计。

## 5. 权威一手信源
- [Check Point Research: Stargazers Ghost Network](https://research.checkpoint.com/2024/stargazers-ghost-network/)
