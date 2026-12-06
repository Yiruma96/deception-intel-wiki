---
title: "[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包"
category: 密码框诱导
tags: [密码框诱导, DigitStealer, KoiStealer, CrashStealer, macOS窃密, Ledger调包, 假系统组件]
created: 2026-12-06
updated: 2026-12-06
---

# [事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包

## 1. 事件与攻击范式概述
2025–2026 年新兴 macOS 窃密器集群（DigitStealer、KoiStealer、CrashStealer）高度聚焦开发者与加密资产持有者：DigitStealer 借 Cloudflare Pages 托管 Ledger 钱包调包脚本并死循环 `dscl` 验密；KoiStealer 冒充 `VisualStudioHelper` 弹窗窃密；CrashStealer 则在 Apple Silicon 上直接伪造 `com.apple.crashreporter` 系统崩溃报告进程窃取浏览器凭据。

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_KoiStealer_Screen0511_ConcatCurl_MultiStage_LNK_202511_996a5b62|Windows 2025-11 KoiStealer screen_0511_2025.lnk（截图伪装 + 字符串拼接 curl.exe 三载荷并发拉取实样）]]（`996a5b62229d`，`Windows`，永久落盘验证）
- [[samples/[sample] macOS_ObsidianPhishing_2024Sep_FabricatedV210DMG_46ed397a|[sample] macOS_ObsidianPhishing_2024Sep_FabricatedV210DMG_46ed397a（2024-09-09 同日并行投毒Obsidian_v.2.10.dmg：5.03MB无公证DMG虚构超前大版本号诱骗老用户抢先升级窃密）]]（`sha256:46ed397a3907` · 本地实样已落盘）
- [[samples/[sample] macOS_ObsidianPhishing_2024Sep_V17DMG_2d52d65e|[sample] macOS_ObsidianPhishing_2024Sep_V17DMG_2d52d65e（2024-09-09 假冒知识库神器Obsidian_v.1.7.malware.dmg：4.27MB无公证DMG精准瞄准科研与研发人员窃取本地笔记与密码）]]（`sha256:2d52d65e91ea` · 本地实样已落盘）
- [[samples/[sample] macOS_NotnullOSX_SystemClient_GoUniversalDscl_ff7f0c39|[sample] macOS_NotnullOSX_SystemClient_GoUniversalDscl_ff7f0c39（notnullOSX双架构29.1MB Go窃密后门：伪装com.system.client签名ID+dscl验密+加密钱包窃取与跨架构覆盖）]]（`sha256:ff7f0c39aa90` · 本地实样已落盘）
- [[samples/[sample] macOS_GoSorry_DylibHijack_GitHubStegoJPEG_17b84ed0|[sample] macOS_GoSorry_DylibHijack_GitHubStegoJPEG_17b84ed0（GoSorry动态库劫持窃密实样liboptimizer.dylib：10.7MB Go恶意dylib+滥用GitHub Raw隐写JPEG拉取二阶段+钥匙串浏览器钱包全窃）]]（`sha256:17b84ed0f8bd` · 本地实样已落盘）
- [[samples/[sample] macOS_FkCodec_SignedKeychainGenieo_979c6de8|[sample] macOS_FkCodec_SignedKeychainGenieo_979c6de8（有效Apple签名Sol Bernstain FkCodec假解码器：调用KeychainFindGenericPassword读取login.keychain）]]（`sha256:979c6de81cc0` · 本地实样已落盘）
- [[samples/[sample] macOS_PureLand_SignedChromeKeychain_82633f6f|[sample] macOS_PureLand_SignedChromeKeychain_82633f6f（有效Apple签名MUCKE N.S. DOO PureLand窃密器：直调security命令导出Chrome Safe Storage主密钥）]]（`sha256:82633f6fec78` · 本地实样已落盘）
- [[samples/[sample] macOS_GoPhoto_SignedKeychainHijack_a4d8367d|[sample] macOS_GoPhoto_SignedKeychainHijack_a4d8367d（有效Apple签名Cool Mirage Ltd. GoPhoto安装器：KeychainPersistence与Genieo流量劫持）]]（`sha256:a4d8367dc2df` · 本地实样已落盘）
- [[[sample] DigitStealer_CloudflareLedger_498d271d]] — 真实 Objective-See `DigitStealer.zip` 实测 `1ststage.scpt`（`498d271d695e`），一次性命中 8 项高危行为：弹出单按钮 `OK` 隐藏密码框并遇错循环提示 `password. Please try again:` 经 `dscl` 核验，同时将 `ledgerScriptURL` 等多阶段载荷全数托管于 Cloudflare `*.pages[.]dev/*.aspx`。
- [[[sample] KoiStealer_VisualStudioHelper_adde2970]] — 真实 Objective-See `KoiStealer.zip` 实测样本（`VisualStudioHelper`，`adde2970b406`，2.8 MB Universal Fat），冒充微软开发辅助工具（Ad-Hoc `update_agent-902af887...`），命中 7 项高危行为并暴露 `check_valid_pass`、`check_cron_asked` 与 `grab_folder_name` 窃密模块。
- [[[sample] CrashStealer_FakeCrashReporter_a1966a6d]] — 真实 Objective-See `CrashStealer.zip` 实测 ARM64 窃密二进制（`CrashReporter`，`a1966a6d6f54`，15.4 MB），在 Ad-Hoc 临时签名中冒用苹果核心系统服务名 `com.apple.crashreporter` 却无任何 Apple 证书链，链接 `AppKit`/`CoreGraphics` 窃取浏览器与钱包凭据。
