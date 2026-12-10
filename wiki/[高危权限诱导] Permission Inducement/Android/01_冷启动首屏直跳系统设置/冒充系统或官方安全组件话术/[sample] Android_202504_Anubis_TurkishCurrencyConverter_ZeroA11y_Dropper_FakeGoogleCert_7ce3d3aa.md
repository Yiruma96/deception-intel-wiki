# [sample] Android 2025-04 Anubis 伪装土耳其汇率工具 Currency Converter 零无障碍清单投放器实样

* **攻击类型**：高危权限诱导 / Android 银行木马释放器（`Anubis` 家族；极简权限零无障碍清单伪装 + 未知来源安装拆盾 + 动态 DEX 加载与二阶段投放）
* **活跃时间与地区**：2025-04-21（首次捕获归档） · 面向土耳其语系金融用户 · 原始归档文件名为 `7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.apk`（体积 `3,900,256` 字节）
* **涉事软件与样本**：伪装应用 `Currency Converter`；包名 `com.finanscepte.dovizceviricimiz`（`targetSdk=26`、`minSdk=14`、主入口 `com.finanscepte.dovizceviricimiz.CanActivity`）；恶意家族 `Anubis`（`Anubis-ZeroA11y-Dropper-APK`）；签名证书 `META-INF/GOOGPLAY.RSA`（主体 `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US`，证书 SHA-256 `E28297A217F2D432EA043B5E53C5DD66B2A6D062BD7C08F1FC6D80FD11C69872`，30 年有效期自签证书）；涉案外联与接口域名 `hxxp://api[.]finanscepte[.]com/json/api/index/registerPhone?android=1&app=`、`hxxp://akur[.]finanscepte[.]com/json/exchange?dc=1`、`hxxp://api[.]finanscepte[.]com/json/api/gold?locale=` 与短链 `hxxp://goo[.]gl/naFqQk`；Manifest 仅声明 10 项极简权限（`RECEIVE_BOOT_COMPLETED`、`VIBRATE`、`REQUEST_INSTALL_PACKAGES`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`WAKE_LOCK`、`ACCESS_NETWORK_STATE`、`INTERNET`、`com.finanscepte.dovizceviricimiz.permission.C2D_MESSAGE`、`com.google.android.c2dm.permission.RECEIVE`，无无障碍服务/设备管理器/通知监听声明）；样本 SHA-256 `7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anubis-ZeroA11y-Dropper-APK_7ce3d3aa7671_7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis-ZeroA11y-Dropper-APK_7ce3d3aa76710a4d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：日常实用工具伪装诱装与浅层审查规避

* **行为序列与强迫交互**：
  1. 攻击者将木马包装为土耳其汇率换算实用工具 `Currency Converter`（`com.finanscepte.dovizceviricimiz`）诱导用户安装。
  2. 样本在 `AndroidManifest.xml` 中刻意仅声明 10 项基础权限（以网络、存储、开机自启与安装未知应用权限为主），`AccessibilityService`、`DeviceAdminReceiver` 与 `NotificationListenerService` 声明均为 0，并伪造 `O=Google Inc., L=Mountain View` 自签证书，借此规避仅检查 Manifest 高危权限的浅层静态审核。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（仅记录以日常实用汇率换算应用诱装）。

#### 阶段 2：诱导放行「允许安装未知应用」并动态加载二阶段载荷

* **行为序列与强迫交互**：
  1. 表面作为汇率工具正常运行并请求基础汇率接口的同时，样本通过内置 `REQUEST_INSTALL_PACKAGES` 权限与 `DexClassLoader` 动态加载机制准备释放二阶段恶意载荷。
  2. 当触发安装或更新流程时，诱导用户在系统设置中开启该应用的「允许安装未知应用（Allow from this source）」开关，完成二阶段核心 APK 的静默安装或动态 DEX 注入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（本机实拍 · 同序列机制参照）：两阶段释放器引导用户打开系统“Install unknown apps”并勾选“Allow from this source”开关，随后确认安装内嵌二阶段载荷并出现土耳其语“Erişilebilirlik İzni Gerekli”（需要无障碍权限）诱导界面](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：以金融安全核验为借口诱导系统级权限与无障碍接管

* **行为序列与强迫交互**：
  1. 二阶段载荷激活或通过动态加载接管后，木马在金融场景下以安全校验或防护为借口，循环弹出权限请求引导用户授予系统级辅助或后台运行权限。
  2. 虽然一阶段 Manifest 未声明无障碍服务，但其 `classes.dex` 已预置 `AccessibilityService` 与 `AccessibilityNodeInfo`（`a11y_find_by_text`）相关逻辑以配合后续模块完成界面读取与劫持。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以金融账户安全核验或系统安全防护为由，要求用户授予后台常驻及高危系统控制权限以继续使用。

![阶段 3 实景（本机实拍 · 同序列机制参照）：9 步真机 UTG 授权流转，展示请求后台常驻与循环弹出“Permission required”提示框引导进入系统无障碍权限页的交互序列](../../../../assets/samples/android/21a682236b42_utg_storyboard.png)

#### 阶段 4：设备注册、锁屏检测与金融凭据窃取

* **行为序列与强迫交互**：
  1. 样本通过 `api[.]finanscepte[.]com/json/api/index/registerPhone?android=1&app=` 等接口向远端注册受控设备并获取控制指令。
  2. 依托 DEX 内预置的 `KeyguardManager` 锁屏检测、`resetPassword` 与动态加载的覆盖层模块，在用户访问网银或支付应用时实施锁屏 PIN 刺探与凭据窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 极简伪装与 DEX 能力反差**：样本共计 529 个 ZIP 条目，包含单个 `classes.dex`（`6,005,760` 字节），无 `.so` 原生库与外层加壳。`AndroidManifest.xml` 仅含常规服务与广播接收器及 `REQUEST_INSTALL_PACKAGES` 权限，而未声明任何无障碍服务或设备管理器；但对 `classes.dex` 进行明文符号扫描即可命中 `AccessibilityService`、`AccessibilityNodeInfo`、`DexClassLoader`、`resetPassword` 与 `KeyguardManager` 等金融木马底层 API。

```xml
<uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES"/>
<uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>
<uses-permission android:name="android.permission.INTERNET"/>

