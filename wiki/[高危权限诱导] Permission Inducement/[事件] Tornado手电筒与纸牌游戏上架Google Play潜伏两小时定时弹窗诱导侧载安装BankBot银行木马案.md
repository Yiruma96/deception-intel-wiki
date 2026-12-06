---
title: "[事件] Tornado手电筒与纸牌游戏上架Google Play潜伏两小时定时弹窗诱导侧载安装BankBot银行木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与全球"
date: "2017-11"
hop: "Hop-89B"
ui_self_check: "受害者从Google Play安装正常可用的Tornado FlashLight手电筒或单机纸牌游戏两小时后，桌面突然弹出伪装系统插件更新的安装确认窗诱导点击安装BankBot网银木马。"
---

# [事件] Tornado手电筒与纸牌游戏上架Google Play潜伏两小时定时弹窗诱导侧载安装BankBot银行木马案

## 0. §四.4 界面诱骗一句话自检
> 受害者从Google Play安装正常可用的Tornado FlashLight手电筒或单机纸牌游戏两小时后，桌面突然弹出伪装系统插件更新的安装确认窗诱导点击安装BankBot网银木马。

## 1. 事件摘要与核心载体
ESET与Avast联合披露突破Google Play自动化沙箱审查的双波次BankBot投放战役：攻击者上架具备完整照明与游戏功能的Tornado FlashLight和Solitaire应用，刻意设置2小时静默倒计时延迟以逃避商店动态检测；计时结束后若设备开启了未知来源安装（或前序版本借无障碍自动勾选），立即向用户弹出伪装系统市场插件（market.plugin.upd）更新安装框投递BankBot覆盖全球百余家网银。

## 2. 端侧交互行为链（4 阶段）
1. 在Google Play上架功能真实正常的Tornado手电筒与经典纸牌游戏绕过云端沙箱 → 2. 安装启动后刻意休眠潜伏2小时确保逃避商店自动化动态行为扫描窗口 → 3. 定时触发拉取伪装成系统市场更新插件的二阶段安装包弹出安装确认界面 → 4. 诱导用户点击安装并授予无障碍与短信权限后针对百余家手机银行实施覆盖层盗刷

## 3. 权威披露原话与界面诱骗信号
> Legitimate-looking Google Play apps such as Tornado FlashLight delay malicious behavior on a two-hour timer to circumvent automated detection, before prompting the user to install the disguised BankBot banking malware plugin.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR审计手电筒与休闲单机游戏注册长延迟定时任务从外部服务器下载APK并调起REQUEST_INSTALL_PACKAGES伪造系统插件更新的投放链路。

## 5. 权威一手信源
- [New Campaigns Spread BankBot Banking Malware Through Google Play Timer Droppers](https://www.welivesecurity.com/2017/11/21/new-campaigns-spread-banking-malware-google-play/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_BankBot_Fotograf_8Perm_Compose_SessionDropper_202603_cadcce6d|Android 2026-03 BankBot 土耳其相册诱饵 Fotoğraf（8 权限 Jetpack Compose Session 投放器实样）]]（`cadcce6d4088`，`Android`，永久落盘验证）
