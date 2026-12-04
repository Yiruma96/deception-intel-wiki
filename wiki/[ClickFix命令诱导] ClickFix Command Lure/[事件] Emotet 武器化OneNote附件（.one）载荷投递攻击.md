---
title: "[事件] Emotet 武器化OneNote附件（.one）载荷投递攻击"
category: "ClickFix命令诱导"
hop: "Hop 23B"
active_period: "2023–2024"
region: "全球企业邮箱用户"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 23B"
---

# [事件] Emotet 武器化OneNote附件（.one）载荷投递攻击

> **归属类别**：`[ClickFix命令诱导] ClickFix Command Lure` ｜ **活跃周期**：2023–2024 ｜ **主要波及地区**：全球企业邮箱用户 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：TA542 / Mummy Spider

## 一、事件核心摘要

在微软默认禁用来自互联网的 Office 宏后，ESET 披露 Emotet 迅速转向武器化 Microsoft OneNote（`.one`）文件，在页面上叠加伪造“双击查看受保护文档”按钮覆盖隐藏的 VBScript 附件，诱骗用户点击执行。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 发票/订单邮件投递：通过劫持线程或伪造商业发票邮件投递 `.one` 附件。
- 2. 视觉遮罩诱骗点击：打开 OneNote 后呈现模糊文档预览与醒目的“View / Double Click to Open”假按钮。
- 3. 触发内嵌 VBS 脚本：假按钮下方实际隐藏多个恶意 `.vbs` 文件，用户点击确认弹窗后即执行下载器。
- 4. 拉取 Emotet 主载荷：从被入侵站点拉取并加载 Emotet DLL，窃取邮箱凭据并投递后续木马。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型 `.one` 样本 SHA-256 前缀：`d7999362...`；载体：OneNote 内嵌隐藏 VBScript。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截 `ONENOTE.EXE` 派生 `wscript.exe` / `cscript.exe` / `powershell.exe` 子进程。

## 五、一手权威信源

- [What's up with Emotet? (OneNote campaign analysis) - ESET WeLiveSecurity](https://www.eset.com/jp/blog/welivesecurity/whats-up-with-emotet/)
