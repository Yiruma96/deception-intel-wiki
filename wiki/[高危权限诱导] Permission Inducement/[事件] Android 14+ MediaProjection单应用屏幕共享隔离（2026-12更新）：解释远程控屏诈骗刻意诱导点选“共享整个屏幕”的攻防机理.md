---
title: "[事件] Android 14+ MediaProjection单应用屏幕共享隔离（2026-12更新）：解释远程控屏诈骗刻意诱导点选“共享整个屏幕”的攻防机理"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-144A"
ui_self_check: "2026年12月更新的Android官方媒体投影与应用屏幕共享规范明确Android 14+默认提供“仅共享单个应用”选项并自动排除状态栏、通知与系统界面，直接解释假客服/远控诈骗话术反复叮嘱受害者必须切换为“共享整个屏幕”的核心动因。"
---

# [事件] Android 14+ MediaProjection单应用屏幕共享隔离（2026-12更新）：解释远程控屏诈骗刻意诱导点选“共享整个屏幕”的攻防机理

## 0. §四.4 界面诱骗一句话自检
> 2026年12月更新的Android官方媒体投影与应用屏幕共享规范明确Android 14+默认提供“仅共享单个应用”选项并自动排除状态栏、通知与系统界面，直接解释假客服/远控诈骗话术反复叮嘱受害者必须切换为“共享整个屏幕”的核心动因。

## 1. 事件摘要与核心载体
综合Android Developers于2026年12月更新的《媒体投影（MediaProjection）》与《分享应用界面（Android 14+）》官方规范：应用经MediaProjectionManager.createScreenCaptureIntent()拉起系统录屏授权弹窗后，Android 14（API 34）起默认向用户提供“共享单个应用（Share a single app）”模式，该模式在虚拟Display输出Surface中自动剥离状态栏、导航栏、短信/银行推送通知及其他系统界面元素，且配合onCapturedContentVisibilityChanged()在遮挡时自动隐藏画面。正因该防线会阻断诈骗分子偷窥顶部短信验证码通知与切换网银密码键盘，冒充客服、公检法与银联会议的诈骗团伙在话术中专门演化出强制诱导步骤——要求受害者手动展开下拉菜单改为“共享整个屏幕”。

## 2. 端侧交互行为链（4 阶段）
1. 诈骗分子诱导受害者安装假会议/假客服远控App，应用调用MediaProjectionManager.createScreenCaptureIntent()拉起Android 14+系统录屏确认窗 → 2. 系统弹窗默认高亮“共享单个应用”，若受害者直接点击将导致顶部OTP通知与网银页面不可见 → 3. 话术脚本或内置引导浮窗随即精准指示“点开上方下拉框，务必选择‘共享整个屏幕’，否则客服看不到您的验证界面” → 4. 受害者切换全屏共享并点击立即开始后，攻击者实时截获后续全部短信验证码、人脸验证与支付密码输入；端侧防线需在全屏MediaProjection活跃期间叠加金融App保护与OTP遮罩

## 3. 权威披露核心信号与界面诱骗机制
> Android 14+ MediaProjection单应用屏幕共享自动剥离状态栏与通知栏，迫使远程控屏诈骗话术专门诱导受害者手动切换为“共享整个屏幕”。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与3B Agent应识别聊天/通话引导中出现“选择共享整个屏幕/不要选单个应用”等高频话术；HSDR在全屏MediaProjection激活且用户切换至网银/支付App时应强制黑屏保护或弹窗阻断。

## 5. 权威一手信源
- [媒体投影 | Android media - Android Developers](https://developer.android.com/media/grow/media-projection?hl=zh-cn)
- [分享应用界面 - Android Developers](https://developer.android.com/about/versions/14/features/app-screen-sharing?hl=zh-cn)
