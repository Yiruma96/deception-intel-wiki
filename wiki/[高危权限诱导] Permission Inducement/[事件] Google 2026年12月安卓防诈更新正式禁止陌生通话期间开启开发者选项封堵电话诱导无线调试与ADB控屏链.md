---
title: "[事件] Google 2026年12月安卓防诈更新正式禁止陌生通话期间开启开发者选项封堵电话诱导无线调试与ADB控屏链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-118A"
ui_self_check: "继此前在陌生人通话期间禁止开启无障碍服务与关闭Play Protect后，黑产转向在电话中手把手诱导受害者连点版本号开启“开发者选项”与无线调试；Google于2026年12月更新中正式在陌生通话期间封禁开启开发者选项。"
---

# [事件] Google 2026年12月安卓防诈更新正式禁止陌生通话期间开启开发者选项封堵电话诱导无线调试与ADB控屏链

## 0. §四.4 界面诱骗一句话自检
> 继此前在陌生人通话期间禁止开启无障碍服务与关闭Play Protect后，黑产转向在电话中手把手诱导受害者连点版本号开启“开发者选项”与无线调试；Google于2026年12月更新中正式在陌生通话期间封禁开启开发者选项。

## 1. 事件摘要与核心载体
Google官方安全博客于2026年12月2日发布最新Android防诈与高级安全特性：面对诈骗团伙在实时通话中远程指导受害者绕过系统防线的持续对抗，Google在早期已实现“与陌生联系人通话期间阻止开启无障碍服务（Accessibility）以及阻止关闭Google Play Protect”的基础上，于2026年12月版本正式追加**通话期间阻断开启开发者选项（Blocking Developer Options during a call）**，直击黑产近年频繁采用的电话诱导开启开发者模式/无线调试/ADB配对控屏新路径；同时在Pixel 11+引入基于端侧Gemini Nano的智能来电筛选进一步拦截涉诈话术。

## 2. 端侧交互行为链（4 阶段）
1. 涉诈团伙在传统通话诱导开启无障碍与关闭Play Protect被系统封堵后，转而在电话中指导受害者连点版本号开启开发者选项 → 2. 企图进一步引导开启无线调试或USB调试以建立ADB Shell级持久化控屏通道 → 3. Android 2026年12月防诈更新检测当前处于陌生人通话态时直接阻断开启开发者选项 → 4. 配合端侧Gemini Nano来电对话分析前置拦截高危涉诈语音诱导

## 3. 权威披露核心信号与界面诱骗机制
> Google 2026年12月更新将陌生通话期禁令从无障碍与Play Protect扩展至开发者选项，直击电话社工诱导开启无线调试与ADB控屏的新型高危路径。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应建立“陌生语音/视频通话状态机”全局联动策略，在通话进行期间及挂断后冷却窗内一律拦截开启无障碍、关闭安全防护、开启开发者选项与无线调试配对。

## 5. 权威一手信源
- [New advanced security and scam protection features for Android - Google Blog](https://blog.google/security/new-android-security-features-dec-2026/)
