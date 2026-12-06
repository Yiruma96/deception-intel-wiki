---
title: "[APT] Nomadic Octopus伪造俄文版即时通讯替代客户端与会议应用诱导安装植入木马案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中亚地区"
date: "2018-10"
hop: "Hop-78B"
ui_self_check: "中亚政务与外交人员在通讯软件受限背景下收到伪装俄文版即时通讯桌面客户端及会议安卓应用界面时，轻信免封禁通讯话术手动安装并授权运行，导致后台间谍木马常驻。"
---

# [APT] Nomadic Octopus伪造俄文版即时通讯替代客户端与会议应用诱导安装植入木马案

## 0. §四.4 界面诱骗一句话自检
> 中亚政务与外交人员在通讯软件受限背景下收到伪装俄文版即时通讯桌面客户端及会议安卓应用界面时，轻信免封禁通讯话术手动安装并授权运行，导致后台间谍木马常驻。

## 1. 事件摘要与核心载体
中亚定向间谍组织借即时通讯封禁热点分发伪装俄文界面的替代通讯桌面程序及伪装官方会议的安卓应用，诱导目标手动安装启动操作窗口，在后台静默植入远控木马。

## 2. 端侧交互行为链（4 阶段）
1. 借通讯受限热点投递伪装俄文版即时通讯客户端与安卓安装包 → 2. 前台展示带消息与日历控件的交互窗口伪装正常工具 → 3. 诱导目标手动安装启动应用并授予移动端高危权限 → 4. 后台静默写入持久化后门回传屏幕截图、通讯录与涉密文件

## 3. 权威披露原话与界面诱骗信号
> In April 2018 we discovered a new Octopus sample pretending to be Telegram Messenger with a Russian interface.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体核验即时通讯客户端官方签名证书链，拦截空壳交互界面下静默写入自启动与采集隐私的伪装应用。

## 5. 权威一手信源
- [Octopus-infested seas of Central Asia - Kaspersky Securelist](https://securelist.com/octopus-infested-seas-of-central-asia/88200/)
- [Nomadic Octopus: Cyber espionage in Central Asia - ESET Research](https://virusbulletin.com/uploads/pdf/conference_slides/2018/Cherepanov-VB2018-Octopus.pdf)
