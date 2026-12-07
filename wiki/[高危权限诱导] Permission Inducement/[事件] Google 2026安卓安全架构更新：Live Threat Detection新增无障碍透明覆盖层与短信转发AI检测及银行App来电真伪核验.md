---
title: "[事件] Google 2026安卓安全架构更新：Live Threat Detection新增无障碍透明覆盖层与短信转发AI检测及银行App来电真伪核验"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-05"
hop: "Hop-118A"
ui_self_check: "针对黑产电话冒充银行客服并诱导安装木马开启无障碍透明覆盖层与短信转发的复合骗局，Google在2026年安卓安全更新中推出银行App后台来电真伪核验，并在端侧AI实时威胁检测中直接将“无障碍不可见覆盖层”与“短信转发”纳入高危行为告警。"
---

# [事件] Google 2026安卓安全架构更新：Live Threat Detection新增无障碍透明覆盖层与短信转发AI检测及银行App来电真伪核验

## 0. §四.4 界面诱骗一句话自检
> 针对黑产电话冒充银行客服并诱导安装木马开启无障碍透明覆盖层与短信转发的复合骗局，Google在2026年安卓安全更新中推出银行App后台来电真伪核验，并在端侧AI实时威胁检测中直接将“无障碍不可见覆盖层”与“短信转发”纳入高危行为告警。

## 1. 事件摘要与核心载体
Google官方安全博客于2026年5月公布2026年度Android安全与隐私核心防线升级：第一，针对假冒银行客服来电诱骗侧载与转账的社交工程链，在Android 11+推出系统级银行来电核验（首批联动Revolut、Itaú与Nubank），来电疑似金融机构时由系统在后台静默向用户已登录的正版银行App核验是否确在拨号，若为伪造或命中银行“仅接听不外呼”号码则由系统直接挂断并告警；第二，端侧AI引擎Live Threat Detection通过动态系统交互信号监测正式新增两类针对性告警——SMS Forwarding（应用将收到的短信/OTP转发至外部号码）与Accessibility Overlay（应用利用无障碍权限持续在屏幕渲染人眼不可见内容以诱骗用户误触非预期操作）。

## 2. 端侧交互行为链（4 阶段）
1. 诈骗分子冒充银行来电实施话术洗脑并诱导安装具备无障碍透明覆盖层与短信转发能力的木马 → 2. Android 11+系统后台静默向已登录正版银行App核验来电真伪，识别仿冒后直接切断通话并提示诈骗风险 → 3. 针对绕过通话链已落地的恶意App，端侧AI Live Threat Detection实时监测系统交互信号 → 4. 对滥用无障碍持续绘制不可见覆盖层（Accessibility Overlay）及后台短信转发（SMS Forwarding）触发端侧即时告警

## 3. 权威披露核心信号与界面诱骗机制
> Google 2026端侧AI实时威胁检测明确将“无障碍不可见覆盖层诱点”与“短信转发”列为核心高危信号，并引入银行App后台来电核验直接切断假客服诱骗入口。

## 4. 3B Agent 端侧防御与检测要点
端侧3B Agent与HSDR可对齐Google Live Threat Detection最新基线，将“无障碍持续渲染不可见/低透明度覆盖层”与“短信收发跨号码转发”设为独立一级高危检测规则。

## 5. 权威一手信源
- [What's New in Android Security and Privacy in 2026 - Google Blog](https://blog.google/security/whats-new-in-android-security-privacy-2026/)
