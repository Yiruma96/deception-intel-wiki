---
title: "[事件] GhostX商业木马生态与新版GhostBat融合幽灵覆盖层及NotificationListenerService双通道窃取银行PIN与OTP案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度与亚太金融市场"
date: "2026-10"
hop: "Hop-104A"
ui_self_check: "受害者从伪造政务或民生服务渠道安装授权版GhostX生态木马并开启无障碍与通知使用权后，每当在手机银行输入PIN码即触发无感幽灵覆盖层（Ghost Overlay）截获按键，同时后台通知监听服务静默截留其他应用弹出的动态验证码。"
---

# [事件] GhostX商业木马生态与新版GhostBat融合幽灵覆盖层及NotificationListenerService双通道窃取银行PIN与OTP案

## 0. §四.4 界面诱骗一句话自检
> 受害者从伪造政务或民生服务渠道安装授权版GhostX生态木马并开启无障碍与通知使用权后，每当在手机银行输入PIN码即触发无感幽灵覆盖层（Ghost Overlay）截获按键，同时后台通知监听服务静默截留其他应用弹出的动态验证码。

## 1. 事件摘要与核心载体
Cyble研究团队揭露以商业许可证模式对外分发定制载荷的`GhostX`移动犯罪生态及其核心载荷`GhostBat RAT`的重大权限架构升级：早期GhostBat版本并不具备无障碍劫持能力，而最新迭代全面引入Android无障碍服务（Accessibility Service）与通知监听服务（`NotificationListenerService`）双特权协同机制；受害者受伪装服务应用引导开启两项权限后，无障碍模块持续监控前台焦点包名、精准识别银行交易PIN码输入上下文并挂载低感知“幽灵覆盖层（Ghost Overlay）”与定向按键捕获器窃取支付口令，而部分变种同步注册通知监听器拦截跨应用弹出的双因素OTP与交易提醒。

## 2. 端侧交互行为链（4 阶段）
1. 依托GhostX商业犯罪套件按客户需求生成伪装政务账单或公共服务的定制化Android侧载包 → 2. 首屏弹出初始化引导界面，诱导受害者依次开启无障碍服务与`NotificationListenerService`通知监听权限 → 3. 枚举全机已装应用匹配目标银行列表，识别前台进入PIN码输入语境时动态激活Ghost Overlay幽灵覆盖层捕获口令 → 4. 通知监听模块并行捕获短信及第三方认证应用弹出的状态栏OTP验证码，拼合完整凭据链实施盗刷

## 3. 权威披露原话与界面诱骗信号
> Cyble对GhostX生态的技术剖析证实，新一代GhostBat RAT全面引入此前版本缺失的无障碍服务滥用能力，结合Ghost Overlay与定向PIN输入捕获窃取支付密码，并在特定变种中同步注册通知监听服务（notification-listener service）窃取跨应用OTP。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层将同时声明`BIND_ACCESSIBILITY_SERVICE`与`BIND_NOTIFICATION_LISTENER_SERVICE`且包含前台包名轮询与PIN输入上下文监听逻辑的非系统侧载包直接纳入银行木马高危熔断库。

## 5. 权威一手信源
- [The GhostX Ecosystem: GhostBat RAT Introducing Accessibility Ghost Overlay & Notification-Listener OTP Theft - Cyble](https://cyble.com/blog/ghostx-forged-in-transit-licensed-to-deceive/)
