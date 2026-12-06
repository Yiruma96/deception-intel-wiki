---
title: "[事件] LockerPin安卓锁屏勒索木马伪装成人视频应用借补丁覆盖层诱骗激活设备管理器重置锁屏密码"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "美国"
date: "2015-09"
hop: "Hop-81A"
ui_self_check: "受害者打开伪装成人视频的Porn Droid应用时，在遮挡了底层系统激活设备管理器窗口的假更新补丁安装弹窗上点击继续按钮，不知情地授予了设备管理器特权。"
---

# [事件] LockerPin安卓锁屏勒索木马伪装成人视频应用借补丁覆盖层诱骗激活设备管理器重置锁屏密码

## 0. §四.4 界面诱骗一句话自检
> 受害者打开伪装成人视频的Porn Droid应用时，在遮挡了底层系统激活设备管理器窗口的假更新补丁安装弹窗上点击继续按钮，不知情地授予了设备管理器特权。

## 1. 事件摘要与核心载体
勒索木马LockerPin伪装成人视频安卓安装包，用假补丁覆盖层遮挡设备管理器激活页诱骗点击授权，静默将锁屏密码重置为随机数字永久锁机索要赎金。

## 2. 端侧交互行为链（4 阶段）
1. 第三方论坛分发伪装成人视频播放器的Porn Droid安卓安装包 → 2. 拉起系统设备管理器激活页并在上方叠加伪造的补丁安装确认弹窗 → 3. 诱骗点击继续穿透激活底层BIND_DEVICE_ADMIN特权且在取消授权时重演遮挡 → 4. 调用设备管理接口将系统锁屏密码重置为随机码并弹出五百美元罚款勒索页

## 3. 权威披露原话与界面诱骗信号
> The activation window is overlaid with the Trojan's malicious window pretending to be an “Update patch installation”. As the victims click through this innocuous-looking installation they also unknowingly activate the Device Administrator privileges in the hidden underlying window.

## 4. 3B Agent 端侧防御与检测要点
在系统设备管理器激活界面强制启用防触摸劫持机制，检测到非系统顶层遮挡窗口时阻断点击事件。

## 5. 权威一手信源
- [Aggressive Android ransomware spreading in the USA - ESET Research](https://www.welivesecurity.com/2015/09/10/aggressive-android-ransomware-spreading-in-the-usa/)
