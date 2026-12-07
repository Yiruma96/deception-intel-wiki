---
title: "[事件] Android Deep Link劫持与App Links域核验规范（2026-10更新）：ACTION_APP_OPEN_BY_DEFAULT_SETTINGS诱导接管支付与OAuth回调链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-146A"
ui_self_check: "2026年10月更新的Android不安全深链风险与App Links核验规范明确未配置android:autoVerify的深链可被恶意应用抢注截获OAuth令牌与支付跳转，并警示恶意App借ACTION_APP_OPEN_BY_DEFAULT_SETTINGS诱导用户手动将其设为目标域名默认打开方式。"
---

# [事件] Android Deep Link劫持与App Links域核验规范（2026-10更新）：ACTION_APP_OPEN_BY_DEFAULT_SETTINGS诱导接管支付与OAuth回调链

## 0. §四.4 界面诱骗一句话自检
> 2026年10月更新的Android不安全深链风险与App Links核验规范明确未配置android:autoVerify的深链可被恶意应用抢注截获OAuth令牌与支付跳转，并警示恶意App借ACTION_APP_OPEN_BY_DEFAULT_SETTINGS诱导用户手动将其设为目标域名默认打开方式。

## 1. 事件摘要与核心载体
综合Android Developers于2026年10月更新的《Unsafe use of deep links》与《Verify App Links》官方指南：Android允许多个应用为同一自定义Scheme或未验证HTTP/HTTPS深链注册Intent Filter，若缺乏android:autoVerify与服务端assetlinks.json双向核验，恶意应用即可截获发往正版网银、钱包或社交App的OAuth登录回调与支付深链；尽管Android 12+收紧了未验证Web Intent默认打开权限，但系统仍提供ACTION_APP_OPEN_BY_DEFAULT_SETTINGS入口允许应用引导用户在系统设置中手动勾选“默认打开受支持的链接”，成为钓鱼应用诱导抢占金融域名的隐蔽入口。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用在清单中抢注主流网银、加密钱包或支付平台的自定义Deep Link Scheme及HTTPS域名Intent Filter → 2. 针对Android 12+域核验拦截，恶意应用弹出“一键开启极速打开/防链接打不开”引导窗，调用ACTION_APP_OPEN_BY_DEFAULT_SETTINGS诱骗用户在系统设置勾选关联目标域名 → 3. 受害者在短信、邮件或浏览器点击正版OAuth登录确认或支付跳转链接时，流量被劫持拉起恶意应用界面窃取授权Token或篡改收款方 → 4. 端侧SG与HSDR需审计侧载应用声明知名金融域名Intent Filter及引导打开默认链接设置页的异常行为

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年10月深链安全规范指出未启用android:autoVerify易致深链劫持，且须防范恶意应用借ACTION_APP_OPEN_BY_DEFAULT_SETTINGS诱导抢占默认域名。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应将非官方签名APK在Intent Filter中声明知名银行/支付/社交域名或自定义Scheme列为深链劫持高危特征，并阻断其诱导开启默认打开链接设置。

## 5. 权威一手信源
- [Unsafe use of deep links | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/unsafe-use-of-deeplinks)
- [Verify App Links | App architecture - Android Developers](https://developer.android.com/training/app-links/verify-applinks)
