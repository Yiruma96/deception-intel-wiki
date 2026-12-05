---
title: "[事件] Xenomorph v3安卓银行木马内置全自动转账引擎ATS覆盖四百余金融机构"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美/全球400+机构"
date: "2024-02"
tactics: ["Privilege Escalation", "Impact"]
tags:
  - "Hop-42A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Xenomorph v3安卓银行木马内置全自动转账引擎ATS覆盖四百余金融机构

## 1. 事件摘要与核心载体
ThreatFabric 披露由 Hadoken 组织开发的 Xenomorph v3 将自动化欺诈推向新高度：借 Zombinder 与钓鱼页分发，获无障碍权限后启动完整运行时自动转账系统（ATS）引擎，瞄准美、西、葡等逾 400 家银行与加密钱包，实现端侧自动查余额、绕过 MFA 与全自动划款。

## 2. 端侧交互行为链（4 阶段）
1. 经钓鱼页或 Zombinder 滴管诱骗侧载伪装工具的恶意 APK → 2. 诱导受害者授予无障碍服务权限并隐藏异常提示 → 3. 弹出高仿银行覆盖层窃取账密与 PIN 码 → 4. 启动无障碍 ATS 运行时引擎自动查询账户余额并完成端侧全自动转账。

## 3. 权威披露原话与诱骗信号
> most notably the introduction of a very extensive runtime engine powered by Accessibility services, which is used by actors to implement a complete ATS framework.

## 4. 3B Agent 端侧防御与检测要点
端侧开启银行应用无障碍访问隔离保护；3B Agent 识别“无障碍服务读取银行余额 + 自动模拟点击转账确认控件”的典型 ATS 行为链并立即中止。

## 5. 权威一手信源
- [ThreatFabric: Xenomorph v3 ATS Targeting 400+ Institutions](https://www.threatfabric.com/blogs/xenomorph-v3-a-new-variant-with-ats-targeting-more-than-400-institutions)
- [ThreatFabric: Xenomorph US Campaign](https://www.threatfabric.com/blogs/xenomorph)
