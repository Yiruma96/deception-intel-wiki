---
title: "[事件] Black Hat Europe揭露Android商用小程序宿主权限弹窗缺失HIDE_NON_SYSTEM_OVERLAY_WINDOWS致悬浮窗劫持定位等高危权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-12"
hop: "Hop-126A"
ui_self_check: "由于超级App宿主本身持有大量系统权限且无法使用仅限系统应用的HIDE_NON_SYSTEM_OVERLAY_WINDOWS标志保护其小程序授权弹窗，第三方恶意Android应用可借悬浮窗覆盖宿主小程序授权窗骗取精准定位等敏感资源。"
---

# [事件] Black Hat Europe揭露Android商用小程序宿主权限弹窗缺失HIDE_NON_SYSTEM_OVERLAY_WINDOWS致悬浮窗劫持定位等高危权限案

## 0. §四.4 界面诱骗一句话自检
> 由于超级App宿主本身持有大量系统权限且无法使用仅限系统应用的HIDE_NON_SYSTEM_OVERLAY_WINDOWS标志保护其小程序授权弹窗，第三方恶意Android应用可借悬浮窗覆盖宿主小程序授权窗骗取精准定位等敏感资源。

## 1. 事件摘要与核心载体
Black Hat Europe专题研究《Design Pitfalls in Commercial Mini-Programs on Android and iOS》系统审计了11款主流商用超级App的小程序安全架构，检出39个逃逸小程序API、5项暴露系统资源与6款受影响宿主应用；研究重点披露Android生态下特有的“新型悬浮窗危害（New Overlay Hazard）”——由于系统级防覆盖标志HIDE_NON_SYSTEM_OVERLAY_WINDOWS仅限系统应用使用而未开放给第三方超级App宿主，而超级App宿主往往已获用户授予精准定位（ACCESS_FINE_LOCATION）、相机与通讯录等全套高危权限并通过自绘弹窗向小程序转授，导致恶意Android应用可直接拉起宿主小程序并在其未受保护的授权弹窗上方叠加诱饵覆盖层骗取宿主高危权限。

## 2. 端侧交互行为链（4 阶段）
1. 恶意Android应用申请悬浮窗权限并利用超级App宿主普遍已持有定位/相机等全套系统权限的现状 → 2. 后台构造指令拉起目标超级App内的恶意或受控小程序触发宿主自绘小程序授权弹窗 → 3. 利用超级App无法使用HIDE_NON_SYSTEM_OVERLAY_WINDOWS系统防覆盖标志的架构缺口，在宿主授权窗上方铺设诱饵悬浮层 → 4. 诱骗用户点击表层按钮静默批准小程序调用宿主精准定位等高危系统资源

## 3. 权威披露核心信号与界面诱骗机制
> 由于第三方超级App宿主无法调用系统级防覆盖标志，其自绘小程序权限弹窗暴露于外部恶意悬浮窗点击劫持之下，成为绕过系统权限防线的隐蔽侧门。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应对主流超级App小程序授权弹窗页补充系统级防悬浮窗遮挡保护，并监控外部第三方应用异常拉起宿主小程序且并发全屏透明悬浮窗的劫持行为。

## 5. 权威一手信源
- [Design Pitfalls in Commercial Mini-Programs on Android and iOS - Black Hat Europe](https://i.blackhat.com/eu-20/Wednesday/eu-20-Lu-Design-Pitfalls-In-Commercial-Mini-Programs-On-Android-And-IOS.pdf)
