---
title: "[APT] QuaDream Reign KingsPawn iOS iCloud日历零点击漏洞监控"
schema_version: "2.2"
hop: "Hop-32A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "全球/多国"
date: "2023-04"
tactics: ["Initial Access", "Collection"]
tags:
  - "Hop-32A"
  - "APT"
---

# [APT] QuaDream Reign KingsPawn iOS iCloud日历零点击漏洞监控

## 1. 事件摘要与核心载体
商业监控软件商 QuaDream 开发的 Reign（KingsPawn）利用 ENDOFDAYS 零点击漏洞，向受害者发送回溯日期的隐形 iCloud 日历邀请（主题常见“Meeting”或“Notes”），在 iOS 14.4/14.4.2 端侧无交互触发植入并依托 600 余台服务器回传敏感数据。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者向目标 Apple ID 发送回溯至过去日期的 iCloud `.ics` 日历邀请 → 2. 系统静默处理邀请触发 ENDOFDAYS 零点击漏洞，端侧无可见弹窗 → 3. 植入 KingsPawn 监控组件并建立隐藏持久化通道 → 4. 窃取通话录音、相机画面、定位及系统凭据并自毁清理。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露面向受害者的社工诱饵话术（属零点击静默触发）。

## 4. 3B Agent 端侧防御与检测要点
对高危目标启用系统锁定模式（Lockdown Mode）；端侧 Agent 重点监测异常日历静默同步后伴随的未知后台进程与外联连接。

## 5. 权威一手信源
- [Citizen Lab: QuaDream Exploits, Victims & Customers](https://citizenlab.ca/research/spyware-vendor-quadream-exploits-victims-customers/)
