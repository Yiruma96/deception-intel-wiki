---
title: "[事件] OSX Dummy伪装加密货币看盘脚本诱导终端执行与交互式提权索密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-06"
hop: "Hop-84B"
ui_self_check: "受害者在即时通讯群组及本地系统终端界面中，被假冒社群管理员分享的行情看盘修复命令诱导直接粘贴运行未签名程序，并在终端交互式提权提示中输入管理员密码。"
---

# [事件] OSX Dummy伪装加密货币看盘脚本诱导终端执行与交互式提权索密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在即时通讯群组及本地系统终端界面中，被假冒社群管理员分享的行情看盘修复命令诱导直接粘贴运行未签名程序，并在终端交互式提权提示中输入管理员密码。

## 1. 事件摘要与核心载体
攻击者冒充加密社群管理员诱骗用户在终端拉取运行伪装交易脚本以规避网关签名拦截，并利用交互式提权提示窃取管理员明文密码注册系统级启动守护进程。

## 2. 端侧交互行为链（4 阶段）
1. 冒充加密货币社群管理员在群聊发布伪装看盘脚本命令 → 2. 诱导用户在终端拉取并直接执行体积庞大的未签名二进制以绕过门禁 → 3. 调用交互式提权命令骗取用户输入密码并明文落盘保存 → 4. 修改恶意脚本归属权限并写入系统启动守护目录建立高权限反向连接

## 3. 权威披露原话与界面诱骗信号
> As the malware executes sudo to change the file's permissions to root, this will require the user enter their password in the terminal.

## 4. 3B Agent 端侧防御与检测要点
关联监控终端会话拉取未签名二进制与交互式提权命令调用，及时拦截系统启动守护目录的异常写入行为。

## 5. 权威一手信源
- [OSX.Dummy - new mac malware targets the cryptocurrency community - Objective-See](https://objective-see.org/blog/blog_0x32.html)
