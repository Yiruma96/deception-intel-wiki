---
title: "[事件] Jisut语音勒索木马伪装免费激活工具诱点按钮授予设备管理器弹出高仿QQ登录框与篡改锁屏码案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "中国与全球华语区"
date: "2017-03"
hop: "Hop-87B"
ui_self_check: "受害者打开伪装免费激活外挂或影视盒子的安卓应用点击底部点击免费激活按钮，批准设备管理器权限后弹出高仿QQ登录页套取账密，随后自动语音播报恭喜中毒并重置手机PIN码锁死屏幕。"
---

# [事件] Jisut语音勒索木马伪装免费激活工具诱点按钮授予设备管理器弹出高仿QQ登录框与篡改锁屏码案

## 0. §四.4 界面诱骗一句话自检
> 受害者打开伪装免费激活外挂或影视盒子的安卓应用点击底部点击免费激活按钮，批准设备管理器权限后弹出高仿QQ登录页套取账密，随后自动语音播报恭喜中毒并重置手机PIN码锁死屏幕。

## 1. 事件摘要与核心载体
ESET披露高发的中文安卓锁屏勒索家族Jisut（又名SLocker分支）演进出语音恐吓与凭证钓鱼复合变种：受害者手动打开伪装应用点击图片底部的“点击免费激活”诱导按钮后，投放器解密核心载荷并弹窗诱导激活BIND_DEVICE_ADMIN设备管理器权限，随即先弹出像素级仿冒的手机QQ登录界面骗取账号密码，再播放中文女声勒索语音并强制重置系统锁屏PIN码索要赎金。

## 2. 端侧交互行为链（4 阶段）
1. 游戏外挂群与论坛传播伪装免费VIP激活器或破解工具的安卓投放器安装包 → 2. 用户打开界面点击底部“点击免费激活”诱导按钮并确认授予设备管理器权限 → 3. 首先弹出高仿手机QQ官方登录覆盖界面诱导用户输入QQ账号与明文密码回传黑客 → 4. 播放中文勒索语音提示、展示微信/QQ转账赎金界面并调用管理员API重置系统锁屏PIN码

## 3. 权威披露原话与界面诱骗信号
> The infection process of this talking Jisut Android ransomware is activated after the user manually taps the Click for free activation button, grants admin rights, faces a fake QQ login screen to steal credentials, and has their protective lock-screen PIN code reset.

## 4. 3B Agent 端侧防御与检测要点
结合page-tagger识别“点击免费激活”外挂诱导页与高仿QQ登录窗，并通过SG + HSDR阻断第三方应用获取BIND_DEVICE_ADMIN后调用resetPassword篡改锁屏密码。

## 5. 权威一手信源
- [Talking Android ransomware Jisut extorts victims and phishes QQ credentials](https://www.eset.com/blog/en/business-topics/threat-landscape/talking-android-ransomware-extorts-victims/)
