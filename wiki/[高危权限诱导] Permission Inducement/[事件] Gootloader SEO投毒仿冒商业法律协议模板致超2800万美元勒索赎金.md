---
title: "[事件] Gootloader SEO投毒仿冒商业法律协议模板致超2800万美元勒索赎金"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美/律所与企业"
date: "2026-11"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-42B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Gootloader SEO投毒仿冒商业法律协议模板致超2800万美元勒索赎金

## 1. 事件摘要与核心载体
FBI IC3 2026 年 11 月联合预警（CSA 261116）披露，Gootloader 长期入侵逾 1,000 个 WordPress 站点（216 个域名）实施精准 SEO 投毒，瞄准律师与企业法务搜索商业合同模板，经仿冒问答论坛诱导下载内含恶意 JS 的 ZIP 包，累计引发超 2,800 万美元勒索赎金损失。

## 2. 端侧交互行为链（4 阶段）
1. 律师或企业法务在搜索引擎查找专业合同/法律协议模板并命中被 SEO 投毒的网页 → 2. TDS 校验来源后展示高仿法律问答论坛提供“免费协议模板 ZIP 下载” → 3. 受害者解压双击伪装文档的 JavaScript 文件触发载荷 → 4. 植入隐蔽后门并导入勒索软件团伙。

## 3. 权威披露原话与诱骗信号
> Gootloader SEO search terms consisted of targeting practicing attorneys, in-house counsel, law firm partners

## 4. 3B Agent 端侧防御与检测要点
法务与行政人员切勿随意从陌生论坛下载压缩包格式“合同模板”，企业终端应禁用 WScript 双击执行 `.js` 脚本。

## 5. 权威一手信源
- [FBI IC3 CSA 261116: Gootloader SEO Poisoning (PDF)](https://www.ic3.gov/CSA/2026/261116.pdf)
- [Trend Micro: Gootloader Active Targeting Analysis](https://www.trendmicro.com/en/research/23/a/gootkit-loader-actively-targets-the-australian-healthcare-indust.html)
