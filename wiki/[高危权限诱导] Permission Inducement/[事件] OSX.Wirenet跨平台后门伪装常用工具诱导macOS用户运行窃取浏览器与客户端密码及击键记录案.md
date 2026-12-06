---
title: "[事件] OSX.Wirenet跨平台后门伪装常用工具诱导macOS用户运行窃取浏览器与客户端密码及击键记录案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2012-08"
hop: "Hop-86A"
ui_self_check: "受害者在macOS端受诱骗手动运行伪装实用工具程序后，程序静默在用户主目录复制隐藏副本并后台截取屏幕与监听浏览器密码输入。"
---

# [事件] OSX.Wirenet跨平台后门伪装常用工具诱导macOS用户运行窃取浏览器与客户端密码及击键记录案

## 0. §四.4 界面诱骗一句话自检
> 受害者在macOS端受诱骗手动运行伪装实用工具程序后，程序静默在用户主目录复制隐藏副本并后台截取屏幕与监听浏览器密码输入。

## 1. 事件摘要与核心载体
Doctor Web与安全机构披露首款同时针对Linux与macOS的跨平台窃密后门BackDoor.Wirenet.1（及后续Netwire演进分支），通过伪装日常多媒体或网络工具诱导用户双击执行；启动后立即在用户主目录创建隐藏自启副本并通过AES加密通道连接远控端，植入键盘记录器实时截获Firefox、Chrome、Opera及邮件即时通讯客户端中输入的账号密码与屏幕快照。

## 2. 端侧交互行为链（4 阶段）
1. 伪装成日常网络与实用工具程序诱导macOS终端用户手动下载双击启动 → 2. 启动后将自身静默复制到当前用户主目录隐藏路径并配置登录自动运行 → 3. 建立基于AES对称加密算法的持久化C2连接等待远端指令下发 → 4. 开启全局击键记录与屏幕截图并搜刮Chrome、Firefox、Thunderbird与Pidgin保存的明文凭据

## 3. 权威披露原话与界面诱骗信号
> Doctor Web reported about the first cross-platform backdoor to run under Linux and Mac OS X identified as BackDoor.Wirenet.1, designed to steal passwords entered by the user in Opera, Firefox, Chrome, and Chromium, as well as Thunderbird and Pidgin.

## 4. 3B Agent 端侧防御与检测要点
利用SG + HSDR拦截未公证用户态程序自我复制到隐藏目录驻留并挂钩键盘输入事件或批量读取多款浏览器登录数据库的窃密行为。

## 5. 权威一手信源
- [Cross-platform Wirenet Trojan targets Mac and Linux users](https://www.helpnetsecurity.com/2012/08/30/cross-platform-wirenet-trojan-targets-mac-and-linux-users/)
- [10 macOS Malware Outbreaks from 2019: Mokes and Netwire/Wirenet](https://www.sentinelone.com/blog/macos-malware-2019-first-six-months/)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] OSX_Wirenet_FakeFinderKeylog_41dfab4a]] — 真实 Objective-See `Wirenet (NetWeirdRC).zip` 实测样本（`41dfab4ade85` + 伪装包 `Finder.app`），无签名二进制冒用系统文件管理器名 `Finder`，链接 `ApplicationServices`/`Cocoa` 实施全局击键/屏幕捕获、网络配置侦测与持久化窃密。
