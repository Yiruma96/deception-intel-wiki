# [事件] Android官方Direct Boot开发指南：ACTION_USER_UNLOCKED与DE与CE加密存储分离及无障碍服务锁屏期自启审计边界

* **攻击类型**：Android 平台机制滥用与锁屏期自启边界 · 违规声明 `android:directBootAware`、滥用 `ACTION_LOCKED_BOOT_COMPLETED` / `ACTION_USER_UNLOCKED` 抢跑及 DE/CE 加密存储越界风险
* **活跃时间与地区**：Android 7.0（API 24）起引入 Direct Boot 机制（档案追踪至 2026-12） · 全球 · 适用于所有启用文件级加密（FBE，`ro.crypto.type=file`）且设置锁屏凭据（PIN、图案或密码）的 Android 设备（指南未披露具体在野发案数或涉案金额）
* **涉事软件与样本**：涉事机制为 Android 系统组件属性 `android:directBootAware="true"`、系统广播 `android.intent.action.LOCKED_BOOT_COMPLETED`（`ACTION_LOCKED_BOOT_COMPLETED`）、`ACTION_USER_UNLOCKED`、`ACTION_BOOT_COMPLETED`、存储上下文接口 `Context.createDeviceProtectedStorageContext()`、状态查询接口 `UserManager.isUserUnlocked()` 及设备策略接口 `DevicePolicyManager.getStorageEncryptionStatus()`；官方指南列举的合法 Direct Boot 适用场景仅限于闹钟应用（定时通知）、关键通知应用（如短信应用）及无障碍服务（如 TalkBack）；无具体恶意样本包名、签名证书或哈希披露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：组件加密感知声明与权限越界预设

* **行为序列与强迫交互**：
  1. Android 7.0（API 24）起，设备在开机后但用户尚未首次解锁前运行于安全的 Direct Boot 模式；系统默认不允许普通应用在 Direct Boot 期间运行。
  2. 官方开发指南界定仅有闹钟、关键短信通知以及 TalkBack 等无障碍服务适合在 Direct Boot 期间运行；恶意无障碍应用或仿冒设备管理应用可借此规则，在清单文件（Manifest）中为非必要组件违规声明 `android:directBootAware="true"`，并注册监听 `android.intent.action.LOCKED_BOOT_COMPLETED` 广播，使自身成为“加密感知（encryption aware）”组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：锁屏未解锁期（Direct Boot）提前常驻与 DE 存储访问

* **行为序列与强迫交互**：
  1. 设备重启并停留在锁屏界面（尚未输入 PIN、图案或密码解锁）时，系统首先激活基于已验证启动（Verified Boot）密钥加密的设备加密存储（Device Encrypted Storage，简称 DE）。
  2. 声明了 `android:directBootAware="true"` 的恶意组件接收 `ACTION_LOCKED_BOOT_COMPLETED` 系统广播，绕过常规应用必须等待首次解锁才能运行的限制，提前在 Direct Boot 模式下启动执行，并通过 `Context.createDeviceProtectedStorageContext()` 访问 DE 存储空间。
  3. 同时，若常规应用违规使用 `Context.moveSharedPreferencesFrom()` 或 `Context.moveDatabaseFrom()` 将密码、授权令牌等私密用户信息从凭据加密存储（Credential Encrypted Storage，简称 CE）错误迁移至 DE 目录，该部分敏感数据在用户未解锁期间即面临暴露风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：首次解锁瞬间借 `ACTION_USER_UNLOCKED` 抢跑触发前景交互

* **行为序列与强迫交互**：
  1. 当用户完成设备重启后的首次解锁时，受用户凭据保护的 CE 存储空间开放（此后即使重新锁屏，CE 存储仍保持可用，直至设备再次重启），所有应用组件均开始恢复运行。
  2. 早已在 Direct Boot 期间驻留的组件若注册了针对前台即时响应的 `ACTION_USER_UNLOCKED` 广播接收器（而非面向后台延迟处理的 `ACTION_BOOT_COMPLETED`），或轮询 `UserManager.isUserUnlocked()` 状态，即可在用户完成解锁的瞬间抢先感知解锁事件并拉起前台界面或执行敏感交互。
  3. 对于声明为设备管理（Device Administration）类的应用，系统要求其在目标 API 24 及以上版本中通过 `DevicePolicyManager.getStorageEncryptionStatus()` 同时核验 `ENCRYPTION_STATUS_ACTIVE`（全盘加密）与 `ENCRYPTION_STATUS_ACTIVE_PER_USER`（带 Direct Boot 的文件级加密），该状态检查与解/锁屏时序共同构成了端侧安全审计的核心控制点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 加密感知组件声明（`AndroidManifest.xml`）**：
  官方指南给出的 Direct Boot 广播接收器注册范式如下；端侧审计可据此识别非闹钟、非短信及非合规无障碍服务组件却异常配置 `directBootAware="true"` 并监听锁屏启动广播的高危特征：

```xml
<receiver
    android:directBootAware="true">
    ...
    <intent-filter>
        <action android:name="android.intent.action.LOCKED_BOOT_COMPLETED" />
    </intent-filter>
</receiver>
```

* **DE 存储上下文切换与数据迁移边界（Kotlin / Java）**：
  * 访问 DE 存储必须显式创建独立上下文 `Context.createDeviceProtectedStorageContext()`，严禁将密码、授权令牌等私密用户数据从 CE 迁移或存放至 DE：

```kotlin
val directBootContext: Context = appContext.createDeviceProtectedStorageContext()
// Access appDataFilename that lives in device encrypted storage
val inStream: InputStream = directBootContext.openFileInput(appDataFilename)
// Use inStream to read content...
```

```java
Context directBootContext = appContext.createDeviceProtectedStorageContext();
// Access appDataFilename that lives in device encrypted storage
FileInputStream inStream = directBootContext.openFileInput(appDataFilename);
// Use inStream to read content...
```

* **加密类型与仿真测试环境核验命令（ADB / Fastboot）**：
  * 检查设备是否启用文件级加密（输出 `file` 为 FBE，输出 `block` 为全盘加密 FDE）：
    ```bash
    adb shell getprop ro.crypto.type
    ```
  * Android 7.0–12 设备转换 FBE（会擦除全盘用户数据）及 Android 13 及以下开启/关闭模拟 Direct Boot 模式命令：
    ```bash
    adb reboot-bootloader
    fastboot --wipe-and-use-fbe

    adb shell sm set-emulate-fbe true
    adb shell sm set-emulate-fbe false
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Support Direct Boot mode | Security - Android Developers](https://developer.android.com/privacy-and-security/direct-boot)
