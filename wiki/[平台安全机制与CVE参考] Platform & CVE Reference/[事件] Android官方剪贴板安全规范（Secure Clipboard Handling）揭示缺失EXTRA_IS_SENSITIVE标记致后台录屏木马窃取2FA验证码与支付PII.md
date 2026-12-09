# [事件] Android官方剪贴板安全规范（Secure Clipboard Handling）揭示缺失EXTRA_IS_SENSITIVE标记致后台录屏木马窃取2FA验证码与支付PII

* **攻击类型**：高危权限诱导与剪贴板敏感信息外泄 · 剪贴板跨应用读取（Android 10 以下）与缺失 `ClipDescription.EXTRA_IS_SENSITIVE` 标记致键盘 GUI 剪贴板预览明文暴露（遭后台截屏/录屏或肩窥窃取）
* **活跃时间与地区**：覆盖 Android < 10（API < 29）、Android 10（API 29）、Android 12（API 31）及 Android 13（API 33）跨版本演进（原始档案记录时间 2024-09 / 原文抓取于 2026-12-08） · 全球 Android 生态（OWASP 分类对应 `MASVS-CODE: Code Quality`；官方规范未披露具体发案数或损失金额）
* **涉事软件与样本**：涉事系统接口与机制包括 `ClipboardManager.setPrimaryClip()`、`ClipboardManager.getPrimaryClip()`、`ClipboardManager.clearPrimaryClip()`、`ClipDescription.EXTRA_IS_SENSITIVE`（Android 13 / API 33+）及字符串键 `"android.content.extra.IS_SENSITIVE"`（API 32 及以下）、系统键盘 GUI 剪贴板预览栏及 Android 12+ 剪贴板访问系统 Toast 提示；高敏波及对象为金融支付应用（payment data / 信用卡与密码）及双因素认证（2FA）验证码应用（官方安全规范文档，无具体恶意软件家族、包名、C2 或样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高敏应用剪贴板防护缺失或运行于低版本系统

* **行为序列与强迫交互**：
  1. 金融应用、密码管理或 2FA 验证类应用在处理个人身份信息（PII）、支付数据、密码或 2FA 验证码时，未对写入剪贴板的敏感内容进行安全标识与生命周期管控。
  2. 若应用允许运行在低于 Android 10（API level 29）的系统版本上，且未在复制后定时清理剪贴板，任何后台应用均可直接读取前台应用的剪贴板数据。
  3. 即使在 Android 12（API level 31）及更高版本上（系统已对任何访问并粘贴剪贴板的行为向用户弹出 Toast 提示），若开发者在调用 `ClipboardManager.setPrimaryClip()` 前未设置 `ClipDescription.EXTRA_IS_SENSITIVE` 或 `"android.content.extra.IS_SENSITIVE"` 标志，剪贴板内容在输入法键盘 GUI 预览区中仍不会进行视觉脱敏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：用户复制支付数据或 2FA 验证码触发明文预览

* **行为序列与强迫交互**：
  1. 受害者在合法金融应用或 2FA 应用中将银行卡号、密码、支付 PII 或 2FA 验证码复制到系统剪贴板。
  2. 当受害者切换至输入界面准备粘贴时，由于缺少 `EXTRA_IS_SENSITIVE` 敏感标记，系统输入法键盘 GUI 中的剪贴板预览框直接以明文（clear-text）展示所复制的敏感内容，而非视觉遮蔽（visually obfuscate）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：后台截屏/录屏恶意软件读取或视觉截获剪贴板内容

* **行为序列与强迫交互**：
  1. **旧版直接读取路径（Android < 10 / API < 29）**：恶意软件在后台直接调用剪贴板读取接口，静默获取前台应用复制的任意敏感数据。
  2. **现代视觉窃密路径（Android 12+ / 缺失敏感标记）**：已获得后台运行权限的恶意应用无需触发剪贴板粘贴接口（从而绕过 Android 12+ 的系统剪贴板访问 Toast 提示），仅通过在后台对用户操作进行截屏（screenshots）或录屏（record videos），即可直接从键盘 GUI 明文预览区截获敏感内容；物理邻近的“肩窥”（shoulder surfing）攻击者亦可直接窥视获取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：金融凭据与身份信息外泄及后续钓鱼/盗用

