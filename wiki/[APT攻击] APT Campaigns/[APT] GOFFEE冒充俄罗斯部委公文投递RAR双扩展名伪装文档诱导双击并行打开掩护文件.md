---
title: "[APT] GOFFEE冒充俄罗斯部委公文投递RAR双扩展名伪装文档诱导双击并行打开掩护文件"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-56A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "俄罗斯政务能源媒体与工业机构"
date: "2025-04"
ui_self_check: "受害者在打开冒充部委通知邮件附带的RAR压缩包界面，被带有`.pdf.exe`或`.doc.exe`双扩展名的伪装公文图标诱导双击，前台自动下载展示真实掩护公文同时后台植入PowerModul。"
tags:
  - "Hop-56A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] GOFFEE冒充俄罗斯部委公文投递RAR双扩展名伪装文档诱导双击并行打开掩护文件

## 0. §四.4 界面诱骗一句话自检
> 受害者在打开冒充部委通知邮件附带的RAR压缩包界面，被带有`.pdf.exe`或`.doc.exe`双扩展名的伪装公文图标诱导双击，前台自动下载展示真实掩护公文同时后台植入PowerModul。

## 1. 事件摘要与核心载体
Kaspersky 披露 Paper Werewolf（GOFFEE）2024–2025 针对俄罗斯关键机构的鱼叉行动：冒充部委公文或采购通知发送带 RAR 压缩包邮件，包内使用双扩展名加超长空格隐藏 `.exe` 后缀并配文档图标；员工双击查阅时程序从远端拉取真实诱饵文档在前台打开消除怀疑，并行在内存部署 PowerTaskel 与 PowerModul 后门。

## 2. 端侧交互行为链（4 阶段）
1. 伪造政府部委或行业采购通知向能源、工业与媒体机构发送带 RAR 附件邮件 → 2. 压缩包内使用双扩展名与文档图标将篡改可执行程序伪装成正式公文 → 3. 员工双击文件瞬间前台自动下载并打开匹配的真实诱饵文档打掩护 → 4. 后台并行运行恶意载荷在内存中驻留 PowerTaskel 与 PowerModul。

## 3. 权威披露原话与界面诱骗信号
> When the user clicks the executable file, a decoy document is downloaded from the C2 and opened, while malicious activity is carried out in parallel.

## 4. 3B Agent 端侧防御与检测要点
端侧解压与文件管理器识别“文档/PDF 图标 + 双重后缀（`.pdf.exe`/`.docx.exe`）或超长空格填充文件名”的伪装二进制程序并直接拦截启动。

## 5. 权威一手信源
- [Kaspersky Securelist: GOFFEE APT Recent Attacks New Tools and Techniques](https://securelist.com/goffee-apt-new-attacks/116139/)
