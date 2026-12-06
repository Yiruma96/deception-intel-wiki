---
title: "[事件] PhoneSpy伪装韩国瑜伽教学与影视相册应用诱导授予通知与音视频权限监控逾千名公民案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "韩国"
date: "2021-11"
hop: "Hop-87A"
ui_self_check: "韩国受害者通过网页重定向下载伪装成瑜伽课程、电视直播或相册浏览的安卓应用，批准相机、麦克风、短信与通知权限并登录社交账号后遭全天候静默监控。"
---

# [事件] PhoneSpy伪装韩国瑜伽教学与影视相册应用诱导授予通知与音视频权限监控逾千名公民案

## 0. §四.4 界面诱骗一句话自检
> 韩国受害者通过网页重定向下载伪装成瑜伽课程、电视直播或相册浏览的安卓应用，批准相机、麦克风、短信与通知权限并登录社交账号后遭全天候静默监控。

## 1. 事件摘要与核心载体
Zimperium披露针对韩国居民的PhoneSpy间谍活动无需利用任何系统漏洞，而是将23款监控木马伪装成学瑜伽、看电视直播与高清相册等日常安卓应用通过网页重定向诱导侧载；用户在启动首屏批准摄像头、录音、通讯录、短信与后台权限后，应用弹出高仿Kakao与Facebook登录页窃取凭据并隐藏桌面图标长期回传音视频隐私。

## 2. 端侧交互行为链（4 阶段）
1. 借网页流量重定向与社交诱导分发伪装成瑜伽教学、视频流媒体与相册管理的安卓包 → 2. 首次启动在首屏连续弹出系统运行时授权框诱导批准相机、麦克风、定位与短信权限 → 3. 叠加高仿韩国主流社交应用登录页面套取账号密码后隐藏自身启动器桌面图标 → 4. 后台静默执行前后置摄像头拍照录像、实时环境拾音、短信拦截与企业通讯窃密

## 3. 权威披露原话与界面诱骗信号
> PhoneSpy hides in plain sight, disguising itself as a regular application with purposes ranging from learning Yoga to watching TV and videos, requesting extensive permissions on installation to steal messages, images, and remotely control over a thousand South Korean Android phones.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR + page-tagger拦截健身影音类侧载应用一次性索取全套音视频短信权限并在授权后弹出第三方社交登录钓鱼页及隐藏桌面图标的行为。

## 5. 权威一手信源
- [PhoneSpy: The App-Based Cyberattack Snooping South Korean Citizens](https://zimperium.com/blog/phonespy-the-app-based-cyberattack-snooping-south-korean-citizens)