* **行为序列与强迫交互**：
  1. 攻击者将窃取的支付数据、账户密码或 2FA 验证码回传，造成敏感数据或金融数据泄露。
  2. 官方文档指出，此类泄露将进一步助长攻击者实施精准钓鱼活动（phishing campaigns）或身份盗窃（identity theft）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers《Secure Clipboard Handling》文档给出三类关键防护代码实现，用于识别缺失安全标记或未做版本/定时清理的薄弱应用：

1. **敏感剪贴板视觉脱敏标记（`EXTRA_IS_SENSITIVE`）**：
   调用 `ClipboardManager.setPrimaryClip()` 前必须写入 `PersistableBundle` 布尔标记（API 33+ 使用 `ClipDescription.EXTRA_IS_SENSITIVE`，API 32 及以下使用 `"android.content.extra.IS_SENSITIVE"`）：
```kotlin
// If your app is compiled with the API level 33 SDK or higher.
clipData.apply {
    description.extras = PersistableBundle().apply {
        putBoolean(ClipDescription.EXTRA_IS_SENSITIVE, true)
    }
}

// If your app is compiled with API level 32 SDK or lower.
clipData.apply {
    description.extras = PersistableBundle().apply {
        putBoolean("android.content.extra.IS_SENSITIVE", true)
    }
}
```

```java
// If your app is compiled with the API level 33 SDK or higher.
PersistableBundle extras = new PersistableBundle();
extras.putBoolean(ClipDescription.EXTRA_IS_SENSITIVE, true);
clipData.getDescription().setExtras(extras);

// If your app is compiled with API level 32 SDK or lower.
PersistableBundle extras = new PersistableBundle();
extras.putBoolean("android.content.extra.IS_SENSITIVE", true);
clipData.getDescription().setExtras(extras);
```

2. **强制最低运行版本至 Android 10（API 29）以阻断后台静默读取（Gradle 配置）**：
```groovy
android {
    namespace 'com.example.testapp'
    compileSdk [SDK_LATEST_VERSION]
    defaultConfig {
        applicationId "com.example.testapp"
        minSdk 29
        targetSdk [SDK_LATEST_VERSION]
        versionCode 1
        versionName "1.0"
        ...
    }
    ...
}
```

3. **针对 Android 13（API 33）以下系统定时自动清空剪贴板（5 秒延迟异步清理）**：
   Android 13 起系统已自动执行剪贴板定时清理；面向旧版本时需自行调度清理（API ≥ 28 调用 `clearPrimaryClip()`，API < 28 以空文本 `ClipData.newPlainText("EmptyClipContent", "")` 覆盖）：
```kotlin
//The Executor makes this task Asynchronous so that the UI continues being responsive
backgroundExecutor.schedule({
    //Creates a clip object with the content of the Clipboard
    val clipboard = getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
    val clip = clipboard.primaryClip
    //If SDK version is higher or equal to 28, it deletes Clipboard data with clearPrimaryClip()
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
        clipboard.clearPrimaryClip()
    } else if (Build.VERSION.SDK_INT < Build.VERSION_CODES.P) {
        //If SDK version is lower than 28, it will replace Clipboard content with an empty value
        val newEmptyClip = ClipData.newPlainText("EmptyClipContent", "")
        clipboard.setPrimaryClip(newEmptyClip)
    }
    //The delay after which the Clipboard is cleared, measured in seconds
}, 5, TimeUnit.SECONDS)
```

```java
//The Executor makes this task Asynchronous so that the UI continues being responsive
ScheduledExecutorService backgroundExecutor = Executors.newSingleThreadScheduledExecutor();
backgroundExecutor.schedule(new Runnable() {
    @Override
    public void run() {
        //Creates a clip object with the content of the Clipboard
        ClipboardManager clipboard = (ClipboardManager)getSystemService(Context.CLIPBOARD_SERVICE);
        ClipData clip = clipboard.getPrimaryClip();
        //If SDK version is higher or equal to 28, it deletes Clipboard data with clearPrimaryClip()
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            clipboard.clearPrimaryClip();
        //If SDK version is lower than 28, it will replace Clipboard content with an empty value
        } else if (Build.VERSION.SDK_INT < Build.VERSION_CODES.P) {
            ClipData newEmptyClip = ClipData.newPlainText("EmptyClipContent", "");
            clipboard.setPrimaryClip(newEmptyClip);
        }
        //The delay after which the Clipboard is cleared, measured in seconds
    }
}, 5, TimeUnit.SECONDS);
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Secure Clipboard Handling | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/secure-clipboard-handling)
