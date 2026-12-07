---
title: "[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）"
category: APT攻击
tags: [APT攻击, Lazarus, SlowPisces, Dacls, WatchCat, GMERA, BotKing, RNStealer, macOS供应链]
created: 2026-12-06
updated: 2026-12-06
---

# [APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）

## 1. 威胁背景与活动脉络
朝鲜背景 APT（Lazarus / Slow Pisces）持续围绕加密交易软件克隆、两步验证工具重打包与开源包管理器供应链渗透 macOS 终端：`GMERA` 借有效开发者签名与同形字标识 `com.appIe.Trezarusios` 克隆交易客户端；`Dacls` 将 Mach-O 隐藏于 `SubMenu.nib` 寄生开源 2FA 工具；`WatchCat`、`BotKing`（Rust `arrayref` 供应链投毒）与 `RNStealer` 则分别通过原生/Rust/Python 多语言载荷持久化窃取钥匙串与加密资产。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_202604_Lazarus_NativeSwiftUIFramework_216MB_TelegramBotC2_MachO_da4c156e|macOS 2026-04 朝鲜 Lazarus 原生 SwiftUI 图形界面 APT 载荷（全库首例 2.16 MB Swift 5 + SwiftUI.framework + Telegram Bot API C2 macOS 二进制实样）]]（`2026-04-23` | `macOS` | `da4c156e240b`）
- [[samples/[sample] macOS_202606_Lazarus_DeepfakeGuard_BashDropper_DeepAIDetect_SelfWipe_SH_d48114cf|macOS 2026-06 朝鲜 Lazarus 伪造 AI 反深度伪造工具 check_bot_m（28 KB Bash 释放 deepfake_guard_run.sh + X-Guard-Platform:macos 上报 + 60 秒自毁清理实样）]]（`2026-06-24` | `macOS` | `d48114cf7680`）
- [[samples/[sample] APT_DPRK_EvilEgg_CoinTickerSigned_4daba6f3|[sample] APT_DPRK_EvilEgg_CoinTickerSigned_4daba6f3（朝鲜关联CoinTicker/EvilEgg：有效签名Andrej Sevostopol+真Bitfinex行情掩护+LSUIElement隐身植入双后门）]]（`sha256:4daba6f3c36c` · 本地实样已落盘）
- [[[sample] APT_Lazarus_DaclsSubMenuNib_846d8647]] — 真实 Objective-See `Dacls.zip` 实测样本（`SubMenu.nib`，`846d8647d27a`，6.7 MB 归档），朝鲜 Lazarus 将开源两步验证器重打包为 `TinkaOTP` 并把核心 x86_64 C++ 远控二进制伪装成 macOS 界面布局文件 `SubMenu.nib` 躲避粗放扫描。
- [[[sample] APT_Lazarus_WatchCat_3bb96bfa]] — 真实 Objective-See `WatchCat.zip` 实测样本（`3bb96bfaf492`，仅 19 KB），朝鲜 Lazarus 针对加密货币从业者的超轻量原生 macOS 后门（Ad-Hoc `watchcat-5555...`），链接 `libcurl.4.dylib` 并借 LaunchAgents 静默驻留拉取指令。
- [[[sample] APT_Lazarus_GMERAHomoglyphID_49feb795]] — 真实 Objective-See `GMERA.zip` 实测套件（`Licatrade` `49feb795e6d9` + `Cointrazer/nytyntrun.sh`），携真实有效苹果开发者签名 `Andrei Sobolev (A265HSB92F)`，并在 CodeDirectory 中用**大写 `I` 替代小写 `l` 构造同形字标识 `com.appIe.Trezarusios.Trezarus`** 欺骗人工与静态规则。
- [[[sample] APT_DPRK_BotKingRustSupplyChain_74d3447e]] — 真实 Objective-See `BotKing.zip` 实测 ARM64 Rust 原生后门 `t_rust_arm64`（`74d3447e7cf9`，1.7 MB），与 Wiz 披露的朝鲜 `arrayref` Rust 生态供应链投毒高度重合，专攻使用 Apple Silicon Mac 的 Web3/区块链开发者终端。
- [[[sample] APT_SlowPisces_RNStealerKeychain_7f9c8142]] — 真实 Objective-See `RNStealer.zip` 实测朝鲜 Slow Pisces 4 KB 轻量 Python 窃密脚本套件（`7f9c81421c34`），直接通过 `os.path.join(home_dir, 'Library', 'Keychains', 'login.keychain-db')` 定位拷贝钥匙串与浏览器钱包数据。
