---
title: "[事件] GPlayed木马克隆官方商店图标循环诱导激活设备管理器并延迟弹出锁屏绑卡表单案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2018-10"
hop: "Hop-85B"
ui_self_check: "受害者桌面上出现酷似官方商店的Google Play Marketplace图标，打开后被定时器反复重弹设备管理器与修改系统设置授权页并在数分钟后锁死在假绑卡界面。"
---

# [事件] GPlayed木马克隆官方商店图标循环诱导激活设备管理器并延迟弹出锁屏绑卡表单案

## 0. §四.4 界面诱骗一句话自检
> 受害者桌面上出现酷似官方商店的Google Play Marketplace图标，打开后被定时器反复重弹设备管理器与修改系统设置授权页并在数分钟后锁死在假绑卡界面。

## 1. 事件摘要与核心载体
基于Xamarin编写的模块化木马GPlayed使用高仿Google官方图标与“Google Play Marketplace”名称诱骗安装，启动后利用定时器持续重弹BIND_DEVICE_ADMIN设备管理器激活页与系统设置修改权限框直至获批；潜伏三至五分钟后全屏弹出不可关闭的Google主题信用卡绑定WebView表单窃取卡号CVV与网银凭据。

## 2. 端侧交互行为链（4 阶段）
1. 第三方渠道分发顶着官方彩标与Google Play Marketplace名称的伪装安装包 → 2. 后台定时器循环拉起系统设备管理器激活屏与允许修改系统设置授权页直至获批 → 3. 延迟数分钟后在屏幕顶层锁定渲染不可取消的Google服务支付卡验证WebView → 4. 校验上传受害者输入的信用卡全套要素并支持远控动态下发编译新窃密插件

## 3. 权威披露原话与界面诱骗信号
> The sample we analyzed uses an icon very similar to Google Apps, with the label Google Play Marketplace to disguise itself. This is done both by requesting admin privileges on the device and asking the user to allow the application to access the device's settings.

## 4. 3B Agent 端侧防御与检测要点
通过SG + page-tagger核验仿冒官方应用商店图标与包名的系统签名证书，阻断第三方应用循环请求BIND_DEVICE_ADMIN并弹出不可退出的绑卡WebView。

## 5. 权威一手信源
- [GPlayed Trojan - .Net playing with Google Market](https://blog.talosintelligence.com/gplayedtrojan/)
