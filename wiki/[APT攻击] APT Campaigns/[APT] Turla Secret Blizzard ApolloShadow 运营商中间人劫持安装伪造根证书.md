---
title: "[APT] Turla Secret Blizzard ApolloShadow 运营商中间人劫持安装伪造根证书"
schema_version: "2.2"
hop: "Hop-32A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "俄罗斯/外交使团"
date: "2025-07"
tactics: ["Credential Access", "Defense Evasion"]
tags:
  - "Hop-32A"
  - "APT"
---

# [APT] Turla Secret Blizzard ApolloShadow 运营商中间人劫持安装伪造根证书

## 1. 事件摘要与核心载体
微软 2025 年 7 月披露 Turla（Secret Blizzard）在莫斯科通过 ISP 级中间人劫持（AiTM）拦截 Windows 联网探测请求，向外交机构终端伪造安全软件更新页面并诱导运行 `CertificateDB.exe`，在系统中植入恶意根证书以解密加密流量。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者在网络出口层劫持终端联网检测重定向流量 → 2. 向受害者展示仿冒知名安全厂商的更新提示页 → 3. 诱导下载并执行伪造程序安装攻击者受信任根证书 → 4. 解密受害者后续 HTTPS 通信并持久窃取外交敏感凭据。

## 3. 权威披露原话与诱骗信号
> 未在公开摘要中披露逐字拦截页面文本（核心伪装为强制安全软件证书/组件更新）。

## 4. 3B Agent 端侧防御与检测要点
在不可信网络环境下强制使用端到端加密隧道（VPN）；端侧 Agent 严格拦截非官方签名程序尝试向系统根证书存储区写入新 CA 的操作。

## 5. 权威一手信源
- [Microsoft Security Blog: Secret Blizzard's AiTM Campaign Against Diplomats](https://www.microsoft.com/en-us/security/blog/2025/07/31/frozen-in-transit-secret-blizzards-aitm-campaign-against-diplomats/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] APT_Turla_Amadey_Ukraine_EmbeddedPE_WordPress_Exfil_PS1_d7e528b5|俄 FSB Turla / Amadey 乌克兰定向脚本 nnas.ps1（597KB 内嵌 Base64 PE 执行 av.exe + 被黑 WordPress 回传实样）]]（`d7e528b55b2e`，`Windows`，永久落盘验证）
- [[samples/[sample] APT_Turla_MacroModifiedVBS_WMI_Win32PingStatus_DNSExfil_d2fad779|俄 FSB Turla APT 宏脚本 macro_modified.vbs（首例 WMI Win32_PingStatus 隐蔽 DNS 隧道外传实样）]]（`d2fad7792897`，`Windows`，永久落盘验证）
- [[samples/[sample] APT_Turla_202509_174MB_SandboxieVBS_WinHttpTLS_ProcessRecon_3ecb09e6|俄 FSB Turla APT 2025-09 1.74MB 侦察脚本 Sandboxie.vbs（进程枚举 + WinHttp 忽略 TLS 校验外传实样）]]（`3ecb09e659bc`，`Windows`，永久落盘验证）
