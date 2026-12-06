---
title: "[APT] Confucius组织投放Hornbill与SunBird伪装宗教及防务聊天应用诱导无障碍权限窃取WhatsApp语音案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "南亚（巴基斯坦与克什米尔）"
date: "2021-02"
hop: "Hop-83B"
ui_self_check: "南亚军政目标在运行从第三方渠道下载的伪装宗教阅读、安全聊天或政府部门通知应用时，被启用消息同步与系统服务提示诱导手动开启无障碍服务与录音存储权限。"
---

# [APT] Confucius组织投放Hornbill与SunBird伪装宗教及防务聊天应用诱导无障碍权限窃取WhatsApp语音案

## 0. §四.4 界面诱骗一句话自检
> 南亚军政目标在运行从第三方渠道下载的伪装宗教阅读、安全聊天或政府部门通知应用时，被启用消息同步与系统服务提示诱导手动开启无障碍服务与录音存储权限。

## 1. 事件摘要与核心载体
南亚APT组织Confucius投放伪装宗教与聊天工具的Hornbill和SunBird安卓间谍软件，诱导军政目标开启无障碍服务与录音权限，免Root抓取WhatsApp消息、语音笔记及网络通话录音。

## 2. 端侧交互行为链（4 阶段）
1. 第三方商店与定向链接分发伪装宗教、安全聊天及官方通知的安卓安装包 → 2. 启动后诱导目标手动开启无障碍服务及麦克风与外部存储读写权限 → 3. 利用无障碍节点抓取WhatsApp与即时通讯软件聊天文本、联系人与状态栏通知 → 4. 探测加密语音通话状态自动启动环境与通话录音并检索上传本地敏感公文

## 3. 权威披露原话与界面诱骗信号
> In both cases, the surveillanceware abused the Android accessibility services in a variety of ways to exfiltrate communications without the need for root access.

## 4. 3B Agent 端侧防御与检测要点
针对涉密与政企移动终端拦截侧载宗教及聊天工具申请无障碍节点读取并在社交语音通话激活时并发调用麦克风录音的行为。

## 5. 权威一手信源
- [Lookout Unmasks State-Sponsored Android Spyware Tied to India-Pakistan Conflict - Lookout](https://www.lookout.com/news-release/lookout-unmasks-state-sponsored-android-spyware-tied-to-india-pakistan-conflict)
- [Confucius APT Android Spyware Targets Pakistani and Other South Asian Regions - Cyble](https://cyble.com/blog/confucius-apt-android-spyware-targets-pakistani-and-other-south-asian-regions/)
