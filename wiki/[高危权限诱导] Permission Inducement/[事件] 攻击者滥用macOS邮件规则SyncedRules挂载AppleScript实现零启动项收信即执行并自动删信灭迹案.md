---
title: "[事件] 攻击者滥用macOS邮件规则SyncedRules挂载AppleScript实现零启动项收信即执行并自动删信灭迹案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-04"
hop: "Hop-99B"
ui_self_check: "受害者在Mac上不慎运行伪装脚本并在弹出的“想要控制邮件（Mail）”自动化TCC弹窗点击一次允许或被写入邮件规则配置后，系统中查不到任何异常LaunchAgent开机启动项，但攻击者只需发一封特定主题邮件即可在Mail进程上下文静默触发木马并自动把触发邮件彻底删除。"
---

# [事件] 攻击者滥用macOS邮件规则SyncedRules挂载AppleScript实现零启动项收信即执行并自动删信灭迹案

## 0. §四.4 界面诱骗一句话自检
> 受害者在Mac上不慎运行伪装脚本并在弹出的“想要控制邮件（Mail）”自动化TCC弹窗点击一次允许或被写入邮件规则配置后，系统中查不到任何异常LaunchAgent开机启动项，但攻击者只需发一封特定主题邮件即可在Mail进程上下文静默触发木马并自动把触发邮件彻底删除。

## 1. 事件摘要与核心载体
MITRE ATT&CK与macOS持久化攻防研究揭示了一种专门规避传统开机启动项扫描器（如仅检查`LaunchAgents`、`LaunchDaemons`与`Login Items`工具）的隐蔽TCC寄生手法——Apple Mail规则脚本触发：攻击者在初始诱导执行阶段将恶意`.scpt`脚本放入`~/Library/Application Scripts/com.apple.mail/`，并通过诱导用户批准一次对`Mail.app`的自动化控制（或直接篡改`~/Library/Mail/V*/MailData/SyncedRules.plist`）注入一条匹配特定暗号主题行的邮件规则，动作设定为“运行AppleScript”并紧跟“删除该邮件”；此后木马在平时完全零进程驻留，唯有当攻击者发送特定主题触发信到达收件箱瞬间，系统原生`Mail.app`自动在自身已获TCC信任的上下文中拉起载荷并瞬间抹除触发邮件。

## 2. 端侧交互行为链（4 阶段）
1. 一阶段诱导脚本运行后将恶意AppleScript载荷投放至`~/Library/Application Scripts/com.apple.mail/*.scpt`专用脚本目录 → 2. 诱导用户点击放行自动化弹窗或直接改写`SyncedRules.plist`，注册命中特定暗号邮件标题即触发脚本且自动删信的过滤规则 → 3. 彻底清除一阶段落地器且不创建任何LaunchAgent或Login Item，使常规持久化检查工具完全失明 → 4. 攻击者按需向目标邮箱发送暗号邮件，macOS原生`Mail.app`收信瞬间自动代为执行恶意脚本并秒删来信销毁触发证据

## 3. 权威披露原话与界面诱骗信号
> macOS持久化与检测分析指出，通过向~/Library/Application Scripts/com.apple.mail/投放脚本并在SyncedRules.plist中配置匹配特定主题即运行AppleScript同时删除该邮件的规则，攻击者可在不创建任何LaunchAgent的情况下，借Mail上下文实现远程按需无痕触发代码执行。

## 4. 3B Agent 端侧防御与检测要点
端侧SG + HSDR必须将`~/Library/Mail/V*/MailData/SyncedRules.plist`与`~/Library/Application Scripts/com.apple.mail/`纳入核心持久化实时监控基线，凡新增包含`AppleScript`动作且并发勾选自动删除（`ShouldTransfer/Delete`）的邮件规则立即阻断告警。

## 5. 权威一手信源
- [macOS Persistence Beyond LaunchAgents: Apple Mail SyncedRules.plist & Application Scripts Execution - HackTricks](https://hacktricks.wiki/en/macos-hardening/macos-auto-start-locations.html)
- [MITRE ATT&CK macOS Behavioral Analytics for Unauthorized Script & Daemon Execution - MITRE](https://attack.mitre.org/analytics/)
