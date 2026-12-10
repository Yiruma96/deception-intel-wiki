# [事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML

* **攻击类型**：Android 银行覆盖层木马集群（`Riltok` / `Copybara` / `BankBot` / `Cerberus`）· 假 Google Play 服务崩溃循环恐吓诱导、运行期动态换标 HTML 引导页注入、无障碍服务劫持与 NFC-HCE/VNC 移动网银盗刷
* **活跃时间与地区**：2019 年（`Riltok`、`BankBot` 分类广告伪装期）延续至 2023–2025 年（`Cerberus` 土耳其变体及 `Copybara` 欧洲银行令牌高发期）· 覆盖俄罗斯及泛欧多国（奥地利、法国、意大利、西班牙、土耳其）· 原文未披露统一全网发案数与涉案金额定量指标；本档案关联核验 10 份在野实测样本
* **涉事软件与样本**：
  * **恶意家族集群**：`Riltok`、`Copybara`、`BankBot`、`Cerberus`
  * **伪装应用与目标品牌**：
    * 分类广告与出行支付平台（`Riltok` / `BankBot`）：`Aviasales`（`com.aviasalea`）、`Leboncoin`（`com.pandar`）、`Avito Pay`（`com.realtalk`）、`Willhaben`（`com.resterent`）
    * 欧洲数字银行与动态令牌（`Copybara`）：`Certificato HYPE`（`com.orijucaroma.newicon`）、`ISP Token`（意大利联合圣保罗银行 Intesa Sanpaolo，`com.dohpgfr.qarthpc`）、`My Poste`（意大利邮政银行，`com.yymcbqm.nssaqwb`）、`BBVA Codigo`（西班牙 BBVA 银行，`com.ebhgqwi.qzgbqzm`）、`My BNL`（意大利 BNL 银行，`com.sqhiibt.wdqknqa`），另有同批 `Widiba Token` 变体
    * 通知工具诱饵（`Cerberus`）：`Bildirim`（土耳其语“通知”，`esoskilaxwlipldf.zxexxdgcajlmfpewlufaqqxb.xif`）
  * **伪装系统身份与进程名**：无障碍服务冒用 `Google Services`、`Безопасность системы`（系统安全）或银行令牌名称；设备管理器冒用 `Play Market`；`AdRequestDialog` 进程属性伪造为 `android:process="com.googleplay.activities.AdminRequestDialog"`
  * **签名证书**：
    * `Cerberus`（`fe329c93`）与 `Copybara`（`8b6d047c`、`f717e944`、`61d38064` 等）：普遍使用泄露的 AOSP 测试密钥（`Email Address: android@android.com, CN=Android, OU=Android, O=Android, L=Mountain View`）
    * `BankBot`（`98f3a0e8`）：`CN=jkljfds fsd`；`Riltok`（`6e995d68`）：`CN=leonso nikson, OU=nnoo company`
  * **C2 落地页与反杀软探测端点**：
    * `Riltok`（`0497b600`）：`http://185[.]212[.]128[.]192/1324273/bee/avia/index1.php?ID=c8fb42ac63dbc690357`
    * `Riltok`（`e3f77ff0`）：`http://185[.]212[.]128[.]152/paymentcenter/login.php?id=3bf2f0f3481fc74a389`
    * `BankBot`（`98f3a0e8`）：`http://www-willhaben[.]com/willhaben/login_web.php?id=ca51e8139ee2b95b783`
    * `Cerberus`（`fe329c93`）：硬编码探测 `hxxps://ds[.]kaspersky[.]com:443`（反病毒网络环境侦测）
  * **高危权限与组件能力**：声明 19–46 项权限，集成无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）、设备管理器（`BIND_DEVICE_ADMIN`）、通知监听（`NotificationListener`）、`SYSTEM_ALERT_WINDOW`、免悬浮窗权限的无障碍覆盖层（`TYPE_ACCESSIBILITY_OVERLAY`）、`NFC_HOST_APDU`（`fe329c93`）、`MediaProjection`、`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`、`READ_CONTACTS`、`REQUEST_INSTALL_PACKAGES`
  * **关联本地样本 SHA-256**：`98f3a0e89f6d73ddc51b090d27c221f91875d027e399e7dd90dac3d39a85154b`、`fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094`、`8b6d047c9a1985c0c15ef0452828e8a77270fe122f51b953d16f0d81c507cce3`、`f717e9449835314b9923aaa5ad0d41ee76bd2803044cb190a77c9b3f4e982d6f`、`6e995d68c724f121d43ec2ff59bc4e536192360afa3beaec5646f01094f0b745`、`61d3806415988b203fdb11594836203501b956c01b7c551e8dff307e2b46eb60`、`0497b6000a7a23e9e9b97472bc2d3799caf49cbbea1627ad4d87ae6e0b7e2a98`、`e3f77ff093f322e139940b33994c5a57ae010b66668668dc4945142a81bcc049`、`bdae3cc96acd16347a7ca568b9972d82ecdef8d637abee96302d20d4d02cd613`、`bf56b2f45649c5aa8dc8195364af66277171398ba642330e44c67239c3fef52b`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：分类广告支付外壳、银行令牌仿冒与冷启动隐藏

