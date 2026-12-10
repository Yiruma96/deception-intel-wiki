# [sample] Vultur 伪装 McAfee Security 两阶段释放器 APK 样本分析（com.wsandroid.suite · 26f9e19c）

* **攻击类型**：移动银行木马 / 高危权限诱导（正版安全软件重打包 + 两阶段投放器 + 未知来源安装拆盾 + 本地 VPN 与多维高危权限索取）
* **活跃时间与地区**：2024-07-09 09:24:00（MalwareBazaar 首次捕获）· 具体国家/地区、发案数、感染量与涉案金额原文未披露
* **涉事软件与样本**：伪装应用名 `McAfee Security`（原始交付文件名 `McAfee_Security.apk`，包名 `com.wsandroid.suite`，`minSdk=24` / `targetSdk=30`）；恶意家族 `Vultur`（标签 `apk, signed, vultur`）；签名证书 `META-INF/KEY0.RSA` 经实测含 Android AOSP 测试密钥标识（`android@android.com` / `Mountain View`）；核心敏感权限共 22 项，含 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`BIND_VPN_SERVICE`、`ACCESS_BACKGROUND_LOCATION`、`ACCESS_FINE_LOCATION`、`MANAGE_EXTERNAL_STORAGE`、`FOREGROUND_SERVICE`、`REQUEST_DELETE_PACKAGES`、`USE_FULL_SCREEN_INTENT`（清单未注册 `BIND_ACCESSIBILITY_SERVICE`）；内置原生库 `libovpn3.so`、`libsqlcipher.so`、`libshapeshifter-obfs4.so`、`libmcs6.so`；实样 SHA-256 `26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400`（体积 `58,457,910` 字节）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_26f9e19c2a82_26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_26f9e19c2a82d2ed.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：安全品牌伪装与侧载更新诱骗

* **行为序列与强迫交互**：
  1. 攻击者将木马化 APK 伪装为知名安全软件 `McAfee Security`（原始交付文件名 `McAfee_Security.apk`），借助安全扫描风险提示、设备防护更新或“账户信息遭泄露”警示话术制造紧迫感，诱导受害者从非官方应用商店渠道下载安装包。
  2. 受害者运行应用后，程序以正版 `McAfee Security` 界面、安全浏览初始化页面（`com.mcafee.sb.view.SafeBrowsingSetup`）及内嵌 WebView 资产作为外壳掩护，引导进入权限开启流程。

