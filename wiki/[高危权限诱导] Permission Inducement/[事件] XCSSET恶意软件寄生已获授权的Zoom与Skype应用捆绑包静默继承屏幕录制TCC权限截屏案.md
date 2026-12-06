---
title: "[事件] XCSSET恶意软件寄生已获授权的Zoom与Skype应用捆绑包静默继承屏幕录制TCC权限截屏案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球开发者群体"
date: "2021-05"
hop: "Hop-88B"
ui_self_check: "苹果开发者受诱骗克隆运行含毒Xcode工程后，后台脚本在已获用户屏幕录制授权的Zoom或Skype应用包内植入隐藏小程序，无需弹出任何TCC授权框即可静默截取全屏桌面。"
---

# [事件] XCSSET恶意软件寄生已获授权的Zoom与Skype应用捆绑包静默继承屏幕录制TCC权限截屏案

## 0. §四.4 界面诱骗一句话自检
> 苹果开发者受诱骗克隆运行含毒Xcode工程后，后台脚本在已获用户屏幕录制授权的Zoom或Skype应用包内植入隐藏小程序，无需弹出任何TCC授权框即可静默截取全屏桌面。

## 1. 事件摘要与核心载体
Jamf Protect团队披露XCSSET针对macOS开发者的TCC隐私权限寄生劫持手法（CVE-2021-30713）：开发者下载并打开被污染的GitHub Xcode项目触发恶意构建脚本后，XCSSET通过osacompile生成设置LSUIElement隐藏图标的AppleScript小程序avatarde.app，并将其塞入用户此前已手动批准过“屏幕录制（Screen Recording）”权限的正版宿主应用（如Zoom、Skype、微信或终端）内部，直接冒用宿主TCC授权无弹窗静默截屏。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者在代码托管平台投放捆绑恶意Run Script构建阶段的Xcode诱导演示工程 → 2. 开发者克隆并在本地Xcode打开构建工程触发隐藏AppleScript下载截屏模块 → 3. 使用osacompile编译生成开启LSUIElement无图标模式的子应用并注入已获TCC授权的Zoom等正版包内 → 4. 完整继承宿主应用的Screen Recording与完全磁盘访问TCC授权在零弹窗感知下高频截取桌面隐私

## 3. 权威披露原话与界面诱骗信号
> Once installed via infected Xcode projects, XCSSET uses osacompile to create a background LSUIElement app with a blank icon and places it inside an existing donor application that already holds Screen Recording TCC permissions to silently capture desktop screenshots without user consent prompts.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR实时监控第三方脚本修改/Applications目录下已签名正版通信会议软件Contents子目录结构及篡改破坏CodeResources签名封印的TCC寄生行为。

## 5. 权威一手信源
- [Zero-Day TCC Screen Recording Bypass Discovered in XCSSET macOS Malware](https://www.jamf.com/blog/zero-day-tcc-bypass-discovered-in-xcsset-malware/)
