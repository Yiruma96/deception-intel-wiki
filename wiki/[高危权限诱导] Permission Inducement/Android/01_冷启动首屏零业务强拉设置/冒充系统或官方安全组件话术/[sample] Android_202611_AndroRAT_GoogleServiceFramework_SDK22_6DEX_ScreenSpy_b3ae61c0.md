# [sample] Android 2026-11 AndroRAT 伪装 Google Service Framework 低 SDK 降级与录屏窃密实样

* **攻击类型**：高危权限诱导 / Android 远控木马（`AndroRAT` 演进实样；系统框架名伪装 + `targetSdk=22` 权限降级绕过 + `MediaProjection` 录屏与虚拟屏远控窃密）
* **活跃时间与地区**：2026-11-18（首次捕获归档） · 全球在野 Android 远控样本 · 原始归档文件名为 `test.apk`（体积 `2,332,330` 字节）
* **涉事软件与样本**：伪装应用 `Google Service Framework`；包名 `com.example.reverseshell2`（`targetSdk=22`、`minSdk=16`、主入口 `com.example.reverseshell2.MainActivity`）；恶意家族 `AndroRAT-ScreenSpy`（`AndroRAT`）；签名证书 `META-INF/ANDROIDD.RSA`（主体 `Common Name: Android Debug, Organizational Unit: Android, Organization: US, Locality: US, State/Province: US, Country: US`，证书 SHA-256 `1E08A903AEF9C3A721510B64EC764D01D3D094EB954161B62544EA8F187B5953`）；Manifest 声明 16 项权限（含 `SYSTEM_ALERT_WINDOW`、`CAMERA`、`RECORD_AUDIO`、`READ_SMS`、`READ_CALL_LOG`、`ACCESS_FINE_LOCATION`、`ACCESS_COARSE_LOCATION`、`READ_PHONE_STATE`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`RECEIVE_BOOT_COMPLETED`、`VIBRATE`、`WAKE_LOCK`、`INTERNET`、`ACCESS_NETWORK_STATE`、`ACCESS_WIFI_STATE`，未声明 `BIND_ACCESSIBILITY_SERVICE`）；核心后台服务与组件 `com.example.reverseshell2.mainService`、`jobScheduler`、`Payloads.videoRecorder`、`Payloads.audioManager`、`keypadListner`、`broadcastReciever`；样本 SHA-256 `b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT-ScreenSpy_b3ae61c01e9a_b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AndroRAT-ScreenSpy_b3ae61c01e9a1be1.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统核心框架诱装

* **行为序列与强迫交互**：
  1. 攻击者将远控木马伪装为系统关键组件 `Google Service Framework`，以系统组件更新名义诱导受害者下载安装 `test.apk`。
  2. 安装包刻意将 `targetSdkVersion` 降级设为 `22`（Android 5.1），以规避现代 Android 运行时动态逐项权限弹窗，并在老旧或兼容模式下降低权限拦截阻力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（仅记录以系统组件更新名义诱骗安装 `Google Service Framework`）。

#### 阶段 2：低 SDK 兼容模式整页批量索权

* **行为序列与强迫交互**：
  1. 安装或首次启动后，系统因 `targetSdk=22` 在高版本 Android 上触发旧版应用整页权限兼容确认界面，默认将全部高敏权限开关置于开启状态，引导用户一次性点击 `Continue` 放行。
  2. 权限清单覆盖摄像头（`Camera`）、文件与媒体（`Files and media`）、短信（`SMS`）、定位（`Location`）、通话记录（`Call logs`）、麦克风（`Microphone`）与电话（`Phone`）。
* **真实诱骗原话 / 界面文案**：

> **【本样本真机实测系统兼容索权页文案】**
> * `"Choose what to allow Google Service Framework to access"`（选择允许“Google Service Framework”访问的内容——列表默认全开 `Camera`、`Files and media`、`SMS`、`Location`、`Call logs`、`Microphone`、`Phone`，底部按钮为 `Cancel` / `Continue`）

![阶段 2 实景（本机实拍 · 本样本真机截图）：SHA-256 前缀 `b3ae61c01e9a` 在模拟器实采画面，深色背景系统权限兼容页列出“Choose what to allow Google Service Framework to access”及 7 项全部默认开启的高危权限开关](../../../../assets/samples/android/b3ae61c01e9a_emu_step1.png)

#### 阶段 3：诱导无障碍或屏幕接管控制授权

* **行为序列与强迫交互**：
  1. 虽然该样本 Manifest 未直接声明 `BIND_ACCESSIBILITY_SERVICE`，但 DEX 内置 `AccessibilityService`、`AccessibilityNodeInfo` 与 `TYPE_ACCESSIBILITY_OVERLAY` 相关调用接口，并在拒绝关键控制权限时配合前置提示反复引导用户完成系统授权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（本机实拍 · 同序列机制参照）：9 步真机 UTG 授权流转，展示应用内无障碍说明引导页跳转至系统无障碍列表及“Allow ... to have full control of your device?”终态授权弹窗的交互路径](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 4：后台反向 Shell 驻留、录屏与锁屏状态窃密

* **行为序列与强迫交互**：
  1. 借助 `broadcastReciever` 监听 `BOOT_COMPLETED`、`SCREEN_OFF` 与 `SCREEN_ON` 事件，在后台持续唤醒并保活 `com.example.reverseshell2.mainService` 与 `jobScheduler`。
  2. 远控端通过反向 Shell 下发指令，调用 `Payloads.videoRecorder`、`Payloads.audioManager` 与 `MediaProjection` / `createVirtualDisplay` 接口实施实时录屏、虚拟屏捕获、音视频偷录以及 `KeyguardManager` 锁屏状态与敏感画面窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 低 SDK 降级与零无障碍声明**：`AndroidManifest.xml`（包名 `com.example.reverseshell2`，`minSdk=16`、`targetSdk=22`）未声明 `BIND_ACCESSIBILITY_SERVICE`、设备管理器与通知监听，仅注册 16 项常见权限及反向 Shell 核心后台服务与屏幕广播接收器：

```xml
<uses-sdk android:minSdkVersion="16" android:targetSdkVersion="22"/>

