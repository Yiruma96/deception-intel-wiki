---
title: "[事件] DoubleLocker安卓勒索木马伪装Flash更新诱导无障碍并静默激活设备管理器重置锁屏码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-10"
hop: "Hop-83A"
ui_self_check: "受害者在伪装成Flash播放器更新包的启动界面中，被冒充Google Play Service的系统服务名称欺骗，在无障碍设置页点击开启了无障碍服务并导致设备管理器被静默激活。"
---

# [事件] DoubleLocker安卓勒索木马伪装Flash更新诱导无障碍并静默激活设备管理器重置锁屏码案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装成Flash播放器更新包的启动界面中，被冒充Google Play Service的系统服务名称欺骗，在无障碍设置页点击开启了无障碍服务并导致设备管理器被静默激活。

## 1. 事件摘要与核心载体
DoubleLocker伪装播放插件更新通过沦陷站分发，冒充谷歌服务诱导开启无障碍权限后，静默激活设备管理器与默认桌面启动器，随机重置锁屏密码并加密文件。

## 2. 端侧交互行为链（4 阶段）
1. 沦陷网页推送伪装为Flash播放器更新的安卓安装包 → 2. 冒用谷歌服务名称诱导受害者在系统设置中开启无障碍服务 → 3. 滥用无障碍自动点击静默激活BIND_DEVICE_ADMIN并篡改默认桌面启动器 → 4. 调用设备管理接口随机重置锁屏PIN码并加密存储目录索要赎金

## 3. 权威披露原话与界面诱骗信号
> Once launched, the app requests activation of the malware's accessibility service, named “Google Play Service”. After the malware obtains the accessibility permissions, it uses them to activate device administrator rights and set itself as the default Home application, in both cases without the user's consent.

## 4. 3B Agent 端侧防御与检测要点
阻断无障碍服务对设备管理器激活确认框与默认桌面启动器选择界面的自动化模拟点击操作。

## 5. 权威一手信源
- [ESET Research: DoubleLocker - Innovative Android Ransomware](https://www.eset.com/blog/en/home-topics/device-protection/doublelocker-innovative-android-malware/)
- [ESET WeLiveSecurity: DoubleLocker Android ransomware explained](https://www.welivesecurity.com/2017/10/16/doublelocker-android-malware-explained/)
