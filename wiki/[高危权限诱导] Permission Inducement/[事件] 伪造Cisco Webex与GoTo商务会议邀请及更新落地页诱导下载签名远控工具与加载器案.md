---
title: "[事件] 伪造Cisco Webex与GoTo商务会议邀请及更新落地页诱导下载签名远控工具与加载器案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "美国与欧洲"
date: "2023-09"
hop: "Hop-72A"
ui_self_check: "参会人员在假冒Cisco Webex或GoTo商务视频会议邀请落地页与搜索广告页面中，被入会前必须升级客户端修复音频与安全组件的话术诱导，下载并双击运行伪装成会议更新包的签名远程控制软件或BatLoader木马。"
---

# [事件] 伪造Cisco Webex与GoTo商务会议邀请及更新落地页诱导下载签名远控工具与加载器案

## 0. §四.4 界面诱骗一句话自检
> 参会人员在假冒Cisco Webex或GoTo商务视频会议邀请落地页与搜索广告页面中，被入会前必须升级客户端修复音频与安全组件的话术诱导，下载并双击运行伪装成会议更新包的签名远程控制软件或BatLoader木马。

## 1. 事件摘要与核心载体
Malwarebytes与Blackpoint披露攻击者通过伪造商务会议邀请及搜索引擎恶意广告将员工导向高仿Cisco Webex或GoTo会议落地页，弹出客户端过旧提示，诱导下载运行MSI加载器（BatLoader）或带合法签名的GoTo Resolve远控客户端接管主机。

## 2. 端侧交互行为链（4 阶段）
1. 投放高仿Webex搜索赞助广告或发送伪造商务视频会议入会链接 → 2. 仿冒会议落地页弹出客户端版本过低需安装更新组件方可入会提示 → 3. 诱导参会者下载并运行伪装MSI安装包或预配置的合法RMM远控程序 → 4. 绕过签名检查建立持久化远控会话并拉取二次窃密或勒索载荷

## 3. 权威披露原话与界面诱骗信号
> Note that Webex has not been compromised, this is a malicious campaign where threat actors are impersonating well-known brands to distribute malware.

## 4. 3B Agent 端侧防御与检测要点
企业终端应建立未授权远程管理软件（RMM）安装阻断清单，并通过统一软件中心分发会议客户端。

## 5. 权威一手信源
- [PSA: Ongoing Webex malvertising campaign drops BatLoader - Malwarebytes ThreatDown](https://www.threatdown.com/blog/ongoing-webex-malvertising-drops-batloader/)
- [Rogue RMMs: RMM Abuse Has a New GoTo - Blackpoint Cyber](https://blackpointcyber.com/threat-intelligence-and-research/rogue-rmm-goto-resolve-abuse/)
