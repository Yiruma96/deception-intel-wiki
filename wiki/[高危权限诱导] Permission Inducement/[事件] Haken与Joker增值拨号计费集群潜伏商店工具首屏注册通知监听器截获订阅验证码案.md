---
title: "[事件] Haken与Joker增值拨号计费集群潜伏商店工具首屏注册通知监听器截获订阅验证码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2020-02"
hop: "Hop-85A"
ui_self_check: "受害者从官方商店安装儿童拼图、相机与翻译工具后，在启动首屏被引导开启系统通知使用权，导致后台自动提取短信通知验证码完成付费订阅。"
---

# [事件] Haken与Joker增值拨号计费集群潜伏商店工具首屏注册通知监听器截获订阅验证码案

## 0. §四.4 界面诱骗一句话自检
> 受害者从官方商店安装儿童拼图、相机与翻译工具后，在启动首屏被引导开启系统通知使用权，导致后台自动提取短信通知验证码完成付费订阅。

## 1. 事件摘要与核心载体
Check Point披露Haken点击欺诈家族与新版Joker增值订阅木马潜伏在Google Play多款实用工具、壁纸与儿童应用中（累计超数十万次下载），应用在MainActivity启动阶段立即注册并引导用户开启NotificationListenerService服务，动态加载远端DEX模块实时读取状态栏短信通知中的一次性验证码，静默代填完成高额月租增值服务订阅。

## 2. 端侧交互行为链（4 阶段）
1. 伪装相机滤镜、指南针与翻译工具绕过审查上架Google Play官方商店 → 2. 主界面OnCreate阶段拉起系统通知访问设置页诱导用户拨动授权开关 → 3. 校验SIM卡国家归属后从远端解密加载动态计费模块模拟点击订阅广告 → 4. 通过NotificationListenerService静默截取状态栏验证短信完成无线增值扣费

## 3. 权威披露原话与界面诱骗信号
> Inside the MainActivity's OnCreate, the malicious application triggers the malicious process, which then registers a receiver that is used to enable the NotificationListenerService service.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR + page-tagger对实用工具启动首屏无业务关联拉起NotificationListenerService授权页且动态加载外部DEX的行为实施端侧拦截。

## 5. 权威一手信源
- [Android App Fraud - Haken Clicker and Joker Premium Dialer](https://research.checkpoint.com/2020/android-app-fraud-haken-clicker-and-joker-premium-dialer/)
