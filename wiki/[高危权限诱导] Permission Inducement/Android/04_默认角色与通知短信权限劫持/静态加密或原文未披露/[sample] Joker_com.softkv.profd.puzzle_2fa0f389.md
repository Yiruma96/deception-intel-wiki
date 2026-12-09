# [sample] Joker 计费木马 2026 年 Android 16 变体寄生益智游戏伪装 Unity 通知服务窃取订阅验证码（2fa0f389）

* **攻击类型**：高危权限诱导与隐蔽计费木马 · `Joker（Bread）` 家族借 Cocos2d 游戏外壳与第三方 SDK 命名空间伪装诱导开启「通知使用权」静默截获 OTP
* **活跃时间与地区**：MalwareBazaar 首次捕获时间 `2026-10-15 16:39:54`（自签证书签发时间 `2026-10-09`，有效期至 `2056-10-09`）· 适配 Android 16（`minSdk=32` / `targetSdk=36`）
* **涉事软件与样本**：伪装应用 `Screw Pin Puzzle`（包名 `com.softkv.profd.puzzle`，版本 `1.8` / `versionCode=28`，主入口 `com.cocos.game.AppActivity`，预埋禁用别名 `cocos.puzzle.game`）；伪造签名证书 `CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（SHA-256 指纹前缀 `42:48:8A:6C:31:06:CE:30...`，非 Google 官方私钥）；核心特权服务 `com.unity3d.services.notification.GamingNotifyService`（`NotificationListenerService`）；关联配置端点（已去活）`http://stable-solar[.]detailroi[.]com/`、`http://test5-solar[.]detailroi[.]com/`；高危权限 `BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_PHONE_STATE`、`RECEIVE_BOOT_COMPLETED` 等（共 20 项，无短信权限声明，但 DEX/资源命中 `AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`）；样本 SHA-256 `2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Joker_2fa0f3893ca8_2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_2fa0f3893ca8fff0.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高完整度益智游戏外壳掩护与零短信权限入场

* **行为序列与强迫交互**：
  1. 样本以一款功能完整的 Cocos2d 拧螺丝益智小游戏 `Screw Pin Puzzle` 为外衣，包内打包 2,344 个游戏 HTML/JS/图片资源与常规商业广告 SDK（如 AnyThink、Audience Network），且刻意将 `targetSdk` 提升至 `36`（Android 16）。
  2. 为规避 Android 高版本系统及应用商店对短信（`READ_SMS` / `RECEIVE_SMS`）与无障碍服务的严格审查，Manifest 仅声明 20 项常见游戏及广告归因权限（`ACCESS_ADSERVICES_*`、`AD_ID`、`CHECK_LICENSE`、`READ_PHONE_STATE` 等），使安装时权限面高度接近普通休闲游戏。
* **真实诱骗原话 / 界面文案**：原文未披露该游戏界面内具体营销或弹窗原话（包内文本字符串含常规 `anythink_debug_*` 广告调试字段）。

#### 阶段 2：借推送奖励或系统提示偷换概念诱导开启「通知使用权」

* **行为序列与强迫交互**：
  1. 在游戏启动或交互流程中，恶意逻辑以开启游戏推送、活动奖励或防护提示为借口，拉起系统 `ACTION_NOTIFICATION_LISTENER_SETTINGS`（通知使用权设置页），而非普通的单应用通知发送开关。
  2. 在系统设置列表与清单声明中，核心 `NotificationListenerService` 被刻意命名为 `com.unity3d.services.notification.GamingNotifyService`，冒用知名游戏引擎广告 SDK（Unity3D）包名前缀，降低普通用户与人工审核人员的警惕性。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以开启游戏免打扰、推送奖励通知或设备安全状态提示为名，诱导用户前往系统「通知使用权」页面为 `com.unity3d.services.notification.GamingNotifyService` 授予读取全机通知的高危权限。

![阶段 2 实景（同类机制参照）：Android 恶意应用伪造安全扫描告警并引导用户点击开启高危系统权限的真机 UTG 流转参照（画面为同类诱骗样本 DR.SECURITY 扫描告警与授权引导流程）](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 3：内存 DEX 脱壳加载与暗屏 WebView 模拟订购

* **行为序列与强迫交互**：
  1. 获得权限后，样本通过 `InMemoryDexClassLoader` 与动态 DEX 加载能力从内存中解密还原二阶段执行模块，或连接远端分发配置端点（如 `detailroi[.]com`）获取运营商 WAP 计费页面及自动化脚本。
  2. 借助 `WebView` JS 桥接接口结合将屏幕亮度调至归零（`screen_brightness_zero`），在后台隐藏视图或暗屏状态下自动提交本机号码并触发订阅扣费或金融验证请求。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：无短信权限静默截获并抹除 OTP 验证码通知

* **行为序列与强迫交互**：
  1. 当运营商扣费确认短信或银行一次性验证码（OTP）到达并弹出系统通知栏消息时，已获权的 `GamingNotifyService#onNotificationPosted` 无需 `READ_SMS` 权限即可直接读取通知正文中的验证码。
  2. 木马将截取的验证码回填至后台 `WebView` 完成静默扣费确认，并可调用 `cancelNotification()` 清除通知栏提示，令受害者全程无感知；同时 DEX 层预埋的 `PackageInstaller$Session`、`FLAG_SECURE` 检测、`Keyguard` PIN 检测及 `MediaProjection` 能力使其具备按指令升级为二阶段金融窃密木马的潜力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 结构与伪装身份特征**：
  * 未加壳标准 APK（`packer_hits` 为空），共含 5,312 个条目、6 个 DEX 文件（含独立 `assets/audience_network.dex`）、无 `.so` 原生库。
  * 双启动入口设计：主入口 `com.cocos.game.AppActivity`（`enabled=true`）与预埋禁用别名 `cocos.puzzle.game`（`enabled=false`）。
  * 自签证书冒充 Google 身份（`O=Google Inc., L=Mountain View, ST=California, C=US`），但私钥签名指纹（`42:48:8A:6C:31:06:CE:30...`）并非 Google 官方证书。
* **高危权限与 DEX API 锚点**：
  * Manifest 声明 `android.permission.BIND_NOTIFICATION_LISTENER_SERVICE` 及一组 `AdServices` 广告归因权限；服务声明类名伪装为 `com.unity3d.services.notification.GamingNotifyService`。
  * DEX 敏感行为命中 10 项高危 API：`dynamic_dex_loader`、`inmemory_dex_loader`、`webview_js_interface`、`screen_brightness_zero`、`package_installer_session`、`a11y_find_by_id`、`a11y_find_by_text`、`type_accessibility_overlay`、`flag_secure_check`、`keyguard_pin_check`；同时字符串层命中 `AccessibilityService`、`AccessibilityNodeInfo` 与 `MediaProjection`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部网页报告链接（本档案依据本地归档实样逆向分析整理）。
* **真实下载样本**：
  * SHA-256：`2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Joker_2fa0f3893ca8_2fa0f3893ca8fff0ba2c2e30d0ba35712ec5dffa27ebe1b87b4a26cb4f7d0aa4.zip`
  * 本地 APK 载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_2fa0f3893ca8fff0.apk`
