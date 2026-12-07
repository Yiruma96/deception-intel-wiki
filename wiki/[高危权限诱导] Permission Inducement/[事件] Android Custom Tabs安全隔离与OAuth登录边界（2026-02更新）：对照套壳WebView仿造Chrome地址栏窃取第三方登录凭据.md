---
title: "[事件] Android Custom Tabs安全隔离与OAuth登录边界（2026-02更新）：对照套壳WebView仿造Chrome地址栏窃取第三方登录凭据"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-02"
hop: "Hop-152A"
ui_self_check: "2026年2月9日更新的Android Custom Tabs概览明确其运行于系统浏览器可信进程、自带Safe Browsing与共享浏览器Cookie隔离（宿主App无法窃读页面输入与Cookie），直接揭示为何仿冒OAuth钓鱼App拒绝使用Custom Tabs而执意自绘WebView假地址栏。"
---

# [事件] Android Custom Tabs安全隔离与OAuth登录边界（2026-02更新）：对照套壳WebView仿造Chrome地址栏窃取第三方登录凭据

## 0. §四.4 界面诱骗一句话自检
> 2026年2月9日更新的Android Custom Tabs概览明确其运行于系统浏览器可信进程、自带Safe Browsing与共享浏览器Cookie隔离（宿主App无法窃读页面输入与Cookie），直接揭示为何仿冒OAuth钓鱼App拒绝使用Custom Tabs而执意自绘WebView假地址栏。

## 1. 事件摘要与核心载体
Android Developers官方《Overview of Android Custom Tabs》（2026年2月9日更新）确立了移动App内嵌网页与OAuth登录的安全黄金标准：Custom Tabs由用户默认浏览器进程托管渲染，天然具备Google Safe Browsing防护、真实不可伪造的HTTPS域名地址栏，以及与宿主App隔离的共享浏览器Cookie池——宿主App既无法向页面注入JS，也无法读取用户输入的密码与Cookie。反观恶意套壳钓鱼App，往往在用户点击“使用Google/微信/银行登录”时拒绝拉起Custom Tabs，而是用自绘WebView叠加一张静态假Chrome地址栏图片诱导输入凭据。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼App在登录界面放置“使用Google/Apple/银行账号一键授权”按钮 → 2. 正规应用会唤起浏览器托管的Android Custom Tabs显示可信真实地址栏并隔离Cookie，而钓鱼App改为打开应用内自绘WebView并在顶部绘制静态假HTTPS地址栏 → 3. 受害者误信顶部“假锁图标与官方域名”而键入真实账号密码，被宿主App经WebView全量截获 → 4. 端侧page-tagger可通过识别“非浏览器进程渲染仿Chrome/Custom Tabs地址栏 + 金融/OAuth密码输入页”瞬间拦截假地址栏钓鱼

## 3. 权威披露核心信号与界面诱骗机制
> Android Custom Tabs由浏览器进程托管隔离Cookie与输入并自带Safe Browsing，任何非浏览器进程自绘假地址栏承载OAuth/银行登录即为高危钓鱼。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与HSDR应将非浏览器包名在WebView上方绘制仿Chrome/Custom Tabs地址栏且包含第三方大厂/银行登录表单的界面直接判定为凭据钓鱼。

## 5. 权威一手信源
- [Overview of Android Custom Tabs | Views - Android Developers](https://developer.android.com/develop/ui/views/layout/webapps/overview-of-android-custom-tabs)
