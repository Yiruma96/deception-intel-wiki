---
title: "[事件] Frogblight借土耳其法院立案短信诱装应用并内嵌真实政务官网充当跳板套取银行凭据与短信案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "土耳其"
date: "2025-12"
hop: "Hop-98A"
ui_self_check: "受害者收到“您涉诉案件卷宗待查阅”的紧急短信点击链接安装卷宗查看器或假Chrome浏览器，批准短信读写权限并在应用内跳转到真实的政府电子政务门户选择“使用网上银行登录”时，输入的网银账密与2FA短信被外层宿主应用全盘截留。"
---

# [事件] Frogblight借土耳其法院立案短信诱装应用并内嵌真实政务官网充当跳板套取银行凭据与短信案

## 0. §四.4 界面诱骗一句话自检
> 受害者收到“您涉诉案件卷宗待查阅”的紧急短信点击链接安装卷宗查看器或假Chrome浏览器，批准短信读写权限并在应用内跳转到真实的政府电子政务门户选择“使用网上银行登录”时，输入的网银账密与2FA短信被外层宿主应用全盘截留。

## 1. 事件摘要与核心载体
Kaspersky于2025年12月披露针对土耳其储户快速迭代的MaaS型安卓银行间谍木马Frogblight：攻击者发送恐吓式涉诉传票钓鱼短信（Smishing），诱导惊慌失措的收件人下载伪装成“法院卷宗查询客户端”或Chrome浏览器的APK并批准短信收发与存储权限；与传统完全自绘粗糙假页面的木马不同，Frogblight在自身受控WebView中直接加载真实合法的土耳其官方电子政务（e-Devlet）登录门户作为中间信任跳板——由于土耳其政务系统原生支持跳转各家商业银行网银完成实名身份核验，受害者在看到百分百真实的政务界面后彻底卸下防备输入银行凭据，外层恶意WebView随即通过注入脚本连同拦截的2FA短信一并窃走。

## 2. 端侧交互行为链（4 阶段）
1. 群发谎称收件人卷入司法诉讼需立即查阅电子卷宗的钓鱼短信，诱导侧载专用卷宗查询App或伪装Chrome安装包 → 2. 启动时索取短信读取、任意短信发送、已装应用枚举及本地目录访问等间谍权限 → 3. 应用内受控WebView直接导航至真实的官方电子政务认证入口，利用政务支持“网银联合登录”的真实业务流充当信任背书跳板 → 4. 受害者在网银核验环节输入卡号口令瞬间由宿主WebView注入JS截获明文，同步配合后台短信劫持夺取双因素动态码

## 3. 权威披露原话与界面诱骗信号
> Kaspersky技术报告披露，Frogblight借虚构法院诉讼短信诱骗土耳其用户手动安装伪装应用并授予短信读写权限，巧妙利用真实的政府官方网站作为中间交互环节博取信任，从而在用户通过网银通道核验身份时窃取银行凭据与验证短信。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR禁止未签名或非官方浏览器侧载APK在内嵌WebView加载国家级电子政务（e-Devlet）与银行OAuth联合认证域名时调用`evaluateJavascript`或`addJavascriptInterface`注入监听脚本。

## 5. 权威一手信源
- [Frogblight Banking Trojan Uses Official Government Websites as Intermediary to Steal Banking Credentials - Securelist](https://securelist.com/frogblight-banker/118440/)
