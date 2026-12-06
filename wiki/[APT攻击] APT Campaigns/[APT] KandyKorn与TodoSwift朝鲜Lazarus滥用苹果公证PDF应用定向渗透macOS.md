---
title: "[APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-37B"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "全球/加密交易所"
date: "2024-08"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-37B"
  - "APT"
---

# [APT] KandyKorn与TodoSwift朝鲜Lazarus滥用苹果公证PDF应用定向渗透macOS

## 1. 事件摘要与核心载体
Elastic、SentinelOne 与 Objective-See 披露朝鲜 Lazarus 组织针对加密交易所工程师投递 KandyKorn 与 TodoSwift：利用 Discord 套利机器人诱饵及经苹果合法签名公证的 Swift/PDF 阅读器应用绕过 Gatekeeper，前台展示正常诱饵 PDF 掩护后台纯内存反射加载后门。

## 2. 端侧交互行为链（4 阶段）
1. 在 Discord 私信推送套利机器人压缩包或行业研究 PDF 诱饵应用 → 2. 借苹果合法公证签名绕过 Gatekeeper 安全警告顺利启动 → 3. 前台打开正常比特币行业 PDF 报告麻痹受害者 → 4. 后台经纯内存反射加载部署远控后门窃取交易所核心资产与凭证。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中摘录逐字对话原话（核心对抗机制为滥用合法 Apple Notarization 签名与纯内存加载）。

## 4. 3B Agent 端侧防御与检测要点
即使通过苹果公证的未知来源 PDF 阅读器应用亦不可轻信；端侧监控陌生文档阅读应用发起异常外联及纯内存反射模块加载行为。

## 5. 权威一手信源
- [Elastic Security Labs: DPRK Passing Out KandyKorn](https://www.elastic.co/security-labs/threat-command/elastic-catches-dprk-passing-out-kandykorn)
- [Objective-See: Mac Malware of 2024 (PDF)](https://objective-see.org/downloads/MacMalware_2024.pdf)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_Lazarus_RustyAttr_ValidDevID_TauriXattr_176e8a5a|[sample] APT_Lazarus_RustyAttr_ValidDevID_TauriXattr_176e8a5a（朝鲜Lazarus RustyAttr重磅实样：持有合法企业Apple开发者签名TANGENT TECHNOLOGIES 4JD8PRGDX9+Tauri/Rust伪造商业协同讨论文档+osascript/Keychain/钱包）]]（`sha256:176e8a5a7b67` · 本地实样已落盘）
- [[[sample] APT_KandyKorn_HLoader_3ea2ead8]] — 真实 Objective-See `KandyKorn.zip` 实测样本（`KandyKorn/log` `3ea2ead8f3ce` + Universal Fat `HLoader-5555...`），朝鲜 Lazarus 借 Discord 冒充加密货币套利工具定向渗透区块链工程师，以 Swift 加载器 `HLoader` 隐蔽加载常驻内存的 macOS 远控模块。
- [[[sample] APT_ToDoSwift_BitcoinPDF_f1b3ce96]] — 真实 Objective-See `ToDoSwift.zip`（2024-07-16）实测样本，将 SwiftUI 应用伪装成比特币行情研报 `Predicting Bitcoin and Altcoins Prices (2024-07-16).app` 并由有效香港公司苹果开发者证书 `Leap World Hongkong Limited (TL684RWA2X)` 签名，双击后一边从 Google Drive 展示真实诱饵 PDF 一边静默从 `buy2x[.]com` 拉取后门。
