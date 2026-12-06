---
title: "[事件] DoubleLocker伪装Flash播放器诱开Google服务无障碍后自授设备管理员与默认桌面篡改PIN加密勒索案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-10"
hop: "Hop-93A"
ui_self_check: "受害者在被黑网站下载伪装Adobe Flash的更新包并在设置中开启名为“Google Play Service”的无障碍开关后，木马零交互自授设备管理员并将自己设为默认Home桌面，瞬间改掉锁屏PIN码且加密全部文件。"
---

# [事件] DoubleLocker伪装Flash播放器诱开Google服务无障碍后自授设备管理员与默认桌面篡改PIN加密勒索案

## 0. §四.4 界面诱骗一句话自检
> 受害者在被黑网站下载伪装Adobe Flash的更新包并在设置中开启名为“Google Play Service”的无障碍开关后，木马零交互自授设备管理员并将自己设为默认Home桌面，瞬间改掉锁屏PIN码且加密全部文件。

## 1. 事件摘要与核心载体
ESET（Lukáš Štefanko）披露全球首款滥用Android无障碍服务实现双重锁死勒索的恶意软件DoubleLocker：通过沦陷网站分发伪装Adobe Flash Player的APK，启动后弹窗诱导用户开启伪装成“Google Play Service”的无障碍服务；一旦用户点开该开关，木马立即利用无障碍模拟点击在后台静默自激活设备管理员（Device Administrator）并将自身设为系统默认桌面启动器（Default Home App，使用户每按Home键即重新触发勒索锁屏），紧接着将锁屏PIN随机篡改为未知数值并用AES加密外部存储全部文件。

## 2. 端侧交互行为链（4 阶段）
1. 在被入侵网站弹出虚假Flash更新提示诱导安卓用户侧载安装伪装播放器APK → 2. 请求开启冒用“Google Play Service”名称的AccessibilityService无障碍辅助功能 → 3. 滥用无障碍自动点击静默批准自身设备管理员权限并篡改系统默认Home主屏幕启动器 → 4. 随机重置机主锁屏PIN码彻底阻断进入系统，同时AES高强度加密机身文件弹出勒索界面

## 3. 权威披露原话与界面诱骗信号
> ESET研究指出，DoubleLocker伪装成Flash播放器诱骗用户激活名为Google Play Service的无障碍服务后，无需机主再次确认即自动点击激活设备管理员并将自身设为默认Home桌面应用，继而修改设备PIN码且同步加密用户数据。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层严格禁止任何第三方无障碍服务对“激活设备管理器”与“切换默认桌面（ROLE_HOME）”系统确认框注入自动化点击事件。

## 5. 权威一手信源
- [DoubleLocker: First Ransomware Misusing Android Accessibility Services to Change PIN & Default Home - ESET](https://www.eset.com/blog/en/home-topics/device-protection/doublelocker-innovative-android-malware/)
