---
title: "[事件] HiddenAds与Skinner家族伪装清理游戏工具诱装后隐藏图标并按前台使用场景精准弹高仿欺诈浮层案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2017-03"
hop: "Hop-89B"
ui_self_check: "受害者安装伪装清理器或游戏辅助工具后桌面图标消失或变为透明，随后每当打开特定类别应用（如地图导航或社交工具）时屏幕顶层立即弹出与当前应用高度贴合的欺诈诱导弹窗。"
---

# [事件] HiddenAds与Skinner家族伪装清理游戏工具诱装后隐藏图标并按前台使用场景精准弹高仿欺诈浮层案

## 0. §四.4 界面诱骗一句话自检
> 受害者安装伪装清理器或游戏辅助工具后桌面图标消失或变为透明，随后每当打开特定类别应用（如地图导航或社交工具）时屏幕顶层立即弹出与当前应用高度贴合的欺诈诱导弹窗。

## 1. 事件摘要与核心载体
Malwarebytes与Check Point分别披露安卓端顽固覆盖欺诈家族HiddenAds与进阶版Skinner：应用通过伪装系统清理、美颜或游戏工具诱骗用户安装授予权限后，HiddenAds立即隐藏启动器桌面图标使机主无法溯源弹窗来源；Skinner更引入原本仅见于银行木马的前台应用上下文感知逻辑，实时监测用户当前正在打开的应用类别（如工具、出行或游戏）定向弹出高度契合的伪装更新或插件下载浮层诱导误点。

## 2. 端侧交互行为链（4 阶段）
1. 伪装清理加速或游戏辅助应用在商店及第三方渠道诱骗用户安装并批准基础及悬浮权限 → 2. 启动后检测非调试与真机环境随即隐藏桌面图标阻止用户识别与卸载源头应用 → 3. 持续轮询监测用户当前正在交互的前台应用包名与功能分类上报远控端 → 4. 仿照银行覆盖木马策略针对当前前台场景精准弹出伪装配套插件更新或推广浮层诱骗点击

## 3. 权威披露原话与界面诱骗信号
> While HiddenAds hides its icon so users cannot identify which app displays full-screen popups, Skinner checks which type of app the user is opening at a given moment and displays a context-tailored overlay—a tactic previously seen only in banking overlay malware.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR阻断无桌面LAUNCHER入口或透明图标应用在后台轮询前台应用使用状态并跨进程投射上下文伪装弹窗的行为。

## 5. 权威一手信源
- [The Skinner Context-Aware Adware Rears Its Head on Google Play](https://blog.checkpoint.com/security/skinner-adware-rears-ugly-head-google-play/)
- [Android/Trojan.HiddenAds Icon-Hiding Overlay Family Analysis](https://www.malwarebytes.com/blog/detections/android-trojan-hiddenads)
