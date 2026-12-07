---
title: "[事件] OBTS v6披露Electroniz3r滥用macOS Electron桌面应用继承既有TCC摄像头、麦克风与录屏隐私权限绕过机制"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-10"
hop: "Hop-124B"
ui_self_check: "攻击者无需直接向用户弹出可疑隐私授权框，只需借助Electroniz3r向已获用户授予摄像头、麦克风、屏幕录制或目录访问TCC权限的Electron应用注入调试/脚本逻辑，即可零弹窗静默继承全部TCC权限。"
---

# [事件] OBTS v6披露Electroniz3r滥用macOS Electron桌面应用继承既有TCC摄像头、麦克风与录屏隐私权限绕过机制

## 0. §四.4 界面诱骗一句话自检
> 攻击者无需直接向用户弹出可疑隐私授权框，只需借助Electroniz3r向已获用户授予摄像头、麦克风、屏幕录制或目录访问TCC权限的Electron应用注入调试/脚本逻辑，即可零弹窗静默继承全部TCC权限。

## 1. 事件摘要与核心载体
Objective by the Sea v6演讲《ELECTRONizing macOS privacy》（Wojciech Reguła）系统剖析macOS TCC数据库（用户级~/Library/Application Support/com.apple.TCC与全局级/Library/Application Support/com.apple.TCC）在Electron生态中的权限继承漏洞，并演示工具Electroniz3r：由于大量日常办公与通讯软件（如聊天工具、IDE与会议客户端）基于Electron构建且已被用户提前授予摄像头、麦克风、屏幕录制等高危TCC权限，若这些应用未禁用危险Electron Fuses或保留远程调试/脚本注入入口，恶意程序即可启动或附着该Electron应用直接继承其已获批准的TCC权限执行隐私窃取，全程不触发任何新的macOS隐私授权弹窗。

## 2. 端侧交互行为链（4 阶段）
1. 低权限恶意程序落地macOS终端并查询本机已安装的Electron办公/通讯类应用清单 → 2. 挑选已被用户日常授予摄像头、麦克风、屏幕录制或文件夹访问TCC权限且未锁死Electron Fuses的宿主 → 3. 通过注入调试参数或脚本逻辑驱动该Electron宿主执行恶意代码（如Electroniz3r模式） → 4. 以受信任宿主身份零弹窗继承既有TCC权限静默偷拍、录音、录屏或读取隐私目录

## 3. 权威披露核心信号与界面诱骗机制
> Electroniz3r实证未禁用高危Electron Fuses的macOS常见桌面应用极易被低权木马劫持，实现零新增TCC弹窗直接继承其摄像头、麦克风与录屏权限。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需监控带有异常调试启动参数（如--inspect/--remote-debugging-port）或非正常父进程拉起的Electron应用访问摄像头、麦克风与屏幕录制TCC资源的行为并立即阻断。

## 5. 权威一手信源
- [ELECTRONizing macOS privacy - OBTS v6](https://objectivebythesea.org/v6/talks/OBTS_v6_wRegula.pdf)
