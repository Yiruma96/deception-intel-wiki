---
title: "[事件] MetaStealer 伪装客户资料macOS DMG与Windows ClickFix窃密木马"
category: "ClickFix命令诱导"
hop: "Hop 24A"
active_period: "2023–2025"
region: "欧美企业（重点针对 macOS 商务用户）"
target_os: "macOS / Windows"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 24A"
---

# [事件] MetaStealer 伪装客户资料macOS DMG与Windows ClickFix窃密木马

> **归属类别**：`[ClickFix命令诱导] ClickFix Command Lure` ｜ **活跃周期**：2023–2025 ｜ **主要波及地区**：欧美企业（重点针对 macOS 商务用户） ｜ **目标端侧**：macOS / Windows ｜ **关联组织/家族**：MetaStealer 运营团伙

## 一、事件核心摘要

SentinelOne 披露的跨平台 Go 语言窃密木马 MetaStealer 打破 Windows 垄断，在 macOS 端伪装成客户发来的“产品资料/合同预览”磁盘镜像（`.dmg`）绕过 Gatekeeper，在 Windows 端则结合 ClickFix 手法窃取钥匙串、浏览器与加密钱包。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 定向商务社工投递：向企业创意/金融从业者发送伪装成客户设计稿或合同的 `.dmg` 压缩包（或 Windows ClickFix 弹窗）。
- 2. 诱导绕过系统拦截：利用伪造 PDF 图标诱使用户右键“打开”绕过 macOS Gatekeeper 防护。
- 3. 假弹窗套取系统密码：弹出高仿 macOS 系统密码框获取管理员口令，进而解锁 Keychain 钥匙串。
- 4. 打包窃取并外传：采集钥匙串、浏览器凭据、MetaMask 钱包与指定文档上传至 C2。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 平台覆盖：macOS（Go 混淆 `.dmg`）与 Windows（ClickFix）；重点窃取：macOS Keychain。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截 `.dmg` 内嵌无签名可执行文件调用 `osascript` 弹出伪造系统密码输入框。

## 五、一手权威信源

- [macOS MetaStealer: New Family of Obfuscated Go Infostealers Spread in Targeted Attacks - SentinelOne](https://www.sentinelone.com/blog/macos-metastealer-new-family-of-obfuscated-go-infostealers-spread-in-targeted-attacks/)
