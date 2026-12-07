---
title: "[事件] Android隐私沙盒与最小权限架构（Android 13+权限自撤销self-revoke与系统照片选择器）：对照恶意应用索要全盘权限的意图背离"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-146A"
ui_self_check: "Android官方隐私架构指南推行系统照片选择器（免存储权限）与Android 13+权限自撤销（self-revoke）API，为端侧安全模型识别恶意应用绕过Photo Picker强索全盘存储与定位/麦/摄权限提供清晰对照基准。"
---

# [事件] Android隐私沙盒与最小权限架构（Android 13+权限自撤销self-revoke与系统照片选择器）：对照恶意应用索要全盘权限的意图背离

## 0. §四.4 界面诱骗一句话自检
> Android官方隐私架构指南推行系统照片选择器（免存储权限）与Android 13+权限自撤销（self-revoke）API，为端侧安全模型识别恶意应用绕过Photo Picker强索全盘存储与定位/麦/摄权限提供清晰对照基准。

## 1. 事件摘要与核心载体
Android Developers官方《Privacy Architecture Overview》汇总了现代Android通过沙盒隔离、最小权限原则、系统照片选择器（Android Photo Picker，无需任何存储权限即可按单张授权图片）以及Android 13+自撤销权限API（self-revoke）收窄数据暴露面的官方范式。在端侧反诱骗检测中，这一官方最小权限基线具有极高的判别价值：凡声称仅需“上传头像/扫描单张收据”却拒绝调用系统Photo Picker、执意索要全量媒体或MANAGE_EXTERNAL_STORAGE权限，并捆绑请求定位、录音与无障碍的应用，即构成显著的“功能声明与权限索取严重背离”高危欺诈信号。

## 2. 端侧交互行为链（4 阶段）
1. 恶意金融欺诈、假客服或窃密App宣称仅需“上传一张身份证/截图用于认证”或“简单图片美化” → 2. 应用刻意规避免权限的Android Photo Picker，转而反复索要全量相册读取、全盘文件访问甚至叠加麦克风与定位运行时权限 → 3. 一旦受害者出于便捷点击“全部允许”，恶意程序即后台遍历整个相册搜寻加密货币助记词截图、银行卡照片与通讯录敏感图档回传 → 4. 端侧SG与3B Agent可基于“任务意图vs.最小权限基线”对比，识别绕过Photo Picker强索全量媒体权限的窃密木马

## 3. 权威披露核心信号与界面诱骗机制
> Android官方推行免存储权限的Photo Picker与最小权限沙盒，刻意规避系统选择器而强索全量存储/媒体权限成为识别相册助记词窃密木马的关键背离信号。

## 4. 3B Agent 端侧防御与检测要点
端侧SG与3B Agent应结合应用宣称功能建立权限最小化基线审计，对简单上传/工具类侧载App索要全盘存储或全量相册读取并伴随后台批量上传图片的行为即时阻断。

## 5. 权威一手信源
- [Privacy - Android Developers](https://developer.android.com/privacy)
