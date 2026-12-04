---
title: "[APT] Sandworm APT44 投毒KMS激活工具与假Windows更新定向投放"
schema_version: "2.2"
hop: "Hop-32A"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "乌克兰/全球"
date: "2024-04"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-32A"
  - "APT"
---

# [APT] Sandworm APT44 投毒KMS激活工具与假Windows更新定向投放

## 1. 事件摘要与核心载体
Sandworm（APT44）利用盗版软件与系统维护需求，在 BT 种子站投毒仿冒 `KMSAuto++` 激活工具（捆绑 BACKORDER 与远控木马），并搭建仿冒 Windows 更新站点诱导目标下载恶意可执行程序实现初始入侵。

## 2. 端侧交互行为链（4 阶段）
1. 在种子社区发布带毒系统激活工具包或推送仿冒 Windows 更新站点 → 2. 受害者为激活系统或修复漏洞主动关闭杀软并运行安装包 → 3. 静默部署加载器与远控木马接管终端控制权 → 4. 进一步窃取凭据、侦察内网并伺机发动破坏性攻击。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字页面话术（以免费系统激活工具与系统更新提醒为诱饵）。

## 4. 3B Agent 端侧防御与检测要点
严禁使用非官方盗版激活工具；端侧 Agent 重点监控“关闭防护软件后运行激活器/更新包”的高危用户操作序列。

## 5. 权威一手信源
- [Mandiant: APT44 Unearthing Sandworm](https://cloud.google.com/blog/topics/threat-intelligence/apt44-unearthing-sandworm)
- [EclecticIQ: Sandworm Trojanized KMS Activation Tools](https://blog.eclecticiq.com/sandworm-apt-targets-ukrainian-users-with-trojanized-microsoft-kms-activation-tools-in-cyber-espionage-campaigns)
