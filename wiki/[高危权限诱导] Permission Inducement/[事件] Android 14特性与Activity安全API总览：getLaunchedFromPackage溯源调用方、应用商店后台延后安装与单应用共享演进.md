---
title: "[事件] Android 14特性与Activity安全API总览：getLaunchedFromPackage溯源调用方、应用商店后台延后安装与单应用共享演进"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-151A"
ui_self_check: "Android 14特性总览与Activity API Diff引入getLaunchedFromPackage()/getLaunchedFromUid()使金融App可精准溯源拉起自身的调用方包名，同时开放应用商店延后后台静默安装与单应用屏幕共享，勾勒出对抗恶意跳转与假商店装毒的双重边界。"
---

# [事件] Android 14特性与Activity安全API总览：getLaunchedFromPackage溯源调用方、应用商店后台延后安装与单应用共享演进

## 0. §四.4 界面诱骗一句话自检
> Android 14特性总览与Activity API Diff引入getLaunchedFromPackage()/getLaunchedFromUid()使金融App可精准溯源拉起自身的调用方包名，同时开放应用商店延后后台静默安装与单应用屏幕共享，勾勒出对抗恶意跳转与假商店装毒的双重边界。

## 1. 事件摘要与核心载体
综合Android Developers官方《Features and APIs Overview（Android 14）》与《android.app.Activity API 34 Diff》：Android 14在Activity层新增getLaunchedFromPackage()与getLaunchedFromUid()，使被拉起的网银、支付或系统授权页能够准确鉴别真正发起跳转的源头应用包名，有效识破恶意App借隐蔽深链或任务栈劫持伪装来源；同时文档改进了应用商店在获用户首次批准后的后台延后下载安装体验，也提示端侧需严加区分官方合规商店与仿冒商店Dropper在后台静默释毒的行为差异。

## 2. 端侧交互行为链（4 阶段）
1. 恶意钓鱼或广告应用试图通过任务栈劫持或深链诱导无缝拉起正版支付/授权Activity，伪装成正常业务跳转 → 2. 接入Android 14 getLaunchedFromPackage()/getLaunchedFromUid()的目标App可直接验证拉起方包名与UID签名，识别并拒绝来自未知侧载应用的异常唤起 → 3. 在安装侧，Dropper木马企图仿效商店后台延后安装机制分批释放恶意Payload → 4. 端侧SG与HSDR应联合校验跨应用唤起链与后台会话安装源签名，拦截非官方商店的后台静默释毒

## 3. 权威披露核心信号与界面诱骗机制
> Android 14新增Activity.getLaunchedFromPackage()与getLaunchedFromUid()，赋予敏感应用精准溯源调用方并拒绝对抗恶意任务栈/深链唤起的能力。

## 4. 3B Agent 端侧防御与检测要点
金融与认证类App应调用getLaunchedFromPackage()校验跨应用敏感跳转来源；端侧HSDR需监控非官方商店APK在后台分批触发静默安装会话。

## 5. 权威一手信源
- [Features and APIs Overview (Android 14) - Android Developers](https://developer.android.com/about/versions/14/features)
- [android.app.Activity API 34 Diff - Android Developers](https://developer.android.com/sdk/api_diff/34/changes/android.app.Activity)
