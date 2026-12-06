---
title: "[事件] Acecard与Pletor木马伪装视频解码器循环重弹设备管理器激活框并叠加全屏网页绑卡锁机案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "澳大利亚与欧洲及俄语区"
date: "2016-06"
hop: "Hop-87A"
ui_self_check: "受害者安装伪装视频解码器的应用后屏幕不断重弹系统设备管理器激活请求，确认授权后前置摄像头静默拍照且所有窗口被全屏HTML绑卡或勒索覆盖层彻底遮挡。"
---

# [事件] Acecard与Pletor木马伪装视频解码器循环重弹设备管理器激活框并叠加全屏网页绑卡锁机案

## 0. §四.4 界面诱骗一句话自检
> 受害者安装伪装视频解码器的应用后屏幕不断重弹系统设备管理器激活请求，确认授权后前置摄像头静默拍照且所有窗口被全屏HTML绑卡或勒索覆盖层彻底遮挡。

## 1. 事件摘要与核心载体
卡巴斯基披露Acecard银行木马及其同源勒索分支Pletor伪装成在线视频解码插件诱骗安装，首次运行即循环请求激活BIND_DEVICE_ADMIN设备管理器权限（拒绝则立即重弹）；获权后采集通话记录与浏览历史并调用前置摄像头抓拍机主照片，随后在所有系统窗口顶层叠加不可绕过的HTML钓鱼绑卡层（覆盖30余家银行及Play商店）或勒索锁屏页。

## 2. 端侧交互行为链（4 阶段）
1. 网页伪装在线视频播放缺少专用解码器插件诱导用户下载安装伪装安卓包 → 2. 启动后高频重弹系统BIND_DEVICE_ADMIN激活界面直至用户被迫点击激活 → 3. 后台窃取通话清单与浏览记录并静默调用前置摄像头拍摄受害者面部照片强化恐吓 → 4. 在全局窗口顶层覆盖不可关闭的HTML金融绑卡覆盖层或展示隐私照片实施锁机敲诈

## 3. 权威披露原话与界面诱骗信号
> Once run, the Trojan requests device administrator rights, collects the list of calls and visited sites, takes a picture with the device camera, and blocks the device by overlaying all windows with an HTML file.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR识别视频插件类应用强制循环拉起BIND_DEVICE_ADMIN激活窗、静默抓拍前置相机并创建全局顶层HTML遮罩窗口的复合恶意序列。

## 5. 权威一手信源
- [KSN Report: Acecard and Pletor Mobile Banking and Ransomware Analysis](https://securelist.com/ksn-report-mobile-ransomware-in-2014-2016/75183/)
