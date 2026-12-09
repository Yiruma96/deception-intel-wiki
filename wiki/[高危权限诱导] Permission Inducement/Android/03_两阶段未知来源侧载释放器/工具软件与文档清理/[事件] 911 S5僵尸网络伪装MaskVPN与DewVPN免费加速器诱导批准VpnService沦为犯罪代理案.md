# [事件] 911 S5僵尸网络伪装MaskVPN与DewVPN免费加速器诱导批准VpnService沦为犯罪代理案

* **攻击类型**：高危权限诱导 / 免费 VPN 代理僵尸网络（Residential Proxy Botnet & Fake Free VPN）及关联假 VPN 多阶段投放与无障碍/默认短信权限诱导
* **活跃时间与地区**：2015 年至 2022 年 7 月（以 911 S5 运营），2022 年更名为 Cloud Router 继续运营，直至 2024 年 5 月 24 日核心运营者 YunHe Wang（35 岁中国籍）在新加坡被捕并遭美国司法部（DOJ）与联邦调查局（FBI）联合查封；波及全球至少 190 个国家与地区、超过 1,900 万台独立计算机（主要为 Microsoft Windows 主机，集中于美国）；已确认导致约 560,000 起虚假失业保险申请（欺诈损失超 59 亿美元）、逾 47,000 起经济伤害灾难贷款（EIDL）疑似欺诈申请及美国金融机构数百万美元损失；非法获利近 1 亿美元，美方联合新加坡、泰国、德国执法部门查扣约 3,000 万美元资产（含 2022 款 Ferrari F8 Spider S-A、BMW i8、BMW X7 M50d、Rolls Royce、十余个境内外银行账户、逾 24 个加密货币钱包、奢侈腕表及 21 处房产）。关联在野 Android 假 TurboVPN 实样于 2026 年 12 月 6 日捕获
* **涉事软件与样本**：
  * **911 S5 / Cloud Router 关联免费 VPN 品牌**：MaskVPN、DewVPN、PaladinVPN、Proxygate、Shield VPN、ShineVPN
  * **捆绑分发伪装载体**：Flash Player 虚假安全更新、文件共享网络上的破解/盗版商业软件（cracked/pirated commercial software）
  * **关联在野 Android 假 TurboVPN 实样（阶段一投放器）**：应用名 `TurboVPN`、包名 `com.lnyxhmys.service.v33850d4e`（家族 `TurboVPN-CoralCobra-Stage1`），声明 `BIND_VPN_SERVICE`、`REQUEST_INSTALL_PACKAGES` 等 5 项权限，SHA-256 `8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/TurboVPN-CoralCobra-Stage1_8292c7ee91ac_8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TurboVPN-CoralCobra-Stage1_8292c7ee91ac5233.apk`）
  * **关联在野 Android 假 TurboVPN 实样（阶段二远控木马）**：应用名 `TurboVPN`、包名 `com.lnyxhmys.mrndmdj`（家族 `FakeVPN-Android16-SpyRAT`），声明 `BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、短信/通讯录等 35 项权限与零桌面启动器（`launchers=0`），SHA-256 `d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FakeVPN-Android16-SpyRAT_d0dd92b217a8_d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FakeVPN-Android16-SpyRAT_d0dd92b217a827c0.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以“免费 VPN”与软件捆绑引流触达终端用户

* **行为序列与强迫交互**：
  1. 911 S5 及其更名后的运营平台 Cloud Router 通过向消费者推广多款“免费”虚拟专网（VPN）客户端来招揽节点，涉事品牌包括 MaskVPN、DewVPN、PaladinVPN、Proxygate、Shield VPN 与 ShineVPN。
  2. 除独立免费 VPN 下载渠道外，911 S5 还通过按安装付费的推广方式，将其代理软件秘密捆绑进其他安装包中进行分发，常见伪装载体包括针对 Adobe Flash Player 等常用程序的虚假安全更新，以及在文件共享网络中传播的破解/盗版商业软件。
  3. **关联在野 Android 变体（TurboVPN CoralCobra 一阶段投放器）**：攻击者制作冒用知名工具 `TurboVPN` 名称的极简安装包（`com.lnyxhmys.service.v33850d4e`），仅声明 5 项基础权限且故意零声明无障碍服务，以此降低静态检测与平台审核阻力，诱导用户下载安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（911 S5 / Cloud Router 免费 VPN 引流与软件捆绑）】**
