---
title: "[APT] StrongPity克隆随机视频交友官网诱骗侧载木马化Telegram客户端监听十七款应用通知与通话录音案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与中东"
date: "2023-01"
hop: "Hop-93A"
ui_self_check: "受害者访问像素级克隆的视频交友平台Shagle钓鱼站下载官方本不存在的安卓版App（实为篡改版Telegram）登录使用并授予通知与通话权限后，手机上十七款主流社交应用的通知消息与双向通话录音被全量窃取。"
---

# [APT] StrongPity克隆随机视频交友官网诱骗侧载木马化Telegram客户端监听十七款应用通知与通话录音案

## 0. §四.4 界面诱骗一句话自检
> 受害者访问像素级克隆的视频交友平台Shagle钓鱼站下载官方本不存在的安卓版App（实为篡改版Telegram）登录使用并授予通知与通话权限后，手机上十七款主流社交应用的通知消息与双向通话录音被全量窃取。

## 1. 事件摘要与核心载体
ESET研究团队披露APT组织StrongPity（又名Promethium / APT-C-41）针对Android终端的精细伪装行动：由于知名随机视频聊天平台Shagle仅有网页版而无官方App，攻击者使用HTTrack完整克隆shagle.com官网并在首页增设安卓APK下载按钮（video.apk）；受害者侧载启动后看到完全可用的Telegram v7.5.0界面并批准通知、短信与麦克风通话权限，后台植入的同源证书后门随即静默采集多达17款通讯社交应用的通知栏内容、双向通话录音、短信及通讯录。

## 2. 端侧交互行为链（4 阶段）
1. 利用HTTrack完整镜像纯网页视频社交平台Shagle官网并伪造官方Android客户端下载入口 → 2. 诱导目标下载安装基于正版Telegram深度篡改的video.apk（复用叙利亚电子政务木马签名证书） → 3. 以正常即时通讯与视频聊天交互诱导用户授予通知访问、麦克风录音、通话状态与短信权限 → 4. 后台后门静默截取17款应用的状态栏通知正文、录制双向语音通话并搜刮通讯录外传

## 3. 权威披露原话与界面诱骗信号
> ESET与MITRE ATT&CK记录显示，StrongPity架设像素级仿冒Shagle网站分发由正版Telegram改装的恶意APK，借真实聊天功能骗取高敏权限后静默录制通话并收集多达17款移动应用的通知栏敏感信息。

## 4. 3B Agent 端侧防御与检测要点
通过page-tagger识别仿冒知名Web服务虚假提供官方未发布APK侧载包的克隆站点，并由SG核验Telegram客户端官方签名阻断重打包植入通知监听模块。

## 5. 权威一手信源
- [StrongPity Espionage Campaign Impersonating Shagle with Trojanized Telegram Android App - ESET](https://www.eset.com/blog/en/research/strongpity-espionage-campaign-targeting-android-users/)
- [MITRE ATT&CK Mobile T1517: PROMETHIUM StrongPity Collecting Notifications from 17 Apps](https://attack.mitre.org/techniques/T1517/)
