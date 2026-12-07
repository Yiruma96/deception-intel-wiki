---
title: "[APT] TA551劫持企业邮件回复链投递带密码发票压缩包诱导输密解压与启用宏加载器案"
schema_version: "2.3"
entry_type: "APT"
category: "[APT攻击] APT Campaigns"
region: "欧美及日本"
date: "2021-01"
hop: "Hop-80B"
ui_self_check: "受害者在企业邮箱与办公文档界面中，被劫持自真实历史商务往来的回复邮件及正文解压密码话术诱导，手动输入密码解压商业发票压缩包并点击启用文档宏按钮，触发恶意加载器执行。"
---

# [APT] TA551劫持企业邮件回复链投递带密码发票压缩包诱导输密解压与启用宏加载器案

## 0. §四.4 界面诱骗一句话自检
> 受害者在企业邮箱与办公文档界面中，被劫持自真实历史商务往来的回复邮件及正文解压密码话术诱导，手动输入密码解压商业发票压缩包并点击启用文档宏按钮，触发恶意加载器执行。

## 1. 事件摘要与核心载体
TA551劫持企业真实商务邮件回复链，发送附带密码的伪装商业发票压缩包，诱导员工手动输密解压并点击启用Word文档宏，静默部署IcedID加载器。

## 2. 端侧交互行为链（4 阶段）
1. 劫持真实商务邮件会话发送含解压密码的伪装压缩包 → 2. 员工信任上下文并在解压界面手动输入密码提取Word文档 → 3. 文档展示提示图诱导点击顶部启用内容按钮 → 4. 宏脚本静默拉取并执行IcedID恶意加载器

## 3. 权威披露原话与界面诱骗信号
> The initial lure is an email spoofing an email chain. These email chains are retrieved from email clients on previously infected hosts. The message has an attached ZIP archive and a message informing the user of a password necessary to open the attachment.

## 4. 3B Agent 端侧防御与检测要点
关联检测加密压缩包手动解压后的办公文档宏启用行为，拦截文档进程异常外联与动态库加载。

## 5. 权威一手信源
- [TA551: Email Attack Campaign Switches from Valak to IcedID - Unit 42](https://unit42.paloaltonetworks.com/ta551-shathak-icedid/)
- [Security Brief: TA551 Uses 'SLIVER' Red Team Tool in New Activity - Proofpoint](https://www.proofpoint.com/us/blog/security-briefs/ta551-uses-sliver-red-team-tool-new-activity)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_202404_TA577_VOLUPTASW_PDF20_OctalEncodedURI_LoginMlcrosoftOnline_197e9e75|Web 2024-04 知名初始访问团伙 TA577 八进制编码 URI 钓鱼 PDF（PDF 2.0 隐藏 https\072\057\057loginmlcrosoftonline[.]wobilya[.]info 同形字 M365 诱骗实样）]]（`2024-04-03` | `Web` | `197e9e7523f0`）
