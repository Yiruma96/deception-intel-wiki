---
title: "[事件] Oscorp（UBEL）WebRTC实时VNC与语音诱导Android木马"
category: "高危权限诱导"
hop: "Hop 23A"
active_period: "2021–2024"
region: "意大利及欧洲多国"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 23A"
---

# [事件] Oscorp（UBEL）WebRTC实时VNC与语音诱导Android木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2021–2024 ｜ **主要波及地区**：意大利及欧洲多国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Oscorp / UBEL 团伙

## 一、事件核心摘要

Cleafy 披露银行木马 Oscorp（演进版称 UBEL）将电话语音社工（Vishing）与基于 WebRTC 的低延迟 VNC 实时控屏相结合，并具备禁用 Google Play Protect 及窃取钱包凭据能力。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 语音社工+短信双管齐下：先发钓鱼短信再由假客服致电引导安装恶意安全验证 App。
- 2. 无障碍关闭安全防护：获得无障碍权限后自动关闭 Play Protect 并授予录屏/悬浮窗权限。
- 3. WebRTC 低延迟投屏：经 WebRTC 将手机画面实时推流至操作员控制台，实现手势级远程操控。
- 4. 实时拦截 OTP 完成转账：同步拦截短信验证码并屏蔽通知，完成银行账户资金划转。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 核心演进：Oscorp → UBEL；标志性技术：WebRTC 实时 VNC 流 + 电话社工联动。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控通话状态下触发 `MediaProjection` 录屏 + WebRTC 推流与无障碍模拟点击。

## 五、一手权威信源

- [UBEL / Oscorp Evolution Analysis - Cleafy](https://www.cleafy.com/cleafy-labs/ubel-oscorp-evolution)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] Oscorp_com.cosmos.starwarz_0960616a.md`](./samples/%5Bsample%5D%20Oscorp_com.cosmos.starwarz_0960616a.md) — 2026 全明文源码 + 真机 UTG 双证（独立进程 `.Geny22` 8 秒定时器顺序强拉无障碍/使用情况/电池优化/透明 `React` 批量权限任意拒绝无限自我重入四连闸门 + 伪 `Android System` 设备管理器）
