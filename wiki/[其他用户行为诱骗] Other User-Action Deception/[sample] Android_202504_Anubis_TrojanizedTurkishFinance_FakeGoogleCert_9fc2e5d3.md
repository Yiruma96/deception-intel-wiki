# [sample] Android_202504_Anubis_TrojanizedTurkishFinance_FakeGoogleCert_9fc2e5d3（重打包土耳其金融应用 Döviz Altın Borsa：伪造 Google Inc. 证书与隐藏高危窃密原语）

* **攻击类型**：Android 重打包金融应用木马（Trojanized Finance App）· 伪造谷歌自签名证书、隐藏银行窃密与二阶段投递原语
* **活跃时间与地区**：2025-04-21 首次捕获 · 面向土耳其语用户（金融汇率行情应用生态）；原始报告未披露具体感染规模与涉案金额
* **涉事软件与样本**：
  * **伪装应用**：`Döviz Altın Borsa`（包名 `com.finanscepte.borsa`，`targetSdk=27`，`minSdk=16`，体积 `6,478,584` 字节，单 `classes.dex` 未加壳，无 `.so` 库，无本地 HTML 资产）
  * **签名证书**：`META-INF/GOOGPLAY.RSA`，伪造 Google Inc. 自签名证书（Subject：`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US`，有效期 2019–2049；SHA-256：`BCEF9113A779E3612410D2202B825E05C2C1D6FFF15EACBB18255EE61C22114F`）
  * **恶意家族**：`Anubis-Trojanized-Banker`（情报标签：`android, Anubis, apk, banker, Downloader, signed, trojan`）
  * **嵌入业务与特征 URL**：保留正版土耳其外汇黄金行情接口 `hxxp://api[.]finanscepte[.]com/json/api/calculation/credit`、`hxxp://api[.]finanscepte[.]com/json/api/calculation/interestRates`、`hxxp://api[.]finanscepte[.]com/json/index/getOtherApps?source=androidakur&question=1&v=akur`、`hxxp://api[.]finanscepte[.]com/json/kbul/find`；DEX 内另含短链 `hxxp://goo[.]gl/8Rd3yj`（Google Analytics SDK 常见引导字符串）
  * **高危权限与能力**：Manifest 共声明 `27` 项权限，包含 `REQUEST_INSTALL_PACKAGES`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`RECEIVE_BOOT_COMPLETED`、`INTERNET`、`ACCESS_NETWORK_STATE` 及多款厂商桌面角标读写权限（含 `com.huawei.android.launcher.permission.WRITE_SETTINGS`、`com.oppo.launcher.permission.WRITE_SETTINGS` 等）；未直接声明 `AccessibilityService`、`DeviceAdmin`、`NotificationListener` 与 `VpnService`；保留 1 个桌面启动入口（`com.finanscepte.CanActivity`）
  * **SHA-256**：`9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Anubis-Trojanized-Banker_9fc2e5d32b4a_9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Anubis-Trojanized-Banker_9fc2e5d32b4a4e28.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方渠道“去广告/更新版”金融应用诱骗投递

* **行为序列与强迫交互**：
  1. 攻击者以土耳其主流外汇、黄金与股市行情应用 `Döviz Altın Borsa`（`com.finanscepte.borsa`）为宿主，在第三方渠道以“破解去广告版”或“更新版”名义分发重打包 APK。
  2. 为提升在安全审计或用户核验中的可信度，攻击者未使用常规随机测试证书，而是使用文件名 `META-INF/GOOGPLAY.RSA` 并伪造了 `O=Google Inc.`、`L=Mountain View`、`C=US` 的自签名证书进行打包。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名称与伪造宿主品牌】**
> * `"Döviz Altın Borsa"`（土耳其语：“外汇黄金交易所”，正版热门金融行情应用名称）

#### 阶段 2：正版行情业务掩护与前台正常交互

* **行为序列与强迫交互**：
  1. 受害者安装并启动应用后，主入口 `com.finanscepte.CanActivity` 正常加载原有金融应用界面与 Facebook 登录 UI。
  2. 应用在后台照常请求正版行情接口 `api[.]finanscepte[.]com/json/api/calculation/interestRates`、`calculation/credit`、`index/getOtherApps` 与 `kbul/find`，向受害者实时展示外汇与黄金报价，使受害者误以为其运行的是完全正常的金融行情工具，从而放松警惕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除应用名称外的具体诱骗对话文案，前台以正版汇率行情页面作为交互掩护。

#### 阶段 3：安装投放、后台潜伏与高敏 API 原语准备

* **行为序列与强迫交互**：
  1. 应用在 Manifest 中声明了 `REQUEST_INSTALL_PACKAGES`、`RECEIVE_BOOT_COMPLETED` 与外部存储读写等 `27` 项权限，无需在首启阶段强迫开启无障碍权限（Manifest 中 `AccessibilityService` 与 `DeviceAdmin` 均为 0），从而降低安装与首启阶段的权限摩擦。
  2. 静态字节核验显示，样本 DEX 中包含 `DexClassLoader`、`addJavascriptInterface`、`findAccessibilityNodeInfosByText`、`resetPasswordResetCommand` 等敏感类/方法符号，并具备安装包投放（`REQUEST_INSTALL_PACKAGES`）及持久化自启（`RECEIVE_BOOT_COMPLETED`）能力，可在后台等待条件触发或拉取下一阶段载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（APK 本地不含独立 HTML 钓鱼覆盖页资产）。

#### 阶段 4：银行木马载荷衔接与账户凭据收割

* **行为序列与强迫交互**：
  1. 结合同家族 `Anubis` 银行木马作案模式，重打包宿主在维持正常金融行情浏览的同时，可在后台借助安装包投放能力或运行期加载机制衔接银行木马组件，进而针对土耳其网银应用实施账密与短信验证码窃取，或调用设备管理锁屏重置原语实施勒索控制。
  2. 注：对当前落地单包实样的离线静态复核确认，该 APK 仅含单个 `classes.dex`、无本地 HTML 覆盖层资产，实际动态载荷加载与覆盖页弹出依赖运行期触发或外部投放载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **真应用重打包与业务流保留**：
  * 完整保留 `com.finanscepte.*`（如 `CanActivity`、`ActivityDetail`、`ActivityItemGraph`、`ProfileService`、`WidgetService`、`RssPullService`）及 `api[.]finanscepte[.]com` 四组真实金融 API 路径，以完整真功能掩护恶意投递/窃密能力。
* **伪造 Google Inc. 自签名证书（`META-INF/GOOGPLAY.RSA`）**：
  * 证书字段伪装为 `CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（2019–2049），指纹 `BCEF9113A779E3612410D2202B825E05C2C1D6FFF15EACBB18255EE61C22114F`，与真实土耳其金融开发商及 Google 官方签名均不匹配。
