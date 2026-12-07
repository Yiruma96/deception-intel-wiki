---
title: "[事件] CERT Polska剖析cifrat移动远控伪装Booking.com分阶段释放io.cifnzm.utility67pu与隐藏FH.svg集齐五类高危权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "波兰与欧洲"
date: "2026-04"
hop: "Hop-117A"
ui_self_check: "受害者下载伪装Booking.com的侧载APK后，应用以分阶段安装器引导释放第二阶段载荷io.cifnzm.utility67pu并解包隐藏FH.svg组件，连贯诱导开启无障碍、设备管理员、通知访问、悬浮窗与屏幕捕获五大高危权限。"
---

# [事件] CERT Polska剖析cifrat移动远控伪装Booking.com分阶段释放io.cifnzm.utility67pu与隐藏FH.svg集齐五类高危权限案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载伪装Booking.com的侧载APK后，应用以分阶段安装器引导释放第二阶段载荷io.cifnzm.utility67pu并解包隐藏FH.svg组件，连贯诱导开启无障碍、设备管理员、通知访问、悬浮窗与屏幕捕获五大高危权限。

## 1. 事件摘要与核心载体
波兰国家计算机应急响应中心（CERT Polska）于2026年4月深度逆向分析新型Android移动远控木马cifrat：攻击者以仿冒Booking.com主题的APK作为第一阶段分阶段安装器（Staged Installer），其AndroidManifest.xml提前声明侧载安装权限并指向伴生包；释放出的第二阶段包io.cifnzm.utility67pu甚至在解包隐藏载荷FH.svg之前，即在清单中暴露了无障碍服务（TscTscbltService）、短信收发、设备管理员、屏幕捕获与摄像头组件，并在侧载完成后连续诱导用户授予无障碍、录屏、通知使用权与悬浮窗等整套端侧接管权限。

## 2. 端侧交互行为链（4 阶段）
1. 借仿冒Booking.com主题的分阶段侧载安装器APK诱骗用户下载并开启未知来源安装权限 → 2. 解包并诱导安装第二阶段载荷io.cifnzm.utility67pu同时暗藏FH.svg后续阶段组件 → 3. 经由应用内引导连续诱骗受害者授予无障碍（TscTscbltService）、通知访问、悬浮窗与录屏权限 → 4. 顺势激活设备管理员、短信与摄像头控制能力实现对受害终端的全维度远程接管

## 3. 权威披露核心信号与界面诱骗机制
> CERT Polska指出侧载安装后若应用连续索取无障碍、屏幕捕获、通知访问与悬浮窗权限即属极高危远控信号，cifrat正是借Booking.com分阶段释放器与隐藏FH.svg载荷完成五类权限收割。

## 4. 3B Agent 端侧防御与检测要点
依托SG静态识别分阶段侧载安装器结构与隐匿资源包（如伪装SVG载荷），并由HSDR对侧载后短时连贯索取无障碍、录屏、通知监听、悬浮窗与设备管理员的五联权限链实施即刻阻断。

## 5. 权威一手信源
- [Analysis of cifrat: could this be an evolution of a mobile RAT? - CERT Polska](https://cert.pl/en/posts/2026/04/cifrat-analysis/)
