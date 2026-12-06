---
title: "[事件] Drinik伪装印度所得税退税应用诱导无障碍与MediaProjection实时录屏窃取生物识别PIN与网银案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "印度"
date: "2022-10"
hop: "Hop-95A"
ui_self_check: "印度纳税人点击退税短信链接侧载仿冒税务局应用并按界面提示开启无障碍服务与屏幕录制授权后，应用加载真实退税门户诱使机主登录手机银行核验，全程录下网银账密与生物识别回退PIN码。"
---

# [事件] Drinik伪装印度所得税退税应用诱导无障碍与MediaProjection实时录屏窃取生物识别PIN与网银案

## 0. §四.4 界面诱骗一句话自检
> 印度纳税人点击退税短信链接侧载仿冒税务局应用并按界面提示开启无障碍服务与屏幕录制授权后，应用加载真实退税门户诱使机主登录手机银行核验，全程录下网银账密与生物识别回退PIN码。

## 1. 事件摘要与核心载体
Cyble与印度CERT-In联合披露针对十八至二十七家印度主流银行储户的退税主题木马Drinik：伪装成印度所得税部门官方应用诱导侧载，启动后请求AccessibilityService无障碍、短信通话与MediaProjection屏幕录制权限；当受害者在内置WebView申请退税跳转登录手机银行时，木马通过实时录屏与无障碍记录器同步捕获登录口令、交易密码及生物识别PIN。

## 2. 端侧交互行为链（4 阶段）
1. 短信与钓鱼链接冒充印度税务部门退税通知诱导纳税人下载侧载伪装政务APK → 2. 首屏弹窗诱导开启AccessibilityService无障碍辅助功能并自动批准MediaProjection录屏确认框 → 3. 展示真实税务网站视图后弹出即时退税资格核验页诱导受害者打开或输入十八家目标银行账户信息 → 4. 后台同步开启屏幕视频录制与无障碍按键捕获，完整窃取网银登录凭据、OTP与解锁PIN码

## 3. 权威披露原话与界面诱骗信号
> Cyble与MITRE披露指出，Drinik假冒印度所得税官方应用诱导开启无障碍服务并调用MediaProjection库实时录制手机屏幕，趁纳税人办理退税核验时窃取银行凭据与生物识别PIN码。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR拦截非官方签名的政务税务类应用并发申请AccessibilityService与MediaProjection屏幕投影并在金融页面前台运行期开启视频编码录制。

## 5. 权威一手信源
- [Drinik Malware Returns Impersonating Indian Income Tax Dept via Screen Recording & Keylogging - Cyble](https://cyble.com/blog/drinik-malware-returns-with-advanced-capabilities-targeting-indian-taxpayers/)
- [MITRE ATT&CK Mobile T1513: Drinik MediaProjection Screen Recording](https://attack.mitre.org/techniques/T1513/)