> * 运营方以提供“免费（free）”虚拟专网（VPN）服务作为核心卖点招揽普通消费者，承诺安装后可实现匿名网页浏览；同时在文件共享站点将代理组件伪装或捆绑在“Flash Player 安全更新”及破解商业软件安装包中诱导下载安装。

#### 阶段 2：诱导安装、批准 VPN 隧道与“允许安装未知应用”拆盾

* **行为序列与强迫交互**：
  1. 在 911 S5 体系下，用户安装并运行 MaskVPN、DewVPN 等免费 VPN 客户端；软件在前端确实按宣传提供基本的匿名上网与 VPN 代理体验，诱导用户信任并保持客户端长期开启与连接授权。
  2. **关联在野 Android 变体（TurboVPN 阶段一投放器实测界面）**：一阶段 `TurboVPN` 启动后在应用内弹出高仿 Google Play 风格的俄语强制更新遮罩页，宣称必须通过 Google Play 完成强制更新才能继续使用，诱导用户点击底部蓝色「Обновить」（更新）按钮。
  3. 点击更新后，应用跳转至 Android 系统「Install unknown apps（安装未知应用）」设置页，诱导用户打开针对 `TurboVPN 1.0` 的「Allow from this source（允许来自此来源的应用）」开关，并调用 `PackageInstaller$Session` 释放第二阶段隐藏载荷。
* **真实诱骗原话 / 界面文案**：

> **【假冒 Google Play 强制更新界面文案（TurboVPN 实样 `8292c7ee91ac` 实拍）】**
> * `"Доступно обновление"`（有可用更新）
> * `"Доступно обязательное обновление через Google Play. Обновите приложение, чтобы продолжить."`（可通过 Google Play 获取强制更新。请更新应用以继续。）
> * `"Обновление через Google Play"`（通过 Google Play 更新）
> * `"Обновить"`（更新）

![阶段 2 实景（本机实拍）：TurboVPN 一阶段投放器（8292c7ee91ac）弹出仿 Google Play 俄语强制更新界面诱导点击“Обновить”](../../../../assets/samples/android/8292c7ee91ac_emu_step1.png)

![阶段 2 实景（本机实拍）：TurboVPN 一阶段投放器（8292c7ee91ac）引导进入 Android“Install unknown apps”系统页诱导开启“Allow from this source”](../../../../assets/samples/android/8292c7ee91ac_emu_step2.png)

#### 阶段 3：静默挂载代理通道与二阶段高危权限接管

* **行为序列与强迫交互**：
  1. 对于 911 S5 / Cloud Router 体系的客户端，一旦用户在不知情的情况下运行所谓“免费 VPN”并批准网络/VPN 连接，程序即在后台静默将其个人计算机转变为面向付费地下客户的住宅网络流量中继节点（traffic relay），在用户毫无察觉的状态下持续在线提供服务（2015 年至 2022 年 7 月期间每日提供数十万台 Windows 主机接入）。
  2. **关联在野 Android 变体（TurboVPN 阶段二远控实样 `d0dd92b217a8`）**：通过一阶段安装后，二阶段 `TurboVPN`（`com.lnyxhmys.mrndmdj`）以无桌面图标（`launchers=0`）隐身驻留，启动后即向用户弹出系统默认应用接管请求，试图将 `TurboVPN` 设为默认短信应用，同时申请无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）、通知监听、屏幕录制（`MediaProjection`）等 35 项高危权限。
* **真实诱骗原话 / 界面文案**：

> **【默认短信应用接管系统请求（TurboVPN 实样 `d0dd92b217a8` 实拍）】**
> * `"Set TurboVPN as your default SMS app?"`（是否将 TurboVPN 设为您的默认短信应用？）

![阶段 3 实景（本机实拍）：TurboVPN 二阶段载荷（d0dd92b217a8）在桌面弹出请求将 TurboVPN 设为默认短信应用的系统对话框](../../../../assets/samples/android/d0dd92b217a8_emu_step1.png)

#### 阶段 4：住宅 IP 商业化转售、金融欺诈代理出口与端内监控收割

