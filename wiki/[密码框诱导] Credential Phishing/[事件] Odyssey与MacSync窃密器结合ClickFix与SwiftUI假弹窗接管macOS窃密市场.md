---
title: "[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球"
date: "2026-06"
tactics: ["Credential Access", "Execution"]
tags:
  - "Hop-37B"
  - "RealWorldCase"
---

# [事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场

## 1. 事件摘要与核心载体
Jamf 与 Huntress 持续追踪发现，AMOS 退出后 Odyssey（2026 上半年占 macOS 窃密检出量 62.7%）与 MacSync（六阶段 Stealer+RAT）迅速主导生态，高频结合 ClickFix 终端粘贴及假冒 Claude Code 下载页分发，借助原生 SwiftUI 伪装窗与 `dscl` 校验窃取密码与钱包。

## 2. 端侧交互行为链（4 阶段）
1. 通过 ClickFix 网页指令粘贴或仿冒热门 AI 工具（如 Claude Code）下载页诱导执行 → 2. 启动原生 SwiftUI 伪装界面（如 Technician Panel）后台拉取远程脚本 → 3. 弹出假 Application Helper 密码框经 `dscl` 校验并落盘隐藏密码文件 → 4. 窃取浏览器 Cookie、凭据与钱包并维持远控。

## 3. 权威披露原话与诱骗信号
> If a previously stored password file (.pwd) isn't found, it falls back to prompting the user with a fake “Application Helper” dialog. This prompt uses dscl . authonly to verify the password against the local directory.

## 4. 3B Agent 端侧防御与检测要点
结合本库 `[[[样本] macOS行为1B-自绘与跨平台框架假密码框UTG空文本对抗（实测样本与比例分析）]]`，对 SwiftUI/自绘假密码框与 ClickFix `curl | sh` 链路同步实施二档视觉与命令拦截。

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `MacSync` / `stage3_93f095b9.applescript` | `93f095b96d962f0a...` | 2026-11 实测 106 KB 源码：AppleScriptObjC 原生 `NSAlert+NSSecureTextField` + ASCII 混淆 + 5 段拼接 `dscl` + TCC FDA 深链 + Ledger/Trezor `app.asar` 本地篡改重签 | [查看完整逆向](./samples/%5Bsample%5D%20MacSync_stage3.applescript_93f095b9.md) |

## 5. 权威一手信源
- [Jamf Threat Labs: Uncovering New Insights on Odyssey Infostealer](https://www.jamf.com/blog/signed-and-stealing-uncovering-new-insights-on-odyssey-infostealer/)
- [Huntress: Reverse Engineering MacSync Stealer and RAT](https://www.huntress.com/blog/macsync-stealer-rat-reverse-engineering)
- [`[sample] MacSync_AppleLake_M1B-01_f668ba17.md`](./samples/%5Bsample%5D%20MacSync_AppleLake_M1B-01_f668ba17.md) — 2026 实测复合包（`SPAM.zip` 多层 `base64|gunzip|eval` + `AppleLake` DMG + `LockedIcon.icns` 150 秒单按钮 `Continue` 无限循环假密码框 + `dscl . authonly` + Chrome 钥匙串）
- [Odyssey (`ATTActiveArmor` / `873bbc32`) — 2026-12-03 冒充AT&T安全软件+C++编译期模板crypt<37211>解密整段脚本直入system()实测逆向](samples/[sample]%20Odyssey_ATTActiveArmor_873bbc32.md)
- [MacSync (`seohumanoid_curl_loader.zsh` / `4e2698b6`) — 2026-11 Base64+Gzip无文件远程拉取AppleScript弹假密码框与10MB分片外传实测逆向](samples/[sample]%20MacSync_seohumanoid_zsh_4e2698b6.md)
- [[[sample] MacSync_Stage1Zsh_bef7f2a7]] — 2026-10-20 捕获的 MacSync Zsh 加载器（1,440 B），静态解码 `PAYLOAD_m109902004914320` 再次印证与 2026-09 MacStealer、2026-11 MacSync 完全同源的 `daemon_function` + `/tmp/osalogging.zip` 无文件窃密框架。
- [[[sample] MacStealer_JetBrainsPush_00560eae]] — 面向 macOS 开发者的 848 KB Universal Fat 窃密二进制，在 Ad-Hoc 临时签名中伪造知名 IDE 厂商标识 `io.jetbrains.push` 却无任何 JetBrains 合法证书链，静态字符串全面加密以对抗静态扫描。
