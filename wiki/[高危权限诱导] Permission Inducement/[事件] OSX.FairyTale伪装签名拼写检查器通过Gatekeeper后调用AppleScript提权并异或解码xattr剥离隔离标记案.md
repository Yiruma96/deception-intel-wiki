---
title: "[事件] OSX.FairyTale伪装签名拼写检查器通过Gatekeeper后调用AppleScript提权并异或解码xattr剥离隔离标记案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-11"
hop: "Hop-93B"
ui_self_check: "Mac用户受网页假更新弹窗诱导下载打开持有开发者签名的SpellingChecker.app拼写检查工具，按弹出的AppleScript管理员密码框输入密码后，木马自动用异或混淆指令调用xattr剥离后续载荷隔离属性绕过XProtect。"
---

# [事件] OSX.FairyTale伪装签名拼写检查器通过Gatekeeper后调用AppleScript提权并异或解码xattr剥离隔离标记案

## 0. §四.4 界面诱骗一句话自检
> Mac用户受网页假更新弹窗诱导下载打开持有开发者签名的SpellingChecker.app拼写检查工具，按弹出的AppleScript管理员密码框输入密码后，木马自动用异或混淆指令调用xattr剥离后续载荷隔离属性绕过XProtect。

## 1. 事件摘要与核心载体
SentinelOne与Objective-See剖析高度模块化且披着合法签名外衣的macOS投放器OSX.FairyTale：通过网页虚假弹窗诱导用户下载持有Apple开发者证书签名的SpellingChecker.app从而直接通过Gatekeeper首次检查；二进制启动后先调用ioreg排查VirtualBox/VMware/Parallels虚拟机环境，随后执行“do shell script ... with administrator privileges”弹出原生密码框骗取管理员特权，并将异或（XOR 0x30）加密的Base64指令解码调用xattr剥离二阶段恶意包隔离位以彻底绕过XProtect阻断。

## 2. 端侧交互行为链（4 阶段）
1. 网页虚假更新弹窗诱导Mac用户下载持有有效开发者签名的SpellingChecker.app绕过初始Gatekeeper → 2. 调用ioreg检索硬件树排查分析虚拟机环境，确认真机后写入推广渠道Affiliate计费ID → 3. 执行AppleScript提权命令弹出系统管理员密码输入框诱导用户授予root执行权限 → 4. 解码XOR混淆指令调用xattr清除二阶段下载组件quarantine隔离位绕过XProtect并注册launchserviced常驻

## 3. 权威披露原话与界面诱骗信号
> SentinelOne与Objective-See逆向证实，签名应用SpellingChecker.app（OSX.FairyTale）排查非虚拟机后调用AppleScript管理员提权弹窗，并解码异或混淆字符串执行xattr移除苹果隔离标记以绕过XProtect拦截。

## 4. 3B Agent 端侧防御与检测要点
通过端侧HSDR监测带开发者签名的轻量工具类应用枚举ioreg虚拟化特征后调用osascript管理员提权并执行xattr -d com.apple.quarantine洗白二阶段下载文件的投放链。

## 5. 权威一手信源
- [On the Trail of OSX.FairyTale: Signed Installer Using AppleScript Escalation & xattr Bypass - SentinelOne](https://www.sentinelone.com/blog/trail-osx-fairytale-adware-playing-malware/)
- [The Mac Malware of 2018: SpellingChecker.app (FairyTale) Persistence Analysis - Objective-See](https://objective-see.org/blog/blog_0x3C.html)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_ChillyHell_2025SignedBackdoor_9a2f76fe|[sample] macOS_ChillyHell_2025SignedBackdoor_9a2f76fe（2025 Jamf披露有效签名模块化后门ChillyHell：Developer ID Maxim Sudakov与LaunchAgents持久化）]]（`sha256:9a2f76fecb29` · 本地实样已落盘）
- [[samples/[sample] macOS_FairyTale_SignedLSUIElement_a9a7a1c4|[sample] macOS_FairyTale_SignedLSUIElement_a9a7a1c4（OSX.FairyTale有效签名隐藏拼写检查器SpellingChecker.app：LSUIElement隐身+AppleScript提权）]]（`sha256:a9a7a1c48cd1` · 本地实样已落盘）
