---
title: "[事件] GoldPickaxe 全球首个跨iOS与Android采集人脸用于AI换脸盗刷木马"
category: "高危权限诱导"
hop: "Hop 28A"
active_period: "2023-10 – 2024-02"
region: "泰国、越南（华语 GoldFactory 团伙）"
target_os: "iOS / Android"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 28A"
---

# [事件] GoldPickaxe 全球首个跨iOS与Android采集人脸用于AI换脸盗刷木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2023-10 – 2024-02 ｜ **主要波及地区**：泰国、越南（华语 GoldFactory 团伙） ｜ **目标端侧**：iOS / Android ｜ **关联组织/家族**：GoldFactory（关联 GoldDigger / Gigabud）

## 一、事件核心摘要

Group-IB 披露全球首个专为反制泰国央行大额转账强制人脸核验而生的跨 iOS/Android 木马 GoldPickaxe：iOS 端借 TestFlight 与恶意 MDM 描述文件下发 `.ipa`，诱导受害者拍摄身份证并按指令完成眨眼/转头/张嘴活体视频录制，随后在攻击者异机上用 AI 换脸（Deepfake）登录银行盗空账户。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 假冒财政/养老金社工投递：经短信与 LINE 仿冒“数字养老金”等 20+ 政务 App，iOS 端诱装恶意 MDM 下发 `.ipa`。
- 2. 反向代理与短信拦截：本地拉起 SOCKS5/FRP 代理，iOS 借 `ILMessageFilterExtension` 转发未知号码短信。
- 3. 采集身份证与活体人脸视频：通过 WebSocket 下发指令诱导拍摄证件正反面并录制眨眼/微笑/转头/张嘴视频上传阿里云。
- 4. 异机 AI 换脸绕过银行核验：将人脸视频生成 Deepfake，结合代理 IP、证件照与拦截短信在攻击者手机盗刷。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- iOS SHA-256：`4571f8c8560a8a66a90763d7236f55273750cf8dd8f4fdf443b5a07d7a93a3df`；Android SHA-256：`b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875`。

## 四、一手权威报告逐字原话

> To exploit the stolen biometric data, the threat actor utilizes AI-driven face-swapping services to create deepfakes. This data combined with ID documents and the ability to intercept SMS, enables cybercriminals to gain unauthorized access to the victim's banking account – a new technique of monetary theft, previously unseen by Group-IB researchers in other fraud schemes.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR/3B Agent: 强预警非官方商店或 MDM 描述文件安装的政务/补贴 App 要求拍摄身份证并录制多动作人脸活体视频。

## 六、一手权威信源

- [Face Off: Group-IB identifies first iOS trojan stealing facial recognition data (GoldPickaxe)](https://www.group-ib.com/blog/goldfactory-ios-trojan/)
