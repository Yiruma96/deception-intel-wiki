---
title: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球24国"
date: "2025-08"
tactics: ["Credential Access", "Persistence"]
tags:
  - "Hop-37B"
  - "RealWorldCase"
---

# [事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发

## 1. 事件摘要与核心载体
Moonlock 与 Darktrace 2025 年披露 Atomic macOS Stealer（AMOS）已从一次性窃密器升级为内置持久化后门的长期控守木马，结合恶意广告、破解 DMG 与 ClickFix 终端粘贴诱骗绕过 Gatekeeper，通过 `osascript` 假系统密码框窃取开机口令与钥匙串数据。

## 2. 端侧交互行为链（4 阶段）
1. 借恶意广告假 DMG 或 ClickFix 剪贴板终端命令诱导受害者主动执行绕过 Gatekeeper → 2. 弹出高仿 `osascript` 系统密码框骗取明文登录密码 → 3. 解锁钥匙串批量窃取浏览器 Cookie、登录凭据与加密钱包 → 4. 回传控制端并植入持久化后门将受害 Mac 转为长期受控节点。

## 3. 权威披露原话与诱骗信号
> every previously infected machine that receives the updated version transforms from a one-time data theft victim into a persistent node in an attacker-controlled network.

## 4. 3B Agent 端侧防御与检测要点
端侧阻断非系统签名进程或 `osascript` 弹出密码框，结合本库 `[[[样本] macOS行为1A-原生与脚本高仿系统密码框（实测样本与比例分析）]]` 拦截 `dscl` 密码校验链。

## 5. 权威一手信源
- [Moonlock: 2025 macOS Threat Report](https://moonlock.com/2025-macos-threat-report)
- [Darktrace: Atomic Stealer Investigation](https://www.darktrace.com/blog/atomic-stealer-darktraces-investigation-of-a-growing-macos-threat)

### 实测在野样本逆向剖析（直接挂载）
- [AMOS (`CoreImageAgent-1.4.137` / `3a1ef9d0`) — 2026-12-06 6.7MB通用胖二进制Mach-O仿冒Apple守护进程与Ad-Hoc签名实测逆向](samples/[sample]%20AMOS_CoreImageAgent_3a1ef9d0.md)
- [[[sample] AMOS_Stage1ZshAES_06eb5acf]] — 2026-12-06 最新 AMOS 第一阶段 Zsh 加载器（3,004 B），伪装成正常客户端更新记账脚本，通过八进制/拼接隐藏 `xxd`/`openssl`/`gunzip` 并将 6 段 AES-128-CTR 密文在内存中动态算钥解密执行，静态全文零敏感关键词。
- [[[sample] MacLoader_SignedOkanAtakol_06c74829]] — 76 KB Universal Fat macOS 载荷，持有真实有效苹果开发者签名 `Developer ID Application: OKAN ATAKOL (GNJLS3UYZ4)` 与伪装标识 `co.runtime.helper.b3f9a2`，直接绕过 Gatekeeper 校验后清除隔离属性并从 `gatemaden[.]space` 拉取二阶段窃密与假密码弹窗载荷。
