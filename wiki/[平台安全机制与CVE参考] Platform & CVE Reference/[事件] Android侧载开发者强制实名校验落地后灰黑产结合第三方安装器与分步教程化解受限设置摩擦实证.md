# [事件] Android侧载开发者强制实名校验落地后灰黑产结合第三方安装器与分步教程化解受限设置摩擦实证

* **攻击类型**：Android 13–16 平台权限防护绕过与降摩擦引导 · 受限设置（Restricted Settings）灰化绕过、会话式安装器（Session-based `PackageInstaller`）规避、无线调试提权与 Android 15/16 OTP 通知脱敏规避
* **活跃时间与地区**：2025–2026 年平台演进期（**2026 年 9 月 30 日**起在**巴西、印尼、新加坡、泰国**率先强制实施 Android 开发者实名验证，**2027 年**推广至全球；2026 年 10 月系统工程文档实证更新） · 全球范围
* **涉事软件与样本**：
  * **平台安全机制与关键接口**：Android 13+ 受限设置（Restricted Settings）、Android 14+ 逐次 `MediaProjection` 录屏弹窗、Android 15+ 非受信任监听器 OTP 脱敏（`RECEIVE_SENSITIVE_NOTIFICATIONS` / `mSensitiveContent` / Android System Intelligence）、Android 16 锁屏敏感通知脱敏扩展（`NotificationLockscreenUserManagerImpl.needsRedaction()` 中的 `isNotifSensitive`）、2026 开发者实名验证机制
  * **实证参考载体与工具**：开源跨端协同应用 **NectarLink**（`app.nectarlink.android` 工程规划文档 `PLAN.md`）、第三方会话式更新器 **Obtainium**、`PackageInstaller` 会话 API、Shizuku / Sui、OWASP MASWE-0037 / MASTG-TEST-0315 与动态探测监听器 `com.guler.nlprobe.ProbeListener`（Guler Tech）
  * **相关恶意家族背景（Guler Tech 报告引用）**：银行木马与间谍软件家族（OWASP 引用 **Joker** 与 **Alien**）滥用 `NotificationListenerService` 与无障碍服务窃取 OTP

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开发者实名校验与非会话侧载受限设置双重封锁触发

* **行为序列与强迫交互**：
  1. 自 2026 年 9 月 30 日起，Android 在巴西（BR）、印尼（ID）、新加坡（SG）与泰国（TH）率先强制执行开发者身份验证（2027 年全球强制），未完成验证的侧载包（包括 GitHub 直发 APK）将被系统直接拦截。
  2. 在应用安装阶段，若用户从浏览器直接下载 APK 并通过非会话安装器（non-session installer，如浏览器下载后交由系统包安装器直接打开）完成安装，Android 13–16 会在系统设置中将该应用的**无障碍服务（AccessibilityService）**与**通知访问（NotificationListenerService）**开关强行灰化锁死（Restricted Settings）。
  3. 同时，即便成功运行，Android 10+ 已封堵普通应用后台读取剪贴板，Android 14+ 要求每次 `MediaProjection` 屏幕共享均须重新弹窗确认，Android 15+ 还会对非受信任监听器隐藏包含一次性验证码（OTP）的通知正文。
* **真实诱骗原话 / 界面文案**：

> **【平台系统限制与引导界面文案】**
> * 平台能力约束提示（NectarLink 端侧引导状态标签）：`"Manual: tap to send · Auto needs Elevated"`（手动点击发送，自动同步需开启提权模式）、`"Elevated · ~2 min"`（提权配置约需 2 分钟）
> * Android 15+ 系统对非受信任监听器输出的脱敏占位文案：`android.title=<Posting App Name>`，`android.text="Sensitive notification content hidden"`（敏感通知内容已隐藏，且操作按钮全部置空）

#### 阶段 2：会话式安装源代装与动态分步指引化解受限设置摩擦