<service android:name="com.finanscepte.dovizceviricimiz.system.FinansIntentService"/>
<receiver android:name="com.finanscepte.dovizceviricimiz.XmlReceiver">
  <intent-filter>
    <action android:name="android.intent.action.BOOT_COMPLETED"/>
  </intent-filter>
</receiver>
<receiver
    android:name="com.finanscepte.dovizceviricimiz.system.FinansReceiver"
    android:permission="com.google.android.c2dm.permission.SEND">
  <intent-filter>
    <action android:name="com.google.android.c2dm.intent.RECEIVE"/>
    <category android:name="com.finanscepte.dovizceviricimiz"/>
  </intent-filter>
</receiver>
```

* **硬编码金融与远控通信接口**：DEX 字符串中包含 `http://api.finanscepte.com/json/api/index/registerPhone?android=1&app=`、`http://akur.finanscepte.com/json/exchange?dc=1`、`http://api.finanscepte.com/json/api/gold?locale=` 及 `http://goo.gl/naFqQk`。
* **伪造 Google 品牌签名证书**：签名文件命名为 `META-INF/GOOGPLAY.RSA`，证书主体伪造为 `CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（SHA-256 `E28297A217F2D432EA043B5E53C5DD66B2A6D062BD7C08F1FC6D80FD11C69872`），试图冒充 Google 官方签名混淆视听。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为在野单包实样静态与行为归档，关联事件页：`wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md`）
* **真实下载样本**：
  * 样本源：`MalwareBazaar`（`source_pool: live_malwarebazaar`）
  * 完整 SHA-256：`7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Anubis-ZeroA11y-Dropper-APK_7ce3d3aa7671_7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis-ZeroA11y-Dropper-APK_7ce3d3aa76710a4d.apk`
  * 本地仓库归档路径：[7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7ce3d3aa76710a4d/7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.apk) 与 [7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7ce3d3aa76710a4d/7ce3d3aa76710a4d70d7dba0379fde70724f923e582381af4ae32365a9b9b516.zip)
