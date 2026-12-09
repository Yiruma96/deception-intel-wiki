# [事件] Android 15与16敏感通知OTP自动脱敏上线后恶意与越权工具诱导伴侣设备或ADB提权解封通知监听实证

* **攻击类型**：高危权限诱导 · 通知监听与二次提权绕过（Android 15/16 敏感通知 OTP 自动脱敏上线后，通过 `CompanionDeviceManager` 伴侣设备关联或无线/USB ADB `appops` 提权授予 `RECEIVE_SENSITIVE_NOTIFICATIONS` 解封全量验证码读取）
* **活跃时间与地区**：2024–2026 年随 Android 13 受限设置、Android 15 敏感通知脱敏、Android 16 锁屏扩展脱敏及 2026 年微软 Phone Link 封堵敏感通知与开源工具 NectarLink 工程方案（2026 年 10 月 9 日更新）演进 · 全球范围 Android 生态
* **涉事软件与样本**：
  * 公开研究中利用通知监听窃取 OTP 并静默消除欺诈告警的恶意家族：**Joker**、**Alien** 等 Android 银行木马与间谍软件（OWASP MASWE-0037 / MAS-ATTACK-0045 引述）；
  * 工程架构中显式设计用户引导 ADB / `appops` / 伴侣设备提权以绕过 Android 15+ OTP 脱敏的开源跨端工具：**NectarLink**（GitHub 仓库 `github.com/thtbee/nectarlink`，包内提权入口 `app.nectarlink.android.elevated.InputServer`，通过 `app_process` 以 `com.android.shell` UID 2000 运行）；同类受平台脱敏影响或采用 ADB/Shizuku 的工具参考 **Microsoft Phone Link**、**KDE Connect**（bug 495146）、**Sefirah**（v3.1）与 **Tandem**；
  * 涉及关键系统权限、接口与测试工具：`BIND_NOTIFICATION_LISTENER_SERVICE`、`NotificationListenerService`、`RECEIVE_SENSITIVE_NOTIFICATIONS`、`CompanionDeviceManager`、`WRITE_SECURE_SETTINGS`、`PROJECT_MEDIA`、`MANAGE_ONGOING_CALLS`、`adb shell appops set ... RECEIVE_SENSITIVE_NOTIFICATIONS allow`、`dumpsys notification --noredact` / `--reveal`、`com.guler.nlprobe`（`ProbeListener`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：引导开启常规通知使用权与绕过 Android 13 受限设置

* **行为序列与强迫交互**：
  1. 在银行木马与跨端同步工具的第一阶段，应用向系统请求绑定 `NotificationListenerService`（受 `BIND_NOTIFICATION_LISTENER_SERVICE` 保护）。由于 Android 的通知监听不存在按应用粒度的隔离作用域，用户一旦在系统设置（`Settings > Notifications > Device & app notifications` 或 `Special app access > Notification access`）开启开关，监听服务即可实时接收设备上**所有应用**发布的完整 `StatusBarNotification` 与 `Notification` 对象（含全部 `extras`、操作按钮与 `PendingIntent`），并可主动读取或静默取消通知。
  2. 为规避 **Android 13 受限设置（Restricted Settings）** 对浏览器直接下载侧载 APK 灰置「通知使用权」与「无障碍服务」开关的限制，恶意软件释放器（Dropper）改用基于会话（session-based）的 `PackageInstaller` API 实施安装；而开源跨端工具 NectarLink 则明确记录通过 GitHub Releases 内置 `PackageInstaller` 更新器或引导用户使用 Obtainium 安装以降低受限设置摩擦，并在新手引导检查清单中探测受限状态、逐步引导用户在应用信息页开启允许受限设置。
* **真实诱骗原话 / 界面文案**：

> **【跨端工具引导界面文案（NectarLink 工程方案原文）】**
> * `"Allow restricted settings"`（中文直译：允许受限设置）
>
> **【原文转述话术】**
> * 银行木马（如研究文献引述的 Joker、Alien 等家族）通过社会工程学话术诱导受害者在系统设置中授予 `NotificationListenerService` 通知访问权（常与无障碍服务并列诱导），以便在受害者触发登录或交易后实时截获银行短信/应用通知内的 OTP 动态口令并静默消除银行风控告警。

#### 阶段 2：Android 15/16 触发敏感通知脱敏导致验证码被系统隐藏

* **行为序列与强迫交互**：
  1. 自 Android 15 起，设备上的通知助手（如 Pixel 设备上的 Android System Intelligence）在后台对包含一次性密码（OTP / 2FA）的通知自动打标 `mSensitiveContent=true`；当应用处于低权限或未受信任状态时，AOSP 的 `NotificationManagerService`（`redactStatusBarNotification`）会在向 `NotificationListenerService` 分发通知前自动抹除正文并清空通知动作（Actions）。
  2. 在 **Android 15** 上，未受信任的监听器收到的通知标题会被替换为发信应用名称（如 `Example Bank`），正文被强制替换为固定的系统脱敏占位文本，导致常规通知监听彻底无法读取 2FA 验证码（该变更亦直接导致 Microsoft Phone Link 在 Android 15+ Play 商店版本及 2026 年政策调整后无法向 PC 同步 OTP，并引发 KDE Connect bug 495146）。
  3. 到 **Android 16**，平台进一步将 `isNotifSensitive` 判断条件合入 SystemUI 的 `NotificationLockscreenUserManagerImpl.needsRedaction()` 逻辑中，在特定条件下将 OTP 自动脱敏防护从第三方监听器进一步延伸至锁屏展示界面。
