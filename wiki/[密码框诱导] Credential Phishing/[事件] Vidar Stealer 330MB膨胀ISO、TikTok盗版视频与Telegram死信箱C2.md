---
title: "[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2"
category: "密码框诱导"
hop: "Hop 31B"
active_period: "2018–2025"
region: "全球 Windows 用户"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31B"
---

# [事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2018–2025 ｜ **主要波及地区**：全球 Windows 用户 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Vidar Stealer（Arkei 分支）

## 一、事件核心摘要

Zscaler 与 Trend Micro（2025）披露 Vidar Stealer 既伪装 Windows 11 下载页投递 330MB 膨胀 `Setup.iso`（绕过沙箱大小上限），又在 2025 年借 TikTok 盗版软件激活视频诱导运行 PowerShell，并利用 Telegram 频道、Mastodon 与 Steam 简介作为死信箱（DDR）动态解析真实 C2。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 假 Win11 下载/TikTok 激活视频：诱导下载 330MB 膨胀 ISO 或按短视频指引粘贴 PowerShell 激活命令。
- 2. 体积膨胀与过时证书规避：填充字节突破 300MB 并用被盗过期证书签名绕过基础网关扫描。
- 3. 社媒死信箱动态解析 C2：访问硬编码 Telegram/Mastodon/Steam 主页按标记提取最新真实 C2 IP。
- 4. 拉取合法 DLL 解密窃密：从 C2 下载 `sqlite3.dll`/`nss3.dll` 解密浏览器、2FA、Telegram 与加密钱包回传。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- `Setup.iso` MD5：`52c47fdda399b011b163812c46ea94a6`；死信箱示例：`t.me/btc20220425`、`ieji.de/@ronxik213`。

## 四、一手权威报告逐字原话

> Both of the hardcoded URLs are from social media sites. However, they are used as a dead drop resolver as a first stage.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控陌生进程访问社媒页面后立即下载 `sqlite3.dll`/`nss3.dll` 并读取浏览器与加密钱包目录。

## 六、一手权威信源

- [Vidar distributed through backdoored Windows 11 downloads and abusing Telegram - Zscaler ThreatLabz](https://www.zscaler.com/jp/blogs/security-research/vidar-distributed-through-backdoored-windows-11-downloads-and-abusing)
- [TikTok Videos Promise Pirated Apps, Deliver Vidar and StealC Infostealers - Trend Micro (2025)](https://www.trendmicro.com/es_es/research/25/e/tiktok-videos-infostealers.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_DarkGate_127KB_3333PngLnk_PDFViewer_Masquerade_b8a1bbd6|Windows DarkGate 127KB 畸形双扩展快捷方式 3333.png.lnk（PDF Viewer 伪装 + 大体量载荷拼接实样）]]（`b8a1bbd67a97`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_MetaStealer_ReviewOneNote_EmbeddedFakeChromeMSI_1ad3662b|Windows MetaStealer OneNote 陷阱 review.one（3.28MB 笔记内直接封装伪造 Google Chrome 112 MSI 安装器实样）]]（`1ad3662bd1d6`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_WARDENStealer_202612_Newfolder_IMAPI2_ISO_MotWBypass_573bf31d|Windows 2026-12 WARDENStealer Newfolder.iso（1.95MB Windows IMAPI2 制作光盘镜像绕过 MotW 窃密实样）]]（`573bf31de338`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_MetaStealer_Msiexec_RemoteURL_Silent_LNK_202510_c9392773|Windows 2025-10 MetaStealer msiexec.exe.lnk（远程 URL 静默安装 /qn + Azure AD 开发者 SID 暴露实样）]]（`c93927732655`，`Windows`，永久落盘验证）
- [[samples/[sample] WinVBS_NeedleHDRAT_2026Dec_8MB_BloatedVBS_d174c91d|[sample] WinVBS_NeedleHDRAT_2026Dec_8MB_BloatedVBS_d174c91d（2026-12-04 NeedleHDRAT 8.59MB超级膨胀VBS实样ss_vbs.vbs：巨量文本填充规避网关+curl与提权释放远控窃密）]]（`sha256:d174c91d9c22` · 本地实样已落盘）
- [[samples/[sample] WinBAT_DCRat_2026Nov_EDRMarker_BatchPSPolyglot_ff34caae|[sample] WinBAT_DCRat_2026Nov_EDRMarker_BatchPSPolyglot_ff34caae（2026-11-20 DCRat 2.53MB批处理多态体edr_marker(1).bat：复现<# : @echo off自复制update.ps1双语骨架窃密）]]（`sha256:ff34caae4b69` · 本地实样已落盘）
- [[samples/[sample] WinZIP_MetaStealer_750MB_BloatBomb_Video0045_ecb97da9|[sample] WinZIP_MetaStealer_750MB_BloatBomb_Video0045_ecb97da9（MetaStealer 750MB膨胀炸弹实样Video_0045.mp4.zip：2.27MB高压缩比伪视频归档解压膨胀至750MB击穿杀软体积上限）]]（`sha256:ecb97da92850` · 本地实样已落盘）
- [[samples/[sample] WinPS1_SaberLoader_2026Dec_SslipIo_ElectronCollector_71729e6e|[sample] WinPS1_SaberLoader_2026Dec_SslipIo_ElectronCollector_71729e6e（2026-12-05 SaberLoader窃密脚本实样：伪装ghfarm/Electron-loader+滥用sslip[.]io通配DNS+计划任务+全量窃取Chrome/钱包/Telegram/Discord）]]（`sha256:71729e6e707a` · 本地实样已落盘）
- [[[sample] MacStealer_SteamTelegramDualDDR_e2b2f428]] — 101 KB Universal Fat macOS 窃密加载器（Ad-Hoc 标识 `3becfb33...UBF-5555...`），罕见同时集成 **Steam 社区个人主页**（`steamcommunity[.]com/id/phefuckxia`）与 **Telegram 机器人**（`t[.]me/phefuckxiabot`）双死信箱（DDR）动态解析活动 C2，随后拉起 `osascript` 假密码框并写入持久化。
