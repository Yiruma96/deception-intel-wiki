# [事件] Crocodilus安卓银行木马借无障碍与黑屏遮罩诱导备份助记词

* **攻击类型**：高危权限诱导 · Android 设备接管木马（Device Takeover Malware），利用专有释放器绕过 Android 13+ 受限设置诱导授予无障碍服务（Accessibility Service），随后通过银行/加密钱包覆盖层攻击、“12 小时备份钱包密钥”恐吓社工诱导出示助记词、Google Authenticator 屏幕元素抓取，以及静音黑屏遮罩下的隐藏远控（Hidden RAT）盗刷与钱包清空
* **活跃时间与地区**：2025 年 3 月首次在野披露（ThreatFabric 于 2025 年 3 月 28 日发布公开分析报告，2025 年持续出现适配 Android 15 / `targetSdk=35` 的加密投放壳变种） · 首波攻击重点瞄准 **西班牙与土耳其** 零售银行客户及主流加密货币钱包用户
* **涉事软件与样本**：
  * **恶意家族**：Crocodilus（开发者代码中自称 `"Crocodile"`，早期样本带 `"sybupdate"` 标签，疑似与曾运营 Ermac 分支 `"MetaDroid"` 及 Hook / Octo 的威胁行为者 `"sybra"` 存在关联，源码调试信息表明开发者使用土耳其语）
  * **仿冒应用与包名**：伪装 `Chrome`（包名 `quizzical.washbowl.calamity`）；本地实测 Android 15 投放壳样本显示为 `Magicstyle` / 无障碍服务名 `Magicstyle Service`（包名 `baggage.stream.gonad`）
  * **C2 域名**：`register-buzzy[.]store`
  * **高危权限与组件**：`BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService`、`BIND_DEVICE_ADMIN`、默认短信管理权（`SpinderSpike` 指令）、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`
  * **样本哈希与签名**：
    * ThreatFabric 报告核心样本（`Chrome` / `quizzical.washbowl.calamity`）：SHA-256 `c5e3edafdfda1ca0f0554802bbe32a8b09e8cc48161ed275b8fec6d74208171f`
    * 本地实测关联样本（`Magicstyle` / `baggage.stream.gonad`）：SHA-256 `b9ddc7c5f9adbf012494ab258acd80ab35311b52e3b28f2a78a1d8dad75ab259`（签名主题 `CN=App1748349182, OU=CR1, O=CR2, C=GB`；归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Crocodilus_b9ddc7c5f9ad_b9ddc7c5f9adbf012494ab258acd80ab35311b52e3b28f2a78a1d8dad75ab259.zip` 与 `payloads/Crocodilus_b9ddc7c5f9adbf01.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：专有释放器投递与绕过 Android 13+ 受限设置

* **行为序列与强迫交互**：
  1. 攻击者通过恶意投放渠道向受害者 Android 设备下发专有释放器（Proprietary Dropper），由释放器使用基于会话的安装路径完成 Crocodilus 主体载荷的部署，从而直接绕过 Android 13 及以上系统针对侧载应用施加的“受限设置（Restricted Settings）”拦截。
  2. 在 2025 年针对 Android 15（`targetSdk=35`）的实测变种 `baggage.stream.gonad`（`Magicstyle`）中，外壳层本身仅包含极简代码与多组随机命名 Activity 别名，并在冷启动时直接从本地 `assets/encroc*.enc` 通过 AES 解密释放二阶段载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段释放器页面的具体诱导文字。

#### 阶段 2：伪装 Chrome / 系统组件弹窗诱授无障碍服务权限

* **行为序列与强迫交互**：
  1. 安装完成后，Crocodilus 伪装成 `Chrome` 或系统组件，弹出白色圆角卡片式权限引导窗（顶部配有 Chrome 图标与蓝色标题栏），宣称必须授予“无障碍权限（Accessibility）”应用才能正常运行，底部仅提供单一高亮渐变按钮诱导跳转系统设置，并在页面最下方悬浮深色气泡提示用户到已安装应用列表中勾选 `Chrome` 或 `Android`。
  2. 在实测变种 `b9ddc7c5` 中，启动界面展示带 Chrome 图标的渐变页并配合桌面混淆图标网格与红色圆形悬浮控件，引导文字及跳转逻辑均在加密二阶段载荷解密后动态呈现。
* **真实诱骗原话 / 界面文案**：

> **【Crocodilus 土耳其语版无障碍诱导弹窗原话】**
> * 标题：`"Erişilebilirlik İzni Gerekli"`（需要无障碍权限）
> * 正文：`"Uygulamanın çalışabilmesi için erişilebilirlik izni vermelisiniz."`（您必须授予无障碍权限，应用才能正常工作。）
> * 按钮：`"Erişilebilirliği Etkinleştir"`（启用无障碍）
> * 底部说明：`"Erişilebilirlik ayarları, yüklü uygulamalar altında veya Erişilebilirlik bölümünde bulunabilir."`（无障碍设置可在“已安装的应用”或“无障碍”栏目下找到。）
> * 底部悬浮引导条：`"Please enable accessibility Chrome"`（请为 Chrome 开启无障碍）
>
> **【Crocodilus 英语版无障碍诱导弹窗原话】**
> * 标题：`"Accessibility Permission Required"`（需要无障碍权限）
> * 正文：`"You need to grant accessibility permission for the app to function properly."`（您需要授予无障碍权限以使应用正常运行。）
> * 按钮：`"Enable Accessibility"`（启用无障碍）
> * 底部说明：`"Accessibility settings can be found under installed applications or in the Accessibility section."`（无障碍设置可在已安装应用或无障碍栏目下找到。）
> * 底部悬浮引导条：`"Please enable accessibility Android"`（请为 Android 开启无障碍）

![阶段 2 实景（报告原图）：Crocodilus 伪装 Chrome 的土耳其语与英语无障碍服务诱导弹窗及底部气泡提示](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-d3b4e5c745_7d070fdb.png)

![阶段 2 实景（本机实拍）：Crocodilus Android 15 实样 b9ddc7c5f9ad 启动期 Chrome 图标页与混淆组件流转](../../../../assets/samples/android/b9ddc7c5f9ad_utg_storyboard.png)

#### 阶段 3：高仿银行/加密钱包覆盖层窃密与“12 小时备份助记词”恐吓诱导

* **行为序列与强迫交互**：
  1. 获授无障碍权限后，Crocodilus 连接 C2 服务器 `register-buzzy[.]store` 拉取目标应用列表与对应的 HTML/界面覆盖层（Overlay），持续驻留后台监控前台应用启动。
  2. 当受害者打开目标西班牙/土耳其银行应用或加密货币钱包时，木马立即弹出高仿登录或 PIN 验证覆盖层（如土耳其语网银登录页要求输入客户号/身份证号与密码，以及 6 位数字 PIN 键盘页），截获登录凭据或 PIN 码。
  3. 针对加密货币钱包，在受害者向覆盖层输入密码/PIN 后，Crocodilus 随即弹出一条具有强烈紧迫感的恐吓提示，声称“若不在 12 小时内于设置中备份钱包密钥，应用将被重置并可能失去钱包访问权”，借此迫使受害者亲自打开钱包设置界面调出助记词（Seed Phrase）明文。
  4. 与此同时，Crocodilus 的“无障碍记录器（Accessibility Logger）”实时监听全部无障碍事件并枚举屏幕上的所有界面文本，在受害者查看助记词的瞬间将完整助记词明文捕获并回传 C2。
* **真实诱骗原话 / 界面文案**：

> **【针对加密货币钱包的“12 小时限期备份助记词”恐吓覆盖层原话】**
> * `"Back up your wallet key in the settings within 12 hours. Otherwise, the app will be reset, and you may lose access to your wallet."`（请在 12 小时内在设置中备份您的钱包密钥。否则应用将被重置，您可能会失去对钱包的访问权限。）
>
> **【针对银行与钱包的凭据/PIN 覆盖层界面文案（报告实录）】**
> * 土耳其银行登录覆盖层：`"Giriş"`（登录）、`"Müşteri / T.C. Kimlik Numarası"`（客户号 / 土耳其公民身份证号）、`"Parola"`（密码）、`"Parola Al / Parolamı Unuttum"`（获取密码 / 忘记密码）
> * 通用数字密码覆盖层：`"Enter your PIN"`（输入您的 PIN）

![阶段 3 实景（报告原图）：Crocodilus 针对土耳其银行与加密钱包的登录及 6 位 PIN 码高仿覆盖层](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-d3b4e5c745_af2356f8.png)

#### 阶段 4：Google Authenticator 验证码窃取、静音黑屏遮罩与隐藏远控清空账户

* **行为序列与强迫交互**：
  1. **实时枚举双因素验证码**：当受害者使用 Google Authenticator 进行动态口令认证时，操作员下发 RAT 指令 `TG32XAZADG`，Crocodilus 利用无障碍元素遍历能力读取 Google Authenticator 界面中的所有文本（包含对应服务名称与实时 OTP 数值）并立即回传 C2。
  2. **静音黑屏遮罩下的隐藏远控（Hidden RAT）**：掌握受害者 PII、银行凭据、助记词及实时 2FA 验证码后，操作员下发 `M55TRM321XA` / `BL03902910AA` 与 `TR2XAQSWDEFRGT` 指令，在全屏顶层叠加纯黑遮罩（Black Screen Overlay）并将设备完全静音，使受害者误以为手机处于息屏或待机状态。
  3. **远程操作与防卸载驻留**：在黑屏掩护下，攻击者通过无障碍模拟点击（`clickScreen`）、复杂手势（`trXSB123QEBASDF`）、滑动与文本注入完成未授权银行转账或加密货币提现；同时可通过 `allAdmGet` 索取设备管理员权限、`mrSemploks` 开启防删除自保护、以及 `SpinderSpike` 将自身设为默认短信管理器拦截短信验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段向受害者展示的诱骗文案（该阶段以纯黑全屏遮罩隐藏攻击者后台操盘行为）。

---

### 真实样本静态逆向与代码对抗特征

* **ThreatFabric 披露 Bot 与 RAT 核心控制协议（Appendix）**：
  * **数据窃取与屏幕枚举**：`TG32XAZADG`（抓取 Google Authenticator 屏幕中的 OTP 名称与数值）、`NwSrx`（开关无障碍键盘/全屏记录）、`KingGetDears`（读取联系人）、`KingGetTs`（读取已安装应用列表）、`KingBoxSex`（读取短信）。
  * **黑屏遮罩与隐藏远控**：`TR9S0XZ`（启用黑屏遮罩）、`TR2XAQSWDEFRGT`（开关隐藏 RAT）、`M55TRM321XA` / `BL03902910AA`（设备静音并开启黑屏遮罩）、`PCROC9F9PCROC` / `BLD10192OQXX`（恢复声音并移除遮罩）、`chzModes`（声音开关）。
  * **手势注入与输入劫持**：`clickScreen`、`trXSB123QEBASDF`（复杂手势）、`TCL9CLSKDLX12`（点击按钮）、`O6155FI2SXZ`（修改焦点框文本）、`messagesLenght`（向焦点区域写入文本）、`RightSlider` / `LeftSlider` / `864512532655` / `852147414735`（四向滑动）、`Back_Action` / `Home_Action` / `Menu_Action`（系统导航按键）。
  * **提权、持久化与辅助功能滥用**：`allAdmGet`（申请设备管理员权限）、`mrSemploks`（开启防删除自保护）、`SpinderSpike`（夺取默认短信应用）、`TR039OQ1QXZXS`（开启呼叫转移）、`DearTetherDest`（执行 USSD 请求）、`GoodNightBro`（远程自卸载）、`InfinityGetTo` / `InfinityGetStop`（开关前置摄像头视频流）。
* **本地实测 Android 15 变种（`Magicstyle`，SHA-256：`b9ddc7c5f9adbf012494ab258acd80ab35311b52e3b28f2a78a1d8dad75ab259`）**：
  * **包结构与极简壳**：包名 `baggage.stream.gonad`，桌面显示名 `Magicstyle`，系统无障碍服务列表名 `Magicstyle Service`（`1,883,155` 字节，`targetSdk=35`）；包内含 3 个未加壳 DEX（共 `132,520` 字节，外壳层仅含 33 个类），签名为 `Common Name: App1748349182, Organizational Unit: CR1, Organization: CR2, Country: GB`。
  * **加密载荷与别名混淆**：明文 DEX 中完全隐藏 `ACTION_ACCESSIBILITY_SETTINGS` 跳转与诱导文本，冷启动直接对 `assets/encroc*.enc` 执行 AES 解密加载二阶段诱导与黑屏窃密模块；`AndroidManifest.xml` 声明 31 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）并注册十余个随机大小写词组 `activity` / `activity-alias`（如 `baggage.stream.gonad.bLKJUcuMiLMbuN.EgRjNorhkhvLN`、`baggage.stream.gonad.HoyoVHrILE.HyGChkfdoIVnT`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Exposing Crocodilus Android Device Takeover Malware](https://www.threatfabric.com/blogs/exposing-crocodilus-new-device-takeover-malware-targeting-android-devices)
* **真实下载样本**：
  * Crocodilus（`Magicstyle` / `baggage.stream.gonad`）本地实样：SHA-256 `b9ddc7c5f9adbf012494ab258acd80ab35311b52e3b28f2a78a1d8dad75ab259`，归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Crocodilus_b9ddc7c5f9ad_b9ddc7c5f9adbf012494ab258acd80ab35311b52e3b28f2a78a1d8dad75ab259.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Crocodilus_b9ddc7c5f9adbf01.apk`
* [New Android Trojan Crocodilus Abuses Accessibility to Steal Banking and Crypto Credentials - The Hacker News](https://thehackernews.com/2025/03/new-android-trojan-crocodilus-abuses.html)
