---
title: "[事件] Tizi间谍软件伪装健身与系统更新上架Google Play社工骗取越权通话短信权限监控社交聊天案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "非洲与全球"
date: "2017-11"
hop: "Hop-91A"
ui_self_check: "受害者受社交媒体专页推广吸引从Google Play安装健身打卡应用Tizi或系统更新工具并批准远超功能所需的短信、录音与拍照权限后，WhatsApp、Telegram与Skype聊天记录及环境录音被后台窃取。"
---

# [事件] Tizi间谍软件伪装健身与系统更新上架Google Play社工骗取越权通话短信权限监控社交聊天案

## 0. §四.4 界面诱骗一句话自检
> 受害者受社交媒体专页推广吸引从Google Play安装健身打卡应用Tizi或系统更新工具并批准远超功能所需的短信、录音与拍照权限后，WhatsApp、Telegram与Skype聊天记录及环境录音被后台窃取。

## 1. 事件摘要与核心载体
Google Play Protect安全团队披露针对社交媒体用户的社工间谍软件家族Tizi：攻击者专门搭建宣传网站与社交账号引导用户从Google Play及第三方站点安装伪装肯尼亚健身品牌的运动应用（com.dailyworkout.tizi）或伪系统更新包；在首屏诱导用户批准短信、通话记录、麦克风与摄像头等不合理高危权限，并结合旧内核提权漏洞窃取WhatsApp、Viber、Skype聊天数据且无预览画面静默录音拍照。

## 2. 端侧交互行为链（4 阶段）
1. 运营虚假品牌网站与社交媒体贴文诱导目标群体从Google Play或外部链接安装健身与工具应用 → 2. 应用启动时以功能初始化为由诱导用户批准与健身工具无关的短信读写、录音与相机高危权限 → 3. 在未打补丁旧机型上尝试本地提权并在新机型上直接依托已获高敏权限驻留后台 → 4. 窃取主流即时通讯软件私密消息、通讯录与GPS位置并在黑屏无取景框状态下静默录音抓拍

## 3. 权威披露原话与界面诱骗信号
> The Tizi app developer created a website and used social media to encourage installs from Google Play and third-party sites such as com.dailyworkout.tizi, requesting unreasonable permissions to steal sensitive data from social media apps and record ambient audio and pictures without displaying them on screen.

## 4. 3B Agent 端侧防御与检测要点
通过SG + page-tagger开展应用类别—权限最小化审计，对运动健身、手电筒等工具类应用越界索取短信读写与后台静默音视频采集权限实施端侧风险提示与拦截。

## 5. 权威一手信源
- [Tizi: Detecting and Blocking Socially Engineered Spyware on Android - Google Online Security Blog](https://security.googleblog.com/2017/11/tizi-detecting-and-blocking-socially.html)
