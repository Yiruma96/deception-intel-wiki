---
title: "[事件] Android android.content.pm包管理与CallScreeningService来电筛选规范（2026-08更新）：隐藏桌面图标驻留与来电静默拦截链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-08"
hop: "Hop-145A"
ui_self_check: "2026年8月更新的Android包管理与电信API规范涵盖PackageManager.ComponentEnabledSetting（木马诱权后禁用启动器组件隐身）与CallScreeningService（拦截/静默反诈劝阻与银行回拨来电）两大高危滥用原语。"
---

# [事件] Android android.content.pm包管理与CallScreeningService来电筛选规范（2026-08更新）：隐藏桌面图标驻留与来电静默拦截链

## 0. §四.4 界面诱骗一句话自检
> 2026年8月更新的Android包管理与电信API规范涵盖PackageManager.ComponentEnabledSetting（木马诱权后禁用启动器组件隐身）与CallScreeningService（拦截/静默反诈劝阻与银行回拨来电）两大高危滥用原语。

## 1. 事件摘要与核心载体
Android Developers官方《android.content.pm API Reference》（2026年8月28日更新）汇总了包管理与电信组件的关键控制接口：其中PackageManager.ComponentEnabledSetting允许应用在运行时动态启用或禁用自身Activity组件，长期被银行木马与间谍软件用于在诱获无障碍或通知监听权限后立刻隐藏桌面启动图标以逃避用户卸载；而在通信侧，CallScreeningService与InCallService赋予获批来电筛选或默认拨号角色的应用拦截、静音与拒接来电的能力，被冒充客服与金融诈骗软件广泛滥用于静默屏蔽反诈预警热线与银行风控核验来电。

## 2. 端侧交互行为链（4 阶段）
1. 伪装为防骚扰或系统更新的恶意APK安装后，先诱导受害者授予无障碍权限与来电筛选/默认拨号角色 → 2. 授权完成瞬间，恶意应用调用PackageManager.setComponentEnabledSetting()禁用自身Launcher入口组件，令桌面图标“凭空消失”误导用户以为安装失败或已自动清理 → 3. 随后借CallScreeningService/InCallService在后台静默拒接银行风控回拨与反诈劝阻电话，为资金转移争取窗口 → 4. 端侧HSDR需将“新装侧载应用刚获高危权限即禁用自身Launcher图标”及“异常高频静音官方短号来电”列为高危恶意特征

## 3. 权威披露核心信号与界面诱骗机制
> 恶意APK常在诱获无障碍或来电筛选权限后立即借ComponentEnabledSetting隐藏桌面图标，并利用CallScreeningService静默阻断风控回拨。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应对侧载应用在获授无障碍、悬浮窗或来电角色后短时内禁用自身Launcher组件的行为触发持久化隐身告警，并审计CallScreeningService异常拦截银行/官方号码。

## 5. 权威一手信源
- [android.content.pm | API reference - Android Developers](https://developer.android.com/reference/android/content/pm/package-summary)
