---
title: "[事件] Latrodectus借企业官网联系表单发版权侵权投诉链接诱运行JS脚本"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-51B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球企业"
date: "2024-04"
ui_self_check: "企业员工在官网联系表单界面，被冒充法务的“版权侵权投诉”话术诱导点击定制链接下载并运行 JS 脚本加载 Latrodectus。"
tags:
  - "Hop-51B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Latrodectus借企业官网联系表单发版权侵权投诉链接诱运行JS脚本

## 0. §四.4 界面诱骗一句话自检
> 企业员工在官网联系表单界面，被冒充法务的“版权侵权投诉”话术诱导点击定制链接下载并运行 JS 脚本加载 Latrodectus。

## 1. 事件摘要与核心载体
Proofpoint 披露 TA578 自 2024 年 2 月起批量向企业官网联系表单提交冒充法务的“版权侵权律师函”，诱骗客服或法务员工点击取证云盘链接下载运行恶意 JS 脚本触发 MSI 安装 Latrodectus。

## 2. 端侧交互行为链（4 阶段）
1. 企业客服收到官网联系表单发来的“版权侵权投诉”工单 → 2. 点击工单内附定制取证云盘链接 → 3. 下载所谓侵权证据压缩包中的 JS 文件 → 4. 双击运行触发 MSI 安装 Latrodectus。

## 3. 权威披露原话与界面诱骗信号
> On 20 February 2024, Proofpoint researchers observed TA578 impersonating various companies to send legal threats about alleged copyright infringement.

## 4. 3B Agent 端侧防御与检测要点
企业客服与法务工作机严禁直接点击官网工单内外部云盘链接并运行 `.js`/`.msi` 文件。

## 5. 权威一手信源
- [Proofpoint: Latrodectus Fake Copyright Infringement Lures](https://www.proofpoint.com/us/blog/threat-insight/latrodectus-spider-bytes-ice)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_TA577_Pikabot_ForgedSIG_MultiCompromisedSite_JS_74b1ea0f|Windows TA577 / Pikabot 伪造数字签名块脚本 Noteac.js（// SIG // 假签 + 四座失陷站点 curl/rundll32 实样）]]（`74b1ea0f99da`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_Latrodectus_EVSigned_FakeSentinelOne_RunKey_MSI_202511_b78dbc66|Windows 2025-11 Latrodectus 持有 EV 扩展验证代码签名仿冒 SentinelOne 杀软 MSI（sentinelsheduler 持久化实样）]]（`b78dbc66a99c`，`Windows`，永久落盘验证）
