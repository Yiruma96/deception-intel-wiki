---
title: "[事件] DarkGate借企业协作聊天投递脚本与AutoIt加载器入侵"
schema_version: "2.2"
hop: "Hop-33B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美/全球"
date: "2023-10"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-33B"
  - "RealWorldCase"
---

# [事件] DarkGate借企业协作聊天投递脚本与AutoIt加载器入侵

## 1. 事件摘要与核心载体
DarkGate 恶意软件广泛利用被入侵的外部合作方 Teams 或 Skype 账号直接向企业员工发送伪装工作日程/表格的压缩包，通过脚本与 AutoIt 运行时加载器落地窃密与远控组件，绕过传统邮件安全网关。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者接管外部合作方企业聊天账号，直接向目标员工发起私聊 → 2. 发送伪装为“休假排班表/财务明细”的压缩附件或云盘链接 → 3. 受害者解压双击脚本触发下载 AutoIt 运行时并加载 DarkGate → 4. 窃取浏览器凭据、加密钱包并开放隐蔽远程桌面控制。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字聊天原文（核心话术围绕内部排班与财务表格文件）。

## 4. 3B Agent 端侧防御与检测要点
限制企业聊天工具接收未知外部租户文件传输；端侧 Agent 对聊天软件下载目录释放脚本并调用 AutoIt 解释器的链路强制告警。

## 5. 权威一手信源
- [Trend Micro: DarkGate Opens Organizations via Skype & Teams](https://www.trendmicro.com/en_us/research/23/j/darkgate-opens-organizations-for-attack-via-skype-teams.html)
- [Unit 42: DarkGate Malware Uses Excel Files](https://unit42.paloaltonetworks.com/ja/darkgate-malware-uses-excel-files/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_DarkGate_PureCrypter_StolenDigiCert_FujiFurukawa_MSI_630acefe|Windows DarkGate / PureCrypter 盗用越南富士古河工程 DigiCert 代码签名 6.72MB MSI 实样（630acefe）]]（`630acefe136e`，`Windows`，永久落盘验证）
