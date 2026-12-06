---
title: "[事件] Oscorp与UBEL银行木马伪装客户安全防护与播放器采用悬浮弹窗诱导开启无障碍与设备管理器"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与全球"
date: "2021-10"
hop: "Hop-81A"
ui_self_check: "受害者侧载伪装成银行客户保护组件或媒体播放器的应用后，在系统级悬浮窗强制弹出的L2伪系统服务授权提示下点击开启无障碍服务与设备管理器权限。"
---

# [事件] Oscorp与UBEL银行木马伪装客户安全防护与播放器采用悬浮弹窗诱导开启无障碍与设备管理器

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载伪装成银行客户保护组件或媒体播放器的应用后，在系统级悬浮窗强制弹出的L2伪系统服务授权提示下点击开启无障碍服务与设备管理器权限。

## 1. 事件摘要与核心载体
银行木马Oscorp与UBEL伪装安全防护与播放器安装包，用悬浮窗叠加无障碍L2弹窗诱导开启无障碍与设备管理器权限，建立实时控屏通道盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼短信或网页诱导下载伪装成客户保护服务或播放器的安卓安装包 → 2. 借助悬浮窗弹出无障碍L2伪系统服务必装提示迫使用户开启无障碍服务 → 3. 利用无障碍手势自动同意忽略电池优化并诱导激活BIND_DEVICE_ADMIN防卸载 → 4. 隐藏图标并通过WebRTC反向控屏配合冒充银行客服来电在原机完成盗刷

## 3. 权威披露原话与界面诱骗信号
> During the installation phase, OSCORP utilizes this permission to prompt the user to accept the Accessibility permission.

## 4. 3B Agent 端侧防御与检测要点
检测安装初期利用悬浮窗强制跳转无障碍设置并随即发起WebRTC控屏与设备管理器激活的链路。

## 5. 权威一手信源
- [A Variant Of OSCORP Masquerades As Flash Player App Targeting Global Users - Cyble](https://cyble.com/blog/a-variant-of-oscorp-masquerades-as-flash-player-app-targeting-global-users/)
- [Oscorp evolves into UBEL: an Android malware spreading across the globe | Cleafy Labs](https://www.cleafy.com/cleafy-labs/ubel-oscorp-evolution)
