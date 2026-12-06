---
title: "[事件] Coper哥伦比亚银行木马伪装官方安全认证二维码工具分步引导绕过防护与开启无障碍权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "哥伦比亚"
date: "2021-07"
hop: "Hop-83B"
ui_self_check: "受害者在打开伪装哥伦比亚官方网银与二维码安全认证工具的引导界面时，被同步账户安全证书需忽略系统误报并启用缓存插件辅助功能的分步图文话术诱导，手动关闭了应用安全扫描并授予了无障碍服务、通知管理与设备管理员权限。"
---

# [事件] Coper哥伦比亚银行木马伪装官方安全认证二维码工具分步引导绕过防护与开启无障碍权限案

## 0. §四.4 界面诱骗一句话自检
> 受害者在打开伪装哥伦比亚官方网银与二维码安全认证工具的引导界面时，被同步账户安全证书需忽略系统误报并启用缓存插件辅助功能的分步图文话术诱导，手动关闭了应用安全扫描并授予了无障碍服务、通知管理与设备管理员权限。

## 1. 事件摘要与核心载体
哥伦比亚银行木马Coper伪装官方网银与安全二维码工具，分步诱导关闭系统防护并开启无障碍与设备管理员权限，锁定卸载入口并实施远程网银盗转。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼短信传播伪装哥伦比亚主流银行与二维码工具的投递器应用 → 2. 分步引导受害者忽略并关闭系统安全保护且释放齿轮图标缓存插件 → 3. 诱导授予无障碍服务、通知读取及电池优化白名单并自授设备管理员 → 4. 隐藏图标阻断手动卸载并弹出动态钓鱼层配合屏幕监控实施盗转

## 3. 权威披露原话与界面诱骗信号
> It tries to disable Google Play Protect, built-in malware protection in the operating system; it also tries to allow installing apps from unknown sources and to install and run the main malicious module, providing it with access to the Accessibility Services.

## 4. 3B Agent 端侧防御与检测要点
检测智能体应识别引导关闭系统安全扫描并同步索取无障碍与设备管理员权限的分步诱导链，强制恢复卸载入口。

## 5. 权威一手信源
- [The Coper - a new Android banking trojan targeting Colombian users - Doctor Web](https://news.drweb.com/show/?i=14259)
- [Joker, Facestealer and Coper banking malwares on Google Play store - Zscaler](https://www.zscaler.com/blogs/security-research/joker-facestealer-and-coper-banking-malwares-google-play-store)
