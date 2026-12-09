# [sample] Android Ermac 拼写错误加密钱包诱饵 CrpyoCollector（11 桌面别名与双高危服务窃密实样）

* **攻击类型**：移动银行与加密钱包覆盖木马（Mobile Banking & Crypto Overlay Trojan）· 伪造加密资产聚合应用诱导侧载、Android 无障碍服务与设备管理器越界授权、11 桌面别名动态换标隐藏及覆盖层助记词/口令窃取
* **活跃时间与地区**：`2022-12-13` 首次捕获归档（MalwareBazaar 在野样本池） · 关联 `Ermac` 租用制移动金融与加密货币窃密活动 · 原有档案未披露本单包具体感染量或涉案金额
* **涉事软件与样本**：伪装应用名 `CrpyoCollector`（刻意或疏忽将 Crypto 拼错为 `Crpyo`，原始交付名 `ermac.apk`，体积 `2,956,410` 字节）；包名 `com.heruhifosexowe.piwi`（`targetSdk=30`、`minSdk=27`）；恶意家族 `Ermac`；签名证书 `META-INF/TESTKEY.RSA`（泄露的 AOSP 测试密钥，`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`，证书 SHA-256 `A4:0D:A8:0A:59:D1:70:CA:A9:50:CF:15:C1:8C:45:4D:47:A3:9B:26:98:9D:8B:64:0E:CD:74:5B:A7:1B:F5:DC`）；高危组件与权限：AndroidManifest 声明 34 项权限，包含无障碍服务（`com.silujabuvini.cowiteso.hasakanecijo.bacisibe` / `BIND_ACCESSIBILITY_SERVICE`）、设备管理器（`com.silujabuvini.cowiteso.saraxere.jalubobo` / `BIND_DEVICE_ADMIN`，策略含 `force-lock` 与 `wipe-data`）、悬浮窗（`SYSTEM_ALERT_WINDOW` / `ACTION_MANAGE_OVERLAY_PERMISSION`）、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DISABLE_KEYGUARD`、`GET_CLIPS`/`WRITE_CLIPS`，并注册 10 个 `activity-alias`（与主入口共 11 个桌面启动别名）；样本 SHA-256 `4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Ermac_4ccf02c87de6_4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_4ccf02c87de6c0bf.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：加密资产聚合与空投诱饵引流侧载

* **行为序列与强迫交互**：
  1. 攻击者面向加密货币用户群体，将 `Ermac` 恶意载荷包装为空投或加密资产收益聚合工具 `CrpyoCollector`（交付文件 `ermac.apk`），诱导受害者在官方应用商店之外侧载安装。
  2. 该样本与 5 周后捕获的 `Google Chrome` 变种（SHA-256 `c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622`）共享同一套 MaaS 生成器底层骨架，仅通过更换应用名、图标与伪装主题即可面向币圈与大众浏览器用户批量切换社工诱饵。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本借空投及加密资产收益聚合器 `CrpyoCollector` 主题吸引加密货币用户下载并侧载安装（原档案未收录本阶段具体宣传弹窗或短信引流原话）。

#### 阶段 2：端内诱导开启无障碍服务与设备管理器权限

* **行为序列与强迫交互**：
  1. 应用运行后，以加密资产管理工具正常运行为由诱导受害者前往系统设置开启无障碍服务（`com.silujabuvini.cowiteso.hasakanecijo.bacisibe`，服务标签沿用 `CrpyoCollector`），使木马获得全局窗口内容读取、触摸探索与手势模拟能力。
  2. 同步诱导或利用无障碍权限激活设备管理器组件（`com.silujabuvini.cowiteso.saraxere.jalubobo`），绑定锁屏与擦除数据等高危策略，阻止受害者后续直接卸载应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段端内弹窗具体逐字文案。

#### 阶段 3：11 桌面别名动态换标隐藏与黑屏静默控制

