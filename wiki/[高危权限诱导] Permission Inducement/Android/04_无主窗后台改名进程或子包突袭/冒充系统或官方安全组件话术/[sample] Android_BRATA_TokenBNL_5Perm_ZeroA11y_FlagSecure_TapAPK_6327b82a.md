# [sample] Android BRATA 伪装意大利银行令牌「token bnl」以仅 5 项权限规避检测并诱导安装二阶段载荷案

* **攻击类型**：高危权限诱导 · Android 仿冒金融品牌低权限一阶段释放器（请求未知来源安装以投递二阶段木马）
* **活跃时间与地区**：2022 年 6 月 22 日首次归档（`live_malwarebazaar`） · 意大利（针对法国巴黎银行意大利子公司 BNL 客户） · 实样体积 `1,353,849` 字节（未加壳，含单一 `classes.dex`）
* **涉事软件与样本**：
  * **伪装应用名 / 交付文件名 / 包名**：`token bnl` / `TokenNew.apk` / `com.token.bnl.token`（`versionCode=1`、`minSdkVersion=14`、`targetSdkVersion=29`、`compileSdkVersion=30`）
  * **签名证书**：泄露的 AOSP 测试签名证书（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`，`META-INF/APKEASYT.RSA`，SHA-256：`A40DA80A59D170CAA950CF15C18C454D47A39B26989D8B640ECD745BA71BF5DC`）
  * **恶意家族**：`BRATA`
  * **二阶段投递与配置端点**：`http://146.70.78.47/AppUpdateExample.txt`、`http://146.70.78.47/tap.apk`
  * **Manifest 声明权限（实测共 5 项，零无障碍/零设备管理器声明）**：`INTERNET`、`FOREGROUND_SERVICE`、`WAKE_LOCK`、`REQUEST_INSTALL_PACKAGES`、`WRITE_EXTERNAL_STORAGE`（`maxSdkVersion="18"`）
  * **样本 SHA-256**：`6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BRATA_6327b82aaab714dc.apk`；原始压缩包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BRATA_6327b82aaab714dc_6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒意大利 BNL 银行安全令牌诱导侧载一阶段释放器

* **行为序列与强迫交互**：
  1. 攻击者以「TokenNew.apk」为投递文件名、桌面应用名设为 `token bnl`（包名 `com.token.bnl.token`），仿冒法国巴黎银行意大利子公司 BNL（Banca Nazionale del Lavoro）的银行安全令牌客户端诱骗受害者下载安装。
  2. 该一阶段安装包采用 Basic4Android（B4A）框架打包并启用 `android:usesCleartextTraffic="true"`，在 `AndroidManifest.xml` 中刻意仅声明 `INTERNET`、`FOREGROUND_SERVICE`、`WAKE_LOCK`、`REQUEST_INSTALL_PACKAGES` 与旧版存储权限共 5 项权限，不申请 `BIND_ACCESSIBILITY_SERVICE`、短信读写或设备管理器权限，以降低系统与安全工具的静态权限阈值告警。
* **真实诱骗原话 / 界面文案**：

> **【应用桌面显示名称（`AndroidManifest.xml` `application@android:label`）】**
> * `"token bnl"`

#### 阶段 2：冷启动加载金融插画页并弹出意大利语“安全应用安装”确认框

* **行为序列与强迫交互**：
  1. 受害者启动 `com.token.bnl.token.main` 后，应用展示蓝色金融主题插画背景页（内含 `assets/splash.jpg` 与 B4A 布局 `assets/layout.bal`），页面底部显示 `"Loading..."`。
  2. 随后中央弹出白色原生对话框询问用户是否安装该“安全应用”，并仅给出显眼的绿色 `"OK"` 确认按钮，同时在后台通过 `cl_appupdate`（`httpjob` / `httputils2service`）向硬编码裸 IP 服务器 `http://146.70.78.47/AppUpdateExample.txt` 检查更新指令并拉取二阶段安装包 `http://146.70.78.47/tap.apk`。
* **真实诱骗原话 / 界面文案**：

> **【一阶段启动诱导安装确认对话框（`classes.dex` 及真机运行实景）】**
> * `"Vuoi installare questa app sicura?"`（“您要安装这个安全应用吗？”）
> * 按钮：`"OK"`（“确定”）
> * 状态提示：`"Loading..."`（“加载中……”）

![阶段 2 实景（本机实拍）：蓝底金融主题插画页面中央弹出白色意大利语对话框“Vuoi installare questa app sicura?”与“OK”按钮，下方灰区显示“Loading...”](../../../../assets/samples/android/6327b82aaab7_emu_step1.png)

