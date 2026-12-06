---
title: "[事件] SoumniBot伪装韩国金融认证应用诱导侧载安装并窃取端侧NPKI数字证书案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "韩国"
date: "2024-04"
hop: "Hop-71B"
ui_self_check: "受害者在钓鱼短信跳转的仿冒韩国金融机构与安全认证安装页面，被办理信贷核验或安全升级需侧载专用客户端并授予存储与短信权限的话术欺骗完成安装，导致桌面图标隐藏且本地韩国网银NPKI公私钥数字证书被打包盗走。"
---

# [事件] SoumniBot伪装韩国金融认证应用诱导侧载安装并窃取端侧NPKI数字证书案

## 0. §四.4 界面诱骗一句话自检
> 受害者在钓鱼短信跳转的仿冒韩国金融机构与安全认证安装页面，被办理信贷核验或安全升级需侧载专用客户端并授予存储与短信权限的话术欺骗完成安装，导致桌面图标隐藏且本地韩国网银NPKI公私钥数字证书被打包盗走。

## 1. 事件摘要与核心载体
卡巴斯基披露专攻韩国用户的SoumniBot银行木马，利用安卓Manifest解析漏洞构造畸形APK逃避查杀，诱骗侧载伪装金融认证应用。启动后立即隐藏图标，静默上传短信并遍历外部存储将韩国网银NPKI数字证书目录打包外传。

## 2. 端侧交互行为链（4 阶段）
1. 短信引流伪装韩国金融安全认证客户端诱骗用户开启未知来源侧载安装 → 2. 利用Android清单解析器容错差异封装畸形APK头绕过静态查杀引擎 → 3. 启动后立即隐藏桌面图标并通过MQTT长连接持久运行后台监控服务 → 4. 遍历外部存储压缩窃取NPKI网银数字证书文件并同步拦截短信验证码

## 3. 权威披露原话与界面诱骗信号
> These files are digital certificates issued by Korean banks to their clients and used for signing in to online banking services or confirming banking transactions.

## 4. 3B Agent 端侧防御与检测要点
严禁通过短信链接侧载金融认证安装包，端侧解析引擎须对齐系统底层Manifest容错逻辑并拦截安装后即刻隐藏桌面图标与遍历NPKI目录的行为。

## 5. 权威一手信源
- [SoumniBot: the new Android banker's unique techniques | Kaspersky Securelist](https://securelist.com/soumnibot-android-banker-obfuscates-app-manifest/112334/)
- [SoumniBot - Android banking malware | Broadcom Symantec](https://www.broadcom.com/support/security-center/protection-bulletin/soumnibot-android-banking-malware)
