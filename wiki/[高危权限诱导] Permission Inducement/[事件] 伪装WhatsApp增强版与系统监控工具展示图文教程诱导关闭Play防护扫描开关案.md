---
title: "[事件] 伪装WhatsApp增强版与系统监控工具展示图文教程诱导关闭Play防护扫描开关案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-10"
hop: "Hop-81B"
ui_self_check: "受害者在Google Play商店右上角齿轮设置界面中，被防误报卸载与保障增强功能正常运行的分步图文话术诱导，手动关闭了Play防护应用安全扫描与告警通知开关。"
---

# [事件] 伪装WhatsApp增强版与系统监控工具展示图文教程诱导关闭Play防护扫描开关案

## 0. §四.4 界面诱骗一句话自检
> 受害者在Google Play商店右上角齿轮设置界面中，被防误报卸载与保障增强功能正常运行的分步图文话术诱导，手动关闭了Play防护应用安全扫描与告警通知开关。

## 1. 事件摘要与核心载体
卡巴斯基与谷歌安全团队披露伪装WhatsApp增强版及系统工具的侧载木马，通过落地页与安装内嵌图文教程诱导用户进入商店设置手动关闭Play防护扫描开关。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过第三方下载站与社交链接推广伪装WhatsApp增强版或系统辅助插件的安装包 → 2. 落地页显著位置展示图文配置指南谎称防止应用被系统误删需提前调整商店安全设置 → 3. 受害者按指引打开Google Play商店进入Play Protect齿轮菜单手动关闭安全扫描与通知开关 → 4. 失去实时查杀保护后设备静默驻留Triada或监控木马并持续窃取通讯密钥与隐私凭证

## 3. 权威披露原话与界面诱骗信号
> To prevent the app from being uninstalled, you must disable Google Play Protect and disable notifications related to Google Play Protect.

## 4. 3B Agent 端侧防御与检测要点
监测应用安装前后引导跳转商店设置关闭安全扫描的图文话术，通话或侧载窗口期禁止停用系统内置实时防护。

## 5. 权威一手信源
- [Beware of stalkerware | Securelist](https://securelist.com/beware-of-stalkerware/90264/)
- [Malicious WhatsApp mod distributed through legitimate apps - Securelist](https://securelist.com/malicious-whatsapp-mod-distributed-through-legitimate-apps/107690/)
- [What's New in Android Security and Privacy in 2025 - Google Security Blog](https://security.googleblog.com/2025/05/whats-new-in-android-security-privacy-2025.html)
