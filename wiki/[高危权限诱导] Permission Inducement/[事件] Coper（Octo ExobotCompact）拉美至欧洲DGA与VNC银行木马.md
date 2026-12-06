---
title: "[事件] Coper（Octo / ExobotCompact）拉美至欧洲DGA与VNC银行木马"
category: "高危权限诱导"
hop: "Hop 22A"
active_period: "2024–2025"
region: "哥伦比亚及欧洲多国"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 22A"
---

# [事件] Coper（Octo / ExobotCompact）拉美至欧洲DGA与VNC银行木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：哥伦比亚及欧洲多国 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Coper / Octo2 运营团伙

## 一、事件核心摘要

起源于哥伦比亚（针对 Bancolombia 等银行）并迅速外溢至欧洲的 Android 银行木马，常伪装为 NordVPN 或系统工具，结合域名生成算法（DGA）与远程 VNC 控屏实施设备上欺诈（ODF）。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 仿冒工具/银行分发：伪装成 `NordVPN`、浏览器更新或本地银行助手经钓鱼页投放。
- 2. 绕过限制设置安装：借助 Dropper 加载并诱导用户开启无障碍服务与设备管理权限。
- 3. DGA 抗封堵建连：利用内置 DGA 算法动态解析活跃 C2，规避静态黑名单拦截。
- 4. 黑屏 VNC 实施转账：在夜间或锁屏时启动隐蔽 VNC 叠加黑屏遮罩，直接从受害者本机发起转账。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 目标品牌：`Bancolombia`、`NordVPN`（伪装诱饵）；核心能力：DGA C2 + 黑屏 VNC 控机。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测低亮度/黑屏悬浮窗叠加与无障碍手势并发；SG: 对高熵 DGA 域名查询进行端侧拦截。

## 五、一手权威信源

- [Coper / Octo: A Conductor for Mobile Mayhem with Eight Limbs - Team Cymru](https://www.team-cymru.com/post/coper-octo-a-conductor-for-mobile-mayhem-with-eight-limbs)
- [Octo2: European Banks Already Under Attack by New Malware Variant - ThreatFabric](https://www.threatfabric.com/blogs/octo2-european-banks-already-under-attack-by-new-malware-variant)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Octo_FakeGooglePlay_ProtectDevice_A11y_45dbfe5c|Android Octo 仿 Google Play 商店（25 权限三高危组件 + Protect your device 无障碍诱导实样）]]（`45dbfe5c6e12`，`Android`，永久落盘验证）
