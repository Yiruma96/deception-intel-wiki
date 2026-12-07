---
title: "[事件] Android官方点按劫持（Tapjacking）攻防规范剖析完全遮盖0.8透明度阈值与部分遮盖缺失默认防护边界"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-12"
hop: "Hop-127A"
ui_self_check: "即便Android 12+默认屏蔽不透明度≥0.8的跨UID叠加层，攻击者仍可构造低于0.8透明度的SAW悬浮窗或采用“不遮盖触控按钮但遮盖上下文说明”的部分遮盖（Partial Occlusion）点按劫持绕过默认系统保护。"
---

# [事件] Android官方点按劫持（Tapjacking）攻防规范剖析完全遮盖0.8透明度阈值与部分遮盖缺失默认防护边界

## 0. §四.4 界面诱骗一句话自检
> 即便Android 12+默认屏蔽不透明度≥0.8的跨UID叠加层，攻击者仍可构造低于0.8透明度的SAW悬浮窗或采用“不遮盖触控按钮但遮盖上下文说明”的部分遮盖（Partial Occlusion）点按劫持绕过默认系统保护。

## 1. 事件摘要与核心载体
Android Developers官方安全风险文档《点按劫持（Tapjacking）》精准界定了Android点击劫持的两大核心变体与系统防线边界：在“完全遮盖”攻击中，Android 12（SDK 31）及以上虽默认屏蔽跨UID不受信任叠加层的触控事件，但针对已获授权的系统提醒窗口（SAW / SYSTEM_ALERT_WINDOW）与窗口动画仅屏蔽不透明度不低于0.8的叠加层；而在“部分遮盖（Partial Occlusion）”攻击中，恶意叠加层刻意避开真实确认按钮区域、仅遮盖按钮周围的警告文案以篡改用户认知，Android系统对此并无默认保护，需应用显式忽略FLAG_WINDOW_IS_PARTIALLY_OBSCURED标志或调用Window.setHideOverlayWindows(true)。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用获取SYSTEM_ALERT_WINDOW悬浮窗权限，企图诱导用户点击系统或银行高敏确认按钮 → 2. 为绕过Android 12+对高不透明度完全遮盖的默认拦截，改用不透明度<0.8的半透明浮层或“部分遮盖”布局 → 3. 故意露出真实“确认/允许”按钮供触控穿透，同时用浮层遮挡并篡改上方风险警告文案误导用户 → 4. 若目标授权页未显式校验FLAG_WINDOW_IS_PARTIALLY_OBSCURED或启用setHideOverlayWindows，受害者即被诱点误授权限

## 3. 权威披露核心信号与界面诱骗机制
> Android 12+对SAW悬浮窗仅默认拦截不透明度≥0.8的完全遮盖，且对篡改上下文文案的“部分遮盖（Partial Occlusion）”无默认拦截，构成持续点击劫持缝隙。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR与page-tagger需对金融确认页与系统授权页强制启用setHideOverlayWindows(true)及FLAG_WINDOW_IS_PARTIALLY_OBSCURED校验，识别遮挡风险提示文案的局部悬浮窗。

## 5. 权威一手信源
- [Tapjacking (点按劫持) - Android Developers Security Risks](https://developer.android.com/privacy-and-security/risks/tapjacking?hl=zh-cn)
