# [sample] Android 2026-12 畸形 AXML 致盲静态解析器实样 XYRO-012.apk（Manifest 损坏对抗、内存 DEX 加载与改密原语）

* **攻击类型**：高危权限诱导 · 畸形 AXML 对抗静态解析的两阶段内存 DEX 投放器（零无障碍权限，利用损坏的 `AndroidManifest.xml` 头部致盲传统静态分析器，并于运行期通过 `InMemoryDexClassLoader` 释放高危载荷）
* **活跃时间与地区**：`2026-12-01`（首次捕获） · 地区未限定 · 同期发现同构变种 `b12393d6` 与 `3392a090`，且与使用 `Whole Foods Market / Group O`、`AMD / Gillette`、`NBC Universal` 伪造证书的批量样本出自同一地下打包流水线（无具体感染人数或涉案金额披露）
* **涉事软件与样本**：
  * **样本文件名 / 家族**：`XYRO-012.apk`（体积 `3,517,526` 字节；情报标签 `apk, android`） / `XYRO-CorruptedAXML-Dropper`
  * **包名 / 应用名**：因 `AndroidManifest.xml`（AXML）头部被故意构造畸形，开源解析器 Androguard 提取结果为 `pkg=""`、应用名为空、`targetSdk=None`、`minSdk=None`
  * **签名证书主体**：`CN=Lynde, OU=Whole Foods Market, O=Group O, L=Ripatransone, ST=Delaware, C=SC`（证书 SHA-256：`D5 D8 00 FB B7 9E 09 06 DC A6 E5 07 83 33 54 90 63 95 F4 C8 71 6C 6E 41 93 DD 3A 6E CC B0 A5 CF`）
  * **外联网络探针域名（已去活）**：`ip-api[.]com`、`instagram[.]com`
  * **高危权限与关键组件**：Androguard 解析权限归零（`perm_count=0`，`Accessibility=0`）；容错解析器在本地实测可提取出 `15` 项权限，包含 `BIND_VPN_SERVICE`、`DUMP`、`REQUEST_INSTALL_PACKAGES`（无 `READ_SMS`/`SEND_SMS` 及无障碍服务声明）
  * **样本 SHA-256**：`43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8`
  * **本地样本归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/XYRO-CorruptedAXML-Dropper_43b124981f4d_43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/XYRO-CorruptedAXML-Dropper_43b124981f4d31de.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：即时通讯分发畸形 AXML 打包 APK 规避静态检测

* **行为序列与强迫交互**：
  1. 攻击者通过地下批量打包流水线生成伪造企业证书签名的 `XYRO-012.apk`，并对 `AndroidManifest.xml`（AXML）头部实施畸形构造，使仅依赖标准 AXML 解析或 Manifest 权限规则的静态分析工具（如 Androguard）出现包名、SDK 版本与权限列表全部归零的误判。
  2. 攻击者经即时通讯工具向受害者投递该 APK，利用 Android 系统本身较为宽容的解析器完成侧载安装。
* **真实诱骗原话 / 界面文案**：原文未披露即时通讯阶段及应用首页的逐字文字话术（静态资产中仅检出 `assets/launcher.html`）。

![阶段 1 机制参照（本机实拍同类样本 282a4dcdc285 UTG 序列）：展示两阶段诱导前置的典型安全告警/风险提示流转模式（图中为同类样本 DR.SECURITY 扫描告警与权限引导参照）](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 2：引导放行「允许安装未知应用」并依托内存 DEX 释放二阶段载荷

* **行为序列与强迫交互**：
  1. 应用启动后结合内置 `assets/launcher.html` 及安装器权限 `REQUEST_INSTALL_PACKAGES`，遵循两阶段释放器典型路径，诱导受害者手动在系统设置中开启「允许安装未知应用（Allow from this source）」开关，为二阶段载荷落地拆盾。
  2. 随后，样本在运行期通过 `InMemoryDexClassLoader`（`inmemory_dex_loader`）与动态类加载器（`dynamic_dex_loader`）配合原生库 `libnsk.so` 在内存中解密并执行二阶段高危代码，同时通过 `ip-api[.]com` 与 `instagram[.]com` 执行网络状态探测与外联。
* **真实诱骗原话 / 界面文案**：原文未披露本样本运行期弹窗的逐字文本（本样本无 `ui_pwd_hits` 与显式诱饵字符串，依赖通用安装器提示与 `launcher.html` 伪装）。

![阶段 2 机制参照（本机实拍同类样本 545fb5d571ca UTG 序列）：展示两阶段释放器引导用户进入系统 Install unknown apps 页面打开 Allow from this source 开关并确认安装内嵌载荷的标准流转路径](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：设备改密、WebView 注入与 VPN/系统状态控制

* **行为序列与强迫交互**：
  1. 二阶段载荷在内存中展开后，可调用静态命中的 `device_admin_reset_pwd`（锁屏密码重置原语）及 `webview_js_interface`（WebView JavaScript 桥接交互接口）。
  2. 结合 Manifest 中容错提取到的 `BIND_VPN_SERVICE` 与 `DUMP` 等高敏权限，实现对受害者设备网络流量的本地劫持或系统诊断信息获取，以及通过 WebView 实施进一步交互欺骗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **AXML 畸形解析对抗与工具解析分歧**：
  * 样本故意构造畸形 `AndroidManifest.xml`（AXML）头部，导致开源静态分析器 **Androguard 解析出 `pkg=""`、`targetSdk=None`、`perm_count=0`**，直接使依赖 Manifest 规则的静态检测引擎漏报。
  * 经本地容错解析器复核，样本仍可提取出 `15` 项权限（含 `BIND_VPN_SERVICE`、`DUMP`、`REQUEST_INSTALL_PACKAGES`，不含短信或无障碍服务权限）。
* **DEX 结构异常与高敏行为原语**：
  * 本地文件实测 `apk_entries=363`、`dex_count=192`，并包含原生库 `libnsk.so` 与 `assets/launcher.html`（部分统计工具测得 `total_dex_bytes=200,192,320` 远超 APK 实际体积 `3,517,526` 字节，反映其 ZIP/DEX 条目存在重复引用或结构异常对抗）。
  * DEX 字节码层静态命中 4 项核心高敏原语：`device_admin_reset_pwd`、`dynamic_dex_loader`、`inmemory_dex_loader`、`webview_js_interface`，并含 `ip-api[.]com` 与 `instagram[.]com` 网络探针。
* **批量地下签名流水线特征**：
  * 证书字段将无关英文名与知名品牌混拼（`CN=Lynde, OU=Whole Foods Market, O=Group O, L=Ripatransone, ST=Delaware, C=SC`），与同期捕获的 `AMD / Gillette`、`NBC Universal` 签名样本共用同一套随机名企证书生成器。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部独立网页报道（本案为 MalwareBazaar 在野捕获单包实样解析）。
* **真实下载样本**：
  * MalwareBazaar 样本档案：[43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8](https://bazaar.abuse.ch/sample/43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8/)
  * 完整 SHA-256：`43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8`
  * 本地加密归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/XYRO-CorruptedAXML-Dropper_43b124981f4d_43b124981f4d31dee1cec19b3f34d7a50a9edb1e8df4393db887e5fb826a2db8.zip`
  * 本地解包实样：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/XYRO-CorruptedAXML-Dropper_43b124981f4d31de.apk`
