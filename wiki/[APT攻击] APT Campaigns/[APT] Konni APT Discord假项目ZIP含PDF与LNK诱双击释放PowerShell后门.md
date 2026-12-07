---
title: "[APT] Konni APT Discord假项目ZIP含PDF与LNK诱双击释放PowerShell后门"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-51A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "亚太/区块链开发"
date: "2026-01"
ui_self_check: "受害者在 Discord 收假项目 ZIP，被技术文档诱饵诱导双击伪装 PDF 的 LNK 文件运行 PowerShell 后门。"
tags:
  - "Hop-51A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] Konni APT Discord假项目ZIP含PDF与LNK诱双击释放PowerShell后门

## 0. §四.4 界面诱骗一句话自检
> 受害者在 Discord 收假项目 ZIP，被技术文档诱饵诱导双击伪装 PDF 的 LNK 文件运行 PowerShell 后门。

## 1. 事件摘要与核心载体
Check Point 2026 年 1 月披露朝鲜 Konni 定向针对区块链开发者，在 Discord 投递技术项目 ZIP 压缩包，利用 PDF 诱饵叠加同名 LNK 快捷方式诱导双击，弹出 DOCX 掩护同时释放 AI 生成特征的 PowerShell 后门。

## 2. 端侧交互行为链（4 阶段）
1. 在 Discord 收到假项目协作压缩包下载链接 → 2. 解压 ZIP 看到技术文档 PDF 与 LNK 文件 → 3. 误双击伪装文档图标的 LNK 快捷方式 → 4. 前台弹正常 DOCX 掩护后台运行 PowerShell 后门。

## 3. 权威披露原话与界面诱骗信号
> starts with a Discord-hosted link that downloads a ZIP archive via an unknown vector

## 4. 3B Agent 端侧防御与检测要点
操作系统强制显示文件真实扩展名并对压缩包内带文档图标的 `.lnk` 快捷方式直接高危拦截。

## 5. 权威一手信源
- [Check Point Research: KONNI Targets Developers With AI Backdoors](https://research.checkpoint.com/2026/konni-targets-developers-with-ai-malware/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202610_Konni_DPRK_KBWSeoul_44KB_ModularPowerShellBackdoor_805e6e6c|Windows 2026-10 朝鲜 Konni（首次入库国家级 APT 分支）韩国区块链周 KBW 首尔定向后门 SANC_Nine_KBW_Seoul.ps1（44 KB 模块化反沙箱自退 + 互斥锁 + 120±20 秒抖动 C2 实样）]]（`2026-10-11` | `Windows` | `805e6e6c170e`）