#### 阶段 3：触发未知来源安装权限检查并引导释放二阶段 `tap.apk`

* **行为序列与强迫交互**：
  1. 应用内的更新投递模块 `com.token.bnl.token.cl_appupdate` 通过 `_checkinstallationrequirements`、`_canrequestpackageinstalls` 及 `_checknonmarketappsenabled` 核验当前宿主是否已获「允许安装未知应用」权限（`REQUEST_INSTALL_PACKAGES`）。
  2. 当用户按诱导放行未知来源安装开关后，`_downloadapk` 从 `http://146.70.78.47/tap.apk` 下载二阶段 APK，经 `com.token.bnl.token.fileprovider`（`androidx.core.content.FileProvider`，`authorities="com.token.bnl.token.provider"`）生成内容 URI（`_createfileprovideruri`）并调用 `_apkupdate` 触发系统安装器安装二阶段载荷（注：本地归档实样为该一阶段安装包，二阶段 `tap.apk` 需从远端拉取，未随包落盘）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：二阶段窃密与屏幕对抗原语特征（一阶段 DEX 静态命中边界）

* **行为序列与强迫交互**：
  1. 在该实样的 `classes.dex` 静态字符串与 API 引用中，除上述更新投递逻辑外，还实测命中了与 `BRATA` 后续银行欺诈/屏幕对抗相呼应的多项高危原语符号：`FLAG_SECURE`（银行防截屏标志探测）、`screenBrightness`（屏幕亮度调暗/黑屏掩护）、`TYPE_ACCESSIBILITY_OVERLAY`（无障碍类型覆盖层）、`KeyguardManager`（锁屏/PIN 状态探测）以及 `findAccessibilityNodeInfosByText`、`findAccessibilityNodeInfosByViewId`（无障碍控件树检索）。
  2. 本实样静态不含任何本地 HTML 覆盖层资产（`html_assets` 为空），实际银行凭据覆盖层、无障碍自动盗转或屏幕共享窃密需依赖二阶段 `tap.apk` 落地运行后实施。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 极简 5 权限与 FileProvider 投递配置**：

```xml
<manifest package="com.token.bnl.token" ...>
  <uses-sdk android:minSdkVersion="14" android:targetSdkVersion="29"/>
  <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" android:maxSdkVersion="18"/>
  <uses-permission android:name="android.permission.INTERNET"/>
  <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
  <uses-permission android:name="android.permission.WAKE_LOCK"/>
  <uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES"/>
  <application android:label="token bnl" android:usesCleartextTraffic="true" ...>
    <provider android:name="androidx.core.content.FileProvider"
              android:exported="false"
              android:authorities="com.token.bnl.token.provider"
              android:grantUriPermissions="true">
      <meta-data android:name="android.support.FILE_PROVIDER_PATHS" android:resource="@7F0C0000"/>
    </provider>
    <activity android:label="token bnl" android:name=".main" ...>
      <intent-filter>
        <action android:name="android.intent.action.MAIN"/>
        <category android:name="android.intent.category.LAUNCHER"/>
      </intent-filter>
    </activity>
    <service android:name=".starter"/>
    <service android:name=".httputils2service"/>
  </application>
</manifest>
```

* **DEX 静态提取的核心更新投递类与对抗原语**：
  * **B4A 二阶段更新投递模块**：`com.token.bnl.token.cl_appupdate`（含协程状态机 `ResumableSub_CheckInstallationRequirements`、`ResumableSub_JobDone`）及关键方法 `_checkinstallationrequirements`、`_canrequestpackageinstalls`、`_checknonmarketappsenabled`、`_downloadapk`、`_createfileprovideruri`、`_apkupdate`。
  * **明文硬编码服务器端点**：`http://146.70.78.47/AppUpdateExample.txt`、`http://146.70.78.47/tap.apk`。
  * **高危对抗字符串命中**：`FLAG_SECURE`、`screenBrightness`、`TYPE_ACCESSIBILITY_OVERLAY`、`android.app.KeyguardManager`、`findAccessibilityNodeInfosByText`、`findAccessibilityNodeInfosByViewId`、`Vuoi installare questa app sicura?`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar` 在野实样静态与真机实采分析）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`live_malwarebazaar` 归档）
  * 样本 SHA-256：`6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BRATA_6327b82aaab714dc.apk`
  * 本地原始压缩归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BRATA_6327b82aaab714dc_6327b82aaab714dc17322e1f215bca9219f937a1df6f71c8892bf75fcfa53830.zip`
