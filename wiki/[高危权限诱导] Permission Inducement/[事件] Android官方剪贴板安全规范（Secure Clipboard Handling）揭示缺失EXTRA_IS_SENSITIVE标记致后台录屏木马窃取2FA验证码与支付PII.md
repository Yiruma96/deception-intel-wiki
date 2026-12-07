---
title: "[事件] Android官方剪贴板安全规范（Secure Clipboard Handling）揭示缺失EXTRA_IS_SENSITIVE标记致后台录屏木马窃取2FA验证码与支付PII"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-09"
hop: "Hop-135A"
ui_self_check: "若金融与2FA应用未为复制数据设置ClipDescription.EXTRA_IS_SENSITIVE敏感标志，剪贴板预览将在输入法界面明文暴露，极易遭后台录屏或截屏木马静默窃取支付凭据与验证码。"
---

# [事件] Android官方剪贴板安全规范（Secure Clipboard Handling）揭示缺失EXTRA_IS_SENSITIVE标记致后台录屏木马窃取2FA验证码与支付PII

## 0. §四.4 界面诱骗一句话自检
> 若金融与2FA应用未为复制数据设置ClipDescription.EXTRA_IS_SENSITIVE敏感标志，剪贴板预览将在输入法界面明文暴露，极易遭后台录屏或截屏木马静默窃取支付凭据与验证码。

## 1. 事件摘要与核心载体
Android Developers官方安全风险规范《Secure Clipboard Handling》系统梳理了跨Android版本的剪贴板窃密与防护演进：Android 10以下允许后台应用直接静默读取前台剪贴板；Android 12起访问剪贴板会弹出系统Toast提示；但即便在现代Android系统上，若金融应用或身份验证器未设置ClipDescription.EXTRA_IS_SENSITIVE（android.content.extra.IS_SENSITIVE）敏感标志，复制的2FA验证码与支付数据仍会在系统键盘GUI预览栏中明文展示，导致后台运行录屏（MediaProjection）或高频截屏的恶意软件可绕过剪贴板读取审计直接视觉窃密。

## 2. 端侧交互行为链（4 阶段）
1. 恶意软件诱导Android用户开启录屏（MediaProjection）或后台截屏辅助能力 → 2. 受害者在网银或2FA验证器中点击复制银行卡号、密码或一次性验证码 → 3. 因目标应用缺失EXTRA_IS_SENSITIVE敏感标记，系统输入法预览栏以明文弹出剪贴板内容 → 4. 后台录屏/截屏木马绕过Android 12+剪贴板访问Toast告警，直接从画面OCR提取敏感凭据

## 3. 权威披露核心信号与界面诱骗机制
> Android官方规范警示未启用EXTRA_IS_SENSITIVE标志的剪贴板敏感数据会在键盘GUI明文预览，易被后台截屏或录屏恶意应用无声窃取。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应检查金融与OTP类App复制敏感字段时是否设置EXTRA_IS_SENSITIVE标志，HSDR需在输入法剪贴板预览栏出现时拦截后台非白名单进程的屏幕帧捕获。

## 5. 权威一手信源
- [Secure Clipboard Handling | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/secure-clipboard-handling)
