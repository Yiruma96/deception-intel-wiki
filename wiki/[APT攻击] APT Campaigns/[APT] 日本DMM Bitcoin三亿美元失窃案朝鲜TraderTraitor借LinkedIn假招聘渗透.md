---
title: "[APT] 日本DMM Bitcoin三亿美元失窃案朝鲜TraderTraitor借LinkedIn假招聘渗透"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-41A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "日本/DMM Bitcoin"
date: "2024-12"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-41A"
  - "APT"
---

# [APT] 日本DMM Bitcoin三亿美元失窃案朝鲜TraderTraitor借LinkedIn假招聘渗透

## 1. 事件摘要与核心载体
FBI、DC3 与日本警察厅 2024 年 12 月联合归因朝鲜 TraderTraitor 制造了 2024 年 5 月日本 DMM Bitcoin 4,502.9 BTC（约 3.08 亿美元）失窃大案：攻击者在 LinkedIn 冒充猎头向企业钱包软件商 Ginco 员工发送恶意 GitHub Python 面试测试脚本，窃取会话 Cookie 潜入通信系统篡改了 DMM 合法出金请求。

## 2. 端侧交互行为链（4 阶段）
1. 朝鲜攻击者在 LinkedIn 冒充招聘官定向接触日本钱包软件商 Ginco 运维员工 → 2. 发送托管在 GitHub 的恶意 Python “入职前技术测试”脚本诱骗执行感染设备 → 3. 窃取浏览器会话 Cookie 冒充该员工接入 Ginco 未加密通信系统 → 4. 篡改 DMM 员工发起的合法出金交易请求，转走 4,502.9 BTC。

## 3. 权威披露原话与诱骗信号
> In late March 2024, a North Korean cyber actor, masquerading as a recruiter on LinkedIn, contacted an employee at Ginco, a Japan-based enterprise cryptocurrency wallet software company.

## 4. 3B Agent 端侧防御与检测要点
交易所与托管供应商核心运维人员严禁在工作机运行任何外部招聘测试代码，资金审批通信链必须强制端到端加密与硬件级独立复核。

## 5. 权威一手信源
- [FBI Press Release: TraderTraitor Responsible for $308M Theft from DMM Bitcoin](https://www.fbi.gov/news/press-releases/fbi-dc3-and-npa-identification-of-north-korean-cyber-actors-tracked-as-tradertraitor-responsible-for-theft-of-308-million-from-bitcoindmmcom)
