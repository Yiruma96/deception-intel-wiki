---
title: "[事件] Phexia与新一代macOS窃密木马强杀终端分析工具后调用tccutil清空隐私历史逼迫重弹TCC授权窗窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-12"
hop: "Hop-93B"
ui_self_check: "Mac用户点击恶意广告或社工链接运行伪装安装器后，已打开的Terminal窗口被瞬间强行关闭，屏幕弹出osascript密码框且此前点过“不允许”的桌面、文稿与控制权限被tccutil清空重置并重新弹窗诱导点击允许。"
---

# [事件] Phexia与新一代macOS窃密木马强杀终端分析工具后调用tccutil清空隐私历史逼迫重弹TCC授权窗窃密案

## 0. §四.4 界面诱骗一句话自检
> Mac用户点击恶意广告或社工链接运行伪装安装器后，已打开的Terminal窗口被瞬间强行关闭，屏幕弹出osascript密码框且此前点过“不允许”的桌面、文稿与控制权限被tccutil清空重置并重新弹窗诱导点击允许。

## 1. 事件摘要与核心载体
Moonlock Labs与Objective-See在年度macOS威胁报告中披露以Phexia（与AMOS/MacSync高度同源）为代表的2025新一代AppleScript窃密后门手法：通过搜索恶意广告大规模投放的安装器一启动即暴力强杀所有运行中的Terminal进程以中断安全监控，调用osascript隐藏输入弹窗骗取用户明文开机密码并建立LaunchAgent反向Shell驻留；更关键的是主动执行tccutil reset All命令清空用户过往全部TCC拒绝记录，迫使macOS重新弹出“访问桌面/文稿/下载”确认窗诱导用户在安装语境下顺手点“允许”从而洗劫敏感文件。

## 2. 端侧交互行为链（4 阶段）
1. 搜索广告与社工页面诱导Mac用户下载运行伪装生产力软件的AppleScript窃密安装器 → 2. 启动瞬间强行终止全机所有Terminal终端实例干扰排查，并拉起osascript密码窗窃取明文口令 → 3. 在标准用户态执行tccutil reset All暴力重置系统TCC隐私权限决策库抹除历史拒绝记录 → 4. 触发系统重新弹出桌面、文稿与下载目录TCC授权框诱导用户点击允许并打包外传小于100KB的全部敏感文档

## 3. 权威披露原话与界面诱骗信号
> Objective-See与Moonlock威胁报告指出，Phexia等新型macOS窃密木马不仅通过osascript隐藏输入框窃取密码及强杀Terminal进程，还专门执行tccutil reset All重置TCC隐私历史记录以削弱防护并重弹目录访问授权。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层将非交互式脚本子进程执行`tccutil reset All`结合`osascript`隐藏密码框（`with hidden answer`）及批量打包Desktop/Documents目录列为高置信度窃密熔断特征。

## 5. 权威一手信源
- [The Mac Malware of 2025: Phexia Stealer Executing tccutil reset All & osascript Harvesting - Objective-See](https://objective-see.org/blog/blog_0x84.html)
- [2024–2025 macOS Malware Review: AppleScript hidden answer Password Spoofing - SentinelOne](https://www.sentinelone.com/blog/2024-macos-malware-review-infostealers-backdoors-and-apt-campaigns-targeting-the-enterprise/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_Systemd_Demsty_DaemonSpoof_6b379289|[sample] macOS_Systemd_Demsty_DaemonSpoof_6b379289（OSX.Systemd/Demsty 190KB无签名macOS后门：借Linux系统进程名Systemd掩护LaunchAgents驻留）]]（`sha256:6b379289033c` · 本地实样已落盘）
- [[samples/[sample] macOS_BundleAgent_AWSS3QuarantineStrip_eafacc44|[sample] macOS_BundleAgent_AWSS3QuarantineStrip_eafacc44（macOS脚本加载器BundleAgent：变量名随机混淆+剥离Gatekeeper隔离属性+从AWS S3桶拉取驻留载荷）]]（`sha256:eafacc446669` · 本地实样已落盘）
- [[samples/[sample] macOS_WaveShaper_AppleDaemonSpoof_92ff0877|[sample] macOS_WaveShaper_AppleDaemonSpoof_92ff0877（2026 WaveShaper窃密后门：仿Apple守护进程com.apple.act.mond与osascript采集）]]（`sha256:92ff08773995` · 本地实样已落盘）