* **行为序列与强迫交互**：
  1. **Riltok / BankBot 分类广告与出行钓鱼路径（2019）**：木马以俄罗斯 `Avito Pay`（`6e995d68`）、`Aviasales`（`0497b600`）、法国 `Leboncoin`（`e3f77ff0`）及奥地利 `Willhaben`（`98f3a0e8`）等知名二手交易、分类广告与比价平台为外壳诱导侧载。安装启动后，部分变体直接通过权限复核界面请求电话、短信、联系人权限并尝试在内置 WebView 中加载仿冒平台登录页（如 `http://www-willhaben.com/willhaben/login_web.php`、`http://185.212.128.192/1324273/bee/avia/index1.php`、`http://185.212.128.152/paymentcenter/login.php`）；而 `Avito Pay`（`6e995d68`）则在 `MainActivity.onCreate` 首次启动瞬间调用 `setComponentEnabledSetting` 禁用自身 `LAUNCHER` 图标隐藏桌面入口，`Aviasales`（`0497b600`）则采用透明入口藏身后台。
  2. **Cerberus 通知工具路径（2023）**：面向土耳其用户以消息通知工具 `Bildirim`（`fe329c93`）诱导安装，启动后向 `hxxps://ds[.]kaspersky[.]com:443` 发起探测以识别反病毒与网络监测环境。
  3. **Copybara 银行安全令牌路径（2024–2025）**：直接仿冒意大利与西班牙主力银行的官方安全证书及动态令牌应用（`Certificato HYPE`、`ISP Token`、`My Poste`、`BBVA Codigo`、`My BNL`）诱导下载安装。
* **真实诱骗原话 / 界面文案**：

> **【分类广告与交易外壳初始权限界面文案（实拍画面直采）】**
> * `Willhaben`（`98f3a0e8`）：`"Choose what to allow Willhaben to access"`（“选择允许 Willhaben 访问的内容”：`Phone - make and manage phone calls`、`SMS - send and view SMS messages`）
> * `Avito Pay`（`6e995d68`）：`"Choose what to allow Avito Pay to access"`（请求 `Phone`、`SMS`、`Contacts` 权限，底部按钮 `"Cancel"` / `"Continue"`）
> * `Aviasales`（`0497b600`）& `Leboncoin`（`e3f77ff0`）：`"Choose what to allow Aviasales to access"` / `"Choose what to allow Leboncoin to access"`

![阶段 1 实景（本机实拍）：BankBot 仿奥地利分类广告 Willhaben（98f3a0e8）索取电话短信权限并加载仿冒登录页面流转](../../../../assets/samples/android/98f3a0e89f6d_utg_storyboard.png)

![阶段 1 实景（本机实拍）：Riltok 仿俄语二手交易支付应用 Avito Pay（6e995d68）首启权限请求界面](../../../../assets/samples/android/6e995d68c724_emu_step1.png)

![阶段 1 实景（本机实拍）：Riltok 仿俄语出行平台 Aviasales（0497b600）请求电话短信权限并加载恶意落地页流转](../../../../assets/samples/android/0497b6000a7a_utg_storyboard.png)

#### 阶段 2：假 Google Play 服务崩溃恐吓循环与运行期动态换标 HTML 引导

