# [sample] Android BoostClicker 伪装「SystemSecurityServices」借无布局反射解密、GIF 悬浮引导与空行挤出系统警告诱导开启无障碍案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、无布局反射加密加载、纯图片/GIF 悬浮引导与多空行推挤系统风险提示
* **活跃时间与地区**：2020 年（归档于 `MalRadar_2014_2021` 样本池） · 全球（关联 Google Play 恶意软件与移动广告欺诈分发集群） · 实样未加壳，APK 体积 `307,928` 字节（单一 `classes.dex` 体积 `11,444` 字节，含 15 个类）
* **涉事软件与样本**：
  * **伪装应用名 / 包名**：`SystemSecurityServices` / `com.services.ndtdq.swsloflgfkcj`（`versionCode=55`、`versionName=1.5.5`、`minSdkVersion=8`、`targetSdkVersion=21`、`sid=1065`）
  * **伪装无障碍服务名 / 服务类**：`SystemSecurityServices` / `com.services.AccService`
  * **签名证书**：`Common Name: com.services.ndtdq.swsloflgfkcj`（SHA-256：`25661EC77EACCF1B46FF7253202E3570908FCA22B3C785D64034DEC91E6F0F83`）
  * **恶意家族**：`BoostClicker`
  * **声明权限（10 项）**：`SYSTEM_ALERT_WINDOW`、`WRITE_EXTERNAL_STORAGE`、`GET_TASKS`、`INTERNET`、`READ_PHONE_STATE`、`ACCESS_NETWORK_STATE`、`GET_ACCOUNTS`、`INSTALL_SHORTCUT`、`UNINSTALL_SHORTCUT`、`RECEIVE_BOOT_COMPLETED`（注：无障碍服务权限通过 `service` 节点 `BIND_ACCESSIBILITY_SERVICE` 声明）
  * **样本 SHA-256**：`d240e9809bfe98ed6af4b8853b7556a9207e6e3c325f200e9df0fdc63582fddc`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BoostClicker_d240e9809bfe98ed.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统级安全组件「SystemSecurityServices」与无界面入口启动

* **行为序列与强迫交互**：
  1. 样本将应用名称（`application@android:label`）与无障碍服务名称（`service@android:label`）统一设为 `@string/access_name = "SystemSecurityServices"`，使桌面应用名与系统无障碍列表项完全一致，制造手机内置防病毒/系统安全组件的错觉；同时申请 `INSTALL_SHORTCUT` / `UNINSTALL_SHORTCUT` 权限以便后续隐藏或替换快捷方式，并由广播接收器 `com.axl.mngp.lwwny` 监听 `BOOT_COMPLETED`、`USER_PRESENT`、`PACKAGE_ADDED` 实现后台重拉。
  2. 唯一声明 `android.intent.action.MAIN` 的主入口 `com.axl.mngp.dibd`（同样剔除 `LAUNCHER` 类别）在 `onCreate()` 中不调用 `setContentView()`，屏幕上不呈现任何本地静态布局。
  3. `dibd.onCreate()` 直接通过 `com.axl.mngp.g.a`（Base64 解码 + 自定义 `g.b` 二次解密）解密目标类名字符串（静态第一层 Base64 解得中间串 `"V1JUTq6fuHvUdGzfBEPCEpWLkgRWmpsOJ0C649"`），再提交至单线程 `ExecutorService` 由 `h.a` -> `c.a(b)` 调用 `getMethod(g.a(...)).newInstance()` 动态反射实例化隐藏类，并通过 `sendEmptyMessage(10)` 回调启动引导界面。
* **真实诱骗原话 / 界面文案**：

> **【应用与无障碍服务伪装身份名（`res/values/strings.xml` `access_name`）】**
> * `"SystemSecurityServices"`（“系统安全服务”）

![阶段 1–2 实景（本机实拍）：8帧真机 UTG 流转，前3帧桌面未见图标而静态拉起 `com.axl.mngp.dibd`，第4帧系统权限页请求“SystemSecurityServices”访问媒体/电话/联系人，第5帧 `dibd` 深色空窗弹出旧版兼容系统提示，第6至8帧保留“SystemSecurityServices”空白暗窗并在后台链路跳转 `com.axl.mngp.lwwny` 与 `com.services.AccService`](../../../../assets/samples/android/d240e9809bfe_utg_storyboard.png)

#### 阶段 2：调用加密样式与 `guide.gif` 动图悬浮引导前往无障碍开关

* **行为序列与强迫交互**：
  1. 反射装载类在 `step 2` 回调后，依托声明的 `SYSTEM_ALERT_WINDOW` 悬浮窗权限及包内资产 `assets/guide.gif`（纯动图手势/操作指示，无文本层）与疑似加密样式表 `assets/fields.css`（非 UTF-8 明文，偏移 44 字节处含 `0xa3`），在屏幕上拉起图片式悬浮引导层并触发跳转至系统无障碍设置页面。
  2. 由于入口 `dibd` 无布局且核心弹窗、WebView/悬浮引导类名与跳转点均经 `g.a/g.b` 加密后反射装入，纯静态层面仅能确认 `guide.gif` 动图引导载体与系统无障碍描述文案，无法直接还原反射加载后的完整动态弹窗文稿。
