---
title: "[事件] GhostCtrl多功能安卓远控伪装热门游戏与通讯软件循环弹窗诱导通知监听与设备管理器案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "以色列与全球"
date: "2017-07"
hop: "Hop-85A"
ui_self_check: "受害者打开伪装成Pokémon GO或WhatsApp的应用包后，屏幕持续重弹设备管理员与通知访问授权框，拒绝点击仍被死循环拉回授权界面。"
---

# [事件] GhostCtrl多功能安卓远控伪装热门游戏与通讯软件循环弹窗诱导通知监听与设备管理器案

## 0. §四.4 界面诱骗一句话自检
> 受害者打开伪装成Pokémon GO或WhatsApp的应用包后，屏幕持续重弹设备管理员与通知访问授权框，拒绝点击仍被死循环拉回授权界面。

## 1. 事件摘要与核心载体
GhostCtrl安卓远控兼锁屏勒索木马伪装成Pokémon GO与WhatsApp等热门应用分发，启动后释放加密载荷并循环弹出系统设备管理器（Device Administrator）与通知监听权限请求，获权后可按远控指令定制虚假状态栏通知与桌面快捷方式、拦截清除指定通知、静默开启后台音视频录制并重置锁屏密码。

## 2. 端侧交互行为链（4 阶段）
1. 捆绑伪装成WhatsApp与Pokémon GO热门客户端诱骗用户下载安装 → 2. 启动外层封装器释放内嵌恶意包并循环弹窗索取设备管理器与通知权限 → 3. 获取系统管理与通知操控权后驻留后台并阻断用户常规卸载路径 → 4. 执行静默环境录音录像、伪造自定义系统通知链接及重置锁屏PIN码勒索

## 3. 权威披露原话与界面诱骗信号
> We've named this Android backdoor GhostCtrl, which can customize the notification and shortcut link, including the style and content, set the accessibility to TRUE and terminate an ongoing phone call.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR识别同名仿冒热门社交游戏客户端循环拉起设备管理器与通知监听授权弹窗的行为并强制熔断进程。

## 5. 权威一手信源
- [Android Backdoor GhostCtrl Can Silently Record Your Audio, Video, and More](https://www.trendmicro.com/zh_hk/research/17/g/android-backdoor-ghostctrl-can-silently-record-your-audio-video-and-more.html)
