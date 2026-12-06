---
title: "[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门"
category: APT攻击
tags: [APT攻击, SysJoker, macOS后门, GoogleDrive死信箱, 伪装脚本扩展名]
created: 2026-12-06
updated: 2026-12-06
---

# [APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门

## 1. 威胁背景与活动脉络
SysJoker 是同时覆盖 Windows、Linux 与 macOS（含 Universal Fat 原生双架构）的跨平台 APT 后门，常伪装成前端开发脚本文件（如 `types-config.ts`）混迹于开发包或项目目录中，借助托管于 Google Drive 的加密死信箱文档动态获取真实 C2 地址并通过 `LaunchAgents` 持久化。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_StormCloud_Gimmick_GDriveC2_2a9296ac|[sample] APT_StormCloud_Gimmick_GDriveC2_2a9296ac（Storm Cloud APT跨平台macOS后门Gimmick：Universal Fat+滥用Google Drive API作为隐蔽C2隧道）]]（`sha256:2a9296ac999e` · 本地实样已落盘）
- [[[sample] APT_SysJoker_TypesConfig_1a9a5c79]] — 真实 Objective-See `SysJoker.zip` 实测样本（`types-config.ts` `1a9a5c797777`，98 KB），将双架构 Universal Fat Mach-O 伪装成 TypeScript 配置文件（Ad-Hoc 标识 `test-5555...`），经硬编码 Google Drive 下载链接动态解码真实 C2 并借助 LaunchAgents 持久潜伏。