* **真实诱骗原话 / 界面文案**：

> **【系统脱敏拦截界面实证文案（Android 15 未信任监听器实测输出）】**
> * `"Sensitive notification content hidden"`（中文直译：敏感通知内容已隐藏；系统将原正文 `"Your code is 482913. It expires in 5 minutes."` 抹除并替换为该占位文本）

#### 阶段 3：检测到 OTP 脱敏后的两段式提权诱导（伴侣设备配对或 ADB `appops`）

* **行为序列与强迫交互**：
  1. 当应用前端或后台监听器检测到常规 `NotificationListenerService` 无法获取明文 OTP 后，越权或跨端工具利用 AOSP `NotificationManagerService` 对「受信任监听器（trusted listener）」的四类豁免判定条件（满足其一即跳过脱敏）：持有签名/角色级 `RECEIVE_SENSITIVE_NOTIFICATIONS` 权限、系统平台签名、拥有 `CompanionDeviceManager`（CDM）伴侣设备关联（如智能手表或车载伴侣应用），或对应 `appops` 操作项被设为允许（`allow`）。
  2. **路径 A（伴侣设备关联提权）**：部分工具在应用内调用 `CompanionDeviceManager` 请求建立伴侣设备关联（例如 `NectarLink` 通过 `CompanionDeviceHelper.kt` 与 PC 端 BLE 信标配对，借 CDM 关联同时豁免后台限制与敏感通知限制）。
  3. **路径 B（前端分阶解锁与 ADB 无线调试自配对提权）**：以 NectarLink 为例，其应用在配对后直接弹出权限分级卡片，将未提权状态标灰锁定并提示需升级至高权限档位方可解锁 OTP 通知与自动剪贴板，随后向用户提供四种低门槛提权引导路径：
     - **手机端无电脑无线调试自配对（Android 11+）**：应用直接跳转打开系统的「无线调试（Wireless debugging）」，诱导用户查看 6 位配对码并回填至该应用自己弹出的通知框中，由应用内置的纯 Rust ADB 客户端（`nectarlink-adb` via `SPAKE2/TLS`）在本机直接与自身完成无线 ADB 配对，完全无需连接 PC；
     - **PC 二维码无线调试配对（Android 11+）**：PC 端显示 ADB 配对二维码，引导用户在手机「开发者选项 → 无线调试 → 使用二维码配对」中扫码授权；
     - **USB 数据线引导**：播放按厂商定制的动画步骤引导开启「USB 调试」，插线后由 PC 内置 ADB 客户端自动接管；
     - **Shizuku / Sui 一键授权**：若设备已安装 Shizuku 则一键调用提权。
* **真实诱骗原话 / 界面文案**：

> **【工具前端分级诱导与配置向导文案（NectarLink 界面设计原文）】**
> * `"Choose your power"`（中文直译：选择你的权限级别 — 配对后弹出的权限选择页标题）
> * `"Manual: tap to send · Auto needs Elevated"`（中文直译：手动：点击发送 · 自动模式需要高级权限）
> * `"Elevated · ~2 min"`（中文直译：高级权限 · 约需 2 分钟 — 灰显锁定功能芯片上的提示文案）
> * `"enable USB debugging"`（中文直译：启用 USB 调试）
> * `"Developer options → Wireless debugging → Pair with QR code"`（中文直译：开发者选项 → 无线调试 → 使用二维码配对）

#### 阶段 4：以 `shell` 身份执行 `appops` 解封敏感通知并实现重启后自动重装武器

* **行为序列与强迫交互**：
  1. 一旦用户按向导完成无线调试或 USB/Shizuku 授权，应用通过 ADB 以 `com.android.shell`（UID 2000）特权运行内置代码（如执行 `app_process` 启动自身 APK 内的 `InputServer`），并调用 `appops` 将自身包名的 `RECEIVE_SENSITIVE_NOTIFICATIONS` 权限设为 `allow`，从而正式被 `NotificationManagerService` 判定为受信任监听器，恢复全量明文银行、支付与社交 2FA/OTP 通知读取。
  2. **连锁扩权收割**：在同一次 `shell` 提权会话中，相关工具还可顺带为自身授予 `PROJECT_MEDIA`（实现完全无系统弹窗提示的静默录屏，绕过 Android 14+ 每次 `MediaProjection` 授权确认）、`WRITE_SECURE_SETTINGS`（用于后续持久化控制）以及 `MANAGE_ONGOING_CALLS`（控制通话状态）。
  3. **重启后静默或低摩擦复权（Re-arming）**：由于非 Root 的 `shell` 提权会在手机重启后失效，工程方案设计了两套复权机制：其一，当双方处于同一受信任 Wi-Fi 网络且已配对无线调试时，由 PC 端或已获 `WRITE_SECURE_SETTINGS` 的手机端在开机后自动重新开启无线调试并静默重新提权；其二，若无法静默复权，则向用户推送一条静默通知引导一键点击重新激活。
