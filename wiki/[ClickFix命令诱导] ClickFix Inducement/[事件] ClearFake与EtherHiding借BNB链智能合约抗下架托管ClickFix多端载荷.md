---
title: "[事件] ClearFake与EtherHiding借BNB链智能合约抗下架托管ClickFix多端载荷"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42B"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "全球"
date: "2026-05"
tactics: ["Defense Evasion", "Execution"]
tags:
  - "Hop-42B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] ClearFake与EtherHiding借BNB链智能合约抗下架托管ClickFix多端载荷

## 1. 事件摘要与核心载体
Proofpoint 与 Trend Micro 持续追踪首创 ClickFix 技法的 ClearFake 行动：攻击者利用 EtherHiding 将按操作系统区分的恶意脚本持久化写入不可篡改的 BNB Smart Chain（BSC）智能合约（单组 4 个测试网合约持续运行逾 1 年），通过被黑 WordPress 弹窗诱导粘贴命令执行。

## 2. 端侧交互行为链（4 阶段）
1. 被入侵合法 WordPress 站点加载前端脚本并直接查询 BNB 链智能合约读取实时恶意载荷 → 2. 按访客系统展示高仿浏览器报错或人机验证 ClickFix 弹窗 → 3. 诱骗复制剪贴板命令至运行框或终端执行 → 4. 落地窃密或远控载荷并借链上合约动态轮换防下架。

## 3. 权威披露原话与诱骗信号
> The ClickFix social engineering technique uses dialogue boxes containing fake error messages to trick people into copying, pasting, and running malicious content

## 4. 3B Agent 端侧防御与检测要点
由于区块链智能合约无法通过传统域名封禁下架，端侧必须锁定 ClickFix 物理交互特征（网页写入剪贴板命令 + 系统运行框/终端执行）实施根治拦截。

## 5. 权威一手信源
- [Proofpoint: ClickFix Social Engineering Floods Threat Landscape](https://www.proofpoint.com/us/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)
- [Trend Micro: Smart Contracts for Command-and-Control (ClearFake)](https://www.trendmicro.com/ja_jp/research/26/f/smart-contracts-for-command-and-control.html)
