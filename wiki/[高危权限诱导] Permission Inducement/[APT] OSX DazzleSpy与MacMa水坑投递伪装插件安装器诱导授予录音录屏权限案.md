---
title: "[APT] OSX DazzleSpy与MacMa水坑投递伪装插件安装器诱导授予录音录屏权限案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中国香港与亚太"
date: "2022-01"
hop: "Hop-84A"
ui_self_check: "受害者在水坑网站提示下载的浏览器多媒体插件磁盘映像及随后的系统隐私权限弹窗中，被更新网页播放插件及系统服务组件的名义误导，运行安装器并点击允许授予了麦克风录音与辅助功能等监控权限。"
---

# [APT] OSX DazzleSpy与MacMa水坑投递伪装插件安装器诱导授予录音录屏权限案

## 0. §四.4 界面诱骗一句话自检
> 受害者在水坑网站提示下载的浏览器多媒体插件磁盘映像及随后的系统隐私权限弹窗中，被更新网页播放插件及系统服务组件的名义误导，运行安装器并点击允许授予了麦克风录音与辅助功能等监控权限。

## 1. 事件摘要与核心载体
定向攻击者在水坑网站分发伪装浏览器播放插件的磁盘映像安装器，诱导目标运行并在图形桌面会话中弹窗请求麦克风录音、辅助功能与屏幕采集授权，实施全方位监控窃密。

## 2. 端侧交互行为链（4 阶段）
1. 水坑站点向特定访客投递伪装浏览器多媒体更新插件的磁盘映像安装器 → 2. 诱导用户运行安装脚本释放驻留代理并限定图形桌面会话加载 → 3. 触发系统隐私授权弹窗诱导目标授予麦克风录音、辅助功能与屏幕录制权限 → 4. 后台持续记录全键盘输入、采集环境音频与屏幕画面并窃取钥匙串凭据

## 3. 权威披露原话与界面诱骗信号
> This is likely necessary to ensure other functionality, such as requesting that the user gives access to the Microphone and Accessibility features.

## 4. 3B Agent 端侧防御与检测要点
严格审计隐藏目录驻留代理发起的麦克风、屏幕录制与辅助功能授权请求，阻断伪装更新进程的外联。

## 5. 权威一手信源
- [Infect If Needed | A Deeper Dive Into Targeted Backdoor Macma - SentinelOne](https://www.sentinelone.com/labs/infect-if-needed-a-deeper-dive-into-targeted-backdoor-macos-macma/)
- [Watering hole deploys new macOS malware, DazzleSpy, in Asia - ESET WeLiveSecurity](https://www.welivesecurity.com/2022/01/25/watering-hole-deploys-new-macos-malware-dazzlespy-asia/)
- [Analyzing DazzleSpy and MacMa - Objective-See](https://objective-see.org/blog/blog_0x69.html)
