---
title: "[事件] macOS假浏览器更新DMG借LockedIcon与CSIdentity本地口令校验API绕过dscl监控窃取钥匙串与钱包"
type: case-study
category: 密码框诱导
tags: [密码框诱导, macOS, 假密码框, SafariUpdate, Chrome假更新, CSIdentityAuthenticateUsingPassword, dscl校验, ToolbarAdvanced图标, LSUIElement隐身, 加密钱包窃取]
date_updated: 2026-12-06
---

# [事件] macOS 假浏览器更新 DMG 借系统设置图标与 CSIdentity 本地口令校验 API 绕过 dscl 监控窃取钥匙串与钱包

> **核心威胁画像**：面向 macOS 用户的「假浏览器更新（`SafariUpdate.dmg`、`Chrome-App.dmg`）」密码框窃密集群，通过恶意 SEO、劫持广告或仿冒下载页诱导用户双击 DMG 映像并运行未公证可执行体。其关键对抗演进在于：**① 系统官方图标视觉劫持**——直接引用系统内置 `ToolbarAdvanced.icns` / `LockedIcon.icns` 与标题 `"System Preferences"` 伪装系统级密码验证；**② 本地口令校验预言机多元化**——从传统 `osascript` + `dscl /Local/Default -authonly` 演进至原生调用 CoreServices 框架的 **`CSIdentityAuthenticateUsingPassword`**（零子进程调用，彻底绕过基于 `dscl` 命令行监控的传统 EDR）；**③ 隐身驻留与报错障眼法**——嵌入 `bundle_id=app.app`、`LSUIElement=true` 消除程序坞图标，并在窃密或拒权后弹出 `AlertStopIcon.icns` 假报错掩护退出；**④ 目标直指 `login.keychain-db`、Chrome 钥匙串密码及 Electrum / MetaMask / Phantom / Exodus / Trezor 等加密资产钱包**。

---

## 一、典型攻击链与 UI 诱导手法

1. **假浏览器升级映像入场**：以 `SafariUpdate.dmg`、`Chrome-App (4).dmg` 等升级包命名降低防备，包内真实 `Info.plist` 却为 `bundle_name=upd`、`bundle_id=app.app` 且开启 `LSUIElement=true` 隐身无图标运行。
2. **伪系统设置弹窗循环索密**：弹出标题为 `"System Preferences"`、加载系统原版齿轮/锁头图标的密码输入框，并设 `giving up after 30` 与 `with hidden answer`，以 `"macOS needs to access System settings / Please enter your password."` 迫使用户输入开机管理员密码。
3. **无痕口令真伪核验（`dscl` vs `CSIdentityAuthenticateUsingPassword`）**：
   - 脚本/混合变体调用 `dscl /Local/Default -authonly` 实时核验输入密码，错误则弹窗 `"You entered invalid password."` 无限循环逼填；
   - 原生 Mach-O 变体直接动态链接并调用 **`CSIdentityAuthenticateUsingPassword`**，在进程内部完成本地密码真伪校验，不拉起任何 `dscl` / `osascript` 子进程。
4. **钥匙串与加密钱包收割 + 假报错善后**：一旦拿到真实开机密码，立即调用 `security find-generic-password -ga 'Chrome'` 提取浏览器主密钥、打包 `/Library/Keychains/login.keychain-db` 及 `Electrum`、`MetaMask`、`Binance Chain Wallet`、`Phantom`、`Trezor Password Manager`、`Exodus Web3` 钱包数据，最后弹出 `"Some error ocured while running the application."` 假崩溃框麻痹用户。

---

## 二、核心检测与拦截要点（SG / HSDR / page-tagger / 3B Agent）

- **SG 静态图谱**：对非苹果官方签名且 `LSUIElement=true` 的 DMG/Mach-O，检出 `CSIdentityAuthenticateUsingPassword`、`dscl -authonly`、`ToolbarAdvanced.icns` / `LockedIcon.icns` 与 `login.keychain-db` / `find-generic-password` 共现即直接标黑。
- **HSDR 高敏行为识别**：将本地密码核验监控范围从 `dscl` 扩展至 **`CSIdentityAuthenticateUsingPassword` 与 `pam_authenticate`** 三类原生 API，并在非系统进程尝试弹窗索密后访问 `login.keychain-db` 时即时阻断。
- **page-tagger / 3B Agent**：核验前台密码模态窗宿主进程真实 `bundle_id`（如 `app.app`）与窗口宣称身份（`System Preferences` / `Chrome` / `Safari`）是否冲突，零误报拦截假密码框。

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_iWebUpdate_FakeAppleUpdater_3e66e664|[sample] macOS_iWebUpdate_FakeAppleUpdater_3e66e664（OSX.iWebUpdate假苹果iWeb更新器：无签名Mach-O回连iwebservicescloud.com与LaunchAgents持久化）]]（`sha256:3e66e664b05b` · 本地实样已落盘）
- [[samples/[sample] macOS_CookieMiner_MITMRootCA_ede85868|[sample] macOS_CookieMiner_MITMRootCA_ede85868（CookieMiner整套载荷：提权植mitmproxy根证书+Wi-Fi代理劫持+Little Snitch检测+挖矿窃Cookie）]]（`sha256:ede858683267` · 本地实样已落盘）

- [`[sample] SafariUpdate_M3-03_4cb531bd.md`](./samples/%5Bsample%5D%20SafariUpdate_M3-03_4cb531bd.md) — **2023 实测样本**（`SafariUpdate.dmg`，`ToolbarAdvanced.icns` + `dscl -authonly` + `"You entered invalid password."` + Chrome 钥匙串 + 6 大加密钱包 + `AlertStopIcon.icns` 假崩溃善后）
- [`[sample] ChromeApp_CSIdentity_M5-02_1f2fbb8b.md`](./samples/%5Bsample%5D%20ChromeApp_CSIdentity_M5-02_1f2fbb8b.md) — **2024 实测样本**（`Chrome-App (4).dmg`，表面冒充 Chrome、内嵌 `bundle_id=app.app` + `LSUIElement=true` 隐身 + 零 `dscl` 调用 **`CSIdentityAuthenticateUsingPassword`** 原生口令验证 API）
- [`[sample] FlutterShell_FlutterMacOS_M1B-02.md`](./samples/%5Bsample%5D%20FlutterShell_FlutterMacOS_M1B-02.md) — 42.7 MB Flutter 自绘桌面恶意客户端（双 DMG 诱饵 + 默认 `io.flutter.flutter-macos` 包名，实证桌面自绘框架造成原生 UTG 空文本盲区）
