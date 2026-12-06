---
title: "[事件] MysteryBot安卓银行木马伪装Flash安装包诱导使用情况访问权限与设备管理器劫持网银案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与澳洲及美洲"
date: "2018-06"
hop: "Hop-83A"
ui_self_check: "受害者在打开伪装成Flash播放器的恶意应用后，被系统跳转的有权查看使用情况的应用设置页及插件配置话术诱导，手动开启了PACKAGE_USAGE_STATS使用情况访问权限并授予设备管理器与无障碍特权。"
---

# [事件] MysteryBot安卓银行木马伪装Flash安装包诱导使用情况访问权限与设备管理器劫持网银案

## 0. §四.4 界面诱骗一句话自检
> 受害者在打开伪装成Flash播放器的恶意应用后，被系统跳转的有权查看使用情况的应用设置页及插件配置话术诱导，手动开启了PACKAGE_USAGE_STATS使用情况访问权限并授予设备管理器与无障碍特权。

## 1. 事件摘要与核心载体
MysteryBot伪装播放插件绕过新版安卓限制，诱导开启使用情况访问权限与设备管理器特权，实时识别前台网银包名以精准叠加钓鱼层并按屏幕坐标记录按键。

## 2. 端侧交互行为链（4 阶段）
1. 伪装Flash播放器诱骗用户侧载安装并启动恶意安卓应用 → 2. 跳转系统设置页诱导开启PACKAGE_USAGE_STATS使用情况访问及无障碍与设备管理器权限 → 3. 调用使用统计接口每秒轮询识别当前处于前台的手机银行包名 → 4. 精准触发网银钓鱼覆盖层并布设零像素透明视图按坐标窃取键盘输入

## 3. 权威披露原话与界面诱骗信号
> A new technique has been conceived and is currently being used, it abuses the Android PACKAGE_USAGE_STATS permission (commonly named Usage Access permission).

## 4. 3B Agent 端侧防御与检测要点
监控非系统管理工具利用使用情况访问权限高频轮询顶层网银包名并同步创建零尺寸触屏监听悬浮窗的行为。

## 5. 权威一手信源
- [ThreatFabric: MysteryBot; a new Android banking Trojan ready for Android 7 and 8](https://www.threatfabric.com/blogs/mysterybot__a_new_android_banking_trojan_ready_for_android_7_and_8)