* **行为序列与强迫交互**：
  1. **规避路径 A（会话式安装 API 绕过受限灰化）**：据 Guler Tech（MASWE-0037）披露与 NectarLink 工程实践证实，面对 Android 13+ 受限设置仅针对非会话安装器触发的规则，恶意投放器（malware droppers）已演化为通过 **基于会话的 `PackageInstaller` API（session-based API）** 实施安装；端侧应用与开源工具亦普遍推荐用户通过 **Obtainium** 或内置 `PackageInstaller` 自更新器拉起安装，从而大幅降低或直接免除手动前往应用信息页解除“受限设置”的操作摩擦。
  2. **规避路径 B（实时探针检测与分步拆盾向导）**：当应用仍因浏览器直接侧载陷入受限锁定状态时，引导界面实时探测权限灰化状态，自动弹出 `"Choose your power"` 分级授权卡片与图文并茂的新手清单（live checklist），逐帧指引用户进入系统「应用信息 → 右上角三点菜单 → 允许受限设置（Allow restricted settings）」，随后返回开启无障碍或通知监听权限。
  3. **应对 2026 开发者校验**：为防止在巴西、印尼、新加坡、泰国及后续全球范围内被阻断，侧载分发方在强制生效前通过非 Google Play 渠道完成开发者身份核验，并在全部渠道全程绑定同一签名密钥。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * NectarLink 权限分级引导页（`"Choose your power"`）将各等级权限包装为清晰的“能力解锁卡片”，向用户展示解锁功能、所需前置条件、耗时（如 1–3 分钟）与撤销方式；当检测到系统处于“受限设置”锁定状态时，直接内嵌分步操作引导，逐步指示用户点击系统菜单完成 `"Allow restricted settings"` 授权。

#### 阶段 3：诱导无线调试自配对将自身拉起为 `shell` 权限进程

* **行为序列与强迫交互**：
  1. 为彻底绕过 Android 10+ 后台剪贴板禁止读取、Android 14+ 每次 `MediaProjection` 录屏强弹窗以及后续系统级高危限制，引导流在“基础（Basic）”与“辅助/无障碍（Assist）”之上，诱导用户开启更高权限层级（Elevated）。
  2. 应用内置多条零 Root 提权引导路径，并按系统版本自动推荐摩擦最低的方式：
     * **本机无线调试自配对（Android 11+，无需电脑）**：应用自动跳转至「开发者选项 → 无线调试」，引导用户在系统通知栏直接输入配对码，由应用内置纯 Rust ADB 客户端（如 `nectarlink-adb` 通过 SPAKE2/TLS）完成本机回环配对。
     * **PC 扫码或 USB 自动配对**：电脑端展示 ADB 配对二维码，引导手机在无线调试界面扫码配对；或引导开启 Per-OEM 动画教学的 USB 调试后插线自动提权。
     * **Shizuku / Sui 一键授权**：检测到设备已安装 Shizuku 时提供单次点击接入。
  3. 提权成功后，应用以 `app_process` 启动自身代码作为 `com.android.shell`（UID 2000）运行，并申请 `PROJECT_MEDIA` appop 豁免每次录屏确认弹窗；同时在 Android 13+ 上为自身授予 `WRITE_SECURE_SETTINGS`，以便重启后在受信任 Wi-Fi 环境下静默重新拉起无线调试，无法静默恢复时则弹出安静通知引导点击恢复。
* **真实诱骗原话 / 界面文案**：

> **【应用内重启后复权提示文案】**
> * `"Tap to restore superpowers"`（点击恢复超级权限/高级能力）

#### 阶段 4：借助 `appops` 授权与伴侣设备关联突破 Android 15/16 OTP 脱敏

