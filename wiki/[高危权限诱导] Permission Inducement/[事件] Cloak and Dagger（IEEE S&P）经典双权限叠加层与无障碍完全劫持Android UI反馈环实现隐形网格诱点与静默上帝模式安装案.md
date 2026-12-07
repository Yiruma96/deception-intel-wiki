---
title: "[事件] Cloak and Dagger（IEEE S&P）经典双权限叠加层与无障碍完全劫持Android UI反馈环实现隐形网格诱点与静默上帝模式安装案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-05"
hop: "Hop-126A"
ui_self_check: "恶意应用只需组合SYSTEM_ALERT_WINDOW悬浮窗与BIND_ACCESSIBILITY_SERVICE无障碍两项权限，即可通过隐形网格与上下文遮罩诱骗用户盲点授权，进而静默安装全权限“上帝模式”应用、窃取Google Authenticator 2FA并在熄屏下注入PIN解锁操控手机。"
---

# [事件] Cloak and Dagger（IEEE S&P）经典双权限叠加层与无障碍完全劫持Android UI反馈环实现隐形网格诱点与静默上帝模式安装案

## 0. §四.4 界面诱骗一句话自检
> 恶意应用只需组合SYSTEM_ALERT_WINDOW悬浮窗与BIND_ACCESSIBILITY_SERVICE无障碍两项权限，即可通过隐形网格与上下文遮罩诱骗用户盲点授权，进而静默安装全权限“上帝模式”应用、窃取Google Authenticator 2FA并在熄屏下注入PIN解锁操控手机。

## 1. 事件摘要与核心载体
加州大学圣巴巴拉分校与佐治亚理工学院在IEEE Symposium on Security and Privacy（S&P 2017，获杰出实践论文奖）及Black Hat USA发表里程碑式研究《Cloak and Dagger: From Two Permissions to Complete Control of the UI Feedback Loop》：系统揭示仅凭SYSTEM_ALERT_WINDOW（悬浮窗绘制）与BIND_ACCESSIBILITY_SERVICE（无障碍服务）两项非漏洞特性组合，即可完全劫持Android人机交互反馈环——利用隐形网格（Invisible Grid）与上下文遮罩点击劫持诱骗用户盲点开启无障碍权限，随后无约束记录全部按键（含密码与锁屏PIN）、窃取短信与Google Authenticator等2FA令牌、在保持屏幕关闭状态下自动注入PIN解锁设备执行任意操作，以及静默安装拥有全套权限的“上帝模式（God-mode）”应用。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用借常规界面伪装获取SYSTEM_ALERT_WINDOW悬浮窗权限（早期Play商店应用自动授予） → 2. 在系统无障碍授权页上方叠加隐形网格与误导性上下文诱饵窗，诱导受害者完成点击盲授BIND_ACCESSIBILITY_SERVICE → 3. 拿到无障碍权限后接管整机UI反馈环，记录全量密码/PIN并窃取SMS与Google Authenticator双因素验证码 → 4. 进一步在熄屏状态下自动注入PIN解锁设备执行隐蔽操作，或静默安装具备全量权限的“上帝模式”应用

## 3. 权威披露核心信号与界面诱骗机制
> Cloak and Dagger奠定了Android双权限（悬浮窗+无障碍）劫持UI反馈环的经典攻击范式，促成Google后续禁止普通权限窗被悬浮窗覆盖并在Settings层收紧特殊权限隔离。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需强制禁用任何非系统悬浮窗覆盖系统设置（Settings）及所有特殊权限授权页，并对同时持有SYSTEM_ALERT_WINDOW与BIND_ACCESSIBILITY_SERVICE的应用实施一级高危审计。

## 5. 权威一手信源
- [Cloak and Dagger: From Two Permissions to Complete Control of the UI Feedback Loop - IEEE S&P / Project Site](https://cloak-and-dagger.org/)
