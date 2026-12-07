---
title: "[事件] 新加坡CSA与Google全球首发Google Play Protect互联网侧载高危金融权限自动阻断试点（应对社工诱导关闭防护）"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "新加坡"
date: "2024-02"
hop: "Hop-134A"
ui_self_check: "新加坡网络安全局（CSA）与Google于2024年2月全球首发Play Protect增强防诈试点，自动阻断经浏览器、即时通讯或文件管理器侧载且请求金融盗刷高危权限的APK安装。"
---

# [事件] 新加坡CSA与Google全球首发Google Play Protect互联网侧载高危金融权限自动阻断试点（应对社工诱导关闭防护）

## 0. §四.4 界面诱骗一句话自检
> 新加坡网络安全局（CSA）与Google于2024年2月全球首发Play Protect增强防诈试点，自动阻断经浏览器、即时通讯或文件管理器侧载且请求金融盗刷高危权限的APK安装。

## 1. 事件摘要与核心载体
新加坡网络安全局（CSA）与Google新加坡于2024年2月7日联合发布官方公报，宣布新加坡成为全球首个落地Google Play Protect增强防诈（Enhanced Fraud Protection）试点的国家：针对诈骗团伙频繁通过社工话术诱骗受害者从浏览器、聊天软件或文件管理器进行互联网侧载（Internet Sideloading）并关闭安全提示、进而盗取金融资金的严峻态势（调研显示尽管民众自认具备防诈信心，仍有二分之一在线用户曾遭遇诈骗），该机制在安装阶段直接自动阻止请求金融窃密高频敏感权限的侧载应用落地，成为后续推广至全球多国的端侧反侧载诱骗标杆方案。

## 2. 端侧交互行为链（4 阶段）
1. 涉诈团伙以低价优惠、客服退款或紧急核验话术诱骗新加坡Android用户经浏览器、聊天软件或文件管理器下载恶意APK → 2. 话术进一步诱导受害者忽略系统安全警示并试图完成互联网侧载安装 → 3. Google Play Protect增强防诈机制在安装瞬间检测该侧载包声明的高危金融窃密权限并强制自动阻断安装 → 4. 有效截断后续无障碍、短信与通知监听等高危权限诱导链

## 3. 权威披露核心信号与界面诱骗机制
> 新加坡CSA与Google联合首发的Play Protect增强防护直接阻断经浏览器、聊天应用或文件管理器侧载且索取金融窃密高危权限的APK安装。

## 4. 3B Agent 端侧防御与检测要点
端侧SG与安装守卫应借鉴CSA+Google阻断范式，对浏览器/IM/文件管理器来源且声明无障碍、通知监听、READ_SMS或设备管理器权限的侧载包默认执行硬阻断。

## 5. 权威一手信源
- [Google partners with CSA Singapore to pilot enhanced Android anti-scam sideloading protection - CSA Singapore](https://www.csa.gov.sg/news-events/press-releases/google-partners-with-the-cyber-security-agency-of-singapore-to-pilot-a-new-enhanced-security-feature-to-better-protect-android-mobile-users-from-scams/)
