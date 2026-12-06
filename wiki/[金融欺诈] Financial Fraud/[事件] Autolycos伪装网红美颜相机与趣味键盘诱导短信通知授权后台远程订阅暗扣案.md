---
title: "[事件] Autolycos伪装网红美颜相机与趣味键盘诱导短信通知授权后台远程订阅暗扣案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "欧洲与亚太"
date: "2022-07"
hop: "Hop-71B"
ui_self_check: "受害者在社交广告引流的网红视频剪辑、美颜相机与表情键盘安装授权界面，被启用个性化主题需授予短信读取或通知访问权限的话术诱导点击允许，导致木马通过远端浏览器执行订阅请求并静默截获验证码完成暗扣。"
---

# [事件] Autolycos伪装网红美颜相机与趣味键盘诱导短信通知授权后台远程订阅暗扣案

## 0. §四.4 界面诱骗一句话自检
> 受害者在社交广告引流的网红视频剪辑、美颜相机与表情键盘安装授权界面，被启用个性化主题需授予短信读取或通知访问权限的话术诱导点击允许，导致木马通过远端浏览器执行订阅请求并静默截获验证码完成暗扣。

## 1. 事件摘要与核心载体
Malwarebytes披露下载超300万次的Autolycos订阅木马，潜伏于美颜相机与表情键盘等8款商店应用并靠70余组社交广告引流。骗取短信或通知权限后，弃用本地WebView而改由远端服务器浏览器代执订阅页并回传验证码静默扣费。

## 2. 端侧交互行为链（4 阶段）
1. 在社交平台密集投放炫酷键盘与滤镜广告引导用户从官方商店下载安装 → 2. 在首次配置引导界面夹带索取读取短信与通知监听权限 → 3. 将运营商增值订阅页面交由远端服务器浏览器渲染规避本地界面察觉 → 4. 后台实时拦截订阅确认短信验证码并经HTTP回填完成无感高额月租订购

## 3. 权威披露原话与界面诱骗信号
> Autolycos avoids WebView by executing URLs on a remote browser and then including the result in HTTP requests.

## 4. 3B Agent 端侧防御与检测要点
拒绝向相机滤镜与第三方皮肤键盘授予短信读取或通知监听权限，端侧智能体重点审计非通讯应用拦截一次性口令通知并外发HTTP请求的行为。

## 5. 权威一手信源
- [New variant of Android SpyJoker (Autolycos) removed from Play Store after 3 million+ installs | Malwarebytes](https://www.malwarebytes.com/blog/news/2022/07/new-variant-of-android-spyjoker-malware-removed-from-play-store-after-3-million-installs)
- [Autolycos Malware Advisory | CERT-In Cyber Swachhta Kendra](https://www.csk.gov.in/alerts/Autolycos_Malware.html)
