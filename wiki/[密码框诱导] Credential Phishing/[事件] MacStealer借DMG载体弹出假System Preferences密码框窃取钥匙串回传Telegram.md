---
title: "[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球macOS用户"
date: "2023-03"
ui_self_check: "受害者在运行伪装DMG镜像程序弹出的标题为“System Preferences”且带黄色警告图标的对话框界面，被“MacOS wants to access the System Preferences”话术诱导输入本机登录密码致钥匙串与文档外泄。"
tags:
  - "Hop-53B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram

## 0. §四.4 界面诱骗一句话自检
> 受害者在运行伪装DMG镜像程序弹出的标题为“System Preferences”且带黄色警告图标的对话框界面，被“MacOS wants to access the System Preferences”话术诱导输入本机登录密码致钥匙串与文档外泄。

## 1. 事件摘要与核心载体
Uptycs 与 Objective-See 披露以 Telegram Bot 为回传通道的 MacStealer 木马：通过 `.dmg` 镜像投递无签名 PyInstaller 打包程序，启动即调用 `osascript` 绘制带系统黄色 `caution` 警示图标与 `System Preferences` 标题的假认证框，骗得明文密码后连同 Base64 钥匙串、浏览器卡密与本地办公文档压缩回传 Telegram。

## 2. 端侧交互行为链（4 阶段）
1. 将未签名 Mach-O 封装进伪装 `.dmg` 镜像经社交与软件渠道诱导挂载运行 → 2. 调用 `osascript` 弹出标题为 `System Preferences` 且带黄色警告图标的假密码框 → 3. 受害者误认系统设置鉴权输入本机登录密码点击确认 → 4. 打包明文密码、钥匙串数据库、浏览器 Cookie 与本地文档推送至攻击者 Telegram 频道。

## 3. 权威披露原话与界面诱骗信号
> After a user executes the file, it opens a fake password prompt to gather passwords using osascript -e display dialog "MacOS wants to access the System Preferences".

## 4. 3B Agent 端侧防御与检测要点
端侧 UI 引擎严格区分真系统 `SecurityAgent` 鉴权窗与第三方拉起的 `osascript` 对话框：凡 `osascript` 窗口标题冒用 `System Preferences/Settings` 且含密码框即 100% 拦截。

## 5. 权威一手信源
- [Uptycs: Unveiling MacStealer macOS Malware](https://www.uptycs.com/blog/threat-research-report-team/macstealer-command-and-control-c2-malware)
- [Objective-See: The Mac Malware of 2023](https://objective-see.org/blog/blog_0x77.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_SMSSend_ZipHelp_ArchiveBillingTrojan_0e8269e4|[sample] macOS_SMSSend_ZipHelp_ArchiveBillingTrojan_0e8269e4（OSX.SMSSend假压缩包解压向导实样：13.2MB双架构ObjC伪装加密归档诱骗输入手机号验证码实施高额扣费）]]（`sha256:0e8269e42512` · 本地实样已落盘）
- [[samples/[sample] macOS_PerfectKeylog_BlazingKeylogger_SysPrefLaunchd_aa890868|[sample] macOS_PerfectKeylog_BlazingKeylogger_SysPrefLaunchd_aa890868（PerfectKeylog/Blazing Keylogger实样：25KB精简ObjC键录器引导System Preferences授权与LaunchAgents驻留）]]（`sha256:aa890868e188` · 本地实样已落盘）
- [[samples/[sample] macOS_EliteKeylogger_CommercialStalkerware_DMG_a9c860f8|[sample] macOS_EliteKeylogger_CommercialStalkerware_DMG_a9c860f8（Elite Keylogger商业键录监控DMG实样：2.59MB安装镜像诱导管理员授权部署全量击键与剪贴板密码窃听）]]（`sha256:a9c860f8d98c` · 本地实样已落盘）
- [[samples/[sample] macOS_MacDefender_FakeAVScareware_feb61676|[sample] macOS_MacDefender_FakeAVScareware_feb61676（OSX.MacDefender/MacSecurity经典假杀毒恐吓软体：LSUIElement隐身+弹色情页恐吓套取信用卡）]]（`sha256:feb61676d645` · 本地实样已落盘）
- [[samples/[sample] macOS_Mughthesec_FakeFlashKeychain_939bba32|[sample] macOS_Mughthesec_FakeFlashKeychain_939bba32（OSX.Mughthesec假FlashPlayerInstaller：钥匙串+osascript+LaunchAgents四维窃密投放）]]（`sha256:939bba329de7` · 本地实样已落盘）
- [[samples/[sample] macOS_MacSweeper_FakeCleanerPwd_8886e98b|[sample] macOS_MacSweeper_FakeCleanerPwd_8886e98b（MacSweeper流氓清理软件：以清理系统缓存为由诱导输入管理员密码并强推付费）]]（`sha256:8886e98ba9d8` · 本地实样已落盘）
- [MacStealer (`genovaw.com` / `2a3a49a0`) — 2026-09 与MacSync同源MaaS脚本框架实证(远程dynamic管道osascript+osalogging.zip)实测逆向](samples/[sample]%20MacStealer_genovaw_zsh_2a3a49a0.md)
- [[[sample] MacStealer_PackedUpdate_8e9dd132]] — 2026-05-24 捕获的 4.18 MB Universal Fat macOS 窃密载荷 `update`（Ad-Hoc 标识 `setup-5555...`），全文件仅露出 1 条系统动态库明文串，实证 2026 年原生 macOS 窃密器已普遍采用编译期全串加密对抗静态特征库。
- [[[sample] MacStealer_AppleScript_TelegramDDR_1280cb0d]] — 2026 年在野明文 AppleScript 加载器（伪装 `Chrome/145` UA），先轮询 3 个备选 C2 域，全部失效后自动抓取 Telegram 机器人页面 `t[.]me/ax03bot` 的 `<span dir="auto">` 标题动态解析新 C2（死信箱机制），随后按 `txid` 拉取二阶段模块经内存管道直交 `osascript` 弹窗窃密。
- [[[sample] MacStealer_DMGB64GzipQuarantine_8f850c8a]] — 2.18 MB 实测 macOS `.dmg` 窃密投递镜像，内部同时命中 `b64_gzip_loader`、`quarantine_bypass`、`app_data_harvest` 与 `remote_stage_fetch` 四大关键能力，构成从磁盘映像挂载到清除隔离属性拉起假密码弹窗的完整样本证据。
- [[[sample] MacStealer_MacIRCLoader_4b973335]] — 430 KB x86_64 macOS 窃密加载器（Ad-Hoc CodeDirectory 直留构建名 `macircloader-5555...`），同时命中 `browser_or_wallet_theft` 与 `native_ui_dialog`，结合原生弹窗窃取浏览器与加密钱包凭据。
- [[[sample] MacStealer_FudCityNetPHP_9b5ba906]] — 仅 36 KB 的极简无签名 x86_64 Mach-O 加载器，硬编码双备选 PHP 控制端 `fudcitydelivers[.]com/net.php`（直白带地下免杀暗语 `fud`）与 `sctemarkets[.]com/net.php`，用于静默下发窃密与弹窗任务。
