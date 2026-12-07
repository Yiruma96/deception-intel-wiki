---
title: "[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马"
category: "密码框诱导"
hop: "Hop 24A"
active_period: "2024–2025"
region: "拉美、西语区及全球外贸企业"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 24A"
---

# [事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：拉美、西语区及全球外贸企业 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Agent Tesla 商业窃密生态

## 一、事件核心摘要

FortiGuard 披露针对西语及外贸企业的 Agent Tesla 钓鱼波次，借仿冒银行 SWIFT 跨境汇款凭证的 Excel 加载项（`transferencia_swift_87647574684.xla`）诱导启用宏，窃取浏览器、邮件客户端与 FTP 凭据及键盘输入。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 假 SWIFT 汇款通知邮件：冒充客户发送“货款已汇出，请查收 SWIFT 水单”邮件附 `.xla` 文件。
- 2. 诱导启用 Excel 宏/漏洞：受害者打开加载项触发混淆下载脚本拉取 .NET 窃密载荷。
- 3. 静默驻留与全量采集：提取 Chrome/Edge/Outlook/FileZilla 凭据、剪贴板与实时击键记录。
- 4. SMTP/Telegram 外传：将打包凭据经被盗 SMTP 服务器或 Telegram Bot 定时回传。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型附件名：`transferencia_swift_87647574684.xla`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截邮件来源 `.xla`/`.xlsm` 触发外连下载及非浏览器进程读取 `Login Data` 凭据库。

## 五、一手权威信源

- [New Agent Tesla Campaign Targeting Spanish-Speaking People - FortiGuard Labs](https://www.fortinet.com/blog/threat-research/new-agent-tesla-campaign-targeting-spanish-speaking-people)

### 实测在野样本逆向剖析（直接挂载）