* **静态清单与 DEX 行为特征锚点**：
  * `AndroidManifest.xml`：声明 `27` 项权限，核心敏感权限为 `android.permission.REQUEST_INSTALL_PACKAGES`、`android.permission.WRITE_EXTERNAL_STORAGE`、`android.permission.READ_EXTERNAL_STORAGE`、`android.permission.RECEIVE_BOOT_COMPLETED`；`Accessibility=0`、`DeviceAdmin=0`。
  * `classes.dex`：单 DEX 结构（无 `.so` 原生库、无本地 `.html` 资源），DEX 字符串表中存在 `Ldalvik/system/DexClassLoader;`、`addJavascriptInterface`、`findAccessibilityNodeInfosByText`、`resetPasswordResetCommand` 及 `password`/`login`/`bank`/`webview` 等敏感调用与特征字面量。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于真实落地二进制样本的静态分析档案）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar`（标签：`android, Anubis, apk, banker, Downloader, signed, trojan`；原始文件名 `9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.apk`）
  * **SHA-256**：`9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Anubis-Trojanized-Banker_9fc2e5d32b4a_9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Anubis-Trojanized-Banker_9fc2e5d32b4a4e28.apk`
  * **本地历史归档样本路径**：[9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9fc2e5d32b4a4e28/9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.apk)
