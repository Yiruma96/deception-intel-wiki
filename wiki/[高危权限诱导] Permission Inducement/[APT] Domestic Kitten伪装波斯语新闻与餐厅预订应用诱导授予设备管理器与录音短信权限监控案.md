---
title: "[APT] Domestic Kitten伪装波斯语新闻与餐厅预订应用诱导授予设备管理器与录音短信权限监控案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "伊朗与中东"
date: "2021-02"
hop: "Hop-85B"
ui_self_check: "目标用户从电报频道与短信链接下载伪装成时尚杂志、餐厅点餐与反恐新闻的波斯语应用，启动时批准设备管理员与录音短信权限后正常浏览掩护内容。"
---

# [APT] Domestic Kitten伪装波斯语新闻与餐厅预订应用诱导授予设备管理器与录音短信权限监控案

## 0. §四.4 界面诱骗一句话自检
> 目标用户从电报频道与短信链接下载伪装成时尚杂志、餐厅点餐与反恐新闻的波斯语应用，启动时批准设备管理员与录音短信权限后正常浏览掩护内容。

## 1. 事件摘要与核心载体
APT-C-50发起的Domestic Kitten行动在十轮战役中针对逾1200名目标投递重打包FurBall监控软件，伪装成波斯语餐厅外送、安全增强、VIP壁纸及新闻博客应用；受害者启动后按界面提示授予设备管理器、短信读取、麦克风环境录音与通话录音权限，前台正常展示新闻或点餐界面降低戒心，后台静默回传通讯与媒体隐私。

## 2. 端侧交互行为链（4 阶段）
1. 通过Telegram频道、博客与定向短信分发伪装波斯语餐厅点餐与新闻资讯的安装包 → 2. 应用启动弹出系统设备管理器激活请求及短信、通话记录、麦克风录音授权弹窗 → 3. 获权后前台正常渲染餐厅菜单、壁纸或新闻网页作为诱饵界面掩护驻留 → 4. 后台FurBall植入体持续采集双向通话录音、环境拾音、短信列表与外置存储照片回传

## 3. 权威披露原话与界面诱骗信号
> In these campaigns, victims are lured to install a malicious application by multiple vectors, including an Iranian blog site, Telegram channels, and SMS, with capabilities including collecting device identifiers, grabbing SMS messages, surround recording with the device microphone, and call recording.

## 4. 3B Agent 端侧防御与检测要点
利用SG + HSDR + page-tagger检测资讯点餐类重打包应用越权申请BIND_DEVICE_ADMIN与双向通话环境录音的行为组合并阻断未授权回传。

## 5. 权威一手信源
- [Domestic Kitten – An Inside Look at the Iranian Surveillance Operations](https://research.checkpoint.com/2021/domestic-kitten-an-inside-look-at-the-iranian-surveillance-operations/)