* **行为序列与强迫交互**：
  1. **Riltok / BankBot 假崩溃恐吓循环**：常驻服务（如 `StDlgSrs`）与后台定时器监测到无障碍服务未开启时，每隔数秒反复拉起不可取消、屏蔽返回键的原生系统风格对话框，谎称「Google Play Services 已停止，请在菜单中自行启用」或俄语「系统严重故障」，界面无跳过按钮，唯一 `OK` 按钮直连 `android.settings.ACCESSIBILITY_SETTINGS`；弹窗组件进程名甚至伪装为 `com.googleplay.activities.AdminRequestDialog`。
  2. **Copybara 运行期动态换标 HTML 模板**：冷启动即加载全屏本地 HTML 引导页（页面无取消按钮），源码内置写死的 `Chrome Update` / `Google Chrome` 文本占位符与 `appiconhere` 图标插槽（HTML 标签含 `lang="tr"` 且内嵌多语种引导模板）。运行期通过 `Application.getLabelName()` 或 `_create_ui2` 执行全局字符串替换，将其动态改写为当前包所冒充的银行令牌名称（`Certificato HYPE`、`ISP Token`、`My Poste`、`BBVA Codigo`、`My BNL`）及本应用图标的 Base64 编码，从而使同一套钓鱼 HTML 模板在视觉上无缝变身为对应银行官方安装教程。
  3. **高频 Toast 与振动通知催权环**：`Copybara` 页面点击唯一蓝色 `Continue` 按钮即跳转系统无障碍设置页；在受害者未授予权限期间，后台每 **3 秒**（`Certificato HYPE`、`ISP Token`、`My BNL`）或 **5 秒**（`BBVA Codigo` 附带振动通知）循环弹出 Toast 与系统通知并反复重拉设置页，持续施压直至授权。
* **真实诱骗原话 / 界面文案**：

> **【Copybara 动态换标后银行证书引导页文案（实拍画面直采）】**
> * `Certificato HYPE`（`8b6d047c`）：`"Certificato HYPE"` / `"Update your Certificato HYPE."` / `"Click the \"Continue\" button and follow the installation steps."`（“更新您的 Certificato HYPE。点击‘Continue’按钮并按照安装步骤操作。”）
> * 三步图文步骤：`"1 Open settings"`（“1 打开设置”） / `"2 In Accessibility, open the \"Downloaded Services\" or \"Installed Services\" section."`（“2 在无障碍中打开‘已下载的服务’或‘已安装的服务’部分。”） / `"3 Activate the \"Certificato HYPE\" option."`（“3 激活‘Certificato HYPE’选项。”）
> * 底部按钮：`"Continue"`

> **【Copybara 未替换前原始 HTML 模板文案（实提画面直采，61d38064）】**
> * `"Chrome Update"`
> * `"Ενημερώστε το Google Chrome σας."`（“更新您的 Google Chrome。”）
> * `"Κάντε κλικ στο κουμπί \"Συνέχεια\" και ακολουθήστε τα βήματα εγκατάστασης."`（“点击‘继续’按钮并按照安装步骤操作。”）
> * `"1 Ανοίξτε τις ρυθμίσεις"` / `"2 Στην Προσβασιμότητα, ανοίξτε την ενότητα \"Ληφθείσες υπηρεσίες\" ή \"Εγκατεστημένες υπηρεσίες\"."` / `"3 Ενεργοποιήστε την επιλογή \"Google Chrome\"."` / 按钮 `"Να συνεχίσει"`

> **【原文转述话术】**
> * `Riltok` / `BankBot` 假崩溃恐吓弹窗：以不可取消的单按钮弹窗谎称「Google Play Services 已停止，请在菜单中自行启用」（`Aviasales` / `Leboncoin` / `Willhaben`），或以俄语「系统严重故障」要求手动启用名为「Безопасность системы」的无障碍服务（`Avito Pay`）。

![阶段 2 实景（本机实拍）：Copybara 仿意大利数字银行 Certificato HYPE（8b6d047c）运行期动态换标三步无障碍引导流转](../../../../assets/samples/android/8b6d047c9a19_utg_storyboard.png)

![阶段 2 实景（本机实拍）：Copybara 仿意大利邮政银行 My Poste（61d38064）包内提取的原始 Chrome Update 占位符与 appiconhere 图标插槽模板](../../../../assets/samples/android/61d380641598_apk_webview_overlay.png)

#### 阶段 3：无障碍列表身份伪装、杀毒话术掩饰与自动防撤权

