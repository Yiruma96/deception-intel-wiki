---
title: "[事件] Apple Platform Security《Protecting app access to user data》：Data Vault与macOS输入监控与屏幕录制TCC细粒度授权清单"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-12"
hop: "Hop-143B"
ui_self_check: "Apple官方保护应用访问用户数据规范明确macOS通过Data Vault与系统设置隐私控制强制约束输入监控（键盘击键）、屏幕录制（静态截屏与录屏）、摄像头/麦克风及通讯录照片访问，构成M1类TCC诱导的核心目标面。"
---

# [事件] Apple Platform Security《Protecting app access to user data》：Data Vault与macOS输入监控与屏幕录制TCC细粒度授权清单

## 0. §四.4 界面诱骗一句话自检
> Apple官方保护应用访问用户数据规范明确macOS通过Data Vault与系统设置隐私控制强制约束输入监控（键盘击键）、屏幕录制（静态截屏与录屏）、摄像头/麦克风及通讯录照片访问，构成M1类TCC诱导的核心目标面。

## 1. 事件摘要与核心载体
Apple官方《Protecting app access to user data》系统罗列了Apple全平台依托Data Vault与TCC隐私框架强制隔离的用户敏感数据与交互能力：除跨平台受控的日历、相机、通讯录、麦克风、照片、提醒事项与语音识别外，文档专门单列了macOS独有的高危交互控制项——输入监控（Input monitoring，涵盖全局键盘击键捕获）与屏幕录制（Screen recording，涵盖静态截屏与动态视频捕获），并要求用户在“系统设置 > 隐私与安全性”中显式逐项授权与随时撤销。大量macOS远控木马、假会议客户端与盗版效率工具正是围绕这两项开关设计分步截图引导弹窗，诱骗用户亲自勾选放行。

## 2. 端侧交互行为链（4 阶段）
1. 伪装为远程协作、屏幕标注、快捷键增强或AI会议纪要的macOS恶意App首次运行即弹出内置图文向导，诱导用户打开“系统设置 > 隐私与安全性” → 2. 引导页以“同步快捷键/开启画面共享”为借口，指示用户依次勾选Input Monitoring（输入监控）与Screen Recording（屏幕录制）并重启App → 3. 授权生效后，恶意程序无需内核提权即可合法记录全系统键盘击键（含密码与聊天记录）并持续静默截屏外传 → 4. 端侧防线需对新装低信誉App同时诱导开启输入监控与屏幕录制两项TCC开关的组合触发高危阻断

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方数据访问保护规范将macOS输入监控（键盘击键）与屏幕录制（截屏/录屏）纳入独立TCC强控清单，成为假效率与远控App的重点诱导目标。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应实时监测TCC数据库对Input Monitoring与Screen Recording的新增授权，若授权主体为无知名开发者公证历史的新装应用且伴随引导截图弹窗，立即触发二次高危确认。

## 5. 权威一手信源
- [Protecting app access to user data - Apple Support](https://support.apple.com/guide/security-pdf/protecting-app-access-to-user-data-secc01781f46/web)
