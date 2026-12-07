---
title: "[事件] Android官方android与exported风险规范（2026-11更新）系统界定组件意外导出导致的零权限跨应用调用与界面劫持面"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-11"
hop: "Hop-139A"
ui_self_check: "2026年11月更新的Android官方android:exported安全规范明确组件错误设为导出将允许同机任意零权限应用直接拉起内部Activity、Service或Receiver，成为权限代理与登录流程绕过的高频入口。"
---

# [事件] Android官方android与exported风险规范（2026-11更新）系统界定组件意外导出导致的零权限跨应用调用与界面劫持面

## 0. §四.4 界面诱骗一句话自检
> 2026年11月更新的Android官方android:exported安全规范明确组件错误设为导出将允许同机任意零权限应用直接拉起内部Activity、Service或Receiver，成为权限代理与登录流程绕过的高频入口。

## 1. 事件摘要与核心载体
Android Developers于2026年11月6日更新官方安全风险规范《android:exported》（归属OWASP MASVS-PLATFORM），系统规范了AndroidManifest.xml中android:exported属性的安全边界：当高权应用的内部Activity、Service、BroadcastReceiver或ContentProvider因配置疏漏或隐式intent-filter暴露为导出状态且缺乏签名级权限校验时，零权限恶意应用可直接通过显式Intent绕过主界面鉴权拉起内部敏感页面或特权服务，构成免弹窗权限代理与业务流程绕过的常见底层弱点。

## 2. 端侧交互行为链（4 阶段）
1. 零权限恶意应用落地Android终端并枚举本机常用金融/办公App中android:exported=true的导出组件清单 → 2. 定位缺失调用方权限校验的内部敏感Activity或特权Service → 3. 直接发送构造Intent绕过目标App正常登录/PIN锁屏鉴权界面拉起内部受保护功能 → 4. 借目标应用权限上下文完成未授权操作或敏感信息读取

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年11月官方android:exported规范强调未加访问控制的导出组件将暴露内部特权能力，使零权限恶意应用得以绕过前端鉴权直接调用。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在静态审计中全面核查android:exported=true的Activity/Service/Receiver是否缺失签名权限或调用方身份校验，杜绝无保护内部组件暴露。

## 5. 权威一手信源
- [android:exported | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/android-exported)
