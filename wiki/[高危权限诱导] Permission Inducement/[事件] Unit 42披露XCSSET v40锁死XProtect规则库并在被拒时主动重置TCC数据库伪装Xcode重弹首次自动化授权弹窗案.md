---
title: "[事件] Unit 42披露XCSSET v40锁死XProtect规则库并在被拒时主动重置TCC数据库伪装Xcode重弹首次自动化授权弹窗案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-04"
hop: "Hop-110B"
ui_self_check: "开发者打开被投毒的Xcode工程后，XCSSET v40一旦遭遇用户拒绝TCC权限，立即重置TCC数据库并伪装System Settings或Xcode让系统将其视为首次请求重新弹出自动化授权框，同时抹除并临时重签替换正版Telegram。"
---

# [事件] Unit 42披露XCSSET v40锁死XProtect规则库并在被拒时主动重置TCC数据库伪装Xcode重弹首次自动化授权弹窗案

## 0. §四.4 界面诱骗一句话自检
> 开发者打开被投毒的Xcode工程后，XCSSET v40一旦遭遇用户拒绝TCC权限，立即重置TCC数据库并伪装System Settings或Xcode让系统将其视为首次请求重新弹出自动化授权框，同时抹除并临时重签替换正版Telegram。

## 1. 事件摘要与核心载体
Palo Alto Networks Unit 42 深度逆向了 2026 年 4 月中旬现身在野的最新一代模块化 macOS 恶意软件 `XCSSET v40`。该版本继续通过被感染的 `Xcode` 开发工程在苹果开发者生态内横向传播，但在端侧权限对抗与反防御上实现了大幅升级：首先，它禁用软件更新通道、终止云端遥测，并专门派生一个 `Perl` 进程对端侧 `XProtect` YARA 签名库（`XPdb`）施加独占文件锁，使系统即便收到苹果安全更新也无法落盘生效；其次，针对用户可能点击“不允许”拒绝授权的场景，**`XCSSET v40` 实现了“拒权即重置 TCC 数据库（TCC Database Reset Upon Denial）”战术**——重置对应记录后，伪装 `System Settings` 或 `Xcode` 身份重新触发自动化（AppleEvents）授权请求，迫使 macOS 将其视为“首次请求”再次弹出系统同意对话框实施疲劳轰炸；此外，新模块还会下载木马化 `Telegram` 替换正版应用、执行临时自签名（ad-hoc code-signing）并强杀原进程逼迫受害者重启后打开假 `Telegram`。

## 2. 端侧交互行为链（4 阶段）
1. **L0 受感染Xcode工程供应链潜入**：苹果开发者克隆或打开内嵌恶意编译期脚本的 `Xcode` 工程文件触发 `XCSSET v40` 感染。
2. **L1 Perl独占锁死XProtect规则库与切断更新**：关闭 `SoftwareUpdate` 通道、终止遥测上报，并用 `Perl` 进程长期持有 `XPdb` 文件排他锁阻断杀软特征库更新。
3. **L2 权限被拒即重置TCC并伪装Xcode疲劳重弹**：一旦受害者拒绝自动化授权，木马立即重置 `TCC` 数据库并冒充 `System Settings` 或 `Xcode` 再次弹出“首次”同意弹窗，直至诱骗点击允许。
4. **L4 强杀并ad-hoc重签替换正版Telegram窃密**：删除正版 `Telegram`、落盘木马副本、本地临时签名并强杀原进程，诱导用户重新点开后全量窃取聊天、密钥与浏览器凭据。

## 3. 权威披露原话与界面诱骗信号
> Unit 42 剖析揭示，XCSSET v40 在权限被拒后会主动重置 TCC 数据库，随后伪装 System Settings 或 Xcode 诱使系统重新抛出首次同意对话框，并配合 Perl 进程锁死 XProtect 规则库与强杀替换正版 Telegram 构建极顽固的开发者端侧接管链。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：扫描第三方 `Xcode` `.xcodeproj` 构建阶段脚本中的远端拉取逻辑及针对 `/Applications/Telegram.app` 的删改重签指令。
- **HSDR（高敏行为识别）**：严密监控非系统进程对 `XProtect` `XPdb` 规则文件施加文件锁、频繁调用 `tccutil reset` 后立即重发自动化弹窗，以及原正规签名应用被临时自签名（ad-hoc）二进制替换的事件。
- **3B Agent**：当开发者刚刚点击拒绝某 TCC 自动化弹窗，短时间内又收到伪装 `Xcode` 或 `System Settings` 的同类首次授权提示时，立即发出 TCC 重置疲劳攻击告警。

## 5. 权威一手信源
- [The Xcode Assassin Returns: XCSSET v40 Locking XProtect XPdb, Resetting TCC Upon Denial & Trojanizing Telegram - Unit 42](https://unit42.paloaltonetworks.com/xcsset-v40-malware-analysis/)
