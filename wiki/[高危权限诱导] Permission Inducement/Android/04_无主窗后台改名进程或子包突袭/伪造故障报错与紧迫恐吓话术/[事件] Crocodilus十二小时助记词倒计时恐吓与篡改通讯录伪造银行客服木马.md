# [事件] Crocodilus十二小时助记词倒计时恐吓与篡改通讯录伪造银行客服木马

* **攻击类型**：Android 银行木马与设备接管（Device Takeover, DTO） · 社交媒体广告与假更新引流 × 双层 Dropper 绕过 Android 13+ 受限设置 × 12 小时助记词倒计时恐吓 × 通讯录静默注入伪造客服 × 黑屏静音隐藏远控
* **活跃时间与地区**：2025 年 3 月首次被 ThreatFabric 披露（早期测试与零星实战主要针对西班牙与土耳其）；2025 年 6 月扩散至波兰、阿根廷、巴西、美国、印度尼西亚与印度。波兰单场恶意 Facebook 广告仅存活 1–2 小时，但每条展示超 `1,000` 次，受众主要锁定 35 岁以上有支付能力人群。
* **涉事软件与样本**：
  * **恶意家族**：`Crocodilus`（开发者内部自称 `"Crocodile"`，早期样本含 `"sybupdate"` 标签，疑似关联运营 `MetaDroid`、`Hook`、`Octo` 的威胁团伙 `"sybra"`；源码调试信息显示开发者为土耳其语背景）
  * **伪装应用**：`Chrome`（浏览器更新/下载）、`IKO`（波兰银行应用）、`ETH Mining app`、欧洲数字银行及土耳其在线赌场
  * **报告披露样本、包名与 C2**：
    * `Chrome`（包名 `quizzical.washbowl.calamity`，SHA-256：`c5e3edafdfda1ca0f0554802bbe32a8b09e8cc48161ed275b8fec6d74208171f`，C2：`register-buzzy[.]store`）
    * `IKO`（包名 `nuttiness.pamperer.cosmetics`，SHA-256：`6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2`，C2：`rentvillcr[.]homes`）
    * `ETH Mining app`（包名 `apron.confusing`，SHA-256：`fb046b7d0e385ba7ad15b766086cd48b4b099e612d8dd0a460da2385dd31e09e`，C2：`rentvillcr[.]online`）
  * **关联本地实测样本**：
    * `Chrome` 两阶段释放器（外层包名 `stinky.massive`、内嵌缓存 APK 包名 `sizing.catsup.thriving`，大小 `3,056,452` 字节，SHA-256：`545fb5d571cab5d861d1259d4c31cd292795189aee79041821c9d9221c570e9c`）
    * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Crocodilus_545fb5d571cab5d8.apk`
  * **高危权限与系统组件**：`BIND_ACCESSIBILITY_SERVICE`（无障碍服务，实样服务名 `Chrome` / `sizing.catsup.thriving.eWmumTIktlkbl.QcFhDbuhroJFiB`）、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、默认短信管理器接管（`SpinderSpike`）、设备管理器请求（`allAdmGet`）、前置摄像头图像流采集（`InfinityGetTo`）、呼叫转移（`TR039OQ1QXZXS`）、通讯录写入与系统黑屏遮罩

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短时社交广告与假浏览器更新引流

* **行为序列与强迫交互**：
  1. 在波兰等地区，攻击者通过 Facebook Ads 投放恶意广告，仿冒当地银行与电商平台，以“领取积分/奖金（claim bonus points）”诱导用户点击“Download”按钮。每条广告仅上线 1–2 小时即下线以规避审查，但单条展示量均超过 1,000 次，且定向推送给 35 岁以上人群。
  2. 在土耳其、西班牙及全球化活动中，攻击者分别通过伪装“在线赌场”、假冒 `Chrome` 浏览器更新、假冒 `ETH Mining app` 挖矿应用及欧洲数字银行引导受害者跳转至恶意下载站点。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 波兰 Facebook 恶意广告仿冒银行与电商应用，以领取奖励积分（"claim bonus points"）为饵，诱导用户点击 `"Download"` 按钮跳转到 Dropper 下载站。

#### 阶段 2：双层 Dropper 绕过 Android 13+ 受限设置并诱开无障碍

* **行为序列与强迫交互**：
  1. 受害者下载运行专用 Dropper（旨在绕过 Android 13+ 受限设置）。结合本地实测样本（`stinky.massive` / `545fb5d571ca`）的真机运行链：外层 APK 伪装为 `Chrome` 触发系统安装拦截弹窗，引导用户在系统设置页开启“允许来自此来源（Allow from this source）”，随后将内置的二阶段 `sizing.catsup.thriving` APK 写入缓存并拉起系统安装确认框，安装同名的内层假 `Chrome` 应用。
  2. 内层恶意载荷启动后退回桌面并跳转至无障碍权限诱导页（本地实样呈现为土耳其语界面），以“应用运行必须授予无障碍权限”为由诱导用户点击按钮跳转到系统无障碍设置，为名为 `Chrome` 的恶意无障碍服务授予窗口读取与手势操控权限。
* **真实诱骗原话 / 界面文案**：

> **【本地实测样本 `545fb5d571ca` 端内土耳其语无障碍诱导界面原文】**
> * `"Erişilebilirlik İzni Gerekli"`（需要无障碍权限）
> * `"Uygulamanın çalışabilmesi için erişilebilirlik izni vermelisiniz."`（为了使应用程序正常运行，您必须授予无障碍权限。）
> * `"Erişilebilirliği Etkinleştir"`（启用无障碍功能 [按钮]）
> * `"Erişilebilirlik ayarları, yüklü uygulamalar altında veya Erişilebilirlik bölümünde bulunabilir."`（无障碍设置可在已安装的应用下或无障碍部分中找到。）
> * `"Please enable accessibility Chrome"`（请为 Chrome 启用无障碍 [底部弹窗提示]）

![阶段 2 实景（本机实拍）：Crocodilus 实样 545fb5d571ca 真机运行 UTG 截图，展示外层假 Chrome 引导开启“Allow from this source”安装内嵌 APK 后，弹出土耳其语 "Erişilebilirlik İzni Gerekli" 页面诱导开启无障碍](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：网银覆盖层索密、12 小时助记词倒计时恐吓与通讯录伪造客服

* **行为序列与强迫交互**：
  1. 获取无障碍权限后，Crocodilus 连回 C2 获取目标应用清单与钓鱼覆盖层配置，持续监听前台应用启动（覆盖西班牙几乎所有银行、土耳其主流银行及多国金融/加密应用）。一旦目标网银或加密应用打开，即弹出高仿登录与 6 位 PIN 码输入覆盖层窃取账密（例如土耳其银行覆盖层提示输入客户号/身份证号与密码，以及 `"Enter your PIN"` 界面）。
  2. **12 小时助记词重置恐吓**：针对加密货币钱包应用，受害者在覆盖层输入钱包密码或 PIN 码后，恶意覆盖层立即弹出 12 小时倒计时资产清零警告，逼迫受害者自行前往真实钱包应用的设置页面查看并备份助记词（Wallet Key / Seed Phrase）。当助记词显示在屏幕上时，Crocodilus 的无障碍记录器（Accessibility Logger，2025 年 6 月变种进一步集成了端侧正则表达式解析器）自动抓取并结构化提取助记词与私钥。
  3. **通讯录注入伪造银行客服**：2025 年 6 月升级变种支持 C2 指令 `"TRU9MMRHBCRO"`，在受害者手机通讯录中静默写入指定号码并命名为 `"Bank Support"` 等可信名称，使攻击者后续致电受害者时在来电显示上呈现为官方银行客服，从而绕过反欺诈系统对陌生号码的标记。
* **真实诱骗原话 / 界面文案**：

> **【加密钱包 12 小时重置失币恐吓原文】**
> * `"Back up your wallet key in the settings within 12 hours. Otherwise, the app will be reset, and you may lose access to your wallet."`（请在 12 小时内于设置中备份您的钱包密钥。否则，应用将被重置，您可能会失去对钱包的访问权限。）
>
> **【ThreatFabric 披露银行/PIN 覆盖层界面原文】**
> * `"Giriş"` / `"Müşteri / T.C. Kimlik Numarası"` / `"Parola"` / `"Parola Al / Parolamı Unuttum"`（登录 / 客户号或土耳其身份证号 / 密码 / 获取或忘记密码）
> * `"Enter your PIN"`（请输入您的 PIN 码）
>
> **【通讯录伪造写入名称】**
> * `"Bank Support"`（银行客服）

![阶段 3 实景（报告原图）：ThreatFabric 披露的 Crocodilus 针对银行与加密应用的覆盖层界面，包括土耳其语登录框与 6 位 PIN 码窃取弹窗](../../../../assets/report_screenshots/p2_cred/www-threatfabric-com-d3b4e5c745_af2356f8.png)

#### 阶段 4：Google Authenticator OTP 窃取与黑屏静音隐藏远控洗劫

* **行为序列与强迫交互**：
  1. 攻击者下发 RAT 指令 `"TG32XAZADG"` 触发对 `Google Authenticator` 的屏幕采集：恶意无障碍服务枚举页面中的所有文本节点，将动态验证码名称与实时 OTP 数值一并回传至 C2。
  2. 获得银行凭据、OTP 或钱包助记词后，攻击者下发 `"TR2XAQSWDEFRGT"` 开启“隐藏远程控制（Hidden RAT）”，并配合 `"M55TRM321XA"` / `"BL03902910AA"` 指令在屏幕最顶层覆盖全黑遮罩（Black Overlay）同时将手机静音，在受害者毫无察觉的情况下通过无障碍手势与点击指令远程完成转账及加密资产洗劫，事后还可通过 `"mrSemploks"` 开启防删除自我保护或 `"GoodNightBro"` 执行自毁卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段对话话术，攻击者通过全黑屏幕遮罩与系统静音完全隐藏后台操作。

---

### 真实样本静态逆向与代码对抗特征

1. **核心 Bot 与 RAT 控制指令集（ThreatFabric 逆向）**：
   * **伪造与信息窃取指令**：`"TRU9MMRHBCRO"`（向设备通讯录静默注入虚假联系人）、`"TG32XAZADG"`（通过无障碍节点枚举提取 Google Authenticator 应用中的 OTP 名称与验证码）、`"NwSrx"`（启停无障碍键盘/屏幕记录）、`"KingGetDears"` / `"KingBoxSex"` / `"KingGetTs"`（分别窃取通讯录、短信与已安装应用列表）。
   * **隐蔽远控与防卸载指令**：`"TR2XAQSWDEFRGT"`（启停隐藏 RAT）、`"M55TRM321XA"` 与 `"BL03902910AA"`（手机静音并拉起全黑遮罩）、`"TR9S0XZ"`（启用黑屏覆盖层）、`"mrSemploks"`（开启/关闭防删除自我保护）、`"allAdmGet"`（申请设备管理器权限）、`"SpinderSpike"`（将自身设为默认短信管理器）、`"InfinityGetTo"`（开启前置摄像头图像流采集）。

2. **载荷演化与端侧正则提取（2025 年 6 月变种）**：
   * 对 Dropper 与 Crocodilus 主载荷均实施了加壳（Code Packing）、额外一层 XOR 加密以及代码控制流混淆纠缠（Entangled/Convoluted Code）。
   * 在 `AccessibilityLogging` 基础上新增端侧正则表达式预处理器，直接对屏幕捕获文本进行格式化解析，精准提取特定加密钱包的助记词与私钥。

3. **本地实样 `stinky.massive`（`545fb5d571ca`）静态特征**：
   * 外层 APK（`3,056,452` 字节，声明 `QUERY_ALL_PACKAGES` 与 `REQUEST_INSTALL_PACKAGES`）采用双层同名假 `Chrome` 释放模式：将内嵌 APK（`sizing.catsup.thriving`）写入应用 cache 目录后拉起系统安装。
   * 内层 APK 注册服务类为 `sizing.catsup.thriving.eWmumTIktlkbl.QcFhDbuhroJFiB`、`android:label="Chrome"` 的全权无障碍服务，并含休眠伪装组件 `activity-alias`（`sizing.catsup.thriving.StandUpAlias`，`enabled=false`，`icon=@drawable/bfqstlpws`，`label=Chrome`，`targetActivity=nvSdeTFY`），内含 6 个 DEX 文件（总计 `163,167` 字节）与 15 份 HTML/JS 资产，将助记词钓鱼与诱导逻辑藏于加密 DEX 中以逃避静态扫描。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Exposing Crocodilus — New Device Takeover Malware Targeting Android (2025-03)](https://www.threatfabric.com/blogs/exposing-crocodilus-new-device-takeover-malware-targeting-android-devices)
  * [ThreatFabric: Crocodilus Mobile Malware — Evolving Fast, Going Global with Contact Injection (2025-06)](https://www.threatfabric.com/blogs/crocodilus-mobile-malware-evolving-fast-going-global)
* **真实下载样本**：
  * `Crocodilus`（外层包名 `stinky.massive` / 内层 `sizing.catsup.thriving`，SHA-256：`545fb5d571cab5d861d1259d4c31cd292795189aee79041821c9d9221c570e9c`）：
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Crocodilus_545fb5d571cab5d8.apk`
    * 本地实测路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Crocodilus__545fb5d571.apk`
    * 本地样本剖析：[samples/[sample] Crocodilus_ChromeTwoStageCacheAPK_545fb5d5.md](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E7%9B%B4%E8%B7%B3%E7%B3%BB%E7%BB%9F%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Crocodilus_ChromeTwoStageCacheAPK_545fb5d5.md)
