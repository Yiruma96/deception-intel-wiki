---
title: "[事件] Goldoson恶意第三方组件潜伏六十款官方商店工具借首屏协议弹窗诱导位置与连接权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "韩国与全球"
date: "2023-04"
hop: "Hop-83B"
ui_self_check: "受害者在首次启动从官方应用商店下载的播放器与账单管理等六十余款实用工具首屏界面时，被捆绑的用户服务协议与提供周边服务及基础功能需授权的运行时弹窗话术误导，授予了精确定位、周边蓝牙无线连接及应用列表查询高危权限。"
---

# [事件] Goldoson恶意第三方组件潜伏六十款官方商店工具借首屏协议弹窗诱导位置与连接权限案

## 0. §四.4 界面诱骗一句话自检
> 受害者在首次启动从官方应用商店下载的播放器与账单管理等六十余款实用工具首屏界面时，被捆绑的用户服务协议与提供周边服务及基础功能需授权的运行时弹窗话术误导，授予了精确定位、周边蓝牙无线连接及应用列表查询高危权限。

## 1. 事件摘要与核心载体
恶意组件Goldoson潜伏六十余款官方商店实用工具，借首屏服务协议与定制弹窗诱导授予位置及通知连接权限，静默搜刮已安装应用列表与周边设备定位数据。

## 2. 端侧交互行为链（4 阶段）
1. 开发者在六十余款官方商店实用工具中集成混淆第三方组件 → 2. 应用首屏弹出服务条款与运行时授权框诱导开启位置与连接权限 → 3. 远程下发配置参数周期性采集已安装应用列表与周边无线蓝牙信标 → 4. 后台隐藏加载网页执行静默广告点击并加密回传用户轨迹数据

## 3. 权威披露原话与界面诱骗信号
> If user allows the location permission, the app can access not only GPS data but also Wi-Fi and Bluetooth device information nearby.

## 4. 3B Agent 端侧防御与检测要点
安全智能体需校验第三方广告组件权限声明与主应用业务的一致性，拦截后台高频采集应用列表与信标定位的行为。

## 5. 权威一手信源
- [Goldoson: Privacy-invasive and Clicker Android Adware found in popular apps in South Korea - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/goldoson-privacy-invasive-and-clicker-android-adware-found-in-popular-apps-in-south-korea/)