* **行为序列与强迫交互**：
  1. **系统列表名称与描述错配**：在系统无障碍服务列表中，`Riltok` 与 `BankBot` 伪装成 `Google Services`（或俄语 `Безопасность системы`），其 `res/xml/service_conf.xml` 完全省略 `android:description`，且设备管理器接收器标签伪造为 `Play Market`，使设置页不披露任何敏感权限用途。
  2. **跨语种“反病毒”伪装描述**：`Copybara` 样本虽在无障碍列表显示为银行令牌名称（`Certificato HYPE`、`ISP Token`、`My Poste`、`BBVA Codigo`、`My BNL`），其 `android:description` 却另行填入意大利语或西班牙语反病毒话术（谎称“帮助系统保护设备、用无障碍事件扫描并拦截病毒”），与引导页宣称的“浏览器/银行更新”及服务实际具备的全量读屏（`typeAllMask`）和手势注入能力（`canPerformGestures`）完全割裂。
  3. **获权后提示欺骗与自动防撤权**：在 `Riltok`（`Leboncoin` `e3f77ff0`）中，一旦无障碍权限被开启，木马立即回馈“Google Services 已成功启用”把用户踢回桌面（`Aviasales` 变体直接执行 `HOME` 最小化），并在后台借助无障碍服务自动点击设置页按钮完成自启保护与防撤权锁定。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Copybara` 无障碍服务系统描述（`ISP Token` / `My Poste` / `My BNL` / `BBVA Codigo`）：用意大利语或西班牙语自称「帮助系统保护设备、用无障碍事件扫描并拦截病毒」或「允许系统保护您的设备，用无障碍事件查杀病毒」。
> * `Riltok` 获权瞬间回馈（`Leboncoin` 变体）：弹出提示「Google Services 已成功启用」，随即将受害者踢回桌面。

![阶段 3 实景（本机实拍）：Riltok 仿法国二手平台 Leboncoin（e3f77ff0）请求权限与支付中心落地页流转](../../../../assets/samples/android/e3f77ff093f3_utg_storyboard.png)

#### 阶段 4：全屏银行覆盖层/无障碍叠加窃密、锁屏 PIN 劫持与 NFC-HCE 中继

* **行为序列与强迫交互**：
  1. 获权后，各家族立即激活二阶段核心载荷：`Copybara` 触发 `inj_dnlader` 加载器启动银行注入与远程 VNC 接管能力；`Cerberus`（`fe329c93`）则直接调用 `TYPE_ACCESSIBILITY_OVERLAY`（`type_accessibility_overlay`），无需额外申请 `SYSTEM_ALERT_WINDOW` 权限即可通过无障碍通道渲染高优先级覆盖窗。
  2. 木马持续监听前台目标移动银行、电子钱包或支付应用切换时机，瞬时覆盖全屏高仿登录页或银行卡绑卡表单，窃取网银登录凭据、交易口令及设备锁屏 PIN（`keyguard_pin_check`）。
  3. 同步利用短信收发（`READ_SMS`/`RECEIVE_SMS`）与通知监听截获银行动态验证码（OTP）完成盗刷；`Cerberus`（`fe329c93`）更集成 `nfc_host_apdu` 接口，具备非接触式银行卡 NFC 读卡与中继盗刷能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层网页文字；本地样本逆向实证涵盖 `inj_dnlader` 加载器、`TYPE_ACCESSIBILITY_OVERLAY` 无障碍覆盖、`keyguard_pin_check` 锁屏检测及 `nfc_host_apdu` NFC 读卡中继原语。

---

### 真实样本静态逆向与代码对抗特征

* **`Copybara` 运行期动态换标引擎（`8b6d047c`、`f717e944`、`61d38064`、`bdae3cc9`、`bf56b2f4`）**：
  * 多份 2024–2025 年 `Copybara` 样本（`targetSdk=33`，44–46 项权限，均由泄露 AOSP 密钥 `android@android.com` 签名，含 2 个 DEX 及 12 份内嵌 HTML/JS 资产）高度复用同一套 `_create_ui2` 动态替换逻辑：HTML 模板原文写死 `"Chrome Update"` / `"Google Chrome"` 与图标占位符 `"appiconhere"`，运行期通过 `B4AApplication.getLabelName()` 与 `String.replace` 动态替换为自身银行应用名与图标 Base64 字符串。
  * 在 `8b6d047c` 的无障碍配置中，`android:settingsActivity` 残留第三方包名 `"com.com.androidrr.main"`。
* **`Riltok` 与 `BankBot` 进程名伪造与图标隐藏对抗（`98f3a0e8`、`6e995d68`、`0497b600`、`e3f77ff0`）**：
  * `BankBot`（`98f3a0e8`）与 `Riltok`（`0497b600`、`e3f77ff0`）在 `AndroidManifest.xml` 中刻意为 `AdRequestDialog` 配置伪造系统进程名：`android:process="com.googleplay.activities.AdminRequestDialog"`。
  * `Riltok`（`6e995d68`）在 `MainActivity.onCreate()` 首启即调用 `setComponentEnabledSetting` 禁用自身 `LAUNCHER` 组件隐藏桌面图标，后台靠 `StDlgSrs`（`e3f77ff0`）或定时器循环拉起弹窗，且 `service_conf.xml` 完全省略 `android:description`。
* **`Cerberus` 高配免悬浮窗覆盖与反杀软探测（`fe329c93`）**：
  * 使用 42 字符超长随机包名 `esoskilaxwlipldf.zxexxdgcajlmfpewlufaqqxb.xif` 与泄露 AOSP 证书；DEX 仅在 19 项权限内即同时命中 `type_accessibility_overlay`、`nfc_host_apdu`、`keyguard_pin_check`、`dynamic_dex_loader`，并硬编码探测 `hxxps://ds[.]kaspersky[.]com:443` 侦测安全软件网络环境。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增外部网页报告（本档案依据既有事件研判归档与以下 10 份本地实测恶意 APK 样本逆向取证整理）
