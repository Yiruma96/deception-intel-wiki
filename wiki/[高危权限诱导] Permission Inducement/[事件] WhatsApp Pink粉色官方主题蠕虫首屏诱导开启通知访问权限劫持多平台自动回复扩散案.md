---
title: "[事件] WhatsApp Pink粉色官方主题蠕虫首屏诱导开启通知访问权限劫持多平台自动回复扩散案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度与全球"
date: "2021-04"
hop: "Hop-85A"
ui_self_check: "受害者点击群聊链接安装伪装成粉色新版主题的WhatsApp Pink应用，首屏强制引导开启通知使用权后桌面图标立即消失并向多款聊天软件群发蠕虫链接。"
---

# [事件] WhatsApp Pink粉色官方主题蠕虫首屏诱导开启通知访问权限劫持多平台自动回复扩散案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击群聊链接安装伪装成粉色新版主题的WhatsApp Pink应用，首屏强制引导开启通知使用权后桌面图标立即消失并向多款聊天软件群发蠕虫链接。

## 1. 事件摘要与核心载体
WhatsApp Pink（Android/Spams.V）借社交群组病毒式传播“官方粉色主题更新”下载链接，用户安装并点击图标后应用不索取未知来源安装权，而是直接弹出提示强制要求开启系统通知访问权限（NotificationListenerService），获批后谎称未安装并隐藏自身图标，实时监听WhatsApp、Signal、Telegram与Viber通知自动快捷回复恶意链接。

## 2. 端侧交互行为链（4 阶段）
1. 即时通讯群聊传播宣称解锁官方粉色界面主题的安卓安装包下载链接 → 2. 首次点击启动即强制跳转系统通知使用权设置页诱导开启通知访问开关 → 3. 获权后隐藏桌面图标使受害者误以为安装失败或已自动卸载 → 4. 通过NotificationListenerService捕获多平台来信通知并自动调用快捷回复扩散链接

## 3. 权威披露原话与界面诱骗信号
> However, the malware does request the permission to access the user's notifications. Once the installation process is completed and the user clicks on WhatsApp Pink, the app hides itself, claiming that it was never even installed.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR + page-tagger拦截第三方美化插件索取BIND_NOTIFICATION_LISTENER_SERVICE并随后隐藏启动图标、高频触发通知RemoteInput自动回复的蠕虫行为。

## 5. 权威一手信源
- [WhatsApp in pink? Watch out for this fake update](https://www.welivesecurity.com/2021/04/20/whatsapp-pink-watch-out-fake-update/)
