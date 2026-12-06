---
title: "[事件] macOS第三方应用Sparkle更新框架遭HTTP中间人劫持弹出伪造新版本升级框诱导点击执行恶意代码实证"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-02"
hop: "Hop-88B"
ui_self_check: "受害者在公共Wi-Fi下打开VLC、Sketch或SequelPro等常用Mac正版软件检查更新时，弹出带真实应用图标的Sparkle版本升级窗口，内嵌更新日志WebView直接执行攻击者注入脚本或诱导点击Install更新木马。"
---

# [事件] macOS第三方应用Sparkle更新框架遭HTTP中间人劫持弹出伪造新版本升级框诱导点击执行恶意代码实证

## 0. §四.4 界面诱骗一句话自检
> 受害者在公共Wi-Fi下打开VLC、Sketch或SequelPro等常用Mac正版软件检查更新时，弹出带真实应用图标的Sparkle版本升级窗口，内嵌更新日志WebView直接执行攻击者注入脚本或诱导点击Install更新木马。

## 1. 事件摘要与核心载体
安全研究员Radek（VulnSec）披露波及数百款知名macOS第三方应用（含旧版VLC、Sketch、SequelPro、Adium、uTorrent等）的Sparkle自动更新框架劫持链路：由于大量应用在Info.plist中将SUFeedURL更新源配置为明文HTTP，局域网中间人可实时篡改AppCast XML响应调高版本号，在应用原生升级弹窗的WebKit视图中直接执行任意JavaScript并诱导用户点击安装伪造更新包。

## 2. 端侧交互行为链（4 阶段）
1. 受害者在公共无线网运行配置了明文HTTP更新源的正版macOS桌面应用触发版本检查 → 2. 局域网攻击者拦截篡改Sparkle AppCast XML响应注入高版本号与恶意HTML/JS脚本 → 3. 正版应用弹出原生受信任的软件升级提示窗并在发行说明WebKit框内立即执行注入脚本 → 4. 重定向读取本地敏感文件或诱导用户点击弹窗Install Update按钮下载部署木马安装包

## 3. 权威披露原话与界面诱骗信号
> The vulnerability exists in Mac OS X applications using the Sparkle Updater framework over unencrypted HTTP AppCast feeds, allowing a MITM attacker to bump the version in the XML response, inject JavaScript into the update prompt's WebKit view, and hijack the update.

## 4. 3B Agent 端侧防御与检测要点
通过SG静态扫描本机已安装macOS应用Info.plist中的SUFeedURL配置强制拦截明文HTTP更新源，并由HSDR监控Sparkle升级WebView派生的异常外部跳转与载荷下载。

## 5. 权威一手信源
- [How I discovered a Sparkle Updater vulnerability in hundreds of Mac OS X applications](https://vulnsec.com/2016/osx-apps-vulnerabilities/)
- [Sparkle Updater vulnerability puts huge number of Mac apps at risk of hijacking](https://9to5mac.com/2016/02/09/sparkle-vulnerability-os-x/)
