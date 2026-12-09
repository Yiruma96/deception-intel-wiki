# [sample] Android BoostClicker 伪装系统配置组件「ConfigAPKs」以无桌面入口透明活动与空白无障碍说明反射分派加密载荷案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、无桌面图标隐匿入口、空白权限说明规避与动态加密载荷反射分派
* **活跃时间与地区**：2020 年（归档于 `MalRadar_2014_2021` 样本池） · 全球（关联 Google Play 在野广告欺诈与恶意载荷分发集群） · 实样未加壳，APK 体积 `197,518` 字节（单一 `classes.dex` 体积 `20,588` 字节）
* **涉事软件与样本**：
  * **伪装应用名 / 包名**：`ConfigAPKs` / `com.xolo.qifyf`（`versionCode=7525`、`versionName=7.5.25`、`minSdkVersion=9`、`targetSdkVersion=21`、`sid=1073`）
  * **伪装无障碍服务名 / 服务类**：`ConfigAPKs`（`android:description` 为空字符串 `@string/access_desc`） / `com.app.assists.service.AccService`
  * **签名证书**：`Common Name: com.xolo.qifyf`（SHA-256：`C1B175829A491CDD02B0B541AE012387217B78089ED65C57981244F25104C6C0`）
  * **恶意家族**：`BoostClicker`
  * **声明权限（10 项）**：`SYSTEM_ALERT_WINDOW`、`WRITE_EXTERNAL_STORAGE`、`GET_TASKS`、`INTERNET`、`READ_PHONE_STATE`、`ACCESS_NETWORK_STATE`、`GET_ACCOUNTS`、`INSTALL_SHORTCUT`、`UNINSTALL_SHORTCUT`、`RECEIVE_BOOT_COMPLETED`（注：无障碍服务权限通过 `service` 节点 `BIND_ACCESSIBILITY_SERVICE` 声明）
  * **样本 SHA-256**：`c91327f7e48ca64c829c29e6bcb30451dab6c9d32386048165702df3a728c173`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BoostClicker_c91327f7e48ca64c.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借泛化系统配置名「ConfigAPKs」与无 `LAUNCHER` 入口实现桌面隐身潜伏

* **行为序列与强迫交互**：
  1. 样本将应用名与无障碍服务名统一命名为看似系统组件或配置工具的 `"ConfigAPKs"`，仅申请 10 项静态权限（`targetSdk=21`）。
  2. 主入口 `com.app.assists.AdTransActivity` 在 `AndroidManifest.xml` 中虽声明 `android.intent.action.MAIN`，却刻意省去 `android.intent.category.LAUNCHER`，并配置 `android:excludeFromRecents="true"` 与半透明无标题全屏主题（`Theme.Translucent.NoTitleBar.Fullscreen`）。安装后桌面启动器与最近任务列表中均不显示图标，无法被用户手动点击启动，只能由显式 `Intent` 或系统广播在后台静默拉起。
  3. 广播接收器 `com.app.assists.receiver.MReceiver` 监听 `BOOT_COMPLETED`（开机完成）、`USER_PRESENT`（锁屏解锁）及 `PACKAGE_ADDED`（新应用安装），一旦触发即调用 `context.startActivity(intent2)` 主动拉起前台透明过渡页，实现持久后台重拉。
* **真实诱骗原话 / 界面文案**：

> **【应用及无障碍服务伪装名称（`res/values/strings.xml` `app_name`）】**
> * `"ConfigAPKs"`（无障碍服务用途说明 `access_desc` 刻意设为空字符串 `<string name="access_desc" />`）

#### 阶段 2：环境门禁静默核验与多维沙箱规避

* **行为序列与强迫交互**：
  1. 当 `AdTransActivity.onCreate` 被显式拉起后（在 Android 高版本系统首次运行时会先经过系统权限审核页请求存储、电话、联系人访问权，随后弹出旧版 Android 兼容性系统提示），页面保持全透明覆盖当前桌面，不呈现任何本地引导文案。
  2. `AdTransActivity.onCreate` 随即调用 `com.app.assists.a.a(getApplicationContext())` 执行严格的环境门禁检查（日志标签依次为 `isExistFile :`、`isDevelop :`、`hasLightSensorManager :`、`hasSimCard :`、`isWifiProxy :`、`isAppNumOk :`）：若检测到 `/Download/com.h5game.txt` 存在则直接放行；若发现处于开发者模式（`development_settings_enabled`）、使用 HTTP 代理（`http.proxyHost`）、缺失光线传感器、无 SIM 卡或已装应用数量异常，则判定为测试/沙箱环境并终止后续链路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内面向用户的诱导文案（透明过渡页 `AdTransActivity` 与 `TransActivity` 均无本地可见文本）。

![阶段 2 实景（本机实拍）：8帧真机 UTG 流转，前3帧桌面无目标应用图标，第4帧系统权限审核页请求“ConfigAPKs”访问媒体/电话/联系人，第5帧透明过渡页 `AdTransActivity` 触发旧版兼容系统框，第6至8帧保持透明无文案界面并在后台链式跳转 `TransActivity`、`MReceiver` 与 `AccService`](../../../../assets/samples/android/c91327f7e48c_utg_storyboard.png)

#### 阶段 3：反射分派 `assets/cvzjem` 加密载荷动态呈现诱导与空白说明索权

