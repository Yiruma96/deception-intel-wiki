---
title: "[事件] UltimaSMS百五十一款Google Play相机与扫码应用借短视频广告引流诱导填入手机号秘密开通高额短信订阅案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球八十余国"
date: "2021-10"
hop: "Hop-91A"
ui_self_check: "用户在TikTok或Instagram刷到炫酷滤镜与3D键盘广告跳转Google Play下载应用，启动首屏按解锁功能提示输入手机号与短信验证码后，不仅宣传功能无法使用反而每月被运营商扣取逾四十美元增值订阅费。"
---

# [事件] UltimaSMS百五十一款Google Play相机与扫码应用借短视频广告引流诱导填入手机号秘密开通高额短信订阅案

## 0. §四.4 界面诱骗一句话自检
> 用户在TikTok或Instagram刷到炫酷滤镜与3D键盘广告跳转Google Play下载应用，启动首屏按解锁功能提示输入手机号与短信验证码后，不仅宣传功能无法使用反而每月被运营商扣取逾四十美元增值订阅费。

## 1. 事件摘要与核心载体
Avast威胁运营团队揭露横跨80余国、累计下载超1,050万次的Google Play大规模扣费欺诈战役UltimaSMS（共151款同源马甲包，涵盖3D键盘、二维码扫描器、美颜滤镜与来电拦截等）：攻击者利用TikTok和Instagram吸睛视频广告引流用户从官方商店下载，启动时读取IMEI与地理位置展示本地语言界面，诱导用户输入手机号码与邮箱以“解锁核心功能”，实则将用户绑定至每月高达40美元以上的付费短信订阅，随后直接闪退或继续弹更多订阅窗。

## 2. 端侧交互行为链（4 阶段）
1. 在TikTok与Instagram投放精美功能演示广告引流用户跳转Google Play下载151款工具马甲包 → 2. 启动时读取设备位置与语言渲染本地化引导页要求填入本机号码与验证码以激活宣传功能 → 3. 将用户填写的手机号与验证回执直接提交增值服务网关静默绑定高额周期性付费短信业务 → 4. 扣费成功后拒绝兑现任何承诺功能直接停摆报错或循环弹出更多付费订阅诱导页

## 3. 权威披露原话与界面诱骗信号
> Consisting of 151 apps on the Google Play Store with over 10.5 million downloads promoted via TikTok and Instagram ads, UltimaSMS prompts users to enter their phone numbers to unlock advertised features, only to subscribe them to premium SMS services charging over $40 per month.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别离线工具类应用（扫码器、滤镜、键盘）首屏强制拦截功能入口索要手机号与运营商计费PIN码的欺诈交互界面并向用户高亮账单扣费风险。

## 5. 权威一手信源
- [UltimaSMS: A Widespread Premium SMS Scam on the Google Play Store - Avast Blog](https://blog.avast.com/premium-sms-scam-apps-on-play-store-avast)
- [Over 10 Million Android Users Targeted With UltimaSMS Premium Scam Apps](https://thehackernews.com/2021/10/over-10-million-android-users-targeted.html)
