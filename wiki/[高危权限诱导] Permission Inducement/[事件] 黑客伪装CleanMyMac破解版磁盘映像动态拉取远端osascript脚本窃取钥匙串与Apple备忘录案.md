---
title: "[事件] 黑客伪装CleanMyMac破解版磁盘映像动态拉取远端osascript脚本窃取钥匙串与Apple备忘录案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-06"
hop: "Hop-88B"
ui_self_check: "受害者下载挂载名为CleanMyMacCrack或Launcher的破解软件磁盘映像打开可执行文件后，主程序本身不含窃密逻辑而是静默拉取远端AppleScript弹窗索密并打包备忘录与钥匙串。"
---

# [事件] 黑客伪装CleanMyMac破解版磁盘映像动态拉取远端osascript脚本窃取钥匙串与Apple备忘录案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载挂载名为CleanMyMacCrack或Launcher的破解软件磁盘映像打开可执行文件后，主程序本身不含窃密逻辑而是静默拉取远端AppleScript弹窗索密并打包备忘录与钥匙串。

## 1. 事件摘要与核心载体
Moonlock Lab披露黑客Rodrigo4运营的零检出macOS窃密战役：攻击者分发伪装成CleanMyMac破解版的磁盘映像（CleanMyMacCrack/Launcher），用户手动绕过Gatekeeper打开包内轻量Mach-O加载器后，程序通过system函数从伪装更新接口check_updates动态下载AppleScript并用osascript执行，弹窗骗取密码后一次性窃取login.keychain-db钥匙串、Apple Notes备忘录数据库NoteStore.sqlite、Safari Cookie及加密钱包。

## 2. 端侧交互行为链（4 阶段）
1. 破解软件渠道分发伪装成CleanMyMac激活版磁盘映像诱导Mac用户挂载并手动打开 → 2. 包内极简Mach-O加载器绕过静态查杀并向伪装check_updates接口拉取远端AppleScript脚本 → 3. 通过system调用osascript运行脚本弹出系统密码验证弹窗骗取当前用户明文凭据 → 4. 复制导出login.keychain-db钥匙串、Apple备忘录NoteStore.sqlite与钱包目录经curl回传

## 3. 权威披露原话与界面诱骗信号
> Distributed via DMG installers named CleanMyMacCrack.dmg or Launcher.dmg, the Mach-O payload downloads an AppleScript from a fake check_updates URL and executes it via osascript to steal login.keychain-db, Apple Notes NoteStore.sqlite, Safari cookies, and crypto wallets.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR重点拦截未公证磁盘映像Mach-O程序通过system()拉取外部脚本交由osascript执行并访问NoteStore.sqlite与login.keychain-db的跨进程TCC越权链。

## 5. 权威一手信源
- [Hacker deploys macOS stealer disguised as CleanMyMac crack using remote osascript](https://moonlock.com/macos-stealer-cleanmymac-crack)
