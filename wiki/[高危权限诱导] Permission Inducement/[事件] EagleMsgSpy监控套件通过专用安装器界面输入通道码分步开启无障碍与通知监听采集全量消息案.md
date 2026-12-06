---
title: "[事件] EagleMsgSpy监控套件通过专用安装器界面输入通道码分步开启无障碍与通知监听采集全量消息案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "亚太"
date: "2024-12"
hop: "Hop-87B"
ui_self_check: "操作员或受诱导机主在解锁手机上打开专用安装器界面输入账户通道号，依次点击向导按钮部署无图标后台模块并手动勾选无障碍、通知监听与录屏权限。"
---

# [事件] EagleMsgSpy监控套件通过专用安装器界面输入通道码分步开启无障碍与通知监听采集全量消息案

## 0. §四.4 界面诱骗一句话自检
> 操作员或受诱导机主在解锁手机上打开专用安装器界面输入账户通道号，依次点击向导按钮部署无图标后台模块并手动勾选无障碍、通知监听与录屏权限。

## 1. 事件摘要与核心载体
Lookout披露至少自2017年持续演进的安卓监控软件EagleMsgSpy：其采用独立图形化安装向导（Installer）与无界面监控核心（Headless Module）分离架构，在安装器面板提示输入专属channel通道码，并提供一键跳转勾选列表分步引导开启NotificationListenerService、AccessibilityService与屏幕截图录屏权限，部署完成后卸载外层安装器仅留隐藏服务全量抓取微信、QQ、Telegram与WhatsApp消息。

## 2. 端侧交互行为链（4 阶段）
1. 在终端运行图形化安装器面板输入指定channel通道编码释放无图标隐藏监控载荷 → 2. 安装器界面列出权限配置清单分步跳转系统设置开启无障碍服务与通知访问权限 → 3. 进一步授权屏幕截图录制、通话录音、定位与后台电池无限制保活白名单 → 4. 擦除外层安装器痕迹仅留无界面守护模块持续截获五大即时通讯聊天全文加密打包上传

## 3. 权威披露原话与界面诱骗信号
> At launch, the EagleMsgSpy installer presents multiple options for installing, initiating and granting additional permissions to a headless surveillance module that uses Notification Listener and Accessibility Services to collect all messages from QQ, Telegram, Viber, WhatsApp and WeChat.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR检测两阶段分离式安装向导在批量引导授予AccessibilityService与NotificationListenerService后卸载自身仅留无Launcher入口后台包驻留的取证监控模式。

## 5. 权威一手信源
- [Lookout Discovers EagleMsgSpy Android Surveillance Tool](https://www.lookout.com/threat-intelligence/article/eaglemsgspy-chinese-android-surveillanceware)
