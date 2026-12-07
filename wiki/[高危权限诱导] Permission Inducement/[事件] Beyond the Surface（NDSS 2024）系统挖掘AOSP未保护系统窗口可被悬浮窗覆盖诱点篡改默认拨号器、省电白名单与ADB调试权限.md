---
title: "[事件] Beyond the Surface（NDSS 2024）系统挖掘AOSP未保护系统窗口可被悬浮窗覆盖诱点篡改默认拨号器、省电白名单与ADB调试权限"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-02"
hop: "Hop-122A"
ui_self_check: "恶意应用获取悬浮窗权限后，可针对AOSP中未正确设置防覆盖私有标志的系统授权窗口投射诱饵覆盖层，诱骗用户点击表层按钮即可静默篡改默认拨号器、将木马加入省电白名单或批准ADB调试授权。"
---

# [事件] Beyond the Surface（NDSS 2024）系统挖掘AOSP未保护系统窗口可被悬浮窗覆盖诱点篡改默认拨号器、省电白名单与ADB调试权限

## 0. §四.4 界面诱骗一句话自检
> 恶意应用获取悬浮窗权限后，可针对AOSP中未正确设置防覆盖私有标志的系统授权窗口投射诱饵覆盖层，诱骗用户点击表层按钮即可静默篡改默认拨号器、将木马加入省电白名单或批准ADB调试授权。

## 1. 事件摘要与核心载体
NDSS Symposium 2024发表系统安全研究《Beyond the Surface: Uncovering the Unprotected Components of Android Against Overlay Attack》：通过半自动化分析AOSP系统应用窗口对addSystemFlags、addPrivateFlags与setPrivateFlags等防覆盖层标志的调用情况，系统挖掘出大量未受防叠加保护的高敏系统授权界面；实证验证恶意应用可借覆盖层攻击（Overlay Attack）在用户不知情下诱点完成多项高危特权变更，包括篡改系统默认拨号器（Default Dialer）、将自身加入省电优化白名单以及批准ADB设备调试授权。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用在安装启动阶段以工具浮窗为名诱导用户授予SYSTEM_ALERT_WINDOW悬浮窗权限 → 2. 后台构造特定Intent精准拉起未设置系统防覆盖标志的敏感授权界面（默认拨号器/省电白名单/ADB授权） → 3. 在真实系统确认按钮上方无缝覆盖高仿无害按钮引导用户点击 → 4. 用户触控穿透触发底层敏感界面，静默交出默认拨号器、电池白名单或ADB调试高危权限

## 3. 权威披露核心信号与界面诱骗机制
> NDSS 2024系统暴露AOSP多处未加防覆盖私有标志的系统授权组件，实证悬浮窗点击劫持可静默篡改默认拨号器、省电白名单并授予ADB调试权限。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR中对默认拨号器（ROLE_DIALER）、电池白名单与ADB调试授权窗口强制启用不可覆盖遮罩保护（SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS），阻断悬浮窗穿透诱点。

## 5. 权威一手信源
- [Beyond the Surface: Uncovering the Unprotected Components of Android Against Overlay Attack - NDSS 2024](https://www.ndss-symposium.org/wp-content/uploads/2024-35-paper.pdf)
