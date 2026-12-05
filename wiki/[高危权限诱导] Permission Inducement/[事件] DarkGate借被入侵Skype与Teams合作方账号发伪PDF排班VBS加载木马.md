---
title: "[事件] DarkGate借被入侵Skype与Teams合作方账号发伪PDF排班VBS加载木马"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-51B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "欧美企业"
date: "2024-02"
ui_self_check: "受害者在 Skype/Teams 聊天窗口，被失陷合作方发送的伪装 PDF 排班/报告文件话术诱导双击 VBS/LNK 加载 DarkGate。"
tags:
  - "Hop-51B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] DarkGate借被入侵Skype与Teams合作方账号发伪PDF排班VBS加载木马

## 0. §四.4 界面诱骗一句话自检
> 受害者在 Skype/Teams 聊天窗口，被失陷合作方发送的伪装 PDF 排班/报告文件话术诱导双击 VBS/LNK 加载 DarkGate。

## 1. 事件摘要与核心载体
Trend Micro 披露 DarkGate 利用被接管的外部合作方 Skype/Teams 账号直接在协作聊天窗口投递伪装为 PDF 排班表的 VBS 脚本或压缩包，绕过邮件安全网关诱导双击并经 AutoIt 加载木马。

## 2. 端侧交互行为链（4 阶段）
1. 接管外部合作方 Skype/Teams 账号 → 2. 在协作聊天窗口直接发送伪装 PDF 排班表的 VBS 附件 → 3. 员工基于历史业务信任下载并双击脚本 → 4. 调用 AutoIt 加载 DarkGate 窃密远控。

## 3. 权威披露原话与界面诱骗信号
> 被害者側では、不正なVBSスクリプトの添付されたメッセージを、侵害済みのSkypeアカウントから受信しました。

## 4. 3B Agent 端侧防御与检测要点
企业聊天软件策略拦截外部联系人直接传输 `.vbs`/`.lnk`/`.zip` 脚本文件。

## 5. 权威一手信源
- [Trend Micro: DarkGate Distributed via Compromised Skype & Teams](https://www.trendmicro.com/ja_jp/research/23/k/darkgate-opens-organizations-for-attack-via-skype-teams.html)
