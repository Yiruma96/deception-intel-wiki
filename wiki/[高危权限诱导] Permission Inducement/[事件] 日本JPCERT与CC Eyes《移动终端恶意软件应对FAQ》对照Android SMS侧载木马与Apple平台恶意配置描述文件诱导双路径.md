---
title: "[事件] 日本JPCERT与CC Eyes《移动终端恶意软件应对FAQ》对照Android SMS侧载木马与Apple平台恶意配置描述文件诱导双路径"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "日本"
date: "2021-12"
hop: "Hop-133A"
ui_self_check: "JPCERT/CC官方应急FAQ系统对照了同一波SMS钓鱼链接在双端的分化诱导：面向Android诱导侧载APK并静默群发SMS与回联C2，面向Apple终端则诱导下载安装恶意配置描述文件（構成プロファイル）。"
---

# [事件] 日本JPCERT与CC Eyes《移动终端恶意软件应对FAQ》对照Android SMS侧载木马与Apple平台恶意配置描述文件诱导双路径

## 0. §四.4 界面诱骗一句话自检
> JPCERT/CC官方应急FAQ系统对照了同一波SMS钓鱼链接在双端的分化诱导：面向Android诱导侧载APK并静默群发SMS与回联C2，面向Apple终端则诱导下载安装恶意配置描述文件（構成プロファイル）。

## 1. 事件摘要与核心载体
日本国家计算机应急响应中心JPCERT/CC发布官方指引《モバイル端末を狙うマルウェアへの対応FAQ》，基于日本本土大规模短信钓鱼（Smishing）应急处置经验，清晰对比了攻击者在同一钓鱼落地页针对不同终端操作系统的分流诱骗策略：当识别为Android终端时，伪造快递/运营商站点直接诱导下载并侧载安装恶意APK，感染后在后台连接C2并擅自对外群发钓鱼SMS；当识别为Apple移动/桌面生态时，除跳转Apple ID/运营商钓鱼登录页外，还重点诱导受害者下载并手动安装恶意配置描述文件（Configuration Profile），借此劫持设备网络配置或植入钓鱼书签/管理策略。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者向目标手机号批量发送伪装快递通知或运营商账单的钓鱼SMS链接 → 2. 落地页根据终端UA自动分流：Android端弹出仿冒官方App下载按钮诱导侧载APK，Apple端弹出恶意配置描述文件下载提示 → 3. 受害者按页面引导完成APK安装授信或前往系统设置手动批准安装恶意描述文件 → 4. 终端在后台建立C2通信，窃取本机隐私并擅自群发SMS扩大传播

## 3. 权威披露核心信号与界面诱骗机制
> JPCERT/CC官方FAQ指出同一波SMS钓鱼在Android端诱导侧载恶意APK、在Apple端诱导下载安装恶意配置描述文件（構成プロファイル），形成跨端标准化诱骗分流。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger应识别短信链接跳转后的跨端分流落地页，对未知网页直接触发.apk下载或.mobileconfig配置描述文件安装的流程弹出前置强警示。

## 5. 权威一手信源
- [モバイル端末を狙うマルウェアへの対応FAQ - JPCERT/CC Eyes](https://blogs.jpcert.or.jp/ja/2021/12/mobile-malwarefaq.html)
