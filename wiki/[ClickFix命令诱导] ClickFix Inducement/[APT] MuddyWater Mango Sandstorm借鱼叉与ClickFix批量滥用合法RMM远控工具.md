---
title: "[APT] MuddyWater Mango Sandstorm借鱼叉与ClickFix批量滥用合法RMM远控工具"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-38B"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: true
region: "中东/欧洲/非洲"
date: "2025-04"
tactics: ["Initial Access", "Command and Control"]
tags:
  - "Hop-38B"
  - "APT"
---

# [APT] MuddyWater Mango Sandstorm借鱼叉与ClickFix批量滥用合法RMM远控工具

## 1. 事件摘要与核心载体
CERT-FR、ESET 与 Proofpoint 2025 年连续披露伊朗关联组织 MuddyWater（Mango Sandstorm / TA450）在鱼叉邮件中融合 ClickFix 诱骗话术，大规模投递带正规签名的商用远程管理工具（AteraAgent、SimpleHelp、ScreenConnect、Level），借合法运维流量规避检测。

## 2. 端侧交互行为链（4 阶段）
1. 冒充微软紧急安全通告或业务协作发送鱼叉邮件并引导 ClickFix 粘贴执行 → 2. 静默下载安装具合法数字签名的商用 RMM 远控代理 → 3. 混入正常企业 IT 运维流量维持持久隐蔽远程访问 → 4. 开展内网侦察与敏感政务/企业数据外传。

## 3. 权威披露原话与诱骗信号
> RMM tools to support their offensive operations, such as AteraAgent, SimpleHelp, and ScreenConnect.

## 4. 3B Agent 端侧防御与检测要点
企业终端对非 IT 部门批准的商用 RMM 远控软件实行应用控制黑名单阻断，并重点审计浏览器/终端命令行静默安装 RMM 代理的行为。

## 5. 权威一手信源
- [CERT-FR / ANSSI: Cyber Threat Overview 2025 (PDF)](https://cert.cyber.gouv.fr/uploads/CERTFR-2026-CTI-003.pdf)
- [Proofpoint: State-Sponsored Actors Try ClickFix (TA450)](https://www.proofpoint.com/jp/blog/threat-insight/around-world-90-days-state-sponsored-actors-try-clickfix)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] ClickFix_MuddyWater_2026May_ChainShellTsundereBot_JS_bedb882c|[sample] ClickFix_MuddyWater_2026May_ChainShellTsundereBot_JS_bedb882c（2026-05-10 伊朗MuddyWater APT ChainShell/TsundereBot 207KB混淆JS实样sysuu2etiprun.js：国家级鱼叉与脚本投递链）]]（`sha256:bedb882c6e2c` · 本地实样已落盘）
