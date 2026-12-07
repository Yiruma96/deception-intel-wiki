---
title: "[事件] Android官方不安全导出广播接收器与WebView file与与与文件包含风险规范（2026-10更新）封堵零权限跨组件触发与与data与私有文件窃取"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-135A"
ui_self_check: "未设置exported=false或签名级权限校验的导出广播接收器可被任意第三方应用越权触发敏感行为，而WebView启用setAllowFileAccessFromFileURLs则允许恶意脚本经file://窃取宿主/data/私有目录。"
---

# [事件] Android官方不安全导出广播接收器与WebView file与与与文件包含风险规范（2026-10更新）封堵零权限跨组件触发与与data与私有文件窃取

## 0. §四.4 界面诱骗一句话自检
> 未设置exported=false或签名级权限校验的导出广播接收器可被任意第三方应用越权触发敏感行为，而WebView启用setAllowFileAccessFromFileURLs则允许恶意脚本经file://窃取宿主/data/私有目录。

## 1. 事件摘要与核心载体
综合Android Developers官方两份核心组件安全风险文档（《Insecure broadcast receivers》与2026年10月更新的《WebViews – Unsafe File Inclusion》）：前者指出凡显式导出却未绑定签名级权限或受保护系统广播限制的BroadcastReceiver，均可被零权限恶意应用随意发送伪造Intent触发未预期敏感功能；后者指出在WebView中启用已弃用的setAllowFileAccess、setAllowFileAccessFromFileURLs或setAllowUniversalAccessFromFileURLs将允许加载的恶意脚本通过file://协议直接读取宿主应用/data/目录下的私有会话与凭据文件，构成典型的免权限弹窗跨边界窃密面。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用落地后扫描本机常用高权App中未加签名校验的导出BroadcastReceiver或开启file://文件访问的WebView组件 → 2. 向弱校验导出接收器发送特制Intent触发越权敏感动作，或诱导目标WebView加载含恶意脚本的本地/外部页面 → 3. 借助setAllowFileAccessFromFileURLs绕过同源策略读取宿主/data/私有数据目录 → 4. 免新权限审批静默窃取目标应用核心凭据与令牌

## 3. 权威披露核心信号与界面诱骗机制
> Android官方规范明确未加权限保护的导出广播接收器与启用file://访问的WebView均可被零权限应用利用，导致越权触发敏感行为或窃取/data/私有文件。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在静态审计阶段自动标红exported=true且无签名权限的BroadcastReceiver以及调用setAllowFileAccessFromFileURLs(true)的高危WebView配置。

## 5. 权威一手信源
- [Insecure broadcast receivers | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/insecure-broadcast-receiver)
- [WebViews – Unsafe File Inclusion | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/webview-unsafe-file-inclusion)
