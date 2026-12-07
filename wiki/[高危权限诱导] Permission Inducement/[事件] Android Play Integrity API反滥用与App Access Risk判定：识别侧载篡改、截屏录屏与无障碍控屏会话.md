---
title: "[事件] Android Play Integrity API反滥用与App Access Risk判定：识别侧载篡改、截屏录屏与无障碍控屏会话"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-145A"
ui_self_check: "Android官方Play Integrity API概览与银行微应用演示规范明确通过MEETS_STRONG_INTEGRITY、PLAY_RECOGNIZED与App Access Risk实时识别设备上的侧载恶意应用、正在截屏/录屏或借无障碍控制屏幕的未授权应用。"
---

# [事件] Android Play Integrity API反滥用与App Access Risk判定：识别侧载篡改、截屏录屏与无障碍控屏会话

## 0. §四.4 界面诱骗一句话自检
> Android官方Play Integrity API概览与银行微应用演示规范明确通过MEETS_STRONG_INTEGRITY、PLAY_RECOGNIZED与App Access Risk实时识别设备上的侧载恶意应用、正在截屏/录屏或借无障碍控制屏幕的未授权应用。

## 1. 事件摘要与核心载体
综合Android Developers官方《Play Integrity API 概览》、《Play Integrity API 文档》与《演示 Play Integrity API》：Play Integrity API通过标准按需请求与requestHash内容绑定防重放，向金融与高价值后端回传分层信任判定——包括应用签名与来源完整性（PLAY_RECOGNIZED/LICENSED，识别侧载重打包）、硬件级设备信任层级（MEETS_STRONG_INTEGRITY / MEETS_DEVICE_INTEGRITY）、近期设备高频滥用活跃度、设备回想（Device Recall）跨重置追踪，以及最关键的应用访问风险（App Access Risk）与Play保护机制判定，可在银行关键交互瞬间直接暴露本机是否存在正在截屏、覆盖或通过无障碍控制屏幕的第三方未知应用。

## 2. 端侧交互行为链（4 阶段）
1. 受害者被诱导侧载安装带有录屏或无障碍控屏能力的远控/银行木马，随后打开受Play Integrity保护的正版网银App → 2. 网银App在登录或转账瞬间发起带requestHash内容绑定的Play Integrity标准请求，后端收到App Access Risk告警（提示存在未知应用捕获屏幕或控制无障碍） → 3. 银行后端依据分层强制策略触发交易冻结、验证码降级或应用内安全补救对话框，阻断资金外流 → 4. 攻击者为逃避检测常诱导受害者关闭Play Protect或使用重打包假银行App；端侧防线需协同拦截关闭Play Protect的社工指引

## 3. 权威披露核心信号与界面诱骗机制
> Play Integrity API结合分层硬件完整性、requestHash内容绑定与App Access Risk判定，可在银行高价值会话中实时暴露未知截屏与无障碍控屏风险。

## 4. 3B Agent 端侧防御与检测要点
金融App应在登录与高额转账节点实时调用Play Integrity标准请求并校验App Access Risk及Play Protect状态，绝不在本地缓存判定结果；端侧HSDR需拦截引导关闭Play Protect的社工话术。

## 5. 权威一手信源
- [Play Integrity API 概览 - Android Developers](https://developer.android.com/google/play/integrity/overview?hl=zh-cn)
- [Play Integrity API 文档 - Android Developers](https://developer.android.com/google/play/integrity?hl=zh-cn)
- [演示 Play Integrity API - Android Developers](https://developer.android.com/google/play/integrity/demo?hl=zh-cn)