* **行为序列与强迫交互**：
  1. 环境门禁校验通过后，`AdTransActivity` 调用 `com.a.a.a.a(10, this, getIntent())`，经反射桥 `com.a.a.g.a` 调用本包 `classes.dex` 中并不存在的外部载荷方法 `startA(Context, Activity, Intent)`（另有 `startR`、`startS`），从加密资产 `assets/cvzjem`（索引位于 `assets/resource.json`：`{"data":"cvzjem","id":"84"}`）中动态解密加载二阶段 UI 与无障碍诱导界面（含弹窗/悬浮窗/WebView 引导及 `ACTION_ACCESSIBILITY_SETTINGS` 跳转逻辑，静态层全 DEX 零命中，需运行期解密后绘制）。
  2. 应用同时持有 `SYSTEM_ALERT_WINDOW` 悬浮窗权限及第二个透明全屏活动 `com.app.assists.TransActivity`（`TransActivity.a()` 检测 `isScreenOn()` 后自动 `finish()`），配合加密载荷在跳转系统设置页时实施界面切换与半透明悬浮指引压栈。
  3. 在系统「设置 → 无障碍 → 已下载的服务」列表中，该服务 `com.app.assists.service.AccService` 显示为 `"ConfigAPKs"`，而 `res/xml/accessibility_service_config.xml` 引用的 `android:description="@string/access_desc"` 指向空字符串资源，致使系统列表下方的能力说明行完全空白，受害者无法知晓授权后可能带来的风险。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表展示与说明空白状态（`res/xml/accessibility_service_config.xml` + `res/values/strings.xml`）】**
> * 服务名：`"ConfigAPKs"`
> * 用途说明：`""`（空字符串 `<string name="access_desc" />`；具体诱导弹框文案位于运行期解密的 `assets/cvzjem` 载荷内，静态层不可直接提取）

#### 阶段 4：获权后将全部无障碍事件透传外部加密载荷执行自动点击欺诈

* **行为序列与强迫交互**：
  1. 一旦受害者开启 `AccService`，系统回调 `com.app.assists.service.AccService.onAccessibilityEvent` 与 `onInterrupt`。
  2. `AccService` 不在本地 DEX 中处理任何无障碍逻辑，而是立即将全部事件通过 `com.a.a.a.a` 经 `g.a` 反射转发给加密载荷中的 `setAccessEvent` 与 `setAccessInterrupt` 方法，由动态载荷执行屏幕节点检索、后台静默模拟点击、广告欺诈（`BoostClicker`）或后续应用安装操控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 无 `LAUNCHER` 隐藏入口、空白描述无障碍服务与广播重拉配置**：

```xml
<manifest package="com.xolo.qifyf" ...>
  <uses-sdk android:minSdkVersion="9" android:targetSdkVersion="21"/>
  <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW"/>
  <uses-permission android:name="android.permission.GET_TASKS"/>
  <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>
  ...
  <application android:label="@7F020001" ...>
    <activity android:theme="@android:01030011" android:name="com.app.assists.TransActivity"/>
    <!-- 仅声明 ACTION_MAIN 而剔除 CATEGORY_LAUNCHER，且 excludeFromRecents="true" 隐藏桌面与近期任务图标 -->
    <activity android:theme="@android:01030011"
              android:name="com.app.assists.AdTransActivity"
              android:excludeFromRecents="true"
              android:configChanges="0x000004A0">
      <intent-filter>
        <action android:name="android.intent.action.MAIN"/>
      </intent-filter>
    </activity>
    <service android:label="@7F020001"
             android:name="com.app.assists.service.AccService"
             android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE">
      <intent-filter>
        <action android:name="android.accessibilityservice.AccessibilityService"/>
      </intent-filter>
      <meta-data android:name="android.accessibilityservice" android:resource="@7F030000"/>
    </service>
    <receiver android:name="com.app.assists.receiver.MReceiver">
      <intent-filter>
        <action android:name="android.intent.action.USER_PRESENT"/>
        <action android:name="android.intent.action.BOOT_COMPLETED"/>
      </intent-filter>
      <intent-filter>
        <action android:name="android.intent.action.PACKAGE_ADDED"/>
        <data android:scheme="package"/>
      </intent-filter>
    </receiver>
  </application>
</manifest>
```

* **`res/xml/accessibility_service_config.xml` 与空字符串资源**：

```xml
<!-- res/xml/accessibility_service_config.xml -->
<accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
    android:name="@7F020001"
    android:description="@7F020000"/>
<!-- res/values/strings.xml 中 @7F020000 对应 <string name="access_desc" />（空字符串） -->
```

* **静态反射分派桥与加密资产锚点**：
  * **加密载荷与索引**：`assets/cvzjem` + `assets/resource.json`（`{"data":"cvzjem","id":"84"}`）。
  * **反射调用方法**：`com.a.a.a.a(int, Context, Intent)` 与 `com.a.a.a.a(AccessibilityService, int, AccessibilityEvent)` 经 `com.a.a.g.a` 按字符串名反射调用 `startA` / `startR` / `startS` / `setAccessEvent` / `setAccessInterrupt`。
  * **沙箱门禁日志锚点**：`com.app.assists.a.a(Context)` 中的 `isExistFile :`、`/Download/com.h5game.txt`、`isDevelop :`、`hasLightSensorManager :`、`hasSimCard :`、`isWifiProxy :`、`isAppNumOk :`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malicious Apps on Google Play Communicate With Trojans, Install Malware, Perform Mobile Ad Fraud (Trend Micro)](https://www.trendmicro.com/en_us/research/20/b/malicious-apps-on-google-play-communicate-with-trojans-install-malware-perform-mobile-ad-fraud.html)
* **真实下载样本**：
  * 样本 SHA-256：`c91327f7e48ca64c829c29e6bcb30451dab6c9d32386048165702df3a728c173`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BoostClicker_c91327f7e48ca64c.apk`
