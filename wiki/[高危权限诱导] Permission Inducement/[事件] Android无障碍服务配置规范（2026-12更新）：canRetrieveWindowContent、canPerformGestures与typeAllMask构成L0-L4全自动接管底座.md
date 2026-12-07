---
title: "[事件] Android无障碍服务配置规范（2026-12更新）：canRetrieveWindowContent、canPerformGestures与typeAllMask构成L0-L4全自动接管底座"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-144A"
ui_self_check: "2026年12月更新的Android官方无障碍服务配置文档详述canRetrieveWindowContent=true、canPerformGestures=true与typeAllMask声明如何赋予应用全屏幕节点读取（getSource）与模拟手势点击能力，构成银行木马L0-L4无障碍诱导链的技术核心。"
---

# [事件] Android无障碍服务配置规范（2026-12更新）：canRetrieveWindowContent、canPerformGestures与typeAllMask构成L0-L4全自动接管底座

## 0. §四.4 界面诱骗一句话自检
> 2026年12月更新的Android官方无障碍服务配置文档详述canRetrieveWindowContent=true、canPerformGestures=true与typeAllMask声明如何赋予应用全屏幕节点读取（getSource）与模拟手势点击能力，构成银行木马L0-L4无障碍诱导链的技术核心。

## 1. 事件摘要与核心载体
综合Android Developers于2026年12月1日更新的两份官方指南（《创建无障碍服务》与《创建自己的无障碍服务（视图）》）：应用通过在无障碍配置XML中声明android:canRetrieveWindowContent="true"、android:canPerformGestures="true"及全量事件掩码typeAllMask，并在运行时借AccessibilityServiceInfo与setServiceInfo()动态扩展监听范围，即可在受害者开启无障碍开关后调用getSource()遍览网银、加密钱包与系统设置界面的明文节点，并通过GestureDescription模拟人类点击与滑动。这三项XML高危能力声明与运行时动态提权组合，正是几乎所有Android无障碍银行木马实现自动点选“允许”、自动提权悬浮窗/设备管理器与静默转账的底层底座。

## 2. 端侧交互行为链（4 阶段）
1. 恶意APK在res/xml无障碍配置文件中声明canRetrieveWindowContent=true、canPerformGestures=true与typeAllMask，并伪装为“手机清理/省电优化/反诈守护”诱导用户跳转系统无障碍页 → 2. 受害者在系统设置中开启该服务后，恶意服务立即借AccessibilityEvent监听前台窗口切换并调用getSource()读取敏感输入框与按钮坐标 → 3. 随后通过GestureDescription自动派发点击手势，静默点选系统授权弹窗中的“允许/激活”，级联收割通知监听、悬浮窗、设备管理器与忽略电池优化权限 → 4. 端侧SG与HSDR需对非真正辅具类侧载应用同时声明窗口内容读取与手势注入且在开启后短时内高频触发系统设置自动点击执行拦截

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年12月无障碍服务规范明确canRetrieveWindowContent、canPerformGestures与typeAllMask组合赋予应用全屏节点遍历与模拟手势能力。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在安装前高危标记同时声明canRetrieveWindowContent=true与canPerformGestures=true的非辅具类侧载APK；HSDR需拦截无障碍服务在系统权限授权页或网银确认页注入GestureDescription合成点击。

## 5. 权威一手信源
- [创建无障碍服务 - Android Developers](https://developer.android.com/guide/topics/ui/accessibility/service?hl=zh-cn)
- [创建自己的无障碍服务（视图） | Views - Android Developers](https://developer.android.com/guide/topics/ui/accessibility/views/service?hl=zh-cn)
