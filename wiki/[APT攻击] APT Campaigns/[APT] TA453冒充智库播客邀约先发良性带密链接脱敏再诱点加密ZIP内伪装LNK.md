---
title: "[APT] TA453冒充智库播客邀约先发良性带密链接脱敏再诱点加密ZIP内伪装LNK"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-56A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "欧美国际政策与宗教界知名人士"
date: "2024-08"
ui_self_check: "受害者在首轮输入密码查看良性DocSend网页形成习惯脱敏后，于次轮Google Drive下载并输入密码解压的播客方案窗口，被伪装文档的LNK诱导双击运行BlackSmith与AnvilEcho。"
tags:
  - "Hop-56A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] TA453冒充智库播客邀约先发良性带密链接脱敏再诱点加密ZIP内伪装LNK

## 0. §四.4 界面诱骗一句话自检
> 受害者在首轮输入密码查看良性DocSend网页形成习惯脱敏后，于次轮Google Drive下载并输入密码解压的播客方案窗口，被伪装文档的LNK诱导双击运行BlackSmith与AnvilEcho。

## 1. 事件摘要与核心载体
Proofpoint 披露伊朗关联组织 TA453 极具欺骗性的两步心理脱敏链：冒充战争研究所（ISW）主管发出播客嘉宾邀约，第一轮故意发送受密码保护的真实良性 DocSend 网页让目标习惯“点击外链+输入密码看方案”的安全感，第二轮再发带解压密码的 Google Drive 压缩包，诱骗双击包内恶意 LNK 弹出掩护 PDF 并植入 AnvilEcho。

## 2. 端侧交互行为链（4 阶段）
1. 冒充知名智库研究主管使用近似域名发出播客访谈嘉宾邀请 → 2. 首轮发送带访问密码的完全良性 DocSend 链接对目标进行“输密看文档”行为脱敏 → 3. 次轮发送带解压密码的云盘 ZIP 压缩包谎称内含访谈合同与提纲 → 4. 目标解压双击伪装 LNK 后弹出掩护 PDF，后台执行 PowerShell 模块 AnvilEcho。

## 3. 权威披露原话与界面诱骗信号
> It is likely that TA453 was attempting to normalize the target clicking a link and entering a password so the target would do the same when they delivered malware.

## 4. 3B Agent 端侧防御与检测要点
端侧不会因前序往来正常而放宽拦截，对加密压缩包解压出的任何调用 PowerShell/cmd 的 `.lnk` 快捷方式一律执行零信任阻断。

## 5. 权威一手信源
- [Proofpoint: TA453 Fake Podcast Invite Delivers BlackSmith & AnvilEcho](https://www.proofpoint.com/us/blog/threat-insight/best-laid-plans-ta453-targets-religious-figure-fake-podcast-invite-delivering)
