---
title: "[事件] Realst链游安装器伪造macOS系统密码框窃取钥匙串与加密钱包"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球Web3用户"
date: "2023-07"
ui_self_check: "受害者在伪装为《Brawl Earth》《Dawnland》等Web3链游安装器的macOS桌面弹窗或终端界面，被系统认证授权话术诱导输入Mac管理员开机密码，导致钥匙串被解密并盗空加密钱包。"
tags:
  - "Hop-53B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Realst链游安装器伪造macOS系统密码框窃取钥匙串与加密钱包

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装为《Brawl Earth》《Dawnland》等Web3链游安装器的macOS桌面弹窗或终端界面，被系统认证授权话术诱导输入Mac管理员开机密码，导致钥匙串被解密并盗空加密钱包。

## 1. 事件摘要与核心载体
SentinelOne 披露大规模 Rust 编写的 macOS 窃密家族 Realst（捕获 59 个 Mach-O 样本）：搭建高仿链游官网与社媒账号，私信以“有偿游戏内测”诱骗下载 `.pkg`/`.dmg`，运行后调用 `osascript` 执行带 `with hidden answer` 的 `display dialog` 弹出圆点掩码假系统密码框，截获明文密码传入 `chainbreaker` 导出钥匙串与多款钱包扩展。

## 2. 端侧交互行为链（4 阶段）
1. 在 X 与 Discord 私信以付费内测 Web3 链游为饵诱导从假官网下载 `.dmg`/`.pkg` → 2. 利用 Electron 或原生 App Bundle 封装绕过初步戒心 → 3. 调用 `osascript` 弹出圆点掩码假系统密码框诱骗输入本机开机密码 → 4. 明文密码直传内置 `chainbreaker` 解密 `login.keychain-db` 并打包偷走浏览器钱包。

## 3. 权威披露原话与界面诱骗信号
> This technique involves popping a password request dialog box with the “hidden answer” option... The password is captured and logged in clear text by the AppleScript dialog box.

## 4. 3B Agent 端侧防御与检测要点
监控 `/Volumes/` 或临时目录启动的未公证进程拉起 `osascript` 执行 `display dialog ... with hidden answer`，阻断紧随其后读取 `login.keychain-db` 的行为。

## 5. 权威一手信源
- [SentinelOne: Massive Rust Infostealer Realst Targeting macOS](https://www.sentinelone.com/blog/apple-crimeware-massive-rust-infostealer-campaign-aiming-for-macos-sonoma-ahead-of-public-release/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_PureLand_LauncherDMG_11MB_CrackedSite_5031aa79|[sample] macOS_PureLand_LauncherDMG_11MB_CrackedSite_5031aa79（PureLand假链游/破解启动器Pure Land Launcher.dmg：11.39MB经mac-cracked23[.]site投毒+pureland-55554944临时签名）]]（`sha256:5031aa79912f` · 本地实样已落盘）
