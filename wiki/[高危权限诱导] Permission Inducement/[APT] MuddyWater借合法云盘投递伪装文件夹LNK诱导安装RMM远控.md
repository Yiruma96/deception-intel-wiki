---
title: "[APT] MuddyWater借合法云盘投递伪装文件夹LNK诱导安装RMM远控"
category: "[高危权限诱导] Permission Inducement"
prefix: "[APT]"
hop: "Hop-62A"
region: "以色列及中东政务与企业机构"
date: "2024-07"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-62A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] MuddyWater借合法云盘投递伪装文件夹LNK诱导安装RMM远控

## 0. §四.4 界面诱骗一句话自检

> 受害者从合法云盘下载ZIP解压后，在资源管理器中被伪装成Attachments文件夹图标的LNK快捷方式诱导双击，在弹出官方备忘录掩护下静默安装SimpleHelp等RMM远控。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62A` ｜ **活跃地区**：以色列及中东政务与企业机构 ｜ **时间**：`2024-07`
- **核心摘要**：MuddyWater冒充官方机构发送钓鱼邮件与PDF链接，引导目标从Storyblok等合法云盘下载压缩包，诱骗双击伪装成文件夹图标的LNK快捷方式，在弹出官方备忘录掩护的同时静默安装SimpleHelp等合法RMM远控工具。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充官方机构发送附带合法云盘链接的鱼叉钓鱼邮件 → 2. 受害者下载解压ZIP看到伪装为文件夹图标的LNK → 3. 双击快捷方式后弹出正常官方备忘录窗口掩盖异常 → 4. 后台执行带签名的SimpleHelp等合法RMM安装器获取远控权

## 3. 一手通报与诱骗话术原话

> When the archive is extracted, several folders must be navigated until a LNK shortcut, which looks like another folder named 'Attachments,' is found.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应对压缩包内伪装文件夹图标的LNK文件实施拦截，并通过应用控制策略禁止非IT运维通道静默安装未经批准的RMM远程管理工具。

## 5. 一手核验信源

1. [Deep Instinct: MuddyWater eN-Able spear-phishing with new TTPs](https://www.deepinstinct.com/blog/muddywater-en-able-spear-phishing-with-new-ttps)
2. [Sekoia.io: MuddyWater replaces Atera by custom MuddyRot implant in a recent campaign](https://blog.sekoia.io/muddywater-replaces-atera-by-custom-muddyrot-implant-in-a-recent-campaign/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202606_RustDesk_RMM_VBS_126KB_GoFile_FlutterPlugin_0dff181b|Windows 2026-06 RustDesk（第 8 类武器化 RMM）126 KB 垃圾注释填充 VBS（假谷歌网盘跳转 + GoFile 伪装 Flutter 插件实样）]]（`0dff181b29d6` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_MuddyWater_Tsundere_217MB_JunkBloat_ResetPS1_202603_7ab597ff|伊朗 MuddyWater APT 2026-03 Tsundere 2.17MB 垃圾代码膨胀脚本 reset.ps1（GUID/Ticks 死代码稀释 + 157[.]20[.]182[.]49 实样）]]（`7ab597ff0b1a`，`Windows`，永久落盘验证）
