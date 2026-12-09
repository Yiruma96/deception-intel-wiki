# [事件] Android 14+截屏检测规范（DETECT_SCREEN_CAPTURE与Activity.ScreenCaptureCallback，2026-12更新）：硬件截屏感知与ADB测试截屏盲区

* **攻击类型**：截屏感知机制与无线 ADB 调试绕过盲区 · Android 14 `DETECT_SCREEN_CAPTURE` / `Activity.ScreenCaptureCallback` 仅覆盖硬件按键截屏，无法感知 ADB 命令及插桩截屏
* **活跃时间与地区**：Android 14（API 34）引入（文档采集于 2026-12）· 全球 Android 14+ 设备 · 原文为 Android Developers 官方开发文档，未披露具体案件发案数或涉案金额
* **涉事软件与样本**：涉及安装时权限 `android.permission.DETECT_SCREEN_CAPTURE`、核心接口 `Activity.ScreenCaptureCallback`（`registerScreenCaptureCallback` / `unregisterScreenCaptureCallback` / `onScreenCaptured`）以及窗口防截屏标志 `WindowManager.LayoutParams.FLAG_SECURE`；原文未披露具体恶意样本包名、域名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标应用部署硬件截屏感知与防截屏保护

* **行为序列与强迫交互**：
  1. 敏感应用（如即时通讯、金融或隐私界面）在 `AndroidManifest.xml` 中声明安装时权限 `android.permission.DETECT_SCREEN_CAPTURE`。
  2. 应用在目标 `Activity` 的 `onStart()` 中调用 `registerScreenCaptureCallback` 注册 `Activity.ScreenCaptureCallback` 回调（并在 `onStop()` 中通过 `unregisterScreenCaptureCallback` 注销）；当页面可见期间用户通过硬件按键组合截屏时，系统立即触发回调并向用户展示系统级 Toast 提示（官方建议应用在进入此类界面时提前给出上下文告知，避免系统通知突兀；同时注意该回调本身不提供截屏图像内容，需由应用自行判断当前界面展示内容）。
  3. 若需彻底禁止画面出现在截屏或非安全显示屏上，应用还需对窗口设置 `LayoutParams.FLAG_SECURE` 标志。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：规避硬件按键截屏感知（ADB 静默截屏盲区利用）

* **行为序列与强迫交互**：
  1. 根据 Android 14 官方文档明确界定的支持范围（Supported use cases），`ScreenCaptureCallback` 系统 API **仅能检测用户通过特定硬件按键组合触发的截屏**。
  2. 该 API **无法检测**通过截屏相关测试命令（包括 **ADB** 命令）或在插桩测试（instrumentation tests）中捕获设备当前屏幕内容的行为。
  3. 因此，在真实端侧攻防对抗中，高阶远控黑产或间谍工具若能通过社工话术诱导受害者开启开发者调试模式及无线 ADB 配对，即可在完全不触发 `ScreenCaptureCallback` 回调与系统 Toast 提示的情况下，经由 ADB 通道静默截取常规可见界面（未加 `FLAG_SECURE` 保护的页面），形成针对应用层截屏感知防线的盲区绕过。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下为 Android 14+ 官方截屏检测权限声明、回调注册/注销及 `FLAG_SECURE` 防护标准代码特征：

1. **`AndroidManifest.xml` 权限声明**：
```xml
<uses-permission android:name="android.permission.DETECT_SCREEN_CAPTURE" />
```

2. **`Activity.ScreenCaptureCallback` 生命周期注册与注销（Kotlin / Java）**：
```kotlin
val screenCaptureCallback = Activity.ScreenCaptureCallback {
    // Add logic to take action in your app.
}

override fun onStart() {
    super.onStart()
    // Pass in the callback created in the previous step
    // and the intended callback executor (e.g. Activity's mainExecutor).
    registerScreenCaptureCallback(mainExecutor, screenCaptureCallback)
}

override fun onStop() {
    super.onStop()
    unregisterScreenCaptureCallback(screenCaptureCallback)
}
```

```java
final Activity.ScreenCaptureCallback screenCaptureCallback =
    new Activity.ScreenCaptureCallback() {
        @Override
        public void onScreenCaptured() {
            // Add logic to take action in your app.
        }
    };

@Override
protected void onStart() {
    super.onStart();
    // Pass in the callback created in the previous step
    // and the intended callback executor (e.g. Activity's mainExecutor).
    registerScreenCaptureCallback(executor, screenCaptureCallback);
}

@Override
protected void onStop() {
    super.onStop();
    unregisterScreenCaptureCallback(screenCaptureCallback);
}
```

3. **禁止截屏与非安全显示输出（`FLAG_SECURE`）**：
```kotlin
activity.getWindow().setFlags(
    LayoutParams.FLAG_SECURE,
    LayoutParams.FLAG_SECURE
)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Detect when users take device screenshots - Android Developers](https://developer.android.com/about/versions/14/features/screenshot-detection)
