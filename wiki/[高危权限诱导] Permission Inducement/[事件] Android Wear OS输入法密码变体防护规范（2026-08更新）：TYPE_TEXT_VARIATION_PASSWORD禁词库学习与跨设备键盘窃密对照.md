---
title: "[事件] Android Wear OS输入法密码变体防护规范（2026-08更新）：TYPE_TEXT_VARIATION_PASSWORD禁词库学习与跨设备键盘窃密对照"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-148A"
ui_self_check: "2026年8月25日更新的Android Wear OS输入法规范明确密码模式（TYPE_TEXT_VARIATION_PASSWORD）必须关闭自动纠错、自动补全与手势词库学习以防密码落盘，为审计恶意键盘违规记录密码字段提供直接技术准则。"
---

# [事件] Android Wear OS输入法密码变体防护规范（2026-08更新）：TYPE_TEXT_VARIATION_PASSWORD禁词库学习与跨设备键盘窃密对照

## 0. §四.4 界面诱骗一句话自检
> 2026年8月25日更新的Android Wear OS输入法规范明确密码模式（TYPE_TEXT_VARIATION_PASSWORD）必须关闭自动纠错、自动补全与手势词库学习以防密码落盘，为审计恶意键盘违规记录密码字段提供直接技术准则。

## 1. 事件摘要与核心载体
Android Developers官方《Create input method editors on Wear》（2026年8月25日更新）规定了穿戴设备与移动输入法在密码输入态下的最低隐私底线：当宿主输入框声明TYPE_TEXT_VARIATION_PASSWORD标志时，输入法必须强制禁用自动拼写纠错、自动补全及滑动手势词库学习，确保密码字符不被写入本地用户词典或云端联想同步库。在端安全审计中，违规在密码模式下仍记录击键序列、缓存候选词或向云端同步“输入习惯日志”的第三方输入法，即构成实质性凭据窃密行为。

## 2. 端侧交互行为链（4 阶段）
1. 用户在手机或Wear OS手表安装第三方免费键盘并授予默认输入法权限 → 2. 当用户在密码框（TYPE_TEXT_VARIATION_PASSWORD）输入登录或支付口令时，合规输入法须关闭词库学习与云同步 → 3. 恶意输入法刻意忽略TYPE_TEXT_VARIATION_PASSWORD标志，照常记录击键序列并随“云词库同步”静默外泄至C2 → 4. 端侧动态审计与HSDR可通过构造带TYPE_TEXT_VARIATION_PASSWORD标志的诱饵输入检测第三方IME是否违规外发密文或落盘

## 3. 权威披露核心信号与界面诱骗机制
> Android官方输入法规范要求在TYPE_TEXT_VARIATION_PASSWORD密码态强制禁用纠错、补全与词库学习，违规留存或外传密码击键即为明确窃密特征。

## 4. 3B Agent 端侧防御与检测要点
端侧合规检测与SG审计应对第三方IME实施密码框击键隔离测试，凡在密码态触发本地词库写入或网络外发者直接拦截下架。

## 5. 权威一手信源
- [Create input method editors on Wear | Wear OS - Android Developers](https://developer.android.com/training/wearables/user-input/wear-ime)
