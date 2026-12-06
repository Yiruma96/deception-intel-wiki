---
title: "[APT] LightSpy跨平台监控框架扩展至macOS桌面端诱导运行并调用AVFoundation静默截屏拍照与搜刮钥匙串案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "亚太地区（中国香港及周边跨平台目标）"
date: "2024-05"
hop: "Hop-102B"
ui_self_check: "受害者在Mac（含开启Rosetta 2的Apple Silicon机型）上受水坑或社工链接诱导运行伪装程序后，模块化LightSpy框架从同源C2拉取10余款监控插件，调用苹果原生AVFoundation接口定时抓拍摄像头照片、录制桌面屏幕并导出钥匙串与即时通讯聊天库。"
---

# [APT] LightSpy跨平台监控框架扩展至macOS桌面端诱导运行并调用AVFoundation静默截屏拍照与搜刮钥匙串案

## 0. §四.4 界面诱骗一句话自检
> 受害者在Mac（含开启Rosetta 2的Apple Silicon机型）上受水坑或社工链接诱导运行伪装程序后，模块化LightSpy框架从同源C2拉取10余款监控插件，调用苹果原生AVFoundation接口定时抓拍摄像头照片、录制桌面屏幕并导出钥匙串与即时通讯聊天库。

## 1. 事件摘要与核心载体
ThreatFabric与Huntress威胁研究团队深度揭露知名跨平台监控框架`LightSpy`（原以为仅针对iOS与Android/WyrmSpy）针对macOS桌面端开发的完整模块化植入物：攻击者复用与移动端完全一致的C2基础设施诱导Mac用户（兼容Intel架构及启用Rosetta 2的M系列芯片Mac）运行初始加载器；核心框架拉取十余个专用动态监控插件，直接调用苹果内置`AVFoundation`多媒体框架（利用`AVCaptureStillImage`调取前置摄像头拍照、`AVCaptureScreen`执行指定时长桌面屏幕录制与截屏），触发或绕过TCC多媒体隐私提示后全量搜刮macOS Keychain凭据、浏览器历史、Wi-Fi记录及微信、QQ、Telegram本地数据库。

## 2. 端侧交互行为链（4 阶段）
1. 通过区域定向水坑或社工诱饵诱导Mac用户（含Rosetta 2转译环境）执行LightSpy桌面端初始Mach-O加载器 → 2. 连接跨平台统一C2服务器拉取配置文件与10余个功能各异的macOS原生监控插件动态库 → 3. 调用macOS内置`AVFoundation`框架（`AVCaptureScreen`与`AVCaptureStillImage`）及音频接口实施定时屏幕录制、截屏、摄像头偷拍与环境录音 → 4. 批量提取Keychain钥匙串凭据及Telegram、微信等桌面通讯软件本地数据库分块加密回传

## 3. 权威披露原话与界面诱骗信号
> ThreatFabric与MITRE ATT&CK分析证实，跨平台监控框架LightSpy不仅覆盖iOS与Android，还专门部署macOS桌面植入物，调用苹果内置AVFoundation框架的AVCaptureStillImage与AVCaptureScreen接口采集摄像头画面、录制用户屏幕并窃取钥匙串与社交软件数据。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层识别未经公证的x86_64/Rosetta 2转译进程从用户可写目录动态加载多枚插件dylib并连续调用`AVCaptureScreenInput`录屏、`AVCaptureDevice`摄像头抓拍与Keychain读取的模块化间谍行为特征。

## 5. 权威一手信源
- [LightSpy: Modular Surveillance Implant for macOS Technical Analysis - ThreatFabric](https://www.threatfabric.com/blogs/lightspy-implant-for-macos)
