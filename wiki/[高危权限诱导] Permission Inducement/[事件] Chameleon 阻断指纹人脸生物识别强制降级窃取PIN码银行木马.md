---
title: "[事件] Chameleon 阻断指纹人脸生物识别强制降级窃取PIN码银行木马"
category: "高危权限诱导"
hop: "Hop 28A"
active_period: "2023–2024"
region: "澳大利亚、波兰、英国、意大利"
target_os: "Android"
schema_version: v2.2
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 28A"
---

# [事件] Chameleon 阻断指纹人脸生物识别强制降级窃取PIN码银行木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2023–2024 ｜ **主要波及地区**：澳大利亚、波兰、英国、意大利 ｜ **目标端侧**：Android ｜ **关联组织/家族**：Chameleon 运营团伙

## 一、事件核心摘要

ThreatFabric 披露 Chameleon 新变种通过 HTML 图文引导页绕过 Android 13+ 受限设置获取无障碍权限，并首创 `InterruptBiometric` 攻击：主动中断系统的指纹/人脸生物识别验证，迫使用户回退输入 PIN 码或图案解锁，借键盘记录窃取后随时远程解锁盗刷。

## 二、4 阶段端侧诱骗与交互行为链

- 1. Zombinder 仿冒 Chrome 安装：利用 `PackageInstaller` 会话 API 伪装成 Google Chrome 落地。
- 2. 定制 HTML 绕过受限设置：检测 Android 13+ 后弹出手把手图文指引诱骗解除受限设置并开启无障碍。
- 3. 阻断生物识别降级窃 PIN：收到 `interrupt_biometric` 指令后不断打断指纹/人脸验证，迫使输入 PIN/密码并记录。
- 4. 远程解锁与按需覆盖盗刷：攻击者随时使用窃取的 PIN 远程解锁手机并投放银行覆盖页盗转资金。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 样本包名：`com.busy.lady`（SHA-256 `0a6ffd4163cd96d7d262be5ae7fa5cfc3affbea822d122c0803379d78431e5f6`）、`Z72645c414ce232f45.Z35aad4dde2ff09b48`（SHA-256 `2211c48a4ace970e0a9b3da75ac246bd9abaaaf4f0806ec32401589856ea2434`）。

## 四、一手权威报告逐字原话

> So although the victim's biometric data remains out of reach for actors, they force the device to fall back to PIN authentication, thereby bypassing biometric protection entirely.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非系统应用在系统 `BiometricPrompt` 弹出时高频触发返回/取消事件并伴随键盘记录锁屏 PIN。

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Chameleon` / `com.top.omit` | `153410238d01773e...` | 伪装 `CoinSpot` + `strings.xml` 内 Base64 隐藏 17.9 KB 15 语种高仿 Android 无障碍设置 HTML 页与动态手指 SVG（含机翻指纹 `頂嘴`） | [查看完整逆向](./samples/%5Bsample%5D%20Chameleon_com.top.omit_15341023.md) |

## 六、一手权威信源

- [Android Banking Trojan Chameleon can now bypass any Biometric Authentication - ThreatFabric](https://www.threatfabric.com/blogs/android-banking-trojan-chameleon-is-back-in-action)
