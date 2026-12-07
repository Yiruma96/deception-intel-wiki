---
title: "[事件] Apple Platform Security《Handoff security》：跨端接力域验证与原生App回退URL不受开发商域名限制的跨设备钓鱼跳转盲区"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2021-02"
hop: "Hop-146B"
ui_self_check: "Apple官方Handoff安全文档在阐明BLE 4.2 + AES-256-GCM跨端接力加密的同时，明确披露当接收端未安装对应原生App时，源App指定的Fallback URL不受开发商控制域名限制，形成从移动端恶意App向Mac默认浏览器无缝投递钓鱼/ClickFix页的潜在跳板。"
---

# [事件] Apple Platform Security《Handoff security》：跨端接力域验证与原生App回退URL不受开发商域名限制的跨设备钓鱼跳转盲区

## 0. §四.4 界面诱骗一句话自检
> Apple官方Handoff安全文档在阐明BLE 4.2 + AES-256-GCM跨端接力加密的同时，明确披露当接收端未安装对应原生App时，源App指定的Fallback URL不受开发商控制域名限制，形成从移动端恶意App向Mac默认浏览器无缝投递钓鱼/ClickFix页的潜在跳板。

## 1. 事件摘要与核心载体
Apple官方《Handoff security》详述了iPhone、iPad与Mac之间依托BLE 4.2、APNs与256位AES-GCM密钥实现的跨设备活动接力机制：从浏览器接力至原生App时，系统强制校验App对目标域名的合法控制权；但官方文档同时明确披露了一个极易被忽视的反向边界——当原生App发起Handoff且接收端Mac未安装同一原生App时，系统会在Mac Dock栏展示默认浏览器接力图标，点击后直接加载源App指定的Fallback URL，且“系统并不要求该Fallback URL局限于源App开发者控制的域名”。攻击者可借此从手机端灰产App向同账号Mac无缝接力打开ClickFix或假DMG下载页，利用用户对自有设备Dock接力图标的高度信任降低防备。

## 2. 端侧交互行为链（4 阶段）
1. 受害者在iPhone上运行某灰产或恶意伪装App，该App注册了一个指向外部macOS假安装器或ClickFix页面的Handoff Fallback URL → 2. 因Mac端未安装该移动App，macOS Dock栏随即弹出带有Safari/默认浏览器角标的原生Handoff接力图标 → 3. 受害者基于“这是我自己iPhone接力过来的页面”的心理惯性点击图标，Mac浏览器直接打开不受域名归属校验的外部恶意落地页 → 4. 端侧防线不应对源自Handoff跨端接力打开的浏览器页面放松钓鱼、DMG下载与Terminal粘贴检测

## 3. 权威披露核心信号与界面诱骗机制
> Apple Handoff官方文档明确源App向未装同款App的接收端推送Fallback URL时不受开发商域名限制，可被利用作为手机向Mac投递钓鱼页的信任跳板。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR与浏览器防线应对Handoff接力拉起的新开网页保持与外部邮件/短信链接同等级的钓鱼、ClickFix与DMG落地拦截策略。

## 5. 权威一手信源
- [Handoff security - Apple Support](https://support.apple.com/guide/security/handoff-security-secf78dbe639/web)