* **真实下载样本**：
  * **样本 1（BankBot 仿 Willhaben）**：SHA-256 `98f3a0e89f6d73ddc51b090d27c221f91875d027e399e7dd90dac3d39a85154b`｜样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot_98f3a0e89f6d73dd.apk`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Android_BankBot_WillhabenFakeProcess_98f3a0e8.md)）
  * **样本 2（Cerberus 仿 Bildirim）**：SHA-256 `fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094`（MalwareBazaar 首次捕获 `2023-08-04`）｜样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Cerberus_fe329c93c8a9_fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Cerberus_fe329c93c8a90149.apk`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Android_Cerberus_Bildirim_NFC_A11yOverlay_KasperskyProbe_fe329c93.md)）
  * **样本 3（Copybara 仿 Certificato HYPE）**：SHA-256 `8b6d047c9a1985c0c15ef0452828e8a77270fe122f51b953d16f0d81c507cce3`｜样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Copybara_8b6d047c9a1985c0.apk`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Android_Copybara_2024CertificatoHYPE_8b6d047c.md)）
  * **样本 4（Copybara 仿 ISP Token）**：SHA-256 `f717e9449835314b9923aaa5ad0d41ee76bd2803044cb190a77c9b3f4e982d6f`｜样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Copybara_f717e9449835314b.apk`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Android_Copybara_2025ISPTokenBank_f717e944.md)）
  * **样本 5（Riltok 仿 Avito Pay）**：SHA-256 `6e995d68c724f121d43ec2ff59bc4e536192360afa3beaec5646f01094f0b745`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Android_Riltok_AvitoPaySystemSecurity_6e995d68.md)）
  * **样本 6（Copybara 仿 My Poste）**：SHA-256 `61d3806415988b203fdb11594836203501b956c01b7c551e8dff307e2b46eb60`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Android_Copybara_2025MyPosteRuntimeSwap_61d38064.md)）
  * **样本 7（Riltok 仿 Aviasales）**：SHA-256 `0497b6000a7a23e9e9b97472bc2d3799caf49cbbea1627ad4d87ae6e0b7e2a98`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Riltok_AviasalesPlayStopped_0497b600.md)）
  * **样本 8（Riltok 仿 Leboncoin）**：SHA-256 `e3f77ff093f322e139940b33994c5a57ae010b66668668dc4945142a81bcc049`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Riltok_LeboncoinPlayStopped_e3f77ff0.md)）
  * **样本 9（Copybara 仿 BBVA Codigo）**：SHA-256 `bdae3cc96acd16347a7ca568b9972d82ecdef8d637abee96302d20d4d02cd613`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Copybara_BBVACodigoBase64Icon_bdae3cc9.md)）
  * **样本 10（Copybara 仿 My BNL）**：SHA-256 `bf56b2f45649c5aa8dc8195364af66277171398ba642330e44c67239c3fef52b`（[本地实样报告](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5B%E5%AF%86%E7%A0%81%E6%A1%86%E8%AF%B1%E5%AF%BC%5D%20Credential%20Phishing/samples/%5Bsample%5D%20Copybara_MyBNL3sNag_bf56b2f4.md)）
