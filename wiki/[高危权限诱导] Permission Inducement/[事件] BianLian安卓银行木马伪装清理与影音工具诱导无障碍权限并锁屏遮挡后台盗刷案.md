---
title: "[事件] BianLian安卓银行木马伪装清理与影音工具诱导无障碍权限并锁屏遮挡后台盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与土耳其"
date: "2022-04"
hop: "Hop-83A"
ui_self_check: "受害者在伪装为手机清理器或视频播放器的初始化弹窗中，被确保应用正常运行的提示话术诱导跳转系统设置，手动开启了无障碍服务并随后被自动授予设备管理器特权。"
---

# [事件] BianLian安卓银行木马伪装清理与影音工具诱导无障碍权限并锁屏遮挡后台盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装为手机清理器或视频播放器的初始化弹窗中，被确保应用正常运行的提示话术诱导跳转系统设置，手动开启了无障碍服务并随后被自动授予设备管理器特权。

## 1. 事件摘要与核心载体
BianLian木马伪装清理与影音应用，诱导开启无障碍服务以自授设备管理特权并隐藏桌面图标，利用全屏伪装锁屏界面遮挡视线并在后台自动执行网银转账。

## 2. 端侧交互行为链（4 阶段）
1. 伪装实用清理或影音安卓应用绕过初期检测完成安装 → 2. 弹窗声称需保障功能正常运作诱导用户手动开启无障碍服务 → 3. 隐藏桌面图标并静默接管设备管理与锁屏控制特权阻止卸载 → 4. 弹出系统级伪造恢复锁屏遮挡视线并在后台叠加网银钓鱼层盗刷

## 3. 权威披露原话与界面诱骗信号
> Once installed, it asks the victim to activate Accessibility Services for the app to “work correctly.” In reality, this is needed by the malware to overlay images and validate forms without user interaction.

## 4. 3B Agent 端侧防御与检测要点
实时监测非辅助工具激活无障碍服务后立即隐藏图标、绘制全屏锁定遮罩及注入网银覆盖层的恶意序列。

## 5. 权威一手信源
- [Fortinet FortiGuard Labs: Android/Bianlian Botnet Trying to Bypass Photo TAN Used for Mobile Banking](https://www.fortinet.com/blog/threat-research/android-bianlian-botnet-mobile-banking)
- [ThreatFabric: BianLian - from rags to riches, the malware dropper that had a dream](https://www.threatfabric.com/blogs/bianlian_from_rags_to_riches_the_malware_dropper_that_had_a_dream)
