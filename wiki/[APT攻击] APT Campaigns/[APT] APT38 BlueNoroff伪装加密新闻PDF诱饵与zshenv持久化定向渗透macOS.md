---
title: "[APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-46A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "全球/加密与DeFi企业"
date: "2024-11"
tactics: ["Initial Access", "Persistence"]
tags:
  - "Hop-46A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] APT38 BlueNoroff伪装加密新闻PDF诱饵与zshenv持久化定向渗透macOS

## 1. 事件摘要与核心载体
SentinelOne 2024 年 11 月披露朝鲜 APT38（BlueNoroff）发起的“Hidden Risk”行动：针对加密货币与 DeFi 企业 macOS 高管发送虚假加密市场趋势新闻邮件，诱导运行伪装为 PDF 文件的恶意应用，并创新性滥用 `~/.zshenv` 配置文件建立持久化后门窃取资产。

## 2. 端侧交互行为链（4 阶段）
1. 向加密行业高管发送看似专业的“比特币/加密趋势分析”新闻诱饵邮件 → 2. 诱导点击下载并运行伪装成 PDF 图标的恶意 macOS 应用 → 3. 写入 `~/.zshenv` 实现隐蔽终端环境持久化并规避常见 LaunchAgent 排查 → 4. 下发 RustBucket/后门载荷窃取钱包与企业凭据。

## 3. 权威披露原话与诱骗信号
> uses emails propagating fake news about cryptocurrency trends to infect targets via a malicious application disguised as a PDF file.

## 4. 3B Agent 端侧防御与检测要点
macOS 端侧监控 `~/.zshenv`、`~/.zshrc` 等 Shell 启动文件的非预期写入，并拦截伪装 PDF 图标的应用程序包启动。

## 5. 权威一手信源
- [SentinelOne Labs: BlueNoroff Hidden Risk Targets Macs With Fake Crypto News](https://www.sentinelone.com/labs/bluenoroff-hidden-risk-threat-actor-targets-macs-with-fake-crypto-news-and-novel-persistence/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_BlueNoroff_HiddenRisk_SignedPDF_bd2aa580|[sample] APT_BlueNoroff_HiddenRisk_SignedPDF_bd2aa580（朝鲜BlueNoroff 2024-2025 HiddenRisk行动：有效签名Avantis Regtech+假比特币研报.app+Google Drive真PDF掩护）]]（`sha256:bd2aa5805b76` · 本地实样已落盘）
- [[[sample] APT_RustBucket_InternalPDFViewer_9ca914b1]] — 真实 Objective-See `RustBucket.zip` 完整三阶段套件（Stage 1 `Internal PDF Viewer.app` + Stage 3 Universal Fat Rust `9ca914b1cfa8`），借“加密投资 PDF 需用专用内部阅读器打开”诱导放行 AppleScript 应用与 AppleEvents 控制权，后台拉取 `/users/shared/1...` 并过渡至 Rust 原生持久化远控。
- [[[sample] APT_BlueNoroff_AirmonDyldInject_ad21af75]] — 真实 Objective-See `BlueNoroff.zip` 实测 20.3 MB 综合攻击套件（核心 Universal Fat `airmond` `ad21af758af2`，Ad-Hoc `InjectWithDyldAmd64-5555...`），一次性命中 **7 项高危能力**（辅助功能 API、流氓根证书注入、截屏/击键、`osascript`、浏览器/钱包窃密、代理劫持与远程拉取）。
