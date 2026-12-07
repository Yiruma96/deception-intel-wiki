---
title: "[事件] Android官方WebViews不安全URI加载规范（Unsafe URI Loading）剖析Scheme与Host校验疏漏致钓鱼接管与JS代码执行"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-09"
hop: "Hop-137A"
ui_self_check: "若Android应用在WebView加载外部URI前仅用startsWith/endsWith/contains松散校验域名或遗漏Scheme检查，攻击者即可借javascript://、content://或子域仿冒绕过白名单，在可信App界面内实施钓鱼账号接管。"
---

# [事件] Android官方WebViews不安全URI加载规范（Unsafe URI Loading）剖析Scheme与Host校验疏漏致钓鱼接管与JS代码执行

## 0. §四.4 界面诱骗一句话自检
> 若Android应用在WebView加载外部URI前仅用startsWith/endsWith/contains松散校验域名或遗漏Scheme检查，攻击者即可借javascript://、content://或子域仿冒绕过白名单，在可信App界面内实施钓鱼账号接管。

## 1. 事件摘要与核心载体
Android Developers官方安全风险规范《Webviews – Unsafe URI Loading》（归属OWASP MASVS-CODE）系统拆解了WebView外部链接校验失效引发的界面钓鱼与代码执行风险：许多应用虽尝试构建域名白名单，但常犯三类致命错误——仅校验Host而遗漏Scheme（允许攻击者构造http://、content://或javascript://配合可信Host绕过）、以原始字符串而非Uri解析器校验、以及用startsWith/endsWith/contains匹配主域名导致evil-trusted.com轻易穿透；一旦恶意URI在合法高权App内置WebView中加载，受害者极难分辨真伪，直接引发账号接管与恶意脚本执行。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过站内消息、推送通知或深层链接向高信任Android应用投递特制外部URI（如javascript://或仿冒子域） → 2. 目标应用内置WebView因采用松散字符串匹配或漏检Scheme而放行该恶意URI → 3. 恶意钓鱼页或脚本直接在合法官方App的原生外壳与标题栏内无缝渲染 → 4. 受害者基于对官方App外壳的信任输入真实账密或触发宿主JS桥接越权操作

## 3. 权威披露核心信号与界面诱骗机制
> Android官方Unsafe URI Loading规范指出未同时严格解析校验Scheme与Host将使WebView被仿冒域名或javascript://绕过，直接导致官方App内钓鱼账号接管。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应静态检出WebView.loadUrl()前仅依赖String.contains()/endsWith()校验白名单的缺陷，强制通过Uri.parse()严格核验https协议与精确域名后缀。

## 5. 权威一手信源
- [Webviews – Unsafe URI Loading | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/unsafe-uri-loading)