<service
    android:name="com.example.reverseshell2.mainService"
    android:enabled="true"
    android:exported="false"/>

<receiver
    android:name="com.example.reverseshell2.broadcastReciever"
    android:enabled="true"
    android:exported="true">
  <intent-filter>
    <action android:name="android.intent.action.BOOT_COMPLETED"/>
    <action android:name="android.intent.action.SCREEN_OFF"/>
    <action android:name="android.intent.action.SCREEN_ON"/>
  </intent-filter>
</receiver>
```

* **DEX 高危交互与录屏窃密原语**：单 `classes.dex`（`4,039,744` 字节，无 `.so` 库且无加壳保护）在静态字节码层明文命中 `AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`、`createVirtualDisplay`、`TYPE_ACCESSIBILITY_OVERLAY`、`KeyguardManager` 与 `DevicePolicyManager` 等高危 API，暴露其录屏、虚拟屏捕获、悬浮覆盖及锁屏交互窃密意图。
* **源码原型与默认调试签名**：包名直接暴露源码原型 `com.example.reverseshell2`，签名采用 Android 默认调试证书 `META-INF/ANDROIDD.RSA`（`CN=Android Debug, OU=Android, O=US, L=US, ST=US, C=US`，SHA-256 `1E08A903AEF9C3A721510B64EC764D01D3D094EB954161B62544EA8F187B5953`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为在野单包实样静态与行为归档，关联事件页：`wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md`）
* **真实下载样本**：
  * 样本源：`MalwareBazaar`（`source_pool: live_malwarebazaar`，标签 `androrat, apk, opendir, signed`）
  * 完整 SHA-256：`b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT-ScreenSpy_b3ae61c01e9a_b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AndroRAT-ScreenSpy_b3ae61c01e9a1be1.apk`
  * 本地仓库归档路径：[b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b3ae61c01e9a1be1/b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.apk) 与 [b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/b3ae61c01e9a1be1/b3ae61c01e9a1be1cc1c6b39d2bb6158f2a0f99de7ab16bff2c48973b3885e40.zip)
