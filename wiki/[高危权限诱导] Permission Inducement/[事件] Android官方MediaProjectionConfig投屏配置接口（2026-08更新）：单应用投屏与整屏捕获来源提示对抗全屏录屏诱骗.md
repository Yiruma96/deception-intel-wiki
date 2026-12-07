# [事件] Android官方MediaProjectionConfig投屏配置接口（2026-08更新）：单应用投屏与整屏捕获来源提示对抗全屏录屏诱骗

- **追踪批次**：`Hop-158A`
- **涉及地区**：全球
- **披露/更新时间**：2026-08
- **§0 准入自检**：Android官方MediaProjectionConfig API参考（2026-08-03更新）定义了PROJECTION_SOURCE_APP_CONTENT与PROJECTION_SOURCE_DISPLAY投屏来源掩码及授权弹窗来源提示（hint）机制，为端侧甄别假客服/假面试App刻意屏蔽单应用选项、诱导开启整屏录屏窃取短信验证码与银行密码提供原生对照基线。

## 1. 机制与诱骗面综述

依据Android Developers官方《MediaProjectionConfig》规范（2026-08-03更新）：Android 14+通过`MediaProjectionConfig`精细化区分单应用内容投影（`PROJECTION_SOURCE_APP_CONTENT`）与整屏投影（`PROJECTION_SOURCE_DISPLAY`），并允许授权弹窗展示请求来源提示（例如浏览器标签页标题、会议ID或游戏名）以增强用户知情同意。在野A6屏幕共享与录屏控屏诈骗中，假冒“百万医疗扣费退订”“航司理赔”“金融客服”类恶意会议App常故意绕过单应用投屏配置，在调用`createScreenCaptureIntent`前以全屏图文浮层催促用户“选择整个屏幕并点击立即开始，不要切换单个应用，否则理赔通道校验失败”，从而在受害者切回网银或短信时将OTP验证码与手势密码一览无余。

## 2. 端侧四阶段交互链

1. 受害者被电诈话术引导下载并打开仿冒远程协助或视频会议App，界面弹出“理赔核验需共享屏幕”提示 → 2. 恶意App调用`MediaProjection`配置偏向整屏捕获，并叠加指示箭头话术“务必选择‘共享整个屏幕’，选择单个应用会导致系统核验中断” → 3. 系统弹出录屏同意对话框，受害者在催促下确认整屏共享，状态栏虽亮起投屏指示，但恶意App随即引导受害者切往手机银行或支付应用 → 4. 攻击者在远端实时窥屏捕获银行卡号、动态短信OTP及锁屏密码，或配合无障碍服务直接操控转账

## 3. 核心要点提炼

> `MediaProjectionConfig`已明确支持单应用投屏隔离与请求来源提示，凡非全系统排障场景却强硬要求用户放弃单应用、选择“共享整个屏幕”的引导页均属高危A6录屏诱骗。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应在`MediaProjection`整屏会话活跃期间，一旦检测到前台切换至银行/支付/短信/设置应用即自动黑屏脱敏或弹出强阻断提示；page-tagger与3B Agent需识别“必须选择整个屏幕”“理赔/退费需共享全屏”等典型A6诱骗话术并实时告警；SG应对新装非主流会议应用硬编码整屏投屏配置进行静态风险加权。

## 5. 一手验证来源

- [MediaProjectionConfig | API reference - Android Developers](https://developer.android.com/reference/android/media/projection/MediaProjectionConfig)
