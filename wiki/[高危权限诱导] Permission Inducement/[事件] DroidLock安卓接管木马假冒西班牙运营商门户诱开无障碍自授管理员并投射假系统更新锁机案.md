---
title: "[事件] DroidLock安卓接管木马假冒西班牙运营商门户诱开无障碍自授管理员并投射假系统更新锁机案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "西班牙与欧洲"
date: "2025-12"
hop: "Hop-87A"
ui_self_check: "西班牙受害者从高仿电信运营商钓鱼站下载应用包并按引导开启无障碍服务后，木马自动点击批准设备管理器与录屏短信权限，弹出全屏假安卓更新遮罩并篡改手机锁屏PIN码。"
---

# [事件] DroidLock安卓接管木马假冒西班牙运营商门户诱开无障碍自授管理员并投射假系统更新锁机案

## 0. §四.4 界面诱骗一句话自检
> 西班牙受害者从高仿电信运营商钓鱼站下载应用包并按引导开启无障碍服务后，木马自动点击批准设备管理器与录屏短信权限，弹出全屏假安卓更新遮罩并篡改手机锁屏PIN码。

## 1. 事件摘要与核心载体
Zimperium披露针对西班牙语用户的DroidLock全权接管木马，通过仿冒Orange等电信与政务钓鱼门户投递双阶段Dropper；受害者在界面引导下开启AccessibilityService后，木马自动点击批准短信、通话、录音及BIND_DEVICE_ADMIN设备管理员权限，投放伪造图案解锁层捕获锁屏手势，并以假Android系统更新全屏遮罩掩护VNC录屏盗刷甚至远程重置PIN码彻底锁死机主。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼门户仿冒西班牙主流电信运营商诱导用户下载安装第一阶段释放器应用包 → 2. 释放二阶段载荷并展示定制引导页诱骗受害者在系统设置中开启无障碍服务 → 3. 借助无障碍自动点击授予短信、录音、MediaProjection录屏与设备管理器最高控制权 → 4. 弹出假锁屏图案层窃取解锁手势，投放假系统更新黑屏遮罩实施VNC盗转并远程修改系统PIN码锁机

## 3. 权威披露原话与界面诱骗信号
> Once the victim grants accessibility permission, DroidLock automatically approves additional permissions for SMS, contacts, and audio, exploits device administrator privileges to lock or change the PIN, and shows a fake Android update overlay and pattern-drawing UI while recording the screen.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR阻断无障碍服务链式自审批BIND_DEVICE_ADMIN与MediaProjection录屏弹窗，并严禁非系统组件调用DevicePolicyManager篡改锁屏凭据。

## 5. 权威一手信源
- [Total Takeover: DroidLock Hijacks Your Android Device](https://zimperium.com/blog/total-takeover-droidlock-hijacks-your-device)
