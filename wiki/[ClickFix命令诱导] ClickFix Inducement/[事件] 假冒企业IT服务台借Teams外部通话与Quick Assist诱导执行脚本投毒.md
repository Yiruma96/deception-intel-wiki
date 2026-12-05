---
title: "[事件] 假冒企业IT服务台借Teams外部通话与Quick Assist诱导执行脚本投毒"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53A"
category: "[ClickFix命令诱导] ClickFix Inducement"
is_apt: false
region: "欧美大型企业终端"
date: "2025-07"
ui_self_check: "受害者在Microsoft Teams外部来电聊天与Windows Quick Assist远程协助窗口界面，被假冒IT Helpdesk人员“系统异常需启动快速助手并运行修复脚本”话术欺骗，开启远控并亲手在终端粘贴执行单行PowerShell脚本。"
tags:
  - "Hop-53A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 假冒企业IT服务台借Teams外部通话与Quick Assist诱导执行脚本投毒

## 0. §四.4 界面诱骗一句话自检
> 受害者在Microsoft Teams外部来电聊天与Windows Quick Assist远程协助窗口界面，被假冒IT Helpdesk人员“系统异常需启动快速助手并运行修复脚本”话术欺骗，开启远控并亲手在终端粘贴执行单行PowerShell脚本。

## 1. 事件摘要与核心载体
Morphisec 披露 2025 年 7 月 Matanbuchus 3.0 加载器入侵企业实案：攻击者利用外部 Teams 账号伪装内部“IT Helpdesk”呼叫员工，诱导开启 Windows 内置 Quick Assist 并在实时指令下粘贴运行单行 PowerShell 脚本，拉取伪装 Notepad++ 更新器侧加载植入具备 EDR 枚举能力的 Matanbuchus 3.0。

## 2. 端侧交互行为链（4 阶段）
1. 使用仿冒 IT Helpdesk 名称头像的外部 Teams 租户账号定向呼叫企业员工 → 2. 以紧急故障排查为由诱导打开系统内置 Quick Assist 建立远程协助会话 → 3. 引导受害者在本地终端粘贴执行单行 PowerShell 下载解压伪装更新组件 → 4. 借合法更新器侧加载恶意 `libcurl.dll`（Matanbuchus 3.0）建立持久化通道。

## 3. 权威披露原话与界面诱骗信号
> a Morphisec customer was targeted through external Microsoft Teams calls impersonating an IT helpdesk. During this engagement, Quick Assist was activated, and employees were instructed to execute a script.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体在检测到 Teams 外部租户通话与 Quick Assist 同时活跃时拉起高危社工预警，阻断会话期间执行的 PowerShell 下载指令与异常 regsvr32 调用。

## 5. 权威一手信源
- [Morphisec: From a Teams Call to Matanbuchus 3.0 MaaS](https://www.morphisec.com/blog/ransomware-threat-matanbuchus-3-0-maas-levels-up/)