* **行为序列与强迫交互**：
  1. 911 S5 运营方在其平台公开标价向网络犯罪分子出售被感染用户的住宅 IP 访问权限（例如 2022 年 7 月其定价页面显示，28 美元即可轮换使用 150 个代理节点），允许买家按国家或城市精准挑选住宅代理。
  2. 犯罪分子租用与受害者（如被盗信用卡持卡人或待盗空银行账户持有者）地理位置相近的住宅 IP 作为攻击“最后一公里”出口，从而绕过金融机构、发卡行与政府放贷平台的反欺诈风控检测。
  3. 仅美国政府救济与贷款项目方面，经由 911 S5 受害者 IP 发起的欺诈申请就包括约 560,000 起虚假失业保险索赔（致损超 59 亿美元）及逾 47,000 起 EIDL 贷款欺诈申请，受害者本人对其 IP 地址被用于攻击美国企业或诈骗美国政府完全不知情。
  4. **关联在野 Android 变体**：二阶段 `TurboVPN` 实样一旦获取无障碍、短信与录屏权限，即可通过 `a11y_dispatch_gesture`、`mediaprojection_capture`、`keyguard_pin_check` 与 `webview_js_interface` 实施后台手势代点、锁屏 PIN 探测、短信拦截与屏幕实时窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（911 S5 后台中继过程对终端受害者完全静默）。

---

### 真实样本静态逆向与代码对抗特征

1. **一阶段投放器实样（`8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59`）**：
   * **基础画像**：包名 `com.lnyxhmys.service.v33850d4e`，应用名 `TurboVPN`，`targetSdk=34`、`minSdk=21`，全包仅 13 个压缩条目、体积 `672,596` 字节；含单个未加壳 `classes.dex`（`39,300` 字节），无原生 `.so` 库，签名条目为 `META-INF/DEBUG.RSA`。
   * **极简低权对抗特征**：`AndroidManifest.xml` 仅声明 5 项权限——`BIND_VPN_SERVICE`、`INTERNET`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`REQUEST_INSTALL_PACKAGES`，未声明 `BIND_ACCESSIBILITY_SERVICE` 与 `AccessibilityService`，意图规避针对高危无障碍权限的静态拦截。
   * **关键 DEX 行为原语**：命中 `package_installer_session`（`PackageInstaller$Session` 会话安装二阶段 APK）与 `webview_js_interface`。
2. **二阶段高危远控实样（`d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811`）**：
   * **名 VPN 实零 VPN 结构矛盾**：包名 `com.lnyxhmys.mrndmdj`（与一阶段同属 `com.lnyxhmys.*` 前缀），面向 Android 16（`targetSdk=36`）编译，体积 `627,818` 字节，含 1 个未加壳 DEX（`1,663,800` 字节）。应用名称为 `TurboVPN`，却在 Manifest 中**零声明 `VpnService`** 且**零桌面启动图标（`launchers=0`）**，取而代之声明了 35 项权限与高危组件。
   * **高敏权限与 API 命中**：Manifest 及 DEX 明文命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`、`NotificationListenerService`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`，以及全栈控制原语 `a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`mediaprojection_capture`、`keyguard_pin_check`、`package_installer_session`、`webview_js_interface`。
   * **签名特征**：使用随机化十六进制字符串签名证书 `CN=c0dd5194c279, OU=Mobile, O=4b4f38d081`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [911 S5 Botnet Dismantled and Its Administrator Arrested in Coordinated International Operation](https://www.justice.gov/archives/opa/pr/911-s5-botnet-dismantled-and-its-administrator-arrested-coordinated-international-operation)
  * [Is Your Computer Part of 'The Largest Botnet Ever?'](https://krebsonsecurity.com/2024/05/is-your-computer-part-of-the-largest-botnet-ever)
* **真实下载样本**：
  * MalwareBazaar 在野样本（`TurboVPN-CoralCobra-Stage1`）：SHA-256 `8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59` · 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/TurboVPN-CoralCobra-Stage1_8292c7ee91ac_8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.zip` · 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TurboVPN-CoralCobra-Stage1_8292c7ee91ac5233.apk`
  * MalwareBazaar 在野样本（`FakeVPN-Android16-SpyRAT`）：SHA-256 `d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811` · 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FakeVPN-Android16-SpyRAT_d0dd92b217a8_d0dd92b217a827c00935475de878c38419f0e90fee51da336d5ad7ee5a5a4811.zip` · 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FakeVPN-Android16-SpyRAT_d0dd92b217a827c0.apk`
