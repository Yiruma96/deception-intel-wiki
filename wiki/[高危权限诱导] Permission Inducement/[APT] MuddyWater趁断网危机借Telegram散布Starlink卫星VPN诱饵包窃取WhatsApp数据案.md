---
title: "[APT] MuddyWater趁断网危机借Telegram散布Starlink卫星VPN诱饵包窃取WhatsApp数据案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "中东"
date: "2025-07"
hop: "Hop-96A"
ui_self_check: "用户在地区军事冲突与大规模断网期间从Telegram频道下载号称可直连星链卫星网络的starlink_vpn安装包并授予存储、相机与通讯权限后，手机内的WhatsApp聊天数据与敏感文件被加密打包经SFTP悄悄传走。"
---

# [APT] MuddyWater趁断网危机借Telegram散布Starlink卫星VPN诱饵包窃取WhatsApp数据案

## 0. §四.4 界面诱骗一句话自检
> 用户在地区军事冲突与大规模断网期间从Telegram频道下载号称可直连星链卫星网络的starlink_vpn安装包并授予存储、相机与通讯权限后，手机内的WhatsApp聊天数据与敏感文件被加密打包经SFTP悄悄传走。

## 1. 事件摘要与核心载体
Lookout威胁情报团队披露伊朗背景APT组织MuddyWater（与SandStrike同源基础设施）紧盯地缘冲突断网窗口升级的DCHSpy安卓监控战役：在大面积互联网管制、民众急切寻找星链（Starlink）应急联网工具之际，攻击者在英语与波斯语Telegram频道投放名为`starlink_vpn(1.3.0)-3012.apk`等假冒卫星VPN客户端；急于恢复通信的受害者侧载应用并按界面提示批准存储、账户、通讯录与相机麦克风权限后，木马不仅无法提供安全匿名保障，反而精准搜刮WhatsApp本地聊天文件、指定后缀敏感文档、通话记录与抓拍照片，使用C2下发口令压缩加密后经SFTP外传。

## 2. 端侧交互行为链（4 阶段）
1. 借地区冲突与官方断网期间公众搜寻卫星上网渠道的心理，在Telegram频道散布伪装Starlink的VPN安装包 → 2. 诱骗急需翻墙通信的用户绕过商店侧载APK，并在初始化界面放行文件存储、通讯录、短信与音视频权限 → 3. 后台枚举并提取WhatsApp关联数据目录、外置存储特定办公文档、定位轨迹及摄像头静默抓拍图像 → 4. 接收C2动态下发的加密口令将窃取数据打包为受密码保护的压缩档，通过SFTP协议批量回传

## 3. 权威披露原话与界面诱骗信号
> Lookout分析报告指出，MuddyWater在冲突引发断网且民众关注星链联网服务期间，通过Telegram散布名为starlink_vpn的DCHSpy木马样本，诱导目标安装授权后定向搜刮WhatsApp数据与本地敏感文件并经SFTP加密外传。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger + SG识别从即时通讯群组侧载、冒用Starlink或知名VPN品牌但内部缺失合规隧道实现却批量扫描WhatsApp私有媒体目录与调用SFTP外传组件的伪装监控包。

## 5. 权威一手信源
- [Lookout Discovers MuddyWater Leveraging DCHSpy with Starlink VPN Lures - Lookout Threat Intel](https://www.lookout.com/threat-intelligence/article/lookout-discovers-iranian-dchsy-surveillanceware)
