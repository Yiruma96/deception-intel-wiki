---
title: "[事件] xHelper顽固侧载投放器借网页跳转伪造应用下载页诱导开启未知来源并常驻通知栏弹广告案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-10"
hop: "Hop-85A"
ui_self_check: "受害者浏览网页时被重定向至伪造第三方游戏与加速工具下载站，按页面提示开启允许未知来源侧载后通知栏常驻无法滑除的虚假清理与装包卡片。"
---

# [事件] xHelper顽固侧载投放器借网页跳转伪造应用下载页诱导开启未知来源并常驻通知栏弹广告案

## 0. §四.4 界面诱骗一句话自检
> 受害者浏览网页时被重定向至伪造第三方游戏与加速工具下载站，按页面提示开启允许未知来源侧载后通知栏常驻无法滑除的虚假清理与装包卡片。

## 1. 事件摘要与核心载体
xHelper安卓顽固投放木马在半年内感染超4.5万台设备（日均新增131台），通过恶意网页重定向将用户引流至伪造热门游戏与手机清理工具下载页，诱导开启未知来源安装权限完成侧载；一旦运行即注册前台常驻通知服务隐藏桌面图标，持续在系统通知栏推送伪装应用推荐与解锁弹窗，甚至在手动卸载后自动重装开启未知来源设置。

## 2. 端侧交互行为链（4 阶段）
1. 网页广告重定向跳转至伪造热门游戏与手机清理加速工具的第三方下载落地页 → 2. 页面引导用户在系统安全设置开启允许安装未知来源应用并完成侧载启动 → 3. 木马释放隐蔽组件隐藏桌面图标并在系统通知栏驻留高优先级常驻服务卡片 → 4. 锁屏解锁与通知栏高频弹出虚假清理与广告链接诱导二次下载其他恶意载荷

## 3. 权威披露原话与界面诱骗信号
> Dubbed Xhelper, the malware has already infected more than 45,000 Android devices in just the last six months and is being spread by web redirects that prompt users to download third-party Android apps.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别网页重定向侧载诱导落地页，并通过SG + HSDR阻断无桌面图标后台服务常驻系统通知栏及篡改未知来源安装开关的行为。

## 5. 权威一手信源
- [Android/Trojan.Dropper.xHelper Threat Alert](https://www.malwarebytes.com/blog/detections/android-trojan-dropper-xhelper)
- [Mysterious malware that re-installs itself infected over 45,000 Android Phones](https://thehackernews.com/2019/10/remove-xhelper-android-malware.html)
