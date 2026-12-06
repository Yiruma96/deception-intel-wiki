---
title: "[APT] XcodeSpy篡改开源iOS动画工程Run Script诱导Mac开发者编译植入EggShell弹密码框与录屏窃听案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "北美与亚太苹果开发者"
date: "2021-03"
hop: "Hop-95B"
ui_self_check: "iOS与macOS开发者从代码分享渠道下载名为TabBarInteraction的开源动画Xcode工程并在Xcode点击Build编译瞬间，隐藏构建脚本静默植入伪装苹果统计服务的EggShell后门，随后弹出AppleScript密码框并开启摄像头麦克风与按键记录。"
---

# [APT] XcodeSpy篡改开源iOS动画工程Run Script诱导Mac开发者编译植入EggShell弹密码框与录屏窃听案

## 0. §四.4 界面诱骗一句话自检
> iOS与macOS开发者从代码分享渠道下载名为TabBarInteraction的开源动画Xcode工程并在Xcode点击Build编译瞬间，隐藏构建脚本静默植入伪装苹果统计服务的EggShell后门，随后弹出AppleScript密码框并开启摄像头麦克风与按键记录。

## 1. 事件摘要与核心载体
SentinelOne披露专门针对Apple软件开发者的供应链社工攻击XcodeSpy：攻击者在真实可用的开源iOS界面交互示例项目TabBarInteraction的Build Phases中隐蔽插入混淆Run Script脚本；当Mac开发者下载工程并在受信任的Xcode IDE中按下编译（Cmd+B）时，脚本直接借Xcode已持有的开发者环境权限执行反向Shell下载定制版EggShell后门，写入`~/Library/LaunchAgents/com.apple.usagestatistics.plist`常驻，不仅能通过AppleScript弹出高仿系统窗口套取开发者密码，还支持静默录制麦克风、摄像头、截屏与键盘记录。

## 2. 端侧交互行为链（4 阶段）
1. 在合法开源iOS界面项目TabBarInteraction的Xcode构建阶段（Build Phases）埋入混淆Run Script → 2. 诱导Apple开发者下载源码并在本机Xcode点击编译运行，无任何Gatekeeper弹窗直接触发脚本 → 3. 落地伪装苹果系统服务名的LaunchAgent（com.apple.usagestatistics.plist）拉起定制EggShell后门 → 4. 调用AppleScript弹出逼真系统凭据框骗取开机密码，并在/tmp/.avatmp缓存麦克风录音、摄像头抓拍与按键日志

## 3. 权威披露原话与界面诱骗信号
> SentinelOne实验室报告指出，XcodeSpy在合法Xcode工程TabBarInteraction中植入恶意Run Script，开发者每次点击编译即自动持久化定制版EggShell后门，可借AppleScript弹出逼真窗口骗取密码并录制麦克风、摄像头与键盘。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR在开发者打开外部含`project.pbxproj`工程前自动静态扫描`PBXShellScriptBuildPhase`中的`curl/eval/base64`管道，并拦截Xcode子进程写入伪造`com.apple.*`名称的LaunchAgent。

## 5. 权威一手信源
- [New macOS Malware XcodeSpy Targets Xcode Developers with Custom EggShell Backdoor - SentinelLabs](https://www.sentinelone.com/labs/new-macos-malware-xcodespy-targets-xcode-developers-with-eggshell-backdoor/)
- [iOS Developers Targeted with Trojanized TabBarInteraction Xcode Project - The Record](https://therecord.media/ios-developers-targeted-with-new-xcodespy-macos-malware)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_XcodeSpy_SecondHuobi_TCCSupplyChain_6d93a714|[sample] macOS_XcodeSpy_SecondHuobi_TCCSupplyChain_6d93a714（XcodeSpy供应链攻击实样：伪装Huobi交易所相关second_huobi编译产物+恶意Run Script继承Xcode TCC权限窃听录屏）]]（`sha256:6d93a714dd00` · 本地实样已落盘）
