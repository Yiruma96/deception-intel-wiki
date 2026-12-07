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
- [[samples/[sample] macOS_MacDefender_FakeAVScareware_feb61676|[sample] macOS_MacDefender_FakeAVScareware_feb61676（OSX.MacDefender/MacSecurity经典假杀毒恐吓软体：LSUIElement隐身+弹色情页恐吓套取信用卡）]]（`sha256:feb61676d645` · 本地实样已落盘）
- [[samples/[sample] macOS_MacSweeper_FakeCleanerPwd_8886e98b|[sample] macOS_MacSweeper_FakeCleanerPwd_8886e98b（MacSweeper流氓清理软件：以清理系统缓存为由诱导输入管理员密码并强推付费）]]（`sha256:8886e98ba9d8` · 本地实样已落盘）
- [MacStealer (`genovaw.com` / `2a3a49a0`) — 2026-09 与MacSync同源MaaS脚本框架实证(远程dynamic管道osascript+osalogging.zip)实测逆向](samples/[sample]%20MacStealer_genovaw_zsh_2a3a49a0.md)
