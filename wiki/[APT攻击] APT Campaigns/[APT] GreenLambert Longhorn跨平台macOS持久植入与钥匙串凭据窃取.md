---
title: "[APT] GreenLambert Longhorn跨平台macOS持久植入与钥匙串凭据窃取"
category: APT攻击
tags: [APT攻击, GreenLambert, Longhorn, macOS, 钥匙串窃取, GrowlHelper伪装]
created: 2026-12-06
updated: 2026-12-06
---

# [APT] GreenLambert Longhorn跨平台macOS持久植入与钥匙串凭据窃取

## 1. 威胁背景与活动脉络
GreenLambert 是高隐蔽 APT 工具集（归因于 The Lamberts / Longhorn）的 macOS 变体，伪装为常见桌面通知组件 `GrowlHelper` 长期潜伏，利用 `Security.framework` 接口直接检索钥匙串互联网凭据并借助系统代理配置与 LaunchAgents 维持隐蔽外联。

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] APT_GreenLambert_GrowlHelper_af7c3954]] — 真实 Objective-See `GreenLambert.zip` 实测样本（`GrowlHelper`，`af7c39542664`，93 KB），冒充经典 macOS 通知辅助进程 `GrowlHelper`，直接链接 `Security.framework` 调用 `KeychainFindInternetPassword` 抽取互联网凭据并借助系统代理配置与 LaunchAgents 隐蔽通信。
