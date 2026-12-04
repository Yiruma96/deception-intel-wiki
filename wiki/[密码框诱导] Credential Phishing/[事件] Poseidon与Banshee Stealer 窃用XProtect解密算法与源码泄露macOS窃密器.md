---
title: "[事件] Poseidon与Banshee Stealer 窃用XProtect解密算法与源码泄露macOS窃密器"
category: "密码框诱导"
hop: "Hop 31B"
active_period: "2024–2025"
region: "全球 macOS 企业与个人用户"
target_os: "macOS"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31B"
---

# [事件] Poseidon与Banshee Stealer 窃用XProtect解密算法与源码泄露macOS窃密器

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：全球 macOS 企业与个人用户 ｜ **目标端侧**：macOS ｜ **关联组织/家族**：Poseidon（Rodrigo）/ Banshee 源码泄露衍生团伙

## 一、事件核心摘要

SentinelOne 与 Check Point（2025）披露 macOS 窃密新贵 Poseidon 与 Banshee：常伪装 Obsidian 笔记等企业软件经假 `.dmg` 或养号 GitHub 仓库投递；2024 年 11 月 Banshee 源码泄露停运后，衍生团伙竟窃用苹果 XProtect 字符串解密算法并移除俄语限制继续大肆窃密。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 仿冒 Obsidian 等企业软件投递：经钓鱼站或恶意 GitHub 仓库下发伪装 `.dmg` 并图文引导绕过 Gatekeeper。
- 2. 仿 XProtect 解密与 TCC 诱骗：还原恶意 AppleScript，调用 `System Events.app` 弹窗诱导点击 OK 绕过 TCC 权限限制。
- 3. 静音扫荡浏览器与钱包扩展：静默提取 Chrome/Brave/Edge 凭据、MetaMask/Phantom 钱包与用户敏感文档。
- 4. 临时目录压缩编码外传：在 `/tmp` 打包数据经 XOR/Base64 封装通过中继节点回传 C2。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- Banshee 加载器 SHA-1：`8695ed26aec4b078fc9bd2b109c733ce5edbd736`；Poseidon C++ SHA-1：`fc4246fd2bc0deaf03efad77a6c9c208af7a5864`。

## 四、一手权威报告逐字原话

> A leaked loader for Banshee stealer (8695ed26aec4b078fc9bd2b109c733ce5edbd736) was recently seen masquerading as the Obsidian note-taking app.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测非签名应用调用 `System Events.app` 触发 `RequestFinderAccess` 批量访问浏览器与加密钱包。

## 六、一手权威信源

- [From Amos to Poseidon: A SOC Team's Guide to Detecting macOS Atomic Stealers - SentinelOne](https://www.sentinelone.com/blog/from-amos-to-poseidon-a-soc-teams-guide-to-detecting-macos-atomic-stealers-2024/)
- [Banshee: The Stealer That Stole Code From MacOS XProtect - Check Point Research](https://research.checkpoint.com/2025/banshee-macos-stealer-that-stole-code-from-macos-xprotect/)
