# [sample] Android BankBot 伪装土耳其语相册应用「Fotoğraf」借 Jetpack Compose 与一包一签投放器释放二阶段窃密载荷案

* **攻击类型**：高危权限诱导 · Android 零无障碍一阶段投放器（基于 `PackageInstaller$Session` 引导开启「允许安装未知应用」并释放内嵌二阶段木马）
* **活跃时间与地区**：2026 年 3 月 23 日首次捕获（`live_malwarebazaar`） · 土耳其（土耳其语照片查看器诱饵，构建工具说明残留俄语） · 实样体积 `2,441,463` 字节（未加壳，含单一 `classes.dex` 体积 `1,207,200` 字节，内嵌 `1,168,607` 字节二阶段 APK）
* **涉事软件与样本**：
  * **一阶段伪装应用名 / 交付文件名 / 包名**：`Fotoğraf`（`versionName=1.0`） / `Chrome.apk` / `com.android.bvyavue`（`minSdkVersion=26`、`targetSdkVersion=34`）
  * **一阶段签名证书**：`Common Name: key_bvyavue, Organizational Unit: Development, Organization: AndroidDev, Locality: City, State/Province: State, Country: US`（`META-INF/KEY_BVYA.RSA`，SHA-256：`3304B57D531A0241365248F06A83BF8B1697C3FA7E0D2AF342C6739FFFE444B0`）
  * **一阶段声明权限（8 项，零无障碍声明）**：`INTERNET`、`REQUEST_INSTALL_PACKAGES`、`POST_NOTIFICATIONS`、`FOREGROUND_SERVICE`、`FOREGROUND_SERVICE_SPECIAL_USE`、`WAKE_LOCK`、`SYSTEM_ALERT_WINDOW`、`com.android.bvyavue.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION`
  * **内嵌二阶段载荷（`res/9W`）**：应用名 `Google Chrome` / 包名 `com.athentaw`（`targetSdkVersion=33`，含 4 架构 `libMdgZAX.so`，签名 `META-INF/ANDROIDD.RSA`，声明 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`FOREGROUND_SERVICE_MEDIA_PROJECTION`、`USES_POLICY_FORCE_LOCK` 等 36 项高危权限）
  * **恶意家族**：`BankBot`
  * **样本 SHA-256**：`cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_cadcce6d4088c72f.apk`；原始压缩包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BankBot_cadcce6d4088c72f_cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以极简 8 权限相册诱饵与现代 UI 框架掩护侧载入端

* **行为序列与强迫交互**：
  1. 投放器以 `Chrome.apk` 为外部交付文件名、桌面显示为「Fotoğraf」（土耳其语“照片”）及相册图标，伪装为常规看图工具诱导目标用户侧载安装。
  2. 一阶段 `Manifest` 刻意伪装系统命名空间为 `com.android.bvyavue`（`targetSdk=34`），仅声明 `REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`POST_NOTIFICATIONS` 等 8 项常规/投放权限，完全不包含 `BIND_ACCESSIBILITY_SERVICE` 或短信/通讯录读取权限；同时打包完整 Jetpack Compose 与 Material3 依赖库（含 `androidx.graphics.path` 原生 `.so` 与标准 Material3 资源），压低恶意代码体积占比以逃避静态启发式扫描。
* **真实诱骗原话 / 界面文案**：

> **【应用桌面显示名称（`resources.arsc`）】**
> * `"Fotoğraf"`（“照片”）

#### 阶段 2：全屏黑色遮罩弹出土耳其语“点击继续查看照片”诱骗卡片

* **行为序列与强迫交互**：
  1. 用户启动 `com.android.bvyavue.MainActivity` 后，应用以全屏黑色背景呈现深灰色圆角诱导卡片。
  2. 卡片上以加粗白色字体提示用户必须点击继续才能查看照片，并在右下角放置高对比度的品红色 `"DEVAM ET"` 按钮，不提供任何取消、跳过或拒绝入口，迫使用户点击进入下一步权限流转。
* **真实诱骗原话 / 界面文案**：

> **【应用内强迫交互弹窗（`classes.dex` 及真机实拍）】**
> * `"FOTOĞRAFI GÖRMEK İÇİN DEVAM ET'E TIKLAYIN."`（“点击继续以查看照片。”）
> * 按钮：`"DEVAM ET"`（“继续”）

![阶段 2 实景（本机实拍）：黑色全屏界面中央显示深灰卡片，提示土耳其语“FOTOĞRAFI GÖRMEK İÇİN DEVAM ET'E TIKLAYIN.”，右下角为品红色“DEVAM ET”按钮](../../../../assets/samples/android/cadcce6d4088_emu_step1.png)

#### 阶段 3：跳转系统「安装未知应用」设置页诱导开启放行开关

* **行为序列与强迫交互**：
  1. 用户点击 `"DEVAM ET"` 后，`MainActivity` 调用 `android.settings.MANAGE_UNKNOWN_APP_SOURCES` 跳转至 Android 系统设置中的「Install unknown apps（安装未知应用）」专属授权页面。
  2. 系统页面列出相册图标与 `"Fotoğraf 1.0"` 名称及 `"Allow from this source"` 开关，同时启动前台监听服务 `com.android.bvyavue.BackgroundService`（`FOREGROUND_SERVICE_SPECIAL_USE`，属性声明为 `"App installation monitoring service"`）轮询等待授权完成（`Installation polling started` / `Settings return broadcast received`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内额外引导话术（系统设置页展示宿主名 `"Fotoğraf"` `1.0`）。

![阶段 3 实景（本机实拍）：Android 系统“Install unknown apps”设置页显示“Fotoğraf 1.0”及“Allow from this source”开关与系统风险提示](../../../../assets/samples/android/cadcce6d4088_emu_step2.png)

#### 阶段 4：借 `PackageInstaller$Session` 释放内嵌伪装「Google Chrome」二阶段木马

* **行为序列与强迫交互**：
  1. `BackgroundService` 与 `MainActivity` 一旦捕获到用户打开未知来源安装开关（`Starting APK installation after settings return...` / `Starting APK installation from service`），立即从包内资源 `res/9W` 读取内嵌的二阶段 APK（`1,168,607` 字节），并通过 `PackageInstaller$Session`（`createSession` / `openSession` / `APK installation session committed`）发起安装会话。
  2. 释放出的二阶段 APK（包名 `com.athentaw`，在宿主 Manifest `<queries>` 中已提前声明）桌面伪装为 **`Google Chrome`**，目标 SDK 为 33，内置多架构原生库 `libMdgZAX.so`，并申请包括短信收发拦截（`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`/`RECEIVE_WAP_PUSH`）、通话（`CALL_PHONE`）、通讯录读写（`READ_CONTACTS`/`WRITE_CONTACTS`）、应用列表枚举（`QUERY_ALL_PACKAGES`）、屏幕投影（`FOREGROUND_SERVICE_MEDIA_PROJECTION`）、忽略电池优化及强行锁屏（`USES_POLICY_FORCE_LOCK`）在内的 36 项高危权限，在后续阶段开展 `BankBot` 银行凭据窃取与短信截获。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **一阶段 `AndroidManifest.xml` 权限伪装、`<queries>` 预声明与特殊用途前台服务**：

```xml
<manifest package="com.android.bvyavue" ...>
  <uses-sdk android:minSdkVersion="26" android:targetSdkVersion="34"/>
  <uses-permission android:name="android.permission.INTERNET"/>
  <uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES"/>
  <uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>
  <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
  <uses-permission android:name="android.permission.FOREGROUND_SERVICE_SPECIAL_USE"/>
  <uses-permission android:name="android.permission.WAKE_LOCK"/>
  <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW"/>
  <queries>
    <!-- 预声明内嵌二阶段载荷（伪装 Google Chrome）的包名 -->
    <package android:name="com.athentaw"/>
  </queries>
  <application ...>
    <activity android:name="com.android.bvyavue.MainActivity" android:exported="true" android:launchMode="1">
      <intent-filter>
        <action android:name="android.intent.action.MAIN"/>
        <category android:name="android.intent.category.LAUNCHER"/>
      </intent-filter>
    </activity>
    <service android:name="com.android.bvyavue.BackgroundService"
             android:enabled="true" android:exported="false"
             android:foregroundServiceType="0x40000000">
      <property android:name="android.app.PROPERTY_SPECIAL_USE_FGS_SUBTYPE"
                android:value="App installation monitoring service"/>
    </service>
  </application>
