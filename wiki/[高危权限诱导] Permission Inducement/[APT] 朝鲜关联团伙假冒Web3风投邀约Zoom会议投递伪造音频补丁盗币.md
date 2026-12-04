---
title: "[APT] 朝鲜关联团伙假冒Web3风投邀约Zoom会议投递伪造音频补丁盗币"
schema_version: "2.2"
hop: "Hop-35B"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "全球/Web3创业者"
date: "2025-07"
tactics: ["Initial Access", "Execution"]
tags:
  - "Hop-35B"
  - "APT"
---

# [APT] 朝鲜关联团伙假冒Web3风投邀约Zoom会议投递伪造音频补丁盗币

## 1. 事件摘要与核心载体
慢雾 2025 上半年报告与 ANY.RUN 披露，疑似朝鲜关联组织（`dangrouspassword` / Lazarus 关联活动）盗用行业熟人或假冒知名风投 Telegram 账号邀约项目方视频会议，会中故意制造“音频故障”诱骗下载安装伪造的 Zoom 升级补丁，数分钟内接管设备盗空受害者全部 6 个钱包。

## 2. 端侧交互行为链（4 阶段）
1. 盗用行业熟人或冒充知名 Web3 风投账号在 Telegram 邀约融资视频会 → 2. 进入伪造会议后刻意制造“听不到声音”的音频故障并借融资机会施压 → 3. 发送伪造的“Zoom 音频修复/升级程序”诱导受害者在主力设备运行 → 4. 后门接管系统并在聊天中继续麻痹受害者，数分钟内清空全部钱包资产。

## 3. 权威披露原话与诱骗信号
> During the meeting, he experienced audio issues. The other party offered to help him update his Zoom client—an action that triggered a backdoor. Within minutes, the attacker took control of Farooq's device and drained all six wallets.

## 4. 3B Agent 端侧防御与检测要点
视频会议软件更新必须仅通过官方应用内或官方网站获取，严禁运行会议对方发来的任何“音频修复脚本/补丁”；端侧拦截聊天软件下载并执行的未签名会议更新包。

## 5. 权威一手信源
- [SlowMist: 2025 Mid-year Blockchain Security Report (EN PDF)](https://www.slowmist.com/report/SlowMist-first-half-of-the-2025-report(EN).pdf)
- [ANY.RUN: Inside Lazarus Group's Fake Call & IT Workers Scheme](https://medium.com/@anyrun/smile-youre-on-camera-a-live-stream-from-inside-lazarus-group-s-it-workers-scheme-fdc952c02bbf)
