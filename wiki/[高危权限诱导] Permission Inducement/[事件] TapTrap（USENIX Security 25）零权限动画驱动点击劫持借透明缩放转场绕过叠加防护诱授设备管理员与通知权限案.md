---
title: "[事件] TapTrap（USENIX Security 25）零权限动画驱动点击劫持借透明缩放转场绕过叠加防护诱授设备管理员与通知权限案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-12"
hop: "Hop-119A"
ui_self_check: "零权限恶意应用无需申请SYSTEM_ALERT_WINDOW悬浮窗权限，只需借overridePendingTransition将系统敏感授权页渲染为0.01透明度并放大“允许/激活”按钮铺满屏幕，诱导用户点击表面“下一步”按钮即静默激活设备管理员、相机或通知权限。"
---

# [事件] TapTrap（USENIX Security 25）零权限动画驱动点击劫持借透明缩放转场绕过叠加防护诱授设备管理员与通知权限案

## 0. §四.4 界面诱骗一句话自检
> 零权限恶意应用无需申请SYSTEM_ALERT_WINDOW悬浮窗权限，只需借overridePendingTransition将系统敏感授权页渲染为0.01透明度并放大“允许/激活”按钮铺满屏幕，诱导用户点击表面“下一步”按钮即静默激活设备管理员、相机或通知权限。

## 1. 事件摘要与核心载体
维也纳工业大学（TU Wien）与拜罗伊特大学在USENIX Security 2025发表零权限点击劫持攻击TapTrap：该攻击彻底绕过传统针对悬浮窗（Overlay）设计的防点击劫持机制，改由恶意Activity在同任务栈内调用startActivity()配合overridePendingTransition()或ActivityOptions.makeCustomAnimation()自定义转场动画，将目标系统授权弹窗（相机、定位、通知、设备管理员甚至擦除设备确认页）设置为极低透明度（如alpha=0.01）并叠加缩放动画将真实“允许/激活”按钮铺满屏幕；用户点击看似无害的诱饵按钮（如“Next”）实则触达顶层透明敏感界面，且恶意应用在动画结束前迅速自重启切回前台隐藏痕迹；研究分析99,705款Play应用发现76.3%易受影响，20人用户实验零察觉至少一种变体，Google已于2025年12月安全补丁在Android 13–16修复。

## 2. 端侧交互行为链（4 阶段）
1. 零权限恶意应用正常启动并渲染常规诱饵界面（如“下一步”按钮）诱导用户连续点击 → 2. 后台调用startActivity()拉起系统权限弹窗或设备管理员激活页，并绑定alpha=0.01超低透明度与局部放大自定义转场动画 → 3. 透明目标Activity位于顶层接收全部触控事件，用户点击表面诱饵按钮实则批准敏感权限或设备管理员 → 4. 在转场动画结束目标窗体显形前，恶意应用迅速重新拉起自身将系统授权页压入后台掩盖异常

## 3. 权威披露核心信号与界面诱骗机制
> TapTrap利用自定义Activity转场动画以零权限绕过传统悬浮窗防点击劫持机制，可隐蔽诱授设备管理员、相机与通知权限，影响约76.3%应用并于Android 2025年12月补丁修复。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR中严禁第三方应用对跨包系统权限/设备管理员Activity施加低透明度或异常缩放自定义转场动画，并在2025-12补丁前终端强制拦截动画过渡期内的权限确认触控。

## 5. 权威一手信源
- [TapTrap: Animation-Driven Tapjacking on Android - USENIX Security '25](https://www.usenix.org/conference/usenixsecurity25/presentation/beer)
- [TapTrap: Animation-Driven Tapjacking on Android - Project Page](https://taptrap.click/)