![阶段 1 实景（同序列安全扫描风险告警诱导参照）：8 步 Android 真机 UTG 流转，展示伪装杀毒软件通过红色 RISKY / IN DANGER 假扫描结果告警，诱导用户点击底部 ENABLE NOW / GRANT 按钮开启高危权限](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

* **真实诱骗原话 / 界面文案**：

> **【APK 资源表内提取的安全告警与账户核查话术】**
> * `"Your info's been stolen"`（“您的信息已被窃取”）
> * 同源 `McAfee Security` 外壳内嵌的 `account_breached_card_title` 与 `add_bank_account_desc` 文案用于诱导用户继续核查风险与启用安全组件。

#### 阶段 2：引导放行「允许安装未知应用」拆盾权限

* **行为序列与强迫交互**：
  1. 本样本 `AndroidManifest.xml` 本身并未注册 `BIND_ACCESSIBILITY_SERVICE`，而是承担一阶段释放器角色，声明 `android.permission.REQUEST_INSTALL_PACKAGES` 权限。
  2. 当木马触发二阶段 APK 安装流程遭到 Android 系统安全策略拦截时，界面引导受害者跳转系统「安装未知应用」（Install unknown apps）设置页，手动开启「允许来自此来源的应用」（`Allow from this source`）开关并点击确认安装内嵌/下发的二阶段载荷。

![阶段 2 实景（同序列未知来源安装拆盾流转参照）：展示系统弹出「For your security, your phone is not allowed to install unknown apps from this source」拦截后，引导前往 Settings 开启 Allow from this source 开关并最终点击 Install 安装二阶段载荷的完整流转](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内引导点击未知来源开关的具体弹窗原话。

#### 阶段 3：以安全防护与上网保护名义索取 VPN、定位及文件权限

* **行为序列与强迫交互**：
  1. 应用调用内嵌的 `com.mcafee.vpn_sdk.PermissionActivity`、`com.tunnelbear.sdk.view.VpnPermissionActivity` 与定位/存储权限引导页，以启用安全上网、Wi-Fi 防护与设备扫描为借口，索取本地 VPN（`BIND_VPN_SERVICE`）、后台精细定位（`ACCESS_BACKGROUND_LOCATION`、`ACCESS_FINE_LOCATION`）、所有文件管理权限（`MANAGE_EXTERNAL_STORAGE`）及已安装应用查询权限（`QUERY_ALL_PACKAGES`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外逐字诱骗原话。

#### 阶段 4：静默释放二阶段核心载荷与隐蔽通信接管

* **行为序列与强迫交互**：
  1. 一阶段释放器获得 `REQUEST_INSTALL_PACKAGES` 放行后，完成二阶段核心恶意载荷的释放安装，为后续无障碍授权、屏幕覆盖与远程控屏铺平道路。
  2. 同时样本内捆绑 OpenVPN（`libovpn3.so`）、`obfs4` 流量混淆组件（`libshapeshifter-obfs4.so`）与 `SQLCipher` 加密数据库（`libsqlcipher.so`），结合 `AccessibilityNodeInfo` 节点访问与口令/银行敏感关键词监控实现隐蔽通信与凭证窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基础元数据与包体结构**：
  * 样本 SHA-256 为 `26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400`，文件体积 `58,457,910` 字节，ZIP 容器共 `3,161` 个条目，包含 `classes.dex` 至 `classes7.dex` 共 7 个 DEX 文件。
  * 非 Flutter（`libapp.so = False`）、非 UniApp（`UniApp = False`），内置 WebView 资产（`True`）。
  * 签名证书 `META-INF/KEY0.RSA` 含公开 Android AOSP 测试密钥标识（`android@android.com` / `Mountain View`），与官方 McAfee/Trellix 签名不符。
* **高危权限与原生组件对抗**：
  * 清单共声明 22 项权限，关键高危权限包括 `android.permission.FOREGROUND_SERVICE`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.REQUEST_INSTALL_PACKAGES`、`android.permission.BIND_VPN_SERVICE`、`android.permission.ACCESS_BACKGROUND_LOCATION`、`android.permission.ACCESS_FINE_LOCATION`、`android.permission.MANAGE_EXTERNAL_STORAGE`、`android.permission.REQUEST_DELETE_PACKAGES`、`android.permission.USE_FULL_SCREEN_INTENT`；未注册 `BIND_ACCESSIBILITY_SERVICE` 与无障碍 XML 配置文件（DEX 层仅含 `AccessibilityNodeInfo` 引用）。
  * 原生库 `lib/` 包含 `libovpn3.so`、`libsqlcipher.so`、`libshapeshifter-obfs4.so`（用于网络流量混淆规避检测）、`libmcs6.so`、`libjnihelper.so`、`libnative-lib.so` 等。
* **核心组件拓扑（Activities & Services）**：
  * **Activities**：`com.mcafee.sb.view.SafeBrowsingSetup`、`com.google.android.gms.common.api.GoogleApiActivity`、`com.moengage.pushbase.activities.PushTracker`、`com.moengage.pushbase.activities.PushClickDialogTracker`、`com.moengage.integrationverifier.internal.IntegrationVerificationActivity`、`com.android.mcafee.ui.framework.BaseActivity`、`com.android.billingclient.api.ProxyBillingActivity`、`com.mcafee.vpn_sdk.PermissionActivity`、`com.exvpn.fastvpn.dp.CrashActivity`、`com.tunnelbear.sdk.view.VpnPermissionActivity`
  * **Services**：`com.moengage.pushamp.internal.PushAmpSyncJob`、`com.google.firebase.components.ComponentDiscoveryService`、`com.mcafee.android.broadcast.BroadcastDispacther`、`com.mcafee.pps.messaging.GoogleFCMMessageReceiver`、`com.mcafee.android.framework.EventPostponer`、`com.google.android.datatransport.runtime.backends.TransportBackendDiscovery`、`com.mcafee.vsm.ui.VSMService`、`com.mcafee.vpn.VPNService`、`com.mcafee.wifi.WifiService`、`com.mcafee.sb.core.SafeBrowsingService`
* **提取的外联与配置 URL 及敏感语义关键词命中**：
  * 外联/内置 URL 字符串包括：`http://localhost`、`http://play.google.com/store/apps/details?id=`、`http://shgw.router:8080`、`http://supportcontact.mcafee.com/guide-me/index.html?t=K`、`http://wifiprotectcheck.mcafee.com/auth.html`、`http://www.google.com`、`http://xmlpull.org/v1/doc/features.html`、`https://%s/%s/%s`、`https://%sadrevenue.%s/api/v`、`https://%sapp.%s`、`https://%sars.%s/api/v1/android/validate_subscription`、`https://%sattr.%s/api/v`、`https://%sconversions.%s/api/v`、`https://%sdlsdk.%s/v1.0/android/`、`https://%sgcdsdk.%s/install_data/v4.0/`。
  * 未检出疑似 TRC-20 地址；字符串命中诱骗与金融窃密语义关键词：`accessibility, update, 更新, password, pin, cvv, otp, wallet, seed, install, overlay, chrome, security, verify, bank, loan, credit`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400）](https://bazaar.abuse.ch/sample/26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400)
  * 样本内提取外联与配置 URL 索引（原文记录保留）：
    * [http://localhost](http://localhost)
    * [http://play.google.com/store/apps/details?id=](http://play.google.com/store/apps/details?id=)
    * [http://shgw.router:8080](http://shgw.router:8080)
    * [http://supportcontact.mcafee.com/guide-me/index.html?t=K](http://supportcontact.mcafee.com/guide-me/index.html?t=K)
    * [http://wifiprotectcheck.mcafee.com/auth.html](http://wifiprotectcheck.mcafee.com/auth.html)
    * [http://www.google.com](http://www.google.com)
    * [http://xmlpull.org/v1/doc/features.html](http://xmlpull.org/v1/doc/features.html)
    * [https://%s/%s/%s](https://%s/%s/%s)
    * [https://%sadrevenue.%s/api/v](https://%sadrevenue.%s/api/v)
    * [https://%sapp.%s](https://%sapp.%s)
    * [https://%sars.%s/api/v1/android/validate_subscription](https://%sars.%s/api/v1/android/validate_subscription)
* **真实下载样本**：
  * MalwareBazaar 下载归档：[https://bazaar.abuse.ch/sample/26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400/](https://bazaar.abuse.ch/sample/26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400)
  * 实测 SHA-256：`26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Vultur_26f9e19c2a82_26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Vultur_26f9e19c2a82d2ed.apk`
