---
title: "[事件] OSX.FruitFly设置无界面隐藏属性潜伏十余年静默调用摄像头抓拍与屏幕录制合成键鼠案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "北美与全球"
date: "2017-01"
hop: "Hop-86A"
ui_self_check: "受害者运行诱饵程序后Dock程序坞无任何图标显示，但在回到电脑前活动时摄像头指示灯偶发闪烁且后台静默执行屏幕截图与合成键鼠点击。"
---

# [事件] OSX.FruitFly设置无界面隐藏属性潜伏十余年静默调用摄像头抓拍与屏幕录制合成键鼠案

## 0. §四.4 界面诱骗一句话自检
> 受害者运行诱饵程序后Dock程序坞无任何图标显示，但在回到电脑前活动时摄像头指示灯偶发闪烁且后台静默执行屏幕截图与合成键鼠点击。

## 1. 事件摘要与核心载体
潜伏十余年的macOS监控木马OSX.FruitFly（Quimitchin）经诱骗下载执行后，写入用户态LaunchAgents并以NSUIElement无界面模式隐藏Dock图标驻留，内置图像与硬件控制组件在监测到用户活跃时静默调用摄像头抓拍人脸环境、高频截取屏幕快照，并支持远程注入CGEvent合成鼠标移动点击与键盘输入操控桌面界面。

## 2. 端侧交互行为链（4 阶段）
1. 通过诱骗下载落地运行混淆Perl主脚本并在用户LaunchAgents目录注册自启动项 → 2. 释放内嵌Mach-O辅助程序并以NSUIElement隐藏属性运行确保Dock栏无可见图标 → 3. 监测用户键鼠空闲唤醒状态并在目标回到屏幕前时调用摄像头抓拍与静默截屏 → 4. 接收远控指令读取光标位置并通过底层事件接口注入合成键鼠点击控制宿主界面

## 3. 权威披露原话与界面诱骗信号
> The script also includes some code for taking screen captures via shell commands, and this component appears to be intended to provide a kind of rudimentary remote control functionality.

## 4. 3B Agent 端侧防御与检测要点
依托macOS TCC摄像头、屏幕录制与辅助功能授权审计结合HSDR拦截隐藏NSUIElement后台进程发起的音视频采集与CGEvent合成键鼠注入。

## 5. 权威一手信源
- [New Mac backdoor using antiquated code: OSX.FruitFly](https://www.malwarebytes.com/blog/news/2017/01/new-mac-backdoor-using-antiquated-code)
- [Mac Malware of 2017 Comprehensive Technical Review](https://objective-see.org/blog/blog_0x25.html)
