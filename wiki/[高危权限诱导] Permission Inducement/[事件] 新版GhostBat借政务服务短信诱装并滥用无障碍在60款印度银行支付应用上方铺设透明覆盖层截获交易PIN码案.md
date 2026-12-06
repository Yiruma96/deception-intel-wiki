---
title: "[事件] 新版GhostBat借政务服务短信诱装并滥用无障碍在60款印度银行支付应用上方铺设透明覆盖层截获交易PIN码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度（定向覆盖60款银行与UPI支付应用）"
date: "2026-11"
hop: "Hop-103A"
ui_self_check: "受害者点击冒充政府便民通知的短信安装核验App并授予无障碍与悬浮窗权限后，日常打开60款主流手机银行或UPI支付软件输入支付PIN码时看到的完全是正版银行真界面，实则手指敲击在顶层全透明覆盖层上被木马逐位窃取。"
---

# [事件] 新版GhostBat借政务服务短信诱装并滥用无障碍在60款印度银行支付应用上方铺设透明覆盖层截获交易PIN码案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击冒充政府便民通知的短信安装核验App并授予无障碍与悬浮窗权限后，日常打开60款主流手机银行或UPI支付软件输入支付PIN码时看到的完全是正版银行真界面，实则手指敲击在顶层全透明覆盖层上被木马逐位窃取。

## 1. 事件摘要与核心载体
Zimperium在2026年11月披露升级版`GhostBat`安卓金融木马的隐蔽界面劫持技术：不同于弹出容易因排版瑕疵露馅的HTML假登录页，新版GhostBat通过伪造政府公共服务通知短信诱导受害者下载安装恶意APK并授予**Android无障碍服务（Accessibility Services）**与悬浮窗叠加权限；木马内置涵盖印度**60款主流手机银行与电子支付应用**的目标包名列表，当监测到受害者在任意一款正版银行/UPI应用内进入支付密码输入环节时，立即在真实密码键盘上方铺设一层肉眼完全不可见的**全透明覆盖层（Transparent Overlay）**，在将触控坐标透传或同步记录的同时精准捕获受害者敲击的每一位交易PIN码，并配合短信拦截盗空账户。

## 2. 端侧交互行为链（4 阶段）
1. 发送伪造政府服务办理或账单异常短信诱导目标点击链接侧载升级版`GhostBat`伪装政务APK → 2. 以核验数字身份或启用安全服务名义诱导用户在系统设置中开启无障碍服务与悬浮窗叠加特权 → 3. 借助无障碍窗口状态事件实时监测本机60款目标手机银行与移动支付应用的交易与PIN输入界面 → 4. 在正版银行界面上方精准挂载零视觉异样的全透明覆盖层静默记录用户输入的支付PIN码并同步劫持短信验证码

## 3. 权威披露原话与界面诱骗信号
> Zimperium调查披露，通过虚假政府服务短信传播的升级版GhostBat木马瞄准印度60款银行与支付应用，利用无障碍服务配合全透明覆盖层（transparent overlay）在受害者操作真实银行应用时无感捕获支付PIN码输入。

## 4. 3B Agent 端侧防御与检测要点
在系统窗口合成器与端侧HSDR层强制为所有金融支付密码输入Activity启用`setHideOverlayWindows(true)`与不透明度阈值拦截（严禁非系统进程在金融窗口上方挂载`alpha < 0.8`或透传点击的透明`TYPE_APPLICATION_OVERLAY`及无障碍覆盖层）。

## 5. 权威一手信源
- [GhostBat Android Malware Targets 60 Banking and Payment Apps in India with Accessibility & Transparent PIN Overlays - Zimperium](https://zimperium.com/blog/mobile-threat-watch/ghostbat-android-malware-targets-60-banking-and-payment-apps-in-india)