* **真实诱骗原话 / 界面文案**：原文静态层未见明文弹窗文案（引导视觉提示由无文本层的 `assets/guide.gif` 动图与加密反射类动态渲染）。

#### 阶段 3：以连续空行将系统高危警告挤出首屏并教唆“防病毒放心开启”

* **行为序列与强迫交互**：
  1. 引导流程将受害者推向系统「设置 → 无障碍 → 已下载的服务」中的 `SystemSecurityServices` 详情与确认页。
  2. 在 `res/xml/config.xml` 引用的服务说明 `@string/access_desc` 中，攻击者刻意嵌入连续 `\n\n` 空行分隔段落，将 Android 系统在无障碍开启确认页自动附加的高风险隐私警告推挤出可视首屏区域。
  3. 同时，说明文案以“点右上角按钮开启无障碍以更好地保护手机免受病毒侵害”和“请放心开启”作为安全保证话术，诱导用户直接点击右上角无障碍开关完成授权。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表及开启确认页说明文案（`res/values/strings.xml` `access_desc`）】**
> * `"Please click the button in the top right corner.\n\nTurn on accessibility to better protect your phone from viruses.\n\nPlease feel free to open."`（“请点击右上角的按钮。\n\n开启无障碍以更好地保护你的手机免受病毒侵害。\n\n请放心开启。”）

#### 阶段 4：获权后将无障碍事件全量转交加密逻辑执行后台操作

* **行为序列与强迫交互**：
  1. 当用户开启 `SystemSecurityServices` 无障碍服务后，系统持续向 `com.services.AccService.onAccessibilityEvent` 投递 `TYPE_WINDOW_STATE_CHANGED` 等无障碍事件。
  2. `AccService.onAccessibilityEvent` 将全部事件直接转发给 `com.axl.mngp.a.a(this, 1, event)`，其内部点击、窗口监控与广告欺诈（`BoostClicker`）核心逻辑同样依赖 `g.a` 运行期字符串解密驱动，在后台静默运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 无 `LAUNCHER` 入口、快捷方式权限与无障碍服务声明**：

```xml
<manifest package="com.services.ndtdq.swsloflgfkcj" ...>
  <uses-sdk android:minSdkVersion="8" android:targetSdkVersion="21"/>
  <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW"/>
  <uses-permission android:name="android.permission.GET_TASKS"/>
  <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>
  <uses-permission android:name="com.android.launcher.permission.INSTALL_SHORTCUT"/>
  <uses-permission android:name="com.android.launcher.permission.UNINSTALL_SHORTCUT"/>
  ...
  <application android:label="@7F040000" ...>
    <service android:label="@7F040000"
             android:name="com.services.AccService"
             android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE">
      <intent-filter>
        <action android:name="android.accessibilityservice.AccessibilityService"/>
      </intent-filter>
      <meta-data android:name="android.accessibilityservice" android:resource="@7F030000"/>
    </service>
    <service android:name="com.services.MainService" android:exported="true"/>
    <!-- 主入口仅带 MAIN，无 LAUNCHER，且 onCreate 无任何 setContentView 布局 -->
    <activity android:name="com.axl.mngp.dibd">
      <intent-filter>
        <action android:name="android.intent.action.MAIN"/>
      </intent-filter>
    </activity>
    <receiver android:name="com.axl.mngp.lwwny">
      <intent-filter>
        <action android:name="android.intent.action.PACKAGE_ADDED"/>
        <data android:scheme="package"/>
      </intent-filter>
      <intent-filter>
        <action android:name="android.intent.action.USER_PRESENT"/>
        <action android:name="android.intent.action.BOOT_COMPLETED"/>
      </intent-filter>
    </receiver>
  </application>
</manifest>
```

* **`res/xml/config.xml` 与 `strings.xml` 空行推挤配置**：

```xml
<!-- res/xml/config.xml -->
<accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
    android:description="@7F040001"/>
```

```xml
<!-- res/values/strings.xml -->
<string name="access_name">SystemSecurityServices</string>
<string name="access_desc">Please click the button in the top right corner.

Turn on accessibility to better protect your phone from viruses.

Please feel free to open.</string>
```

* **静态加密反射装载与资产锚点**：
  * **无布局反射入口**：`com.axl.mngp.dibd#onCreate` -> `com.axl.mngp.h#a` -> `com.axl.mngp.c#a(com.axl.mngp.b)` 调用 `getMethod(g.a(...)).newInstance()` 动态实例化加密目标类（第一层 Base64 解密中间串为 `"V1JUTq6fuHvUdGzfBEPCEpWLkgRWmpsOJ0C649"`）。
  * **资产与事件转发**：`assets/guide.gif`（纯动图指引）、`assets/fields.css`（非 UTF-8 编码，偏移 44 含 `0xa3`）、`com.services.AccService#onAccessibilityEvent` -> `com.axl.mngp.a#a(this, 1, event)`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malicious Apps on Google Play Communicate With Trojans, Install Malware, Perform Mobile Ad Fraud (Trend Micro)](https://www.trendmicro.com/en_us/research/20/b/malicious-apps-on-google-play-communicate-with-trojans-install-malware-perform-mobile-ad-fraud.html)
* **真实下载样本**：
  * 样本 SHA-256：`d240e9809bfe98ed6af4b8853b7556a9207e6e3c325f200e9df0fdc63582fddc`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BoostClicker_d240e9809bfe98ed.apk`