* **行为序列与强迫交互**：
  1. 为逃避受害者察觉并手动定位卸载，样本在 Manifest 中注册 10 个 `activity-alias` 配合主启动入口（共 11 个 `CATEGORY_LAUNCHER` 别名），支持将自身图标与显示名动态切换为 `Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`Youtube`、`Chrome`、`Instagram`、`TikTok` 或 `Telegram` 等常见高频应用。
  2. 驻留期间，木马借助 `DexClassLoader` 动态加载补充模块，并结合 `screen_brightness_zero` 将屏幕亮度压至零形成黑屏掩护，避免后台自动化交互或转账操作引起用户警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：监测加密钱包前台切换并触发覆盖层窃取助记词与口令

* **行为序列与强迫交互**：
  1. 借助已获批的无障碍服务与 `QUERY_ALL_PACKAGES` 权限，木马持续监测设备前台应用切换状态；当受害者打开 `MetaMask`、`Trust Wallet`、`Binance` 等目标加密钱包或交易应用时，立即触发覆盖层攻击。
  2. 样本在真实钱包应用上方渲染伪造的登录、私钥或助记词验证页面，诱骗受害者输入 12/24 词助记词、私钥或交易密码。
  3. 同步调用 `READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS` 及剪贴板读写权限（`GET_CLIPS` / `WRITE_CLIPS`）拦截短信验证码与钱包地址剪贴板内容，配合后端指令完成加密资产盗转。
* **真实诱骗原话 / 界面文案**：原文未披露本样本远端下发覆盖层页面的具体逐字文案。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳多 DEX 结构与动态加载**：APK 体积 `2,956,410` 字节，未检出商用加壳器，内部包含 3 个明文 DEX 文件（总计 `2,180,504` 字节）；DEX 内命中 `DexClassLoader` 动态加载机制与 `screen_brightness_zero` 黑屏控制特征，并集成 RxJava 依赖树与 1 份内嵌 HTML/JS 资产（`assets/vpaid_html_template.html`）。
* **AndroidManifest 高危权限与无障碍/设备管理器配置**：
  * 声明 34 项权限（原静态取证汇总亦记录为 35 项权限条目），涵盖 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DISABLE_KEYGUARD`、`GET_CLIPS`、`WRITE_CLIPS`。
  * 无障碍服务配置（`res/xml/jaxewaku.xml`）：
    ```xml
    <accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
        android:accessibilityEventTypes="0x0000187F"
        android:accessibilityFeedbackType="0x00000018"
        android:notificationTimeout="100"
        android:accessibilityFlags="0x00000053"
        android:canRetrieveWindowContent="true"
        android:canRequestTouchExplorationMode="true"
        android:canPerformGestures="true"/>
    ```
  * 设备管理器策略配置（`res/xml/kuduxibekofo.xml`）：
    ```xml
    <device-admin xmlns:android="http://schemas.android.com/apk/res/android">
      <uses-policies>
        <force-lock/>
        <wipe-data/>
      </uses-policies>
    </device-admin>
    ```
* **11 入口 `activity-alias` 多形态伪装矩阵**：除主入口 `com.heruhifosexowe.piwi.kabetipo` 外，Manifest 还声明以下 10 个桌面别名用于动态换标隐匿：
  * `com.heruhifosexowe.piwi.Facebook`（`Facebook`）
  * `com.heruhifosexowe.piwi.Play`（`Google Play`）
  * `com.heruhifosexowe.piwi.Gmail`（`Gmail`）
  * `com.heruhifosexowe.piwi.Contacts`（`Contacts`）
  * `com.heruhifosexowe.piwi.Whatsapp`（`WhatsApp`）
  * `com.heruhifosexowe.piwi.Youtube`（`Youtube`）
  * `com.heruhifosexowe.piwi.Chrome`（`Chrome`）
  * `com.heruhifosexowe.piwi.Instagram`（`Instagram`）
  * `com.heruhifosexowe.piwi.TikTok`（`TikTok`）
  * `com.heruhifosexowe.piwi.Telegram`（`Telegram`）
* **泄露 AOSP 测试签名证书**：使用公开泄露的 AOSP `testkey`（`META-INF/TESTKEY.RSA`）签署，主体为 `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`，SHA-256 指纹为 `A4:0D:A8:0A:59:D1:70:CA:A9:50:CF:15:C1:8C:45:4D:47:A3:9B:26:98:9D:8B:64:0E:CD:74:5B:A7:1B:F5:DC`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案无新增独立外部网页报告（本档案基于 MalwareBazaar 捕获实样与本地静态字节取证整理，关联父级背景事件：`[事件] ERMACV3与PixPirate银行覆盖层与即时支付劫持`）。
* **真实下载样本**：
  * MalwareBazaar 归档：[4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580](https://bazaar.abuse.ch/sample/4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580/)
  * 完整 SHA-256：`4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Ermac_4ccf02c87de6_4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_4ccf02c87de6c0bf.apk`（解包副本：`诱骗类调研wiki/corpus/samples/unpacked/4ccf02c87de6c0bf/4ccf02c87de6c0bf718d9f8cdf6c61a9edc909fab1cdd7d497572e30fea1f580.apk`）
