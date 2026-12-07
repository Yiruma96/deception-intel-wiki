---
title: "[事件] Android反欺诈敏感界面保护规范（FLAG_SECURE与HIDE_OVERLAY_WINDOWS，2026-10更新）：反制合法屏幕共享App诈骗与悬浮窗覆盖盲区"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-151A"
ui_self_check: "2026年10月23日更新的Android反欺诈敏感活动保护规范明确FLAG_SECURE可将录屏与投屏画面置黑以反制“合法屏幕共享App被用于远程诈骗”，同时坦诚披露FLAG_SECURE无法抵御悬浮窗覆盖且在Android 11及以下仅对约70%设备有效（部分机型仍可记录键盘敲击），须叠加HIDE_OVERLAY_WINDOWS。"
---

# [事件] Android反欺诈敏感界面保护规范（FLAG_SECURE与HIDE_OVERLAY_WINDOWS，2026-10更新）：反制合法屏幕共享App诈骗与悬浮窗覆盖盲区

## 0. §四.4 界面诱骗一句话自检
> 2026年10月23日更新的Android反欺诈敏感活动保护规范明确FLAG_SECURE可将录屏与投屏画面置黑以反制“合法屏幕共享App被用于远程诈骗”，同时坦诚披露FLAG_SECURE无法抵御悬浮窗覆盖且在Android 11及以下仅对约70%设备有效（部分机型仍可记录键盘敲击），须叠加HIDE_OVERLAY_WINDOWS。

## 1. 事件摘要与核心载体
Android Developers官方《Secure sensitive activities | Fraud prevention》（2026年10月23日更新）系统剖析了金融登录与在线支付界面的双层反欺诈窗口防护：其一，通过WindowManager.LayoutParams.FLAG_SECURE使后台截屏变黑并阻止界面投射至非安全显示（涵盖正版远控与合法屏幕共享App被诈骗分子滥用的场景）；其二，文档直言FLAG_SECURE本身无法可靠防范悬浮窗覆盖攻击，且在Android 11（API 30）及更低版本上仅覆盖约70%设备（部分机型仍可能暴露键盘击键轨迹），因此金融敏感页必须同步声明HIDE_OVERLAY_WINDOWS权限隐藏非系统悬浮窗。

## 2. 端侧交互行为链（4 阶段）
1. 远程诈骗分子诱导受害者安装正版会议或合法屏幕共享App（规避杀软报毒）后，指示其打开手机银行转账 → 2. 启用FLAG_SECURE的网银页面在对方共享画面中呈现全黑，但攻击者若叠加侧载悬浮窗木马仍可绕过FLAG_SECURE实施覆盖钓鱼，或在旧机型借击键轨迹推断密码 → 3. 金融App按官方规范叠加HIDE_OVERLAY_WINDOWS在密码与转账页强制隐藏第三方悬浮窗，彻底封堵覆盖层钓鱼 → 4. 端侧防线需对合法屏幕共享App活跃期间引导用户切换至无FLAG_SECURE保护的浏览器网银页的行为触发反诈阻断

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年10月反欺诈规范明确FLAG_SECURE可反制合法屏幕共享App诈骗，但无法单靠自身抵御悬浮窗覆盖，须与HIDE_OVERLAY_WINDOWS联合部署。

## 4. 3B Agent 端侧防御与检测要点
金融与高敏App必须在登录、OTP与转账页同时启用FLAG_SECURE与HIDE_OVERLAY_WINDOWS；端侧HSDR需在正版屏幕共享软件活跃期间加强对浏览器金融页的反诈拦截。

## 5. 权威一手信源
- [Secure sensitive activities | Fraud prevention - Android Developers](https://developer.android.com/security/fraud-prevention/activities)
