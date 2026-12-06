---
title: "[事件] OSX.Dummy冒充加密社区管理员诱导终端粘贴脚本绕过Gatekeeper并借sudo提示明文截留root密码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球加密货币社群"
date: "2018-06"
hop: "Hop-91B"
ui_self_check: "加密货币Slack或Discord群成员听信假管理员指示在Mac终端粘贴一行curl下载执行命令后，终端弹出标准Password密码输入提示，输入的开机root密码被直接明文写入/tmp/dumpdummy文件并植入守护后门。"
---

# [事件] OSX.Dummy冒充加密社区管理员诱导终端粘贴脚本绕过Gatekeeper并借sudo提示明文截留root密码案

## 0. §四.4 界面诱骗一句话自检
> 加密货币Slack或Discord群成员听信假管理员指示在Mac终端粘贴一行curl下载执行命令后，终端弹出标准Password密码输入提示，输入的开机root密码被直接明文写入/tmp/dumpdummy文件并植入守护后门。

## 1. 事件摘要与核心载体
SANS互联网风暴中心与Objective-See披露早期针对macOS加密社群的终端粘贴提权木马OSX.Dummy：攻击者在加密货币主题的Slack与Discord群组中冒充管理员或核心开发者，诱导成员打开Mac终端粘贴运行一段切换至/tmp并curl拉取34MB无签名二进制的命令（因直接通过终端拉起而完全绕过Gatekeeper拦截）；脚本执行sudo修改属主触发终端原生Password输入提示，将受害者键入的系统密码明文转储至/tmp/dumpdummy，随后注册root级/Library/LaunchDaemons/com.startup.plist启动反向Python交互式Shell。

## 2. 端侧交互行为链（4 阶段）
1. 在加密货币Discord与Slack群组冒充管理员发布排障或工具命令诱导Mac用户复制粘贴进终端 → 2. 终端执行curl下载34MB无签名二进制至/tmp直接运行，利用命令行上下文完全绕过Gatekeeper检查 → 3. 脚本触发sudo提权提示诱导受害者在终端输入本机密码并将明文口令截留保存至/tmp/dumpdummy → 4. 将启动项移入/Library/LaunchDaemons以root身份常驻维持Python反向交互式远控Shell

## 3. 权威披露原话与界面诱骗信号
> Distributed in crypto-related Slack and Discord groups by impersonating admins, OSX.Dummy convinces users to run a curl command in Terminal—bypassing Gatekeeper—prompts for their sudo password in the terminal, saves it in cleartext to /tmp/dumpdummy, and installs a root LaunchDaemon reverse shell.

## 4. 3B Agent 端侧防御与检测要点
结合HSDR + page-tagger对社交软件复制并在Terminal粘贴含curl下载管道赋予执行权（chmod +x）且紧跟sudo提权写/Library/LaunchDaemons的高危命令序列触发ClickFix/终端诱导实时阻断。

## 5. 权威一手信源
- [OSX.Dummy Analysis: Crypto Chat Terminal Lure and Sudo Password Theft - Objective-See](https://objective-see.org/blog/blog_0x32.html)
- [New macOS Malware OSX.Dummy Targets Crypto-Currency Users via Slack and Discord - SecurityWeek](https://www.securityweek.com/new-macos-malware-targets-crypto-currency-users/)
