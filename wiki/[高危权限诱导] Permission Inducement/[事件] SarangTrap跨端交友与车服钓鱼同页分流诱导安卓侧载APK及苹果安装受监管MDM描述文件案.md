---
title: "[事件] SarangTrap跨端交友与车服钓鱼同页分流诱导安卓侧载APK及苹果安装受监管MDM描述文件案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "东亚与全球"
date: "2025-09"
hop: "Hop-100A"
ui_self_check: "受害者在搜索结果点进带本地语言热词与表情符号的交友或云盘分享网页，页面自动按手机系统给出定制图文教程：安卓用户被引导侧载未签名APK并授予全套隐私权限，苹果用户则被诱导安装请求managedConfiguration准MDM监管特权的mobileconfig描述文件。"
---

# [事件] SarangTrap跨端交友与车服钓鱼同页分流诱导安卓侧载APK及苹果安装受监管MDM描述文件案

## 0. §四.4 界面诱骗一句话自检
> 受害者在搜索结果点进带本地语言热词与表情符号的交友或云盘分享网页，页面自动按手机系统给出定制图文教程：安卓用户被引导侧载未签名APK并授予全套隐私权限，苹果用户则被诱导安装请求managedConfiguration准MDM监管特权的mobileconfig描述文件。

## 1. 事件摘要与核心载体
Zimperium zLabs与移动端钓鱼方法论研究剖析了跨Android与iOS/Apple生态一体化运作的`SarangTrap`双端社工分发体系：攻击者批量注册数十个伪装私密交友、云端相册共享及汽车服务的钓鱼域名，在网页`<title>`中堆砌本地语言关键词与Emoji表情推高搜索引擎自然排名；同一个着陆页同时托管双平台分步诱导向导——针对Android访客直接推送未签名APK或伪造“第三方应用商店”加载器诱导开启未知来源与后台监控权限；针对苹果访客则利用`itms-services://`协议或HTTPS直链投递恶意`.mobileconfig`配置描述文件，请求`com.apple.managedConfiguration`或`com.apple.sharedlicenses`载荷并收集UDID将终端拉入准MDM受控状态推送签名木马。

## 2. 端侧交互行为链（4 阶段）
1. 批量搭建交友、私密云盘与车服主题网站，利用本地化词汇加Emoji实施SEO投毒吸引移动端搜索点击 → 2. 单一落地页根据访客操作系统动态渲染双轨安装教程：Android端诱导下载未签名APK或假第三方商店客户端 → 3. 苹果端通过`itms-services://`或描述文件直链诱导用户在系统设置批准含`managedConfiguration`等准MDM接管载荷的`.mobileconfig` → 4. 双端同步达成持久化驻留：Android端滥用无障碍与通知短信权限搜刮隐私，苹果端窃取设备UDID并静默推送受控企业签名间谍包

## 3. 权威披露原话与界面诱骗信号
> 基于Zimperium揭露的SarangTrap活动及移动钓鱼攻防总结显示，攻击者通过Emoji SEO将目标引流至同一双端钓鱼着陆页：向Android用户分发未签名或假商店APK诱导越权收集数据，向Apple用户投递请求com.apple.managedConfiguration等载荷的恶意mobileconfig将设备注册为准MDM受控终端。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger应针对同页并列包含`.apk`直链、`itms-services://`企业分发协议与`.mobileconfig`系统设置分步安装截图的跨端钓鱼模板建立高置信度联合特征拦截。

## 5. 权威一手信源
- [SarangTrap Campaign: Cross-Platform SEO Phishing Delivering Unsigned Android APKs & Malicious MDM mobileconfig Profiles - HackTricks](https://hacktricks.wiki/zh/generic-methodologies-and-resources/phishing-methodology/mobile-phishing-malicious-apps.html)
