---
title: "[事件] Android 13与14受限设置上线后侧载木马内置五步设置导引图诱导点击三点菜单解封无障碍与通知权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-12"
hop: "Hop-89A"
ui_self_check: "受害者侧载伪装工具尝试开启无障碍或通知监听触发系统受限设置灰化拦截弹窗后，应用立即展示五步操作截图诱导进入设置应用信息点击右上角三点图标选择允许受限设置。"
---

# [事件] Android 13与14受限设置上线后侧载木马内置五步设置导引图诱导点击三点菜单解封无障碍与通知权限案

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载伪装工具尝试开启无障碍或通知监听触发系统受限设置灰化拦截弹窗后，应用立即展示五步操作截图诱导进入设置应用信息点击右上角三点图标选择允许受限设置。

## 1. 事件摘要与核心载体
卡巴斯基剖析Android 13与14“受限设置（Restricted Settings）”对非商店侧载应用默认封锁无障碍（Accessibility）与通知访问（Notification access）两大核心权限后的黑产绕过范式：新一代安卓木马除使用会话式Dropper外，普遍在应用内嵌入定制本地化五步图文引导，手把手教受害者进入“设置 → 应用 → 目标应用详情 → 右上角三点菜单 → 点击允许受限设置”手动拆锁。

## 2. 端侧交互行为链（4 阶段）
1. 非官方渠道侧载安卓木马尝试拉起无障碍或通知访问开关时触发系统受限设置阻断框 → 2. 木马前端检测未获授权立即弹出多语言五步动画或截屏导引浮窗 → 3. 诱导用户打开系统设置进入应用列表点开当前伪装应用右上角三点隐藏菜单 → 4. 点击“Allow restricted settings（允许受限设置）”验证锁屏密码解封无障碍与通知监听权限

## 3. 权威披露原话与界面诱骗信号
> Malware developers have already learned to bypass Restricted Settings in Android 13 and 14 for Accessibility and Notification access, guiding users to open Settings > Apps, tap the three dots icon in the upper right corner, and select Allow restricted settings.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别应用内置包含“右上角三点菜单/允许受限设置”视觉元素的拆盾教程页，并由SG + HSDR对刚解封受限设置即索取无障碍与通知监听的侧载包执行实时隔离。

## 5. 权威一手信源
- [Restricted Settings in Android 13 and 14 and How Malware Bypasses Them](https://www.kaspersky.com/blog/android-restricted-settings/49991/)
