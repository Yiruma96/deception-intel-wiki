---
title: "[事件] Apple官方Dock（com.apple.dock 与 Dock.StaticItem）描述文件规范揭示恶意.mobileconfig在程序坞钉死不可移除钓鱼入口风险"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-141B"
ui_self_check: "Apple官方com.apple.dock描述文件支持通过Dock.StaticItem在macOS程序坞固定无法移除的静态图标并锁定showrecents-immutable，若与WebClip或假App配合可长期占据用户高频视觉入口诱发反复点击。"
---

# [事件] Apple官方Dock（com.apple.dock 与 Dock.StaticItem）描述文件规范揭示恶意.mobileconfig在程序坞钉死不可移除钓鱼入口风险

## 0. §四.4 界面诱骗一句话自检
> Apple官方com.apple.dock描述文件支持通过Dock.StaticItem在macOS程序坞固定无法移除的静态图标并锁定showrecents-immutable，若与WebClip或假App配合可长期占据用户高频视觉入口诱发反复点击。

## 1. 事件摘要与核心载体
Apple Developer官方设备管理规范《Dock》（PayloadType: com.apple.dock）定义了通过配置描述文件集中接管macOS程序坞（Dock）布局的机制：其中Dock.StaticItem允许向程序坞右侧文档区注入“无法被用户移除（cannot be removed from that location）”的静态条目，并可配合showrecents-immutable锁定界面；当恶意.mobileconfig或失陷MDM将其与高仿网银/企业门户WebClip或假安装器快捷方式联动使用时，可在用户桌面最显眼的常驻位置钉死不可删除的钓鱼或后门触发入口。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者将伪装企业门户或高频工具的恶意快捷方式/WebClip封装至com.apple.dock描述文件的Dock.StaticItem → 2. 诱导macOS用户安装恶意.mobileconfig或经恶意MDM统一下发 → 3. 恶意图标永久钉死在受害者程序坞且无法通过常规拖出方式删除 → 4. 受害者在日常高频办公中反复误点该常驻图标触发钓鱼登录或二次载荷激活

## 3. 权威披露核心信号与界面诱骗机制
> Apple官方Dock描述文件规范允许通过Dock.StaticItem向macOS程序坞植入无法手动移除的静态条目，易被恶意.mobileconfig用于钉死常驻钓鱼入口。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应核查外部.mobileconfig是否夹带com.apple.dock与Dock.StaticItem条目，阻断非企业合法MDM向个人Mac程序坞锁定未知可执行或网页快捷入口。

## 5. 权威一手信源
- [Dock (com.apple.dock / Dock.StaticItem) | Apple Developer Documentation](https://developer.apple.com/documentation/devicemanagement/dock)
