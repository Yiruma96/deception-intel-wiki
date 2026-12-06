---
title: "[APT] Mustang Panda SmugX外交议程HTML走私ZIP诱点LNK侧加载PlugX"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-51A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "东欧外交使馆"
date: "2023-07"
ui_self_check: "受害者在外交议程诱饵下打开 HTML 走私落地的 ZIP，双击恶意 LNK 触发 PowerShell 侧加载 PlugX。"
tags:
  - "Hop-51A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] Mustang Panda SmugX外交议程HTML走私ZIP诱点LNK侧加载PlugX

## 0. §四.4 界面诱骗一句话自检
> 受害者在外交议程诱饵下打开 HTML 走私落地的 ZIP，双击恶意 LNK 触发 PowerShell 侧加载 PlugX。

## 1. 事件摘要与核心载体
Check Point 披露 Mustang Panda 发起的 SmugX 行动针对欧洲外交部与使馆，通过 HTML 走私在浏览器本地释放外交会议议程 ZIP 包，诱骗双击内含 LNK 执行 PowerShell 并 DLL 侧加载 PlugX 后门。

## 2. 端侧交互行为链（4 阶段）
1. 收到外交议程鱼叉邮件并打开 HTML 附件 → 2. 浏览器本地走私释放伪装会议资料 ZIP → 3. 解压双击恶意 LNK 触发 PowerShell → 4. 借合法白程序 DLL 侧加载驻留 PlugX。

## 3. 权威披露原话与界面诱骗信号
> the HTML smuggles a ZIP archive that contains a malicious LNK file that runs PowerShell

## 4. 3B Agent 端侧防御与检测要点
拦截浏览器经 Blob URL 静默落地含 LNK/脚本的压缩包，端侧严防白程序目录加载未签名 DLL。

## 5. 权威一手信源
- [Check Point Research: SmugX HTML Smuggling Targeting Europe](https://research.checkpoint.com/2023/chinese-threat-actors-targeting-europe-in-smugx-campaign/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_MustangPanda_202605_TehranEnergy_ZipOffset795_Tar_ErsChk_LNK_a95e3857|Mustang Panda APT 2026-05 德黑兰能源局势简报 LNK（偏移 795 切出 1.51MB 归档 + tar 解包 ErsChk.exe + 掩护 PDF 实样）]]（`a95e3857e2f3`，`Windows`，永久落盘验证）
