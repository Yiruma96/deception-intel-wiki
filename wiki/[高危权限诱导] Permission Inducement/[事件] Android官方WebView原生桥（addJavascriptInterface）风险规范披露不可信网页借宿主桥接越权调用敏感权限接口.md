---
title: "[事件] Android官方WebView原生桥（addJavascriptInterface）风险规范披露不可信网页借宿主桥接越权调用敏感权限接口"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-131A"
ui_self_check: "当持有敏感权限的Android应用在WebView中通过addJavascriptInterface暴露原生方法且加载了不可信外部网页或明文HTTP重定向时，远端恶意脚本即可免额外弹窗直接借宿主权限执行Java敏感操作。"
---

# [事件] Android官方WebView原生桥（addJavascriptInterface）风险规范披露不可信网页借宿主桥接越权调用敏感权限接口

## 0. §四.4 界面诱骗一句话自检
> 当持有敏感权限的Android应用在WebView中通过addJavascriptInterface暴露原生方法且加载了不可信外部网页或明文HTTP重定向时，远端恶意脚本即可免额外弹窗直接借宿主权限执行Java敏感操作。

## 1. 事件摘要与核心载体
Android Developers官方安全风险文档《WebView – Native bridges》（2026年10月更新）系统阐释了WebView通过addJavascriptInterface向JavaScript暴露原生桥接对象的权限越界风险：一旦宿主应用未严格限定HTTPS与域名白名单，或未在加载不可信外部链接前通过shouldInterceptRequest调用removeJavascriptInterface卸载桥接对象，攻击者即可通过钓鱼链接或中间人劫持向WebView注入恶意脚本，以宿主应用的完整权限上下文执行敏感Java接口（读取本地数据、调起敏感能力）而全程不触发新权限弹窗。

## 2. 端侧交互行为链（4 阶段）
1. 受害者使用已获批多项敏感权限但错误暴露WebView addJavascriptInterface的常用宿主应用 → 2. 攻击者通过站内信、广告位或深层链接诱导宿主WebView加载不可信外部钓鱼网页 → 3. 网页内嵌恶意JavaScript直接调用宿主未及时卸载的原生桥接对象 → 4. 远端页面免触发任何新系统权限弹窗即借宿主权限完成敏感信息窃取或静默动作执行

## 3. 权威披露核心信号与界面诱骗机制
> Android官方规范警示WebView通过addJavascriptInterface向不可信页面暴露原生桥将使远端脚本直接继承宿主应用已获批敏感权限执行Java代码。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在静态审计中检出开启setJavaScriptEnabled且向非白名单域名暴露addJavascriptInterface的高危WebView组件，禁止通过JS桥暴露敏感权限操作。

## 5. 权威一手信源
- [WebView – Native bridges | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/insecure-webview-native-bridges)
