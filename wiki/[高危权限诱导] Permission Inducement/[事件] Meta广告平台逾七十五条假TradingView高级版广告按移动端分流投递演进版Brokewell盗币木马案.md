---
title: "[事件] Meta广告平台逾七十五条假TradingView高级版广告按移动端分流投递演进版Brokewell盗币木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧盟与全球"
date: "2025-08"
hop: "Hop-100A"
ui_self_check: "安卓手机用户在Facebook信息流刷到配着热门潮玩图或官方品牌的“免费领取TradingView Premium安卓版”赞助广告，点进克隆官网下载tw-update.apk并按提示放行未知来源与无障碍后，手机屏幕与加密钱包被演进版Brokewell彻底接管（而电脑端点击同一广告只会看到正常网页）。"
---

# [事件] Meta广告平台逾七十五条假TradingView高级版广告按移动端分流投递演进版Brokewell盗币木马案

## 0. §四.4 界面诱骗一句话自检
> 安卓手机用户在Facebook信息流刷到配着热门潮玩图或官方品牌的“免费领取TradingView Premium安卓版”赞助广告，点进克隆官网下载tw-update.apk并按提示放行未知来源与无障碍后，手机屏幕与加密钱包被演进版Brokewell彻底接管（而电脑端点击同一广告只会看到正常网页）。

## 1. 事件摘要与核心载体
Bitdefender Labs披露黑产从Windows桌面端向全球Android移动端大规模迁移的Meta广告系统（Malvertising）精准投毒战役：攻击者在短短一个月内投放至少75条冒充知名金融看盘软件`TradingView Premium`免费的Facebook广告（仅在欧盟即触达数万名投资者，甚至结合Labubu等潮流元素吸引点击）；广告网关实施严格的设备User-Agent分流——若安全审核员用桌面端点击仅返回随机良性页面，唯独Android手机点击会跳往克隆官网（`new-tw-view[.]online`）诱导下载双层加壳的`tw-update.apk`，释放演进版`Brokewell`木马诱导开启无障碍服务，全权接管屏幕窃取加密货币与网银资产。

## 2. 端侧交互行为链（4 阶段）
1. 在社交平台批量投放75条以上“免费解锁TradingView Premium安卓专业版”赞助广告精准圈定金融与加密交易人群 → 2. 服务端校验访问终端UA指纹：对PC端与审核爬虫展示无害页面，仅将真实Android手机重定向至像素级克隆官网 → 3. 诱导投资者下载安装`tw-update.apk`加壳加载器，按升级提示开启允许未知来源安装与AccessibilityService无障碍服务 → 4. 解包运行演进版Brokewell远控木马，捕获锁屏密码、覆盖主流看盘与加密钱包应用实施实时端侧盗币

## 3. 权威披露原话与界面诱骗信号
> Bitdefender Labs追踪报告指出，攻击者在Meta平台投放逾75条承诺免费提供TradingView Premium安卓应用的恶意广告，对桌面端访客返回良性内容躲避审查，而将Android用户导向克隆站点下载tw-update.apk，部署演进版Brokewell无障碍盗币木马。

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger对社交App内置浏览器（In-App Browser）从广告流跳往非官方域名却直接触发`*.apk`下载的行为实施强阻断，并校验金融看盘类应用官方签名证书。

## 5. 权威一手信源
- [Malvertising Campaign on Meta Pushes Fake TradingView Premium APK Dropping Evolved Brokewell Malware - Bitdefender Labs](https://www.bitdefender.com/en-us/blog/labs/malvertising-campaign-on-meta-expands-to-android-pushing-advanced-crypto-stealing-malware-to-users-worldwide)
