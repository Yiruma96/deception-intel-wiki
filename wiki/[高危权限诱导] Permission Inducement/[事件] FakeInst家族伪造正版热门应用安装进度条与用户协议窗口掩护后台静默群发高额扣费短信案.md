---
title: "[事件] FakeInst家族伪造正版热门应用安装进度条与用户协议窗口掩护后台静默群发高额扣费短信案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄罗斯与东南亚及拉美"
date: "2015-08"
hop: "Hop-89B"
ui_self_check: "受害者下载运行伪装热门影视游戏的安装包后看到逼真的软件安装进度条与勾选同意服务条款界面，点击下一步等待安装期间后台已向高额短号静默发出多条付费短信。"
---

# [事件] FakeInst家族伪造正版热门应用安装进度条与用户协议窗口掩护后台静默群发高额扣费短信案

## 0. §四.4 界面诱骗一句话自检
> 受害者下载运行伪装热门影视游戏的安装包后看到逼真的软件安装进度条与勾选同意服务条款界面，点击下一步等待安装期间后台已向高额短号静默发出多条付费短信。

## 1. 事件摘要与核心载体
卡巴斯基长期追踪经典高发安卓界面欺骗家族Trojan-SMS.AndroidOS.FakeInst（覆盖俄、越、中、马、巴等十余国）：该木马本身伪装成热门应用或高清视频安装向导，启动后全屏渲染模仿官方安装程序的进度条与“阅读同意服务协议点击继续”按钮，诱导用户在安装前授予SEND_SMS权限并在点击“下一步/同意”的视觉掩护下向硬编码高额增值特服号静默发送扣费短信。

## 2. 端侧交互行为链（4 阶段）
1. 第三方下载站诱导用户侧载伪装热门影音游戏官方安装器的FakeInst安卓包 → 2. 安装时索取短信发送权限并在启动后渲染高仿软件解包安装进度条与协议确认窗 → 3. 诱导用户点击界面“同意并继续安装”按钮转移注意力以为正在部署目标软件 → 4. 在进度条滚动掩护下根据MCC/MNC识别运营商向硬编码高额收费短号静默连发扣费短信

## 3. 权威披露原话与界面诱骗信号
> Malware in the Trojan-SMS.AndroidOS.FakeInst family shows a fake window to the user imitating the installation process of a legitimate app, and during the fake installation secretly sends SMS messages to hardcoded premium-rate short numbers.

## 4. 3B Agent 端侧防御与检测要点
利用page-tagger识别第三方应用内部自绘高仿系统PackageInstaller安装进度条的欺骗界面，并结合SG阻断未交互确认的高额短号SEND_SMS调用。

## 5. 权威一手信源
- [Trojan-SMS.AndroidOS.FakeInst Fake Installer UI Technical Profile](https://threats.kaspersky.com/en/threat/Trojan-SMS.AndroidOS.FakeInst/)