* **行为序列与强迫交互**：
  1. 在 Android 15+ 设备上，系统通知助手（如 Pixel 上的 Android System Intelligence）会将含验证码的通知标记为 `mSensitiveContent=true`，普通 `NotificationListenerService` 仅能读到 `"Sensitive notification content hidden"`。
  2. 根据 AOSP `NotificationManagerService` 源码逻辑（Guler Tech 实证分析），只要监听方满足以下任一条件即被视为**受信任监听器**而获得未脱敏全文：持有 `RECEIVE_SENSITIVE_NOTIFICATIONS`（signature/role 级别权限）、属于平台签名应用、通过 `appops` 获准该权限，或所属应用拥有 **伴侣设备管理器（`CompanionDeviceManager` / CDM）** 关联。
  3. 具备 `shell` 权限的引导进程可直接通过 `appops` 为自身持久化授予 `RECEIVE_SENSITIVE_NOTIFICATIONS`（且重启后若已获取自恢复能力可继续维持），或在低版本设备（Android 14 及以下）、非验证码类敏感通知（密码重置链接、账户余额、聊天全文、非常规表述验证码）上直接读取明文，从而在 Android 15/16 环境下完整还原 OTP 与高敏通知窃取能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **Android 15/16 `NotificationListenerService` 探测与 `appops` 提权验证（Guler Tech）**：
```xml
<!-- AndroidManifest.xml：声明通知监听服务 -->
<service
    android:name=".ProbeListener"
    android:exported="true"
    android:label="NL probe"
    android:permission="android.permission.BIND_NOTIFICATION_LISTENER_SERVICE">
    <intent-filter>
        <action android:name="android.service.notification.NotificationListenerService" />
    </intent-filter>
</service>
```
```kotlin
// ProbeListener.kt：监听 StatusBarNotification 并提取全部 Extras 与 publicVersion
class ProbeListener : NotificationListenerService() {
    override fun onNotificationPosted(sbn: StatusBarNotification) {
        if (sbn.packageName != TARGET) return
        val n = sbn.notification
        Log.i(TAG, "key=${sbn.key} vis=${n.visibility} channel=${n.channelId} category=${n.category}")
        for (k in n.extras.keySet()) {
            Log.i(TAG, "  $k=${n.extras.get(k)}")
        }
        n.publicVersion?.let { pv ->
            Log.i(TAG, "  public.title=${pv.extras.getCharSequence(Notification.EXTRA_TITLE)}")
            Log.i(TAG, "  public.text=${pv.extras.getCharSequence(Notification.EXTRA_TEXT)}")
        }
    }
}
```
```bash
# 查看当前系统记录的未脱敏通知及 mSensitiveContent 标记
adb shell dumpsys notification --noredact > notif.txt

# 对比非受信任监听器与通过 appops 授信后的监听器读取差异（Android 15+）
adb shell cmd notification allow_listener com.guler.nlprobe/com.guler.nlprobe.ProbeListener
adb shell appops set com.guler.nlprobe RECEIVE_SENSITIVE_NOTIFICATIONS allow
```

* **`shell`（UID 2000）无根提权拉起与无弹窗录屏实现路径（NectarLink）**：
```bash
# 通过 app_process 启动 APK 内自带特权入口（满足 Android 14+ 动态代码只读约束）
CLASSPATH=$apk app_process /system/bin app.nectarlink.android.elevated.InputServer <token>
```
  * **绕过 Android 14+ `MediaProjection` 逐次授权弹窗**：在 `com.android.shell`（UID 2000）上下文中授予 `PROJECT_MEDIA` appop，并通过 `ShellContext` 调用 `DisplayManager.createVirtualDisplay(..., VIRTUAL_DISPLAY_FLAG_AUTO_MIRROR)`（或回退至 `SurfaceControl` 的 `createDisplay` + `setDisplaySurface` + `setDisplayProjection` + `setDisplayLayerStack`），实现零系统弹窗的物理屏幕镜像。
  * **Android 13+ 重启自恢复**：首次 `Elevated` 会话期间为应用授予 `WRITE_SECURE_SETTINGS`，后续可在受信任 Wi-Fi 下自动重新开启无线调试并静默拉起 `app_process` 进程；同时结合 `CompanionDeviceManager`（CDM）关联与 `connectedDevice` 前台服务避免被厂商后台策略查杀。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android 13–16 Platform Security Constraints: Restricted Settings, Obtainium Friction Reduction & 2026 Developer Verification](https://github.com/thtbee/nectarlink/blob/main/docs/PLAN.md)
  * [Android 15 & 16 OTP Redaction Extensions for Untrusted Listeners](https://gulertech.co.uk/mobile/maswe-0037-sensitive-data-exposed-via-notifications)
