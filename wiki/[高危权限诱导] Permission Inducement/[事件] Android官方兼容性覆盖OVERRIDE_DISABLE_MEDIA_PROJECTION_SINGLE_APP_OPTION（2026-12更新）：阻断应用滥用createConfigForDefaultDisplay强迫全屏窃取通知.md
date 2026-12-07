# [事件] Android官方兼容性覆盖OVERRIDE_DISABLE_MEDIA_PROJECTION_SINGLE_APP_OPTION（2026-12更新）：阻断应用滥用createConfigForDefaultDisplay强迫全屏窃取通知

- **追踪批次**：`Hop-158A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：Android官方文档Device compatibility mode（2026-12-03更新）披露系统级兼容覆盖项OVERRIDE_DISABLE_MEDIA_PROJECTION_SINGLE_APP_OPTION，直指恶意或违规应用滥用createConfigForDefaultDisplay()强迫关闭单应用投屏选项、借整屏捕获暴露状态栏与通知栏敏感验证码的隐私诱导风险。

## 1. 机制与诱骗面综述

依据Android Developers官方《Device compatibility mode》规范（2026-12-03更新）：部分应用刻意调用`MediaProjectionConfig.createConfigForDefaultDisplay()`强行屏蔽Android 14+默认的“共享单个应用”选项，迫使用户只能授予整屏录屏权限，从而顺带捕获状态栏、通知横幅与其他后台应用中的高度敏感内容（如银行动态短信验证码、IM私聊与生物/密码输入）。为此Android引入系统级覆盖机制`OVERRIDE_DISABLE_MEDIA_PROJECTION_SINGLE_APP_OPTION`，强制恢复用户自主选择单应用或整屏的权利（合规应用应使用默认`createScreenCaptureIntent()`或`createConfigForUserChoice()`）。该官方机制从反面证实了`createConfigForDefaultDisplay()`已成为检测恶意远控与录屏窃密APK的精准API指纹。

## 2. 端侧四阶段交互链

1. 恶意远控或假客服会议APK在代码中硬编码调用`MediaProjectionConfig.createConfigForDefaultDisplay()`，意图在系统弹窗中隐藏“共享单个应用”选项 → 2. 应用诱导受害者点击“开始远程核验”，系统投屏弹窗被迫仅展示整屏共享路径 → 3. 受害者无从选择单应用隔离，只能点击“立即开始”交出整块屏幕与全部顶部通知横幅画面 → 4. 攻击者随即触发银行登录请求，借整屏录屏直接截获顶部弹出的短信OTP验证码完成盗刷

## 3. 核心要点提炼

> 调用`createConfigForDefaultDisplay()`剥夺用户单应用投屏选择权已被Android官方明确界定为高危隐私滥用行为，是A6录屏窃密木马的黄金静态+动态双重指纹。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态字节码扫描中对非系统录屏白名单却调用`createConfigForDefaultDisplay()`的APK直接标黄/标红；HSDR需联动系统兼容策略强制启用单应用可选边界，并在整屏投屏下屏蔽顶部敏感通知横幅；3B Agent应在弹窗前提示用户优先选用单应用共享。

## 5. 一手验证来源

- [Device compatibility mode - Android Developers](https://developer.android.com/guide/practices/device-compatibility-mode)
