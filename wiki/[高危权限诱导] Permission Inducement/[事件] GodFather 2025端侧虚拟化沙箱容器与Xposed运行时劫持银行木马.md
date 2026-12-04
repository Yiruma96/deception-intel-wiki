---
title: "[事件] GodFather 2025端侧虚拟化沙箱容器与Xposed运行时劫持银行木马"
category: "高危权限诱导"
hop: "Hop 28A"
active_period: "2021–2025-06"
region: "全球 16+ 国（500 款金融应用，2025 重点打击 12 家土耳其银行）"
target_os: "Android"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 28A"
---

# [事件] GodFather 2025端侧虚拟化沙箱容器与Xposed运行时劫持银行木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2021–2025-06 ｜ **主要波及地区**：全球 16+ 国（500 款金融应用，2025 重点打击 12 家土耳其银行） ｜ **目标端侧**：Android ｜ **关联组织/家族**：GodFather MaaS 运营团伙

## 一、事件核心摘要

Group-IB（2022）与 Zimperium zLabs（2025-06）深度披露：Anubis 继任者 GodFather 在 2025 年迎来范式跃迁——不再仅弹假覆盖页，而是内置开源 VirtualApp 与 Xposed 框架在宿主进程（`com.heb.reb:va_core`）中克隆运行**真实银行 App**，钩取 `OkHttpClient` 窃取明文流量并在伪造更新黑屏下远程转账。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 伪装音乐应用与 ZIP 头对抗：借会话式安装释放载荷，篡改 APK 头（`$JADXBLOCK`）阻断静态反编译。
- 2. 构建端侧 VirtualApp 沙箱：扫描本机银行 App 并将其完整克隆进恶意宿主的虚拟化容器内运行。
- 3. 意图劫持与 Xposed 流量 Hook：劫持用户启动真银行的 Intent 重定向至虚拟副本，Hook `OkHttpClient` 窃明文并隐藏无障碍状态。
- 4. 假锁屏窃 PIN 与黑屏转账：`phonelock` 骗取解锁密码，随后用 `blackscreen` 覆盖伪造更新画面完成远控转账。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 虚拟化进程：`com.heb.reb:va_core`；反编译干扰：`$JADXBLOCK`；覆盖文本：`Güncelleme kuruluyor..`。

## 四、一手权威报告逐字原话

> Instead of simply mimicking a login screen, the malware installs a malicious "host" application that contains a virtualization framework. This host then downloads and runs a copy of the actual targeted banking or cryptocurrency app within its controlled sandbox.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非合法多开工具加载 VirtualApp/Xposed 框架并在其私有沙箱进程内启动金融类 APK。

## 六、一手权威信源

- [Your Mobile App, Their Playground: The Dark Side of Virtualization (GodFather 2025) - Zimperium zLabs](https://zimperium.com/blog/your-mobile-app-their-playground-the-dark-side-of-the-virtualization)
- [The Godfather enters: banking Trojan targets more than 400 apps - Group-IB](https://www.group-ib.com/media-center/press-releases/godfather-trojan/)
