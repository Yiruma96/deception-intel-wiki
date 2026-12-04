---
title: "[APT] LianSpy 伪装支付宝与系统服务滥用Yandex Disk截屏窃密Android间谍软件"
category: "高危权限诱导"
hop: "Hop 26B"
active_period: "2021-07 – 2024-08"
region: "俄罗斯 Android 用户"
target_os: "Android"
schema_version: v2.1
actor_type: "APT"
status: verified
sources_count: 1
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 26B"
---

# [APT] LianSpy 伪装支付宝与系统服务滥用Yandex Disk截屏窃密Android间谍软件

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2021-07 – 2024-08 ｜ **主要波及地区**：俄罗斯 Android 用户 ｜ **目标端侧**：Android ｜ **关联组织/家族**：LianSpy 定向间谍软件团伙

## 一、事件核心摘要

卡巴斯基 2024 年 8 月披露高度隐蔽的 Android 间谍软件 LianSpy，伪装为支付宝（Alipay）应用或系统服务并在启动后隐藏图标，利用硬编码 OAuth 令牌滥用合法云盘 Yandex Disk 作为 C2 通道，在目标使用即时通讯软件时静默截屏/录屏并绕过隐私状态栏提示。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 伪装 Alipay 或系统服务植入：经未知漏洞或物理接触植入设备，启动后立即隐藏桌面图标。
- 2. 权限窃取与绕过隐私提示：申请悬浮窗、通讯录与通话记录权限，若获 root 权限则直接绕过 Android 隐私状态栏绿点提示。
- 3. Yandex Disk 云盘 C2 控管：使用硬编码 OAuth 令牌借 Yandex Disk 收发配置，规避自建 C2 暴露。
- 4. 定向 IM 截屏加密外传：监测即时通讯软件启动即静默截屏/录屏，AES+RSA 加密后上传云盘。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 典型伪装：Alipay / 系统服务；C2 渠道：Yandex Disk（硬编码 OAuth 令牌）；加密：AES+RSA。

## 四、一手权威报告逐字原话

> To blend in with legitimate applications, its variants masquerade as the Alipay app or a system service.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控隐藏图标的非商店应用在 IM 前台运行时触发录屏/截屏并向第三方网盘 API 上传加密块。

## 六、一手权威信源

- [LianSpy: Android spyware leveraging Yandex Disk as C2 - Securelist](https://securelist.com/lianspy-android-spyware/113253/)
