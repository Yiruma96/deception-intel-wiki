---
title: "[APT] GoldenCup行动借世界杯官方赛程直播应用上架Google Play分阶段诱导授权窃取八GB军政数据案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "以色列与中东"
date: "2018-07"
hop: "Hop-87B"
ui_self_check: "受害者点击社交主页推广从Google Play安装提供真实世界杯赛程比分的Golden Cup应用，批准存储相机录音与定位权限后后台静默动态加载DEX间谍模块。"
---

# [APT] GoldenCup行动借世界杯官方赛程直播应用上架Google Play分阶段诱导授权窃取八GB军政数据案

## 0. §四.4 界面诱骗一句话自检
> 受害者点击社交主页推广从Google Play安装提供真实世界杯赛程比分的Golden Cup应用，批准存储相机录音与定位权限后后台静默动态加载DEX间谍模块。

## 1. 事件摘要与核心载体
赛门铁克与ClearSky披露在世界杯开赛前夕针对军方与公众发起的GoldenCup间谍行动：攻击者一改此前恋爱交友蜜罐（GlanceLove）侧载手法，制作界面功能完整的世界杯赛程资讯应用上架Google Play并通过Facebook专页引流；用户在查看实时比分界面批准敏感设备权限后，应用根据C2指令动态下发加载二阶段DEX载荷窃取逾8GB照片与机密文档。

## 2. 端侧交互行为链（4 阶段）
1. 运营伪装官方世界杯资讯的Facebook主页将球迷与军人引流至Google Play安装Golden Cup → 2. 一阶段上架包提供真实完整的世界杯赛程表与球队比分界面顺利通过商店安全检测 → 3. 在正常体育资讯交互中弹出运行时权限框诱导用户批准位置、相机、麦克风与存储访问 → 4. 筛选特定目标终端动态下载加载二阶段恶意DEX模块静默回传通讯录、短信与全盘文件

## 3. 权威披露原话与界面诱骗信号
> Launched just before World Cup 2018 via Facebook pages redirecting to Google Play, GoldenCup implements real World Cup features while collecting device data and dynamically loading a malicious .dex payload after installation to exfiltrate over 8GB of stolen data.

## 4. 3B Agent 端侧防御与检测要点
利用SG + HSDR监控赛事热点类商店应用在通过审核后调用DexClassLoader从外部域名热加载包含音视频监控与全盘文件搜刮代码的动态载荷。

## 5. 权威一手信源
- [GoldenCup: New Android Spyware Cyber Threat Targeting World Cup Fans](https://www.security.com/expert-perspectives/goldencup-new-cyber-threat-targeting-world-cup-fans)
