---
title: "[事件] Android 15兼容性定义文档（CDD）确立受限设置对浏览器与本地侧载来源应用（PACKAGE_DOWNLOADED_FILE）的强制提示边界"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-128A"
ui_self_check: "Android 15 CDD将受限设置明确绑定至PackageManager识别的浏览器/聊天下载来源（PACKAGE_DOWNLOADED_FILE）与本地文件侧载来源（PACKAGE_SOURCE_LOCAL_FILE），强制触发可见风险警告与二次确认。"
---

# [事件] Android 15兼容性定义文档（CDD）确立受限设置对浏览器与本地侧载来源应用（PACKAGE_DOWNLOADED_FILE）的强制提示边界

## 0. §四.4 界面诱骗一句话自检
> Android 15 CDD将受限设置明确绑定至PackageManager识别的浏览器/聊天下载来源（PACKAGE_DOWNLOADED_FILE）与本地文件侧载来源（PACKAGE_SOURCE_LOCAL_FILE），强制触发可见风险警告与二次确认。

## 1. 事件摘要与核心载体
Google官方Android 15兼容性定义文档（Android 15 Compatibility Definition，CDD）在权限与安全章节正式规范了受限设置（Restricted Settings）的跨OEM强制实现边界：凡由PackageManager标记为经非应用商店渠道（如浏览器或即时通讯应用）下载安装的PACKAGE_DOWNLOADED_FILE，或直接从本地文件侧载安装的PACKAGE_SOURCE_LOCAL_FILE应用，在请求无障碍、通知监听等高危特权设置时，系统必须向用户展示清晰可见的风险警示并要求显式手动解除限制确认，从系统兼容性红线层面压缩侧载木马“一键直达高危开关”的诱骗空间。

## 2. 端侧交互行为链（4 阶段）
1. 涉诈或木马APK经浏览器落地页、聊天软件附件或本地文件传输方式在Android 15设备上安装 → 2. PackageManager自动为该应用打上PACKAGE_DOWNLOADED_FILE或PACKAGE_SOURCE_LOCAL_FILE受限来源标记 → 3. 恶意应用尝试跳转系统设置诱导用户直接打开无障碍或通知监听开关时触发受限设置强制拦截与风险提示 → 4. 攻击者被迫叠加“应用信息→右上角三点→允许受限设置”多步图文/语音洗脑话术或转向商店上架/Session安装器绕过

## 3. 权威披露核心信号与界面诱骗机制
> Android 15 CDD明确要求对PACKAGE_DOWNLOADED_FILE与PACKAGE_SOURCE_LOCAL_FILE来源应用在授予高危权限前强制展示可见警告并索取显式确认。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与3B Agent应将“浏览器/IM侧载安装源 + 引导前往应用信息页解锁受限设置”列为最高置信度权限诱骗特征，在用户点击解除限制前弹出强阻断提醒。

## 5. 权威一手信源
- [Android 15 Compatibility Definition - Android Open Source Project](https://source.android.com/docs/compatibility/15/android-15-cdd)