* **真实诱骗原话 / 界面文案**：

> **【重启失权后诱导复权通知文案（NectarLink 界面设计原文）】**
> * `"Tap to restore superpowers"`（中文直译：点击以恢复超级能力 — 手机重启导致 Elevated 权限失效后弹出的诱导恢复通知）

---

### 真实样本静态逆向与代码对抗特征

* **1. Android 15 敏感通知脱敏实测对比与 AOSP 信任判定逻辑（源自 OWASP MASWE-0037 / Guler Tech 动态测试实证）**
  * **普通未信任 `NotificationListenerService` 清单声明**：
```xml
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
  * **Android 14 与 Android 15 同条 OTP 通知监听输出对比**：
    * Android 14 测试机上监听器直接获取完整明文：
```text
I NLProbe : key=0|com.example.app|3|null|10234 vis=0 channel=otp category=null
I NLProbe :   android.title=Your sign-in code
I NLProbe :   android.text=Your code is 482913. It expires in 5 minutes.
```
    * Android 15 开启系统分类器（`mSensitiveContent=true`）后，未信任监听器输出被系统强制脱敏：
```text
I NLProbe :   android.title=Example Bank
I NLProbe :   android.text=Sensitive notification content hidden
```
  * **经由 ADB `appops` 解封敏感通知读取权的关键命令**：
```bash
# 授予指定包名读取敏感通知（OTP）的特权 app-op
adb shell appops set com.guler.nlprobe RECEIVE_SENSITIVE_NOTIFICATIONS allow

# 恢复默认受限状态
adb shell appops set com.guler.nlprobe RECEIVE_SENSITIVE_NOTIFICATIONS default
```
  * **系统通知记录原始取证命令（`--noredact` / `--reveal`）**：
```bash
adb shell dumpsys notification --noredact > notif.txt
adb shell cmd notification list | grep com.example.app
adb shell "cmd notification get '0|com.example.app|3|null|10234'"
```
* **2. NectarLink `app_process` 提权入口与多维度权限绕过架构（源自 `github.com/thtbee/nectarlink` `PLAN.md`）**
  * **无额外第三方提权 App 的同包内 `shell` 提权执行模型**：通过 ADB 或 `su` 以 `CLASSPATH` 直接加载自身已安装 APK 中的入口类运行（天然满足 Android 14+ 动态代码加载只读要求）：
```bash
CLASSPATH=$apk app_process /system/bin app.nectarlink.android.elevated.InputServer <token>
```
  * **以 `com.android.shell`（UID 2000）获得的联动越权能力矩阵**：
    * 通知层：授予 `RECEIVE_SENSITIVE_NOTIFICATIONS` app-op，绕过 Android 15+ OTP 脱敏；
    * 录屏层：授予 `PROJECT_MEDIA` app-op 并调用 `DisplayManager.createVirtualDisplay(..., VIRTUAL_DISPLAY_FLAG_AUTO_MIRROR)` 或 `SurfaceControl` 投影，完全跳过 Android 14+ 每次 `MediaProjection` 系统授权弹窗；
    * 持久化层：首轮 Elevated 会话授予自身 `WRITE_SECURE_SETTINGS`，从而在受信任 Wi-Fi 环境下自动重开无线调试实现重启后无感复权；
    * 通话层：绑定伴侣 `InCallService` 并授予 `MANAGE_ONGOING_CALLS` 控制正在进行的通话。
* **3. OWASP MASWE-0037 安全基线与合规对照**
  * **风险映射**：`MAS-THREAT-0037`（含 `MAS-ATTACK-0044` 锁屏窥视与 `MAS-ATTACK-0045` 恶意监听器窃取），对应 `MASVS-PLATFORM-3`、`MASVS-STORAGE-2`、`CWE-200` 与 `CWE-359`。
  * **核心发现**：即使在 Android 15/16 上，系统级脱敏也高度依赖通知助手对文本格式的识别准确度，且会**豁免伴侣设备关联应用（CDM）与被 `appops` 授权的监听器**；因此将完整 OTP 或重置链接放入通知正文（尤其是 `VISIBILITY_PRIVATE` 未配置脱敏 `setPublicVersion()` 的默认通知）在存在伴侣设备或 ADB 提权链的设备上仍面临高危泄露风险。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MASWE-0037: Android 15 and 16 OTP Redaction for Sensitive Notifications](https://gulertech.co.uk/mobile/maswe-0037-sensitive-data-exposed-via-notifications)
  * [Android 15+ Sensitive Notifications Redaction and RECEIVE_SENSITIVE_NOTIFICATIONS Architecture](https://github.com/thtbee/nectarlink/blob/main/docs/PLAN.md)
