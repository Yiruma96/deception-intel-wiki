---
title: "[事件] 波兰CERT Polska经典剖析GMBot开创Android动态目标清单与WebView HTML覆盖层（移动端WebInjects）范式"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲与全球"
date: "2015-10"
hop: "Hop-134A"
ui_self_check: "CERT Polska剖析GMBot将PC端Zeus式动态WebInjects范式移植至Android：实时轮询前台目标银行包名，从C2拉取对应HTML钓鱼片段并在WebView全屏覆盖层中渲染骗取账密与信用卡号。"
---

# [事件] 波兰CERT Polska经典剖析GMBot开创Android动态目标清单与WebView HTML覆盖层（移动端WebInjects）范式

## 0. §四.4 界面诱骗一句话自检
> CERT Polska剖析GMBot将PC端Zeus式动态WebInjects范式移植至Android：实时轮询前台目标银行包名，从C2拉取对应HTML钓鱼片段并在WebView全屏覆盖层中渲染骗取账密与信用卡号。

## 1. 事件摘要与核心载体
波兰国家CERT（CERT Polska）发布经典技术报告《GMBot: Android poor man's “webinjects”》，系统记录了Android银行木马从硬编码静态钓鱼弹窗迈向云端动态下发HTML覆盖层（移动端WebInjects）的架构演进：GMBot不再依赖桌面端配合，而是从C2动态同步受攻击银行App目标清单及对应的定制HTML钓鱼片段；一旦后台监测到用户打开清单中的合法银行客户端，GMBot立即在顶层拉起WebView渲染高仿银行登录/绑卡HTML页面，诱导受害者误以为系官方原生界面而主动提交账密与信用卡敏感信息。

## 2. 端侧交互行为链（4 阶段）
1. GMBot伪装常规工具落地Android设备并从C2动态拉取目标银行清单与配套HTML钓鱼模板 → 2. 后台持续检测前台运行的应用程序包名 → 3. 当受害者启动目标网银App瞬间，木马立即拉起顶层WebView覆盖层渲染对应银行HTML登录/绑卡表单 → 4. 受害者无感输入真实账密与信用卡信息，凭证直接回传C2服务器

## 3. 权威披露核心信号与界面诱骗机制
> CERT Polska指出GMBot通过动态同步目标清单并在目标网银前台拉起WebView渲染C2下发的HTML片段，奠定了移动端动态WebInjects覆盖层攻击范式。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger应识别“合法银行App刚切至前台毫秒内，陌生包名突发全屏WebView覆盖包含账密/卡号输入框”的动态覆盖层注入模式并立即拦截。

## 5. 权威一手信源
- [GMBot: Android poor man's “webinjects” - CERT Polska](https://cert.pl/en/posts/2015/10/gmbot-android-poor-mans-webinjects/)
