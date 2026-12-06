---
title: "[APT] Lipizzan商业间谍软件伪装Google Play备份与清理工具两阶段诱导安装窃取通讯录音与截屏案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中东与全球"
date: "2017-07"
hop: "Hop-89B"
ui_self_check: "定向目标从Google Play安装名为Backup或Cleaner的日常系统维护工具并批准基础存储与设备权限后，应用静默拉取二阶段许可校验模块窃取WhatsApp消息、通话录音与实时截屏。"
---

# [APT] Lipizzan商业间谍软件伪装Google Play备份与清理工具两阶段诱导安装窃取通讯录音与截屏案

## 0. §四.4 界面诱骗一句话自检
> 定向目标从Google Play安装名为Backup或Cleaner的日常系统维护工具并批准基础存储与设备权限后，应用静默拉取二阶段许可校验模块窃取WhatsApp消息、通话录音与实时截屏。

## 1. 事件摘要与核心载体
Google Android安全团队与TAG披露关联商业监控厂商Equus Technologies的多阶段间谍软件Lipizzan：攻击者将20款第一阶段投放器伪装成无害的“手机备份（Backup）”或“垃圾清理（Cleaner）”工具上架Google Play定向引流安装；目标启动工具授权后，程序下载“许可证验证”二阶段载荷核验设备环境，随后截取屏幕画面、录制双向语音通话并搜刮WhatsApp、Telegram、Gmail与短信数据库。

## 2. 端侧交互行为链（4 阶段）
1. 将20款一阶段投放器伪装成手机数据备份与内存清理应用上架Google Play定向分发 → 2. 目标用户下载打开日常备份清理界面并按提示批准存储、通讯录与麦克风权限 → 3. 后台静默拉取二阶段license verification校验模块排除分析环境并尝试本机提权 → 4. 开启通话录音、环境拾音、相机拍照与屏幕截图并导出加密通讯数据库回传C2

## 3. 权威披露原话与界面诱骗信号
> Google Play Protect discovered 20 Lipizzan spyware apps distributed on Google Play impersonating innocuous Backup or Cleaner apps, downloading a second license verification stage to exfiltrate Gmail, WhatsApp, Telegram messages, voice calls, and screenshots.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR拦截备份清理类上架应用在安装后动态加载外部未审查原生库或DEX模块提权读取跨应用私有数据库与实时录屏录音。

## 5. 权威一手信源
- [From Chrysaor to Lipizzan: Blocking a New Targeted Android Spyware Family on Google Play](https://security.googleblog.com/2017/07/from-chrysaor-to-lipizzan-blocking-new.html)
