---
title: "[事件] BADBOX 3.0与PEACHPIT伪装商店应用及系统安全组件在屏幕可视区外隐藏播放视频广告并挂载代理案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-03"
hop: "Hop-87A"
ui_self_check: "受害者从应用商店安装含PEACHPIT欺诈工具或使用预装伪系统安全组件的安卓终端时屏幕表面无任何可见异常，后台却在屏幕外透明窗口日均刷出四百亿次视频广告竞价。"
---

# [事件] BADBOX 3.0与PEACHPIT伪装商店应用及系统安全组件在屏幕可视区外隐藏播放视频广告并挂载代理案

## 0. §四.4 界面诱骗一句话自检
> 受害者从应用商店安装含PEACHPIT欺诈工具或使用预装伪系统安全组件的安卓终端时屏幕表面无任何可见异常，后台却在屏幕外透明窗口日均刷出四百亿次视频广告竞价。

## 1. 事件摘要与核心载体
HUMAN Satori团队披露史上最大规模广告欺诈与住宅代理行动BADBOX 3.0及PEACHPIT，一方面通过官方商店欺诈应用诱导安装，另一方面伪装成GoogleAd与systemsafe组件，在屏幕可视边界外创建透明播放器静默加载VAST视频广告（峰值日均400亿次竞价），同时开启IpMoYu住宅代理服务双向套现。

## 2. 端侧交互行为链（4 阶段）
1. 通过应用商店欺诈工具诱导用户下载安装或在廉价安卓终端潜伏伪系统安全包 → 2. 获取网络与前台保活权限后伪造主流流媒体应用包名身份向广告交易平台发起竞价 → 3. 在用户屏幕可视区域外渲染透明播放器静默播放视频广告使机主毫无视觉感知 → 4. 同步启动内置代理客户端将受控终端家庭宽带IP接入商业住宅代理网络转发流量

## 3. 权威披露原话与界面诱骗信号
> The ad fraud modules load legitimate video ad SDKs and render video ads in a transparent player positioned outside the visible screen so the device owner sees nothing, reaching 40 billion bid requests a day alongside residential proxy modules.

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR检测应用创建负坐标或零透明度屏幕外SurfaceView高频解码视频流及未声明开启后台住宅代理转发的欺诈行为。

## 5. 权威一手信源
- [Satori Threat Intelligence Disruption: BADBOX 3.0 and PEACHPIT Ad Fraud Operation](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-3-0-hides-the-largest-ad-fraud-operation-ever-disclosed-inside-infected-tv-boxes/)
- [PEACHPIT Mobile Ad-Fraud Botnet Technical Advisory](https://www.bsi.bund.de/EN/Themen/Verbraucherinnen-und-Verbraucher/Cyber-Sicherheitslage/Methoden-der-Cyber-Kriminalitaet/Botnetze/Steckbriefe-aktueller-Botnetze/Steckbriefe/PEACHPIT/peachpit_node.html)
