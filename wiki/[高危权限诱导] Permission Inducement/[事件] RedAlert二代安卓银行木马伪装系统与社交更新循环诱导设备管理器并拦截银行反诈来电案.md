---
title: "[事件] RedAlert二代安卓银行木马伪装系统与社交更新循环诱导设备管理器并拦截银行反诈来电案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与全球"
date: "2017-09"
hop: "Hop-83A"
ui_self_check: "受害者在运行伪装为安卓系统更新或主流社交软件更新包的首屏界面时，被完成关键组件升级的循环弹窗诱导，点击激活了设备管理器与悬浮窗叠加权限。"
---

# [事件] RedAlert二代安卓银行木马伪装系统与社交更新循环诱导设备管理器并拦截银行反诈来电案

## 0. §四.4 界面诱骗一句话自检
> 受害者在运行伪装为安卓系统更新或主流社交软件更新包的首屏界面时，被完成关键组件升级的循环弹窗诱导，点击激活了设备管理器与悬浮窗叠加权限。

## 1. 事件摘要与核心载体
RedAlert二代伪装系统与社交软件更新传播，诱导激活设备管理器与悬浮窗权限防卸载驻留，对六十余款金融社交应用叠加钓鱼层并自动挂断银行反欺诈来电。

## 2. 端侧交互行为链（4 阶段）
1. 第三方渠道分发伪装安卓系统更新或社交工具的木马安装包 → 2. 首屏弹窗诱导授予设备管理器与系统悬浮窗等驻留控制权限 → 3. 轮询前台任务针对六十余款银行与社交应用精准弹出钓鱼登录层 → 4. 劫持短信验证码并自动阻断银行反欺诈部门打入的异常核实电话

## 3. 权威披露原话与界面诱骗信号
> Red Alert actors are regularly adding new functionality, such as blocking and logging incoming calls of banks (see image below), which could affect the process of fraud operation departments at financials that are calling users on their infected Android phone regarding potential malicious activity.

## 4. 3B Agent 端侧防御与检测要点
联合审计未知来源应用的设备管理器激活请求、前台覆盖层绘制及针对银行客服号段的来电自动挂断行为。

## 5. 权威一手信源
- [ThreatFabric: New Android trojan targeting over 60 banks and social apps](https://www.threatfabric.com/blogs/new_android_trojan_targeting_over_60_banks_and_social_apps)
- [Zscaler ThreatLabZ: Android Banker malware goes social](https://www.zscaler.com/blogs/security-research/android-banker-malware-goes-social)
