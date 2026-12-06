---
title: "[事件] FireScam高仿俄罗斯RuStore商店分发假Telegram高级版抢占更新所有权与通知监听窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄语区与全球"
date: "2025-01"
hop: "Hop-97A"
ui_self_check: "受害者访问托管于GitHub Pages的高仿俄罗斯官方应用市场RuStore页面下载安装器获取“Telegram Premium”，按向导批准安装未知应用、通知监听与剪贴板权限后，不仅登录凭据被盗，正版应用商店也无法覆盖更新该假包。"
---

# [事件] FireScam高仿俄罗斯RuStore商店分发假Telegram高级版抢占更新所有权与通知监听窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者访问托管于GitHub Pages的高仿俄罗斯官方应用市场RuStore页面下载安装器获取“Telegram Premium”，按向导批准安装未知应用、通知监听与剪贴板权限后，不仅登录凭据被盗，正版应用商店也无法覆盖更新该假包。

## 1. 事件摘要与核心载体
CYFIRMA与ThaiCERT于2025年1月披露架构精密的多阶段安卓窃密远控木马FireScam：攻击者在`github.io`搭建像素级仿冒俄罗斯主流应用商店RuStore的下载页，诱导用户先下载经DexGuard加密的商店加载器`GetAppsRu.apk`；该加载器不仅索取存储与安装包管理权限释放二阶段`Telegram Premium.apk`，更滥用Android 14引入的`ENFORCE_UPDATE_OWNERSHIP`（强制更新所有权）权限将自身声明为唯一合法更新源——从而阻断正版应用市场或安全机制后续覆盖升级；二阶段应用随即弹出高仿Telegram WebView登录页窃取账密，并诱导开启`NotificationListenerService`持续监听全机通知、屏幕亮灭、电商交易与密码管理器剪贴板数据实时同步至Firebase。

## 2. 端侧交互行为链（4 阶段）
1. 在GitHub Pages部署高仿RuStore应用商店门户，诱导想免费体验会员功能的用户侧载`GetAppsRu.apk`商店加载器 → 2. 加载器申请未知来源安装权并声明`ENFORCE_UPDATE_OWNERSHIP`锁定更新所有权，落地二阶段`Telegram Premium.apk` → 3. 弹出逼真的Telegram WebView登录框骗取账号验证码，并引导开启通知监听、短信读取与悬浮窗权限 → 4. 后台建立Firebase WebSocket双向通道，全天候监控入站通知、电商支付状态与剪贴板口令并阻止外部正版渠道覆盖修复

## 3. 权威披露原话与界面诱骗信号
> CYFIRMA与安全响应中心通告指出，FireScam通过托管在GitHub上的高仿RuStore页面诱装GetAppsRu加载器，滥用ENFORCE_UPDATE_OWNERSHIP锁死应用更新控制权以维持持久化，进而释放假Telegram Premium诱导授予通知监听与短信权限窃取交易及凭据。

## 4. 3B Agent 端侧防御与检测要点
在端侧SG + HSDR层审计非系统预装商店包异常声明`ENFORCE_UPDATE_OWNERSHIP`锁定知名IM包名的行为，并拦截侧载WebView套壳应用同时绑定`NotificationListenerService`与高频监听剪贴板。

## 5. 权威一手信源
- [FireScam Android Malware Poses as Telegram Premium via Fake RuStore to Steal Notifications & Data - The Hacker News](https://thehackernews.com/2025/01/firescam-android-malware-poses-as.html)
- [Advisory: FireScam Malware Masquerades as RuStore & Telegram Premium App - ThaiCERT](https://www.thaicert.or.th/en/2025/01/06/firescam-malware-on-android-masquerades-as-telegram-premium-app-to-steal-user-data/)
