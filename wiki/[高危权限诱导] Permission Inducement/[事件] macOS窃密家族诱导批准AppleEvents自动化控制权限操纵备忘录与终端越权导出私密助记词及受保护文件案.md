---
title: "[事件] macOS窃密家族诱导批准AppleEvents自动化控制权限操纵备忘录与终端越权导出私密助记词及受保护文件案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球Web3与企业终端"
date: "2026-01"
hop: "Hop-93B"
ui_self_check: "Mac用户运行伪装工具时看到“想要控制Notes（备忘录）或iTerm”的系统自动化（Automation）小弹窗顺手点击好之后，备忘录中记录的加密钱包助记词与受TCC保护的隐私文件被借壳导出并篡改桌面钱包asar包。"
---

# [事件] macOS窃密家族诱导批准AppleEvents自动化控制权限操纵备忘录与终端越权导出私密助记词及受保护文件案

## 0. §四.4 界面诱骗一句话自检
> Mac用户运行伪装工具时看到“想要控制Notes（备忘录）或iTerm”的系统自动化（Automation）小弹窗顺手点击好之后，备忘录中记录的加密钱包助记词与受TCC保护的隐私文件被借壳导出并篡改桌面钱包asar包。

## 1. 事件摘要与核心载体
macOS安全加固与Nebulock威胁狩猎研究揭示窃密家族围绕kTCCServiceAppleEvents（自动化控制权限）与Apple Notes备忘录数据库的端侧诱导链：由于许多Web3与企业用户习惯将助记词、恢复码存入苹果备忘录，木马通过osascript触发“想要访问并控制Notes/iTerm”的AppleEvents TCC弹窗诱导用户点击允许，借用受控宿主应用自身已持有的TCC特权读取导出备忘录内容或直接违规访问底层的NoteStore.sqlite数据库，并同步强杀Ledger Live、Exodus进程篡改app.asar注入盗币脚本。

## 2. 端侧交互行为链（4 阶段）
1. 伪装实用软件或开发脚本在Mac运行后发起针对Notes.app或iTerm终端的AppleEvents调用 → 2. 诱导用户在系统弹出的kTCCServiceAppleEvents自动化控制确认框中点击“好（OK）”放行 → 3. 操控已获TCC豁免的Notes或终端进程间接读取受保护目录数据或直接窃取notes.sqlite备忘录库 → 4. 后台结束Ledger Live与Exodus等桌面钱包进程解除文件锁并覆写Electron核心包app.asar持久盗取私钥

## 3. 权威披露原话与界面诱骗信号
> Nebulock与macOS TCC安全研究指出，恶意应用一旦诱导用户批准kTCCServiceAppleEvents自动化权限即可借用受控应用的TCC特权，或由命令行异常直读备忘录sqlite库及覆写Ledger Live/Exodus的app.asar资源包。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR严禁未知命令行工具与osascript进程读取NoteStore.sqlite备忘录数据库，并实时阻断外部进程强杀硬件钱包客户端后覆写Electron应用包内app.asar的篡改行为。

## 5. 权威一手信源
- [Hunting DigitStealer & macOS Infostealers: TCC Resets, Notes SQLite & Electron Wallet Tampering - Nebulock](https://nebulock.io/blog/hunting-digitstealer-behaviors-that-give-away-macos-infostealers)
- [macOS TCC Bypasses and kTCCServiceAppleEvents Automation Abuse - HackTricks](https://hacktricks.wiki/en/macos-hardening/macos-security-and-privilege-escalation/macos-security-protections/macos-tcc/macos-tcc-bypasses/index.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_LamePyre_AutomatorDiscordSpy_3952499a|[sample] macOS_LamePyre_AutomatorDiscordSpy_3952499a（OSX.LamePyre伪装DiscordApp：Automator隐身LSUIElement+osascript+截屏监控回传）]]（`sha256:3952499a96ee` · 本地实样已落盘）
- [[samples/[sample] macOS_NightPaw_SystemEventsRename_d64e2688|[sample] macOS_NightPaw_SystemEventsRename_d64e2688（2025 NightPaw后门：借osascript操控System Events篡改进程名并实施截屏键录）]]（`sha256:d64e2688344c` · 本地实样已落盘）
