---
title: "[事件] 假加密交易平台借appleabc1第三方分发站诱导安装mobileconfig采集UDID注册超级签名并双端投递恶意包案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球（欧美与亚太加密投资受害者）"
date: "2021-05"
hop: "Hop-101B"
ui_self_check: "受害者在社交交友推荐下打开高仿知名加密货币交易App下载页，苹果设备被引导点击“第一步：安装描述文件验证设备”批准mobileconfig读取本机UDID完成开发者账号绑定后自动下发免越狱恶意交易包，安卓设备则直接引导侧载同款高危APK。"
---

# [事件] 假加密交易平台借appleabc1第三方分发站诱导安装mobileconfig采集UDID注册超级签名并双端投递恶意包案

## 0. §四.4 界面诱骗一句话自检
> 受害者在社交交友推荐下打开高仿知名加密货币交易App下载页，苹果设备被引导点击“第一步：安装描述文件验证设备”批准mobileconfig读取本机UDID完成开发者账号绑定后自动下发免越狱恶意交易包，安卓设备则直接引导侧载同款高危APK。

## 1. 事件摘要与核心载体
Sophos安全团队揭露滥用苹果Ad-Hoc测试机制（俗称“超级签名”）与双端分流页面规模化投递虚假金融交易客户端的端侧权限诱导链：诈骗团伙依托`appleabc1[.]com`、`abcv120[.]com`等第三方违规分发平台仿冒头部股票与加密货币交易所官方下载页；苹果端用户点击下载时，页面首先下发一枚内含服务器回调URL与UUID清单的`.mobileconfig`配置描述文件，手把手引导用户进入系统设置输入锁屏密码点击“安装”——安装瞬间设备唯一硬件标识符（UDID）即被自动POST回传攻击者后台并动态写入个人Apple开发者账号设备列表，紧接着无缝推送绕过App Store审查的重签名IPA客户端（Android访问者则同页分流引导关闭未知来源限制侧载恶意APK）。

## 2. 端侧交互行为链（4 阶段）
1. 社工引流至托管在`appleabc1[.]com`、`abcv120[.]com`等第三方签名分发平台的高仿知名加密货币与证券交易App官方下载页 → 2. 页面引导苹果用户先下载并前往系统设置批准安装设备注册`.mobileconfig`描述文件（Android端同步引导放行侧载APK） → 3. 描述文件生效瞬间将本机硬件`UDID`自动上报至超级签名服务器，实时将该设备注册进攻击者控制的Apple开发者测试名额 → 4. 自动触发`itms-services://`在线安装免App Store审核的恶意交易客户端，全面接管受害者充值转账与账户凭据

## 3. 权威披露原话与界面诱骗信号
> Sophos调查报告披露，仿冒加密货币交易应用的黑产利用appleabc1[.]com等分发站诱导用户安装mobileconfig清单文件以自动采集上报设备UDID、将其注册至开发者账号并下发绕过官方商店审查的恶意安装包。

## 4. 3B Agent 端侧防御与检测要点
在page-tagger层精准识别包含`Profile Service / UDID获取回调（PayloadType=Profile Service）`特征的第三方超级签名分发页（如两步式“先装描述文件再装App”引导UI），并在端侧提醒用户此类描述文件本质为绕过官方应用商店安全审查的高危侧载通道。

## 5. 权威一手信源
- [Fake Android and iOS Trading & Cryptocurrency Apps Distributed via .mobileconfig UDID Registration - Sophos](https://www.sophos.com/en-us/blog/fake-android-and-ios-apps-disguise-as-trading-and-cryptocurrency-apps)
