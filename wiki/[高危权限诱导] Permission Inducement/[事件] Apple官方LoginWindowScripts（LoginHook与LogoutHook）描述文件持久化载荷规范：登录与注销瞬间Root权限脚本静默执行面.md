---
title: "[事件] Apple官方LoginWindowScripts（LoginHook与LogoutHook）描述文件持久化载荷规范：登录与注销瞬间Root权限脚本静默执行面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-150B"
ui_self_check: "Apple开发者官方文档LoginWindowScripts明确该设备通道描述文件载荷通过/var/root/Library/Preferences/com.apple.loginwindow.plist的LoginHook与LogoutHook键在用户每次登录与注销时以高权限自动执行指定脚本，构成macOS极具隐蔽性的描述文件持久化后门面。"
---

# [事件] Apple官方LoginWindowScripts（LoginHook与LogoutHook）描述文件持久化载荷规范：登录与注销瞬间Root权限脚本静默执行面

## 0. §四.4 界面诱骗一句话自检
> Apple开发者官方文档LoginWindowScripts明确该设备通道描述文件载荷通过/var/root/Library/Preferences/com.apple.loginwindow.plist的LoginHook与LogoutHook键在用户每次登录与注销时以高权限自动执行指定脚本，构成macOS极具隐蔽性的描述文件持久化后门面。

## 1. 事件摘要与核心载体
Apple Developer官方《LoginWindowScripts》规范了macOS设备通道描述文件配置登录与注销钩子脚本的机制：系统读取/var/root/Library/Preferences/com.apple.loginwindow.plist中的LoginHook与LogoutHook路径，在用户每次桌面登录及注销瞬间自动以高权限运行目标可执行脚本并传入当前用户名。尽管该机制在现代企业管理中已逐步被LaunchDaemons与声明式管理取代，但一旦流氓MDM或提权后的配置描述文件注入LoginWindowScripts载荷，即可在不出现在常规“系统设置 > 登录项”列表的情况下实现每次开机登录的Root级静默驻留。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过流氓MDM或假企业配置描述文件向macOS设备通道下发LoginWindowScripts载荷 → 2. 载荷写入LoginHook/LogoutHook指向预先落地或脚本目录中的恶意可执行文件 → 3. 受害者此后每次登录或注销Mac桌面时，恶意脚本均在后台以高权限自动静默触发，且隐蔽绕过普通用户日常检查的Login Items清单 → 4. 端侧SG与HSDR需专门审计.mobileconfig中的LoginWindowScripts载荷及/var/root/Library/Preferences/com.apple.loginwindow.plist的异常LoginHook/LogoutHook键值

## 3. 权威披露核心信号与界面诱骗机制
> Apple LoginWindowScripts载荷借com.apple.loginwindow.plist的LoginHook/LogoutHook在每次登录注销时高权限触发脚本，构成绕过常规登录项检查的持久化面。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应高危拦截非企业可信MDM描述文件中的LoginWindowScripts载荷；HSDR需持续巡检com.apple.loginwindow.plist中异常新增的LoginHook/LogoutHook路径。

## 5. 权威一手信源
- [LoginWindowScripts | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/loginwindowscripts)