</manifest>
```

* **“一包一签”自动化构建指纹与包内残留俄语构建指南（`res/43`）**：
  * 包名随机后缀 `bvyavue` 与签名证书 `CN=key_bvyavue, OU=Development, O=AndroidDev`（`META-INF/KEY_BVYA.RSA`）一一对应。
  * 实测包内 `res/43`（经 R8/AAPT2 资源混淆重命名，原位于 `res/raw/`）完整残留了一份 7 步俄语投放器打包说明，明确指示操作者在每次构建时修改 `strings.xml`、`mipmap` 图标、`MainActivity.kt` 中的 `apkName`（`R.raw.app`）与 `pName`（与 Manifest `<queries>` 中的 `<package android:name="..."/>` 同步）、`build.gradle.kts` 中的 `applicationId`，并在签名时点击 **`CREATE NEW ПРИ КАЖДОМ БИЛДЕ`（每次构建新建签名密钥）**：

```text
4) Когда мы загружаем апк, то удаляем ".apk" и даем название, в примере "app". ...
   При смене названия с "app", идем в файл MainActivity.kt и меняем строку с "private val apkName = R.raw.app" на, например, "private val apkName = R.raw.application"
5) Когда мы меняем имя пакета(бандл), то идем в манифест и меняем строку "<package android:name="com.hadofgy"/>" на, например, "<package android:name="com.new.package"/>"
   Также идем в файл MainActivity.kt и меняем строку "private val pName = "com.hadofgy"" на, например, "private val pName = "com.new.package""
6) Для смены бандла дроппера, идем в файл build.gradle.kts (Module:app) и меняем строку "applicationId = "askjust68"" ...
7) Для создания ключа подписи жмем Build -> Generate Signed App Bundle or APK -> APK -> ЗДЕСЬ ЖМЕМ CREATE NEW ПРИ КАЖДОМ БИЛДЕ, СТАРЫЙ КЛЮЧ МОЖНО УДАЛЯТЬ.
```

* **二阶段载荷与安装会话代码锚点**：
  * `com.android.bvyavue.MainActivity`（`onCreate`/`onResume`/`onNewIntent`）与 `com.android.bvyavue.BackgroundService`（`onStartCommand`）通过 `PackageInstaller$Session`（`createSession` / `openSession`）及轮询日志（`Installation polling started`、`Settings return broadcast received:`、`Starting APK installation after settings return...`、`APK installation session committed`）驱动安装内嵌 ZIP/APK 资产 `res/9W`（`com.athentaw`）。
  * 样本中的 `AccessibilityService` / `AccessibilityNodeInfo` 字符串来自引入的 Jetpack Compose / AndroidX 框架残留，一阶段宿主本身未声明无障碍服务权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar` 2026-03 在野实样逆向与真机实采分析）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`live_malwarebazaar` 归档）
  * 样本 SHA-256：`cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_cadcce6d4088c72f.apk`
  * 本地原始压缩归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BankBot_cadcce6d4088c72f_cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15.zip`
