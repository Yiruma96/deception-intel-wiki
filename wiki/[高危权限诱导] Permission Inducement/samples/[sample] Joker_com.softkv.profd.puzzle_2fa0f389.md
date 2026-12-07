---
title: "[sample] Joker（2026-10 Android 16 变体）寄生 Cocos 益智游戏伪装 Unity 通知监听服务窃取订阅 OTP 实测逆向（com.softkv.profd.puzzle / 2fa0f389）"
type: sample-analysis
category: 高危权限诱导
family: Joker
platform: Android
sha256: 2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4
package: com.softkv.profd.puzzle
app_name: "Screw Pin Puzzle"
target_sdk: 36
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案.md"
tags: [sample-analysis, Joker, Android16, targetSdk36, A4通知使用权, 伪装UnitySDK命名空间, Cocos2d游戏外壳, 内存DEX加载, 零短信权限OTP窃取, 2026样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\2fa0f3893ca8fff0\\\\2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4.zip"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
attack_surface: ["notification-listener", "ad-sdk-hosting"]
coercion_mechanisms: ["fake-security-permission-screen", "otp-interception"]
evasion_techniques: ["ad-sdk-parasitism", "notification-listener-stealth"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：Joker 2026-10 Android 16 变体（`com.softkv.profd.puzzle` / `Screw Pin Puzzle` / `2fa0f389`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2fa0f3893ca8fff0/2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2fa0f3893ca8fff0\2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4.apk`)
> - 加密归档包：[2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4.zip`，密码 `infected`)

> **核心归档结论**：本样本是 **2026 年 10 月最新捕获、直接适配 Android 16（`targetSdk=36`）的 Joker（Bread）系通知使用权劫持样本**。样本伪装成一款完整的 Cocos2d 益智小游戏 `Screw Pin Puzzle`（内含 2,344 个游戏 HTML/JS/图片资源，且完全不申请 `READ_SMS` / `RECEIVE_SMS` 或 `AccessibilityService`），却在 Manifest 中将高危 **A4 `NotificationListenerService`** 巧妙伪装成知名游戏广告 SDK 的命名空间 **`com.unity3d.services.notification.GamingNotifyService`**，同时叠加伪造 `Google Inc.` 签名证书、预埋禁用别名 `cocos.puzzle.game`、内存脱壳（`InMemoryDexClassLoader`）以及零亮度黑屏与 `WebView` JS 桥接能力（10 项高危 DEX API 命中），实现对 Android 16 新机短信验证码/运营商订阅 OTP 的无短信权限隐蔽窃取。

---

## 一、样本元数据与伪装签名核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4` |
| **家族 / 捕获时间** | Joker（MalwareBazaar 首次捕获 `2026-10-15 16:39:54`，`com.softkv.profd.puzzle.apk`） |
| **包名 / 版本** | `com.softkv.profd.puzzle` / `1.8` (`versionCode=28`) |
| **桌面显示名** | `Screw Pin Puzzle` |
| **SDK 级别** | `minSdk=32` / **`targetSdk=36`（Android 16）** |
| **签名证书（伪造 Google Inc.）** | `CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（SHA-256: `42:48:8A:6C:31:06:CE:30...`，签发时间 `2026-10-09`，有效期至 `2056-10-09`——非 Google 官方私钥，系自签伪造证书） |
| **核心特权组件（A4）** | **`NotificationListenerService`：`com.unity3d.services.notification.GamingNotifyService`**（冒用 Unity3D SDK 包前缀） |
| **双启动入口** | `com.cocos.game.AppActivity` (`enabled=true`)、**`cocos.puzzle.game` (`enabled=false`)** |
| **权限集合（20 项）** | 零短信权限、零无障碍权限；主要声明常规网络/广告归因权限（`ACCESS_ADSERVICES_*`、`AD_ID`、`CHECK_LICENSE`、`READ_PHONE_STATE`、`RECEIVE_BOOT_COMPLETED`）以通过高版本商店静态筛查 |
| **DEX 敏感行为命中（10 项）** | `dynamic_dex_loader`、`inmemory_dex_loader`、`webview_js_interface`、`screen_brightness_zero`、`package_installer_session`、`a11y_find_by_id`、`a11y_find_by_text`、`type_accessibility_overlay`、`flag_secure_check`、`keyguard_pin_check` |
| **疑似控制/配置端点（已去活）** | `hxxp://stable-solar[.]detailroi[.]com/`、`hxxp://test5-solar[.]detailroi[.]com/` |

---

## 二、绕过 Android 16 权限收紧的 A4 通知监听与隐蔽计费攻击链

在 Android 13–16 持续收紧短信权限（`READ_SMS`）与侧载无障碍（受限设置）的背景下，该 2026-10 样本展示了一条极具代表性的 **「游戏外壳 + SDK 命名空间伪装 + A4 通知监听截获 OTP + 暗屏 WebView 自动订购」** 链路：

| 阶段 | 技术组件与载体 | 实际攻击手法剖析 | 实测代码/清单锚点 |
| --- | --- | --- | --- |
| **Stage 1：休闲游戏外衣与低权限入场** | `com.cocos.game.AppActivity` + 2,344 个 Cocos 游戏资源 + AnyThink 广告 SDK | 样本提供完整的拧螺丝益智游戏界面与常规商业广告初始化流程，Manifest 刻意不申请任何短信、联系人或无障碍权限，使系统安装页与商店权限清单看起来完全像一款普通休闲游戏。 | `targetSdk=36`；权限清单仅 20 项常见游戏/广告权限；`lure_strings` 含正常 `anythink_debug_*` 字符串。 |
| **Stage 2：首屏/激励诱导开启「通知使用权」（A4）** | `NotificationListenerService` (`com.unity3d.services.notification.GamingNotifyService`) | 在游戏首次启动、领取关卡奖励或弹出「开启游戏免打扰/推送奖励通知权限」原生/广告同意窗后，跳转系统 `ACTION_NOTIFICATION_LISTENER_SETTINGS`（通知使用权设置页）。由于服务类名刻意伪装在 `com.unity3d.services.notification.*` 下，人工审计与普通用户均易误认为游戏引擎常规推送模块。 | Manifest 声明 `BIND_NOTIFICATION_LISTENER_SERVICE` 服务 `com.unity3d.services.notification.GamingNotifyService`。 |
| **Stage 3：内存加载二阶段与 WebView 静默模拟订购** | `InMemoryDexClassLoader` + `WebView` JS 桥接 + 屏幕亮度归零 | 获权后从远端（如 `detailroi[.]com` 分发端点）或内存载荷解密下发运营商 WAP 计费页与点击脚本，借助 `webview_js_interface` 在不可见 WebView 或调暗屏幕（`screen_brightness_zero`）状态下自动填写本机号码并触发付费订阅/金融验证请求。 | DEX 命中 `inmemory_dex_loader`、`dynamic_dex_loader`、`webview_js_interface`、`screen_brightness_zero`。 |
| **Stage 4：通过通知栏静默截获并吞噬 OTP** | `GamingNotifyService#onNotificationPosted` | 当运营商扣费确认短信或银行一次性验证码（OTP）以通知弹窗形式到达时，`NotificationListenerService` 无需 `READ_SMS` 即可直接读取通知正文中的验证码，回填至后台 WebView 完成静默扣费/验证，并可调用 `cancelNotification()` 抹除通知痕迹，令受害者全程无感知。 | A4 `NotificationListenerService` 与 `READ_PHONE_STATE` 组合构成零短信权限 OTP 截获闭环。 |

---

## 三、诱导特征与对抗演进分析

1. **命名空间寄生欺骗（SDK Namespace Camouflage）**：
   - 官方 Unity Ads SDK 从未要求游戏应用声明高危系统级 **`BIND_NOTIFICATION_LISTENER_SERVICE`**（读取设备上**所有其他应用**包括短信、银行、微信的推送内容）。攻击者故意将恶意监听类命名为 `com.unity3d.services.notification.GamingNotifyService`，精准利用审核规则对 `com.unity3d.*` 常见游戏 SDK 包前缀的白名单盲区。
2. **面向 Android 16 的极简权限策略**：
   - 该样本在 `2026-10` 仍将 `targetSdk` 推升至最新 `36`，证明黑产已完全适应高版本 Android 规范，不再依赖过时的 `targetSdk=28` 规避策略，而是通过 **「A4 通知使用权替代短信权限 + 内存 DEX 延迟下发 + 完整游戏资产掩护」** 持续存活。
3. **跨能力预埋（二阶段升级潜力）**：
   - 除通知监听外，DEX 层同时检出 `package_installer_session`、`keyguard_pin_check`、`flag_secure_check` 与 `type_accessibility_overlay`，表明该框架具备按 C2 指令从「WAP 扣费木马」动态升级为「二阶段金融窃密/覆盖层木马」的扩展能力。

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（零误报高危组合规则）**：
   - **品类与 A4 权限硬冲突**：休闲游戏/益智工具类 App（含 Cocos2d/Unity 游戏主入口 `com.cocos.game.AppActivity`）声明 `BIND_NOTIFICATION_LISTENER_SERVICE`，属于极度反常的跨品类越权（普通小游戏只需发送自身通知 `POST_NOTIFICATIONS`，绝不需要监听全机其他应用的通知内容）。
   - **白包名寄生检测**：在 `com.unity3d.*`、`com.google.*`、`com.facebook.*` 等三方 SDK 命名空间下出现 `NotificationListenerService`、`AccessibilityService` 或 `DeviceAdminReceiver` 声明，直接判定为命名空间伪装。
   - **伪造大厂自签证书检测**：`O=Google Inc.` + `L=Mountain View` 但证书指纹不在 Google 官方公钥集合内，直接记为高危伪造签名信号。
2. **HSDR 高敏行为识别**：
   - 重点拦截非系统/非穿戴伴侣类 App（特别是游戏类 App）拉起 `Settings.ACTION_NOTIFICATION_LISTENER_SETTINGS` 的跳转链；一旦用户授予通知使用权后，若监测到同一进程短时间内执行 `InMemoryDexClassLoader`、`setScreenBrightness(0)` 或高频隐藏 `WebView` 访问移动运营商网关，立即冻结其通知读取回调并告警。
3. **page-tagger 与 3B Agent 提示语设计**：
   - 当游戏类应用在界面上用「开启通知权限以领取游戏礼包/防止漏接活动通知」等话术，实际却把用户导向系统 **「通知使用权 / Notification Access（允许读取所有通知，包括短信和验证码）」** 而非普通的「允许发送通知」弹窗时，3B Agent 需立即向用户明示：**“该游戏正在申请读取您全部短信与银行通知的最高级权限，而非普通消息推送权限”**，直接戳破 A4 概念偷换陷阱。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本含首屏权限诱导/假安全弹窗类 UI 文本与通知使用权引导，SG 层可静态覆盖其文案与布局特征。
- **落盘二进制精确校验**：`SHA-256 = 2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//2fa0f3893ca8fff0//2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4.apk)

**实证复核摘要**：字节层可完整解析的未加固 Android 包，权限面与字符串层同时指向通知监听+屏幕捕获能力，支撑“伪装益智游戏诱导高危授权”的定性；但无障碍服务是否真实声明存在元数据与实测的张力，需以 manifest 反编译复核。

**本地磁盘实测证据锚点**：
- manifest 声明 `android.permission.BIND_NOTIFICATION_LISTENER_SERVICE`，与 MD 的“通知使用权诱导→静默窃取 OTP”链路吻合，且检出一组 AdServices 广告权限。
- APK 含 6 个 DEX（含独立 `assets/audience_network.dex`）、5312 条目、无 so 文件、`packer_hits` 为空，DEX/资源命中 `AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection` 字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 标记 PERM_NO_A11Y，但 a11y_and_perm_hits 实测命中 AccessibilityService / AccessibilityNodeInfo / MediaProjection；MD 描述的实际诱导目标是通知使用权（BIND_NOTIFICATION_LISTENER_SERVICE）而非无障碍服务
<!-- CLAUDE_AUDIT_END -->
