---
title: "[事件] macOS劫持软件诱导安装AdminPrefs等恶意配置描述文件锁死浏览器主页扩展及macOS 11+交互确认演进案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球个人与办公Mac"
date: "2025-07"
hop: "Hop-101B"
ui_self_check: "Mac用户被网页弹出“系统存在严重风险需立即安装修复组件”警告诱导下载并双击确认安装名为AdminPrefs的配置描述文件后，Safari与Chrome主页、默认搜索引擎和恶意扩展被企业级策略锁死灰色不可改，常规清理应用仍无法恢复。"
---

# [事件] macOS劫持软件诱导安装AdminPrefs等恶意配置描述文件锁死浏览器主页扩展及macOS 11+交互确认演进案

## 0. §四.4 界面诱骗一句话自检
> Mac用户被网页弹出“系统存在严重风险需立即安装修复组件”警告诱导下载并双击确认安装名为AdminPrefs的配置描述文件后，Safari与Chrome主页、默认搜索引擎和恶意扩展被企业级策略锁死灰色不可改，常规清理应用仍无法恢复。

## 1. 事件摘要与核心载体
趋势科技（Trend Micro）与MITRE ATT&CK（`T1176.001`）联合梳理macOS恶意配置描述文件（如典型家族生成的`AdminPrefs`描述文件）劫持浏览器权限与系统设置的交互演进：在macOS 11 Big Sur之前，木马获取到本地执行权后可直接调用`/usr/bin/profiles`命令行静默导入`.mobileconfig`；苹果自macOS 11起封堵命令行静默安装后，黑产全面转向界面诱骗——先由网页弹窗伪造严重安全告警或功能更新提示落地`.mobileconfig`并自动拉起系统设置“描述文件（Profiles）”通知横幅，诱导用户手动点击安装并输入开机密码；一旦`AdminPrefs`等描述文件生效，即以最高优先级的MDM托管策略锁死Safari/Chromium主页、搜索引擎并通过更新URL强制静默加载高权限窃密浏览器扩展。

## 2. 端侧交互行为链（4 阶段）
1. 网页弹出高危虚假安全告警或播放器升级提示，向Mac释放名为`AdminPrefs`等伪装系统管理的`.mobileconfig`文件 → 2. 因macOS 11+禁止`profiles`命令行静默安装，木马自动唤起系统偏好设置/系统设置`Profiles`面板并弹窗引导用户点击安装输入密码 → 3. 描述文件以托管设备策略（Managed Preferences）最高优先级锁死浏览器主页、默认搜索及`ExtensionInstallForcelist`强制扩展列表 → 4. 恶意浏览器扩展自动继承浏览器全部会话与凭据访问权并在后台静默浏览注入或窃取表单，用户即使删除应用只要未移除描述文件仍被持续劫持

## 3. 权威披露原话与界面诱骗信号
> MITRE ATT&CK T1176.001与趋势科技排障指南指出，macOS 11+封禁profiles命令静默导入后，恶意软件转向释放AdminPrefs等.mobileconfig配置描述文件并诱导用户在系统设置Profiles界面交互确认安装，从而强制锁定浏览器主页并静默持久化高权限恶意扩展。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR监控非浏览器/非MDM进程释放`.mobileconfig`并拉起`x-apple.systempreferences:com.apple.preferences.configurationprofiles`跳转链，结合page-tagger对包含浏览器主页锁定与强制扩展策略的外部描述文件弹出通俗风险阻断提示。

## 5. 权威一手信源
- [How to Scan and Remove AdminPrefs Malicious Configuration Profiles on Mac - Trend Micro](https://helpcenter.trendlife.com/en-us/article/tmka-20703)
- [MITRE ATT&CK T1176.001: Browser Extensions & macOS 11+ Interactive .mobileconfig Persistence](https://attack.mitre.org/techniques/T1176/001/)
