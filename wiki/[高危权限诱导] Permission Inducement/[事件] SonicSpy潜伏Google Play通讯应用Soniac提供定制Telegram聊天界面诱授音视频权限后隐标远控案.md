---
title: "[事件] SonicSpy潜伏Google Play通讯应用Soniac提供定制Telegram聊天界面诱授音视频权限后隐标远控案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "中东与全球"
date: "2017-08"
hop: "Hop-93A"
ui_self_check: "用户从Google Play下载名为Soniac的即时通讯应用批准录音、拍照与短信通话权限后，原桌面图标自动消失并弹出二次安装定制版Telegram提示，后台开启七十三项远程监控指令。"
---

# [事件] SonicSpy潜伏Google Play通讯应用Soniac提供定制Telegram聊天界面诱授音视频权限后隐标远控案

## 0. §四.4 界面诱骗一句话自检
> 用户从Google Play下载名为Soniac的即时通讯应用批准录音、拍照与短信通话权限后，原桌面图标自动消失并弹出二次安装定制版Telegram提示，后台开启七十三项远程监控指令。

## 1. 事件摘要与核心载体
Lookout披露累计衍生逾千个样本并成功混入Google Play官方商店（如Soniac等三款通讯应用）的安卓间谍家族SonicSpy：应用基于开源Telegram深度定制以提供真实的即时聊天功能博取目标信任，诱导用户授予麦克风、相机、电话拨打与短信权限；首次运行即抹除自身启动器图标隐藏行踪，连接2222端口C2并从res/raw目录释放名为su.apk的定制版Telegram诱导覆盖安装，支持静默录音、拍照、代拨电话与窃取Wi-Fi及通讯录等73项远控功能。

## 2. 端侧交互行为链（4 阶段）
1. 基于开源Telegram代码封装Soniac等三款即时通讯应用上架Google Play官方商店建立信任 → 2. 借聊天软件常规功能引导用户在安装与启动阶段授予录音、相机、拨号与短信权限 → 3. 首次启动立即隐藏自身桌面图标并释放内置su.apk诱导完成定制通讯端覆盖部署 → 4. 维持动态域名C2长连接执行静默环境录音、摄像头抓拍、外呼拨号等73项远程控制指令

## 3. 权威披露原话与界面诱骗信号
> Lookout技术分析披露，上架Google Play的Soniac表面通过定制版Telegram提供真实消息收发服务以骗取录音拍照与通话短信权限，但首次启动即隐藏桌面图标并释放内置包，向攻击者开放多达73种远程控制指令。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR检测第三方通讯马甲包首次运行即调用setComponentEnabledSetting隐藏桌面图标、从res/raw释放二级APK请求安装并开启后台无界面录音拍照的行为。

## 5. 权威一手信源
- [SonicSpy: Over a Thousand Spyware Apps Discovered Including Soniac on Google Play - Lookout](https://www.lookout.com/threat-intelligence/article/sonicspy-spyware-threat-technical-research)
