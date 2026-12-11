# [事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案

* **攻击类型**：高危权限诱导 / Android 银行木马（基于泄漏 `Cerberus` 源码演进 · 伪装物流/政务/浏览器更新侧载、首屏强阻断与死循环重拉骗取无障碍权限、自动自授权及金融应用 WebView 覆盖层窃密）
* **活跃时间与地区**：
  * `ERMAC 1.0`：2021 年 7 月 23 日现身地下黑产论坛，2021 年 8 月 17 日起由 `DukeEugene`（原 `BlackRock` 运营者）与 `ermac` 以 **\$3,000/月**（限租 10 人）对外出租，8 月下旬针对**波兰**及全球用户大规模投放，目标覆盖 **378 款**金融及应用。
  * `ERMAC 2.0`：2022 年 3 月 21 日起升级为 **\$5,000/月**（限租 10 人），2022 年 5 月 Cyble 披露其借助波兰 `Bolt Food` 仿冒站点及假浏览器更新站活跃传播，目标应用扩充至 **467 款**全球银行与加密钱包（波及波兰、欧洲、美国、澳大利亚、印度、拉美等多国机构）。
  * 2023–2024 年持续变体演进：2023 年 2 月捕获仿冒 `Google Update` 样本（`51f9c37c`），2024 年 5 月及同年陆续捕获多款 `HookAPP` / `Chrome Update Service` 真机实测变体（`d5ca7ba7`、`692e7b0f`、`d2b5dd74`）。
* **涉事软件与样本**：
  * **2021 年 `ERMAC 1.0` 代表样本**（ThreatFabric 披露）：`mObywatel`（`com.tafupqzpqgmn.tmnhkq`，SHA-256 `495a0621b2afc6adefbf17dc6c3cf5e92ba8227ac6939a20439b1b9dde878617`）、`Google Chrome`（`com.hxfumpfgokky.bufvpk`，SHA-256 `2de0f59fd03512e5527c8b8b19595483564ae54cd4904457c4f5bf127949019d`）、`DPD Mobile`（`com.mhyjbezusdvpxu.jukviuhn`，SHA-256 `1032b42c859c747bcc159b75366c3325869d3722f5673d13a7b06633245ebf32`）、`BoxDeals`（`com.czxvfknrqnqv.huslcn`，SHA-256 `65619e3afe53268f5cbe5eae6a429f23e712c4412eda8c70dcfd3ebb25382894`）；C2 地址 `185.215.113.42:3000/gate.php`、`185.215.113.94:3000/gate.php`、`185.215.113.81:3000/gate.php`、`178.132.6.150:3000/gate.php`。
  * **2022 年 `ERMAC 2.0` 代表样本**（Cyble 披露）：仿冒 `Bolt Food`（包名 `com.kototomumeci.nacipiyi`，SHA-256 `2cc727c4249235f36bbc5024d5a5cb708c0f6d3659151afc5ae5d42d55212cb5`，MD5 `1e0586aef0f106031260fecb412c5cdf`；另一关联变体 SHA-256 `df298b0aba5aad2886ae720577557b3e48fba905055dcee0fd74336660bfd0a2`，MD5 `1bb6da78e3c379afde1978aecfa067b8` / `65f634ef24fd686225aa4765fc63fe2b`）；分发域名 `bolt-food[.]site`、`boltfood[.]site`、`apkphoto[.]co.nz`；C2 服务器 `193.106.191[.]116`、`45.141.85[.]25`（控制面板名 `ERMVC PVNEL`）。
  * **关联本地已落盘实样（4 份）**：
    * `51f9c37c`（`ayxzygxgagiqhdnjnfduerzbeh.hme.egybgkeziplb` / `Google Update`，TargetSDK 28，泄露 AOSP 测试签名 `android@android.com`）：SHA-256 `51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/ERMAC_51f9c37c3eec_51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40.zip` 与 `payloads/ERMAC_51f9c37c3eec0b6f.apk`）
    * `692e7b0f`（`com.nisarexubunajo.xaroca` / `HookAPP` / 宣称 `Chrome Update Service`，双属性伪造）：SHA-256 `692e7b0f657ac34635e0dcd633f9c73b37d0258457d161ec6dbee26820cb72dd`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_692e7b0f657ac346.apk`）
    * `d2b5dd74`（`com.zejapizehiyuki.yijoro` / `HookAPP` / 宣称 `Chrome Update Service`，自点授权开关）：SHA-256 `d2b5dd74b5950953028cabf5d62c40366b14a2e803fb091500c6b6826f03f95e`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_d2b5dd74b5950953.apk`）
    * `d5ca7ba7`（`com.camavoyaxiwokocu.huvusuwi` / `HookAPP` / 宣称 `Chrome Update Service`，签名 `CN=mogo, O=zegu, US`）：SHA-256 `d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9`（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Ermac_d5ca7ba75cfb_d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.zip` 与 `payloads/Ermac_d5ca7ba75cfb8fd7.apk`）
  * **高危权限集合**：`ERMAC 2.0` 申报 43 项权限（核心滥用 `REQUEST_INSTALL_PACKAGES`、`CALL_PHONE`、`RECEIVE_SMS`、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`READ_PHONE_STATE`、`SYSTEM_ALERT_WINDOW`、`READ/WRITE_EXTERNAL_STORAGE`、`RECORD_AUDIO`），并结合无障碍服务 `BIND_ACCESSIBILITY_SERVICE`、设备管理 `BIND_DEVICE_ADMIN` 及 2024 年实样中的 `MediaProjection`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（黑产租售分发 × 仿冒外卖/快递/政务与浏览器报错告警页）

* **行为序列与强迫交互**：
  1. **地下论坛商业化租赁**：运营者 `DukeEugene` 与 `ermac` 在地下论坛以“限租 10 人小圈层”的饥饿营销方式出租 `ERMAC` 僵尸网络（1.0 月租 \$3,000，2.0 涨至 \$5,000），提供包含权限分级（admin/user/seo）与日志管理在内的 `ERMVC PVNEL` 控制台，租户按目标地域定制伪装品牌安装包。
  2. **多主题钓鱼落地页诱骗下载**：
     * *波兰外卖配送主题（`ERMAC 2.0`）*：高仿波兰外卖平台 `Bolt Food` 官网界面，在非加密钓鱼域名 `boltfood[.]site` / `bolt-food[.]site` 上复刻官方视觉与下载按钮，向波兰用户投放恶意 APK。
     * *红色浏览器过期恐吓主题（`ERMAC 2.0`）*：弹出全屏高对比度红色警告页，冒充 Chrome 图标伪造 `"%CRITICAL ERROR%"` 与 `"Your browser is out of date"` 报错，附加伪系统路径字符串诱骗点击 `UPDATE` 按钮下载升级包。
     * *快递、政务与系统更新主题（`ERMAC 1.0` & 实样）*：冒充波兰快递 `DPD Mobile`、波兰官方电子政务应用 `mObywatel`、银行、杀毒软件以及 `Google Chrome` / `Google Update` 系统补丁进行侧载传播。
* **真实诱骗原话 / 界面文案**：

> **【地下黑产论坛招租原话（英文原版）】**
> * `ERMAC 1.0`（2021-08-17，`DukeEugene`）：`"Android botnet ERMAC. I will rent a new android botnet with wide functionality to a narrow circle of people (10 people). 3k$ per month. Details in PM."`（Android 僵尸网络 ERMAC。向 10 人小圈层出租具备广泛功能的全新 Android 僵尸网络，月租 3000 美元，详情私信。）
> * `ERMAC 2.0`（2022-03-21）：`"I will rent to a narrow circle of people (10 people) Android botnet ERMAC-2, with wide functionality. Rent 5k$ per month"`（向 10 人小圈层出租功能丰富的 Android 僵尸网络 ERMAC-2，月租 5000 美元。）
>
> **【仿冒 Bolt Food 钓鱼官网文案（波兰语原版）】**
> * `"Nie wychodź z domu - zamawiaj jedzenie przez Bolt Food. Klik. Klik. Omnomnom."`（别出门了——通过 Bolt Food 点餐吧。点一点，点一点，啊呜啊呜。）
>
> **【假冒浏览器严重过期恐吓页文案（英文原版）】**
> * `"%CRITICAL ERROR%"` / `"Your browser is out of date"` / `"UPDATE"` / `"chrome.update.version android.intent.action.main frameworks.android.smart.a OpenGL.AndroidOS.Obad.a"` / `"For browser work correctly Update required"`（%严重错误% 您的浏览器已过时，请点击更新；为保证浏览器正常运行，必须执行更新。）

![阶段 1 实景（报告原图）：地下犯罪论坛公开按月出租 ERMAC 2.0 银行木马（限租 10 人，月费 5,000 美元）](../../../../assets/report_screenshots/p1_perm/cyble-com-2019448ba3_cd1ec574.png)

![阶段 1 实景（报告原图）：左图为仿冒波兰外卖平台 Bolt Food 的钓鱼下载站（boltfood.site），右图为正版官网（food.bolt.eu）](../../../../assets/report_screenshots/p1_perm/cyble-com-2019448ba3_3458d2cb.png)

![阶段 1 实景（报告原图）：ERMAC 2.0 使用的全红背景假冒 Chrome 严重报错升级诱导页面（MalwareHunterTeam 捕获）](../../../../assets/report_screenshots/p1_perm/cyble-com-2019448ba3_a8676fd2.png)

#### 阶段 2：诱导进入与隐匿伪装（加壳脱壳释放 / 多品牌动态变脸）

* **行为序列与强迫交互**：
  1. 受害者从钓鱼站点点击下载并侧载安装恶意 APK（如包名为随机字符 `com.kototomumeci.nacipiyi` 的 `Bolt Food` 伪装包，或 40 字符超长乱码包名的 `Google Update` / `HookAPP` 样本）。
  2. **加壳释载与加密通信初始化**：`ERMAC 2.0` 壳体在运行期从 `assets` 目录释放隐藏 DEX（如 `pqiRsn.json`）并动态加载全部核心类，字符串采用 Base64 + AES-128 加密（`ERMAC 1.0` 使用 Blowfish 加密字符串与 AES-128-CBC 加密 C2 流量）。
  3. **多图标动态变脸隐藏（2024 年实样实证）**：在 `692e7b0f`、`d2b5dd74`、`d5ca7ba7` 等在野实样中，APK 预先注册了 10–12 个 `activity-alias` 桌面入口，根据受害设备已安装的真实应用动态伪装为 `Chrome`、`Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`YouTube`、`Instagram`、`TikTok`、`Telegram` 等主流品牌图标以逃避肉眼排查。
* **真实诱骗原话 / 界面文案**：原文未披露安装器本身的额外文字（侧载后直接进入阶段 3 首屏无障碍阻塞流程）。

#### 阶段 3：端内强迫交互与无障碍权限死循环诱导

* **行为序列与强迫交互**：
  1. **首屏阻塞与系统无障碍页压栈强跳**：安装完成首次冷启动后，木马不展示正常外卖或浏览器界面，而是直接弹窗或利用 `WindowManager` 拉起全屏/底部悬浮的远端/本地 Base64 解密 WebView 页面（在 2024 年实样中常驻顶部通知栏显示 `"HookAPP / Enable Chrome Update Service"`），强迫用户跳转 Android `Accessibility` 设置页开启无障碍服务（`HookAPPService` 或拼写为 `AccesService` 的服务）。
  2. **拒权 2s/3s 死循环重拉与双属性规避**：真机 UTG 实测（`d5ca7ba7`、`692e7b0f`、`d2b5dd74`）显示，当用户点击返回或拒绝授权时，木马通过 Handler 与 `PendingIntent` 每隔 2–3 秒强制重新拉起系统无障碍设置页并叠加底部遮罩指引；同时在无障碍 XML 配置中伪造 `android:isAccessibilityTool="true"`（并在 `692e7b0f` 中叠加 `accessibilityDataSensitive="no"`），试图抹除 Android 13/14 系统对“受限设置”及“可查看敏感数据”的安全警示；部分变体（`d2b5dd74`）更在无障碍开关被点开或处于授权弹窗瞬间借无障碍能力尝试自动点击确认。
  3. **获权后批量自授权与防关闭**：一旦受害者授予无障碍权限，木马立即自动开启 `SYSTEM_ALERT_WINDOW` 悬浮窗权限、自动批准其余 40 余项高危运行时权限，并可执行 `startAdmin` 请求设备管理器权限及监控设置/卸载页面以阻止撤权卸载。
* **真实诱骗原话 / 界面文案**：

> **【2024 年在野实样常驻引导通知与无障碍服务说明原话（英文原版）】**
> * 顶部常驻引导横幅（`692e7b0f` / `d2b5dd74` / `d5ca7ba7` 真机实采）：`"HookAPP"` / `"Enable Chrome Update Service"`（启用 Chrome 更新服务）
> * 无障碍服务详情页误导说明（`android:description`）：`"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已经开启，请先关闭再重新开启。）
> * 系统高危授权终态确认弹窗（`d5ca7ba7` 真机实采）：`"Allow HookAPPService to have full control of your device?"`（允许 `HookAPPService` 完全控制您的设备吗？）

![阶段 3 实景（本机实拍）：Ermac（d5ca7ba7）真机 UTG 复现记录，展示 HookAPP 常驻「Enable Chrome Update Service」通知、异常关闭重开引导文案及系统完全控制授权弹窗](../../../../assets/samples/android/d5ca7ba75cfb_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Ermac（692e7b0f）真机 UTG 复现记录，利用 isAccessibilityTool=true 与 accessibilityDataSensitive=no 双重伪造在系统详情页隐藏敏感警告](../../../../assets/samples/android/692e7b0f657a_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Ermac 深色模式变体（d2b5dd74）真机 UTG 复现记录，展示 HookAPP 通知引流与 HookAPPService 详情页](../../../../assets/samples/android/d2b5dd74b595_utg_storyboard.png)

#### 阶段 4：金融覆盖层注入、短信拦截与账户资金收割

* **行为序列与强迫交互**：
  1. **上传应用清单与按需下发注入载荷**：获取无障碍权限后，木马调用 `getInstallApps` / `downloadingInjections` 向 C2 回传受害设备已安装的全部应用列表；C2 比对内置的 378–467 款目标银行与加密货币钱包清单后，向设备下发加密的 HTML 钓鱼页面（`downloadInjection`），解密后写入本地 SharedPreferences 文件 `setting.xml`。
  2. **前台触发假覆盖层窃取银行卡与钱包凭据**：每当受害者打开目标正版应用（如 Cyble 实测捕获的 `Unocoin` 加密钱包，以及波兰/欧洲/全球多家银行与交易所 App），木马利用无障碍服务感知前台包名切换，触发 `startInject` / `start_inject` 立即在正版界面上方叠加高仿 WebView 登录或银行卡采集表单（如本地实样 `51f9c37c` 内置的 `Enter card details` 卡号采集页）。
  3. **短信验证码劫持与多维度指令控制**：木马通过 `logs` 指令回传采集到的账号、密码、银行卡号及账户列表（`getAccounts`），同时调用 `getSMS`、`sendSms`、`SendSMSALL`、`forwardCall`、`startUssd`、`startAuthenticator2` 拦截 SMS OTP 双因素验证码与 Google Authenticator 令牌，阻断银行异常通知并完成盗刷与加密货币洗劫。
* **真实诱骗原话 / 界面文案**：

> **【本地实样（51f9c37c）内置 WebView 钓鱼覆盖层文案（英文原版）】**
> * 表单标题与输入提示：`"Enter card details"` / `"Card number"` / `"Continue"`（输入银行卡详情 / 卡号 / 继续；配 American Express、Visa、MasterCard、Diners Club、Discover、JCB 卡组织标识）

![阶段 4 实景（本机实拍）：ERMAC 样本（51f9c37c）包内实提 WebView 银行卡信息窃密覆盖层界面](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **C2 指令协议与加密机制（ThreatFabric & Cyble 逆向实证）**：
  * **加壳释放与加密**：`ERMAC 2.0` 主 APK 在 `AndroidManifest.xml` 中仅暴露 Application 子类，运行后自 `assets` 释放隐藏 DEX（`pqiRsn.json`）并用动态 dumps 获取的 Secret Key 与 IV 进行 Base64 + AES-128 解密（`ERMAC 1.0` 使用 Blowfish 字符串加密及 AES-128-CBC 通信加密并在报文头附加编码长度双字）。
  * **核心 C2 指令集**：`downloadingInjections`（上传应用列表拉取注入模块）、`downloadInjection`（接收加密 HTML 钓鱼页存入 `setting.xml`）、`logs`（回传窃取凭据与注入日志）、`registration`、`checkAP`、`updateBotParams`、`startInject`、`startAdmin`、`startAuthenticator2`、`getInstallApps`、`getContacts`、`getSMS`、`sendSms`、`SendSMSALL`、`forwardCall`、`startUssd`、`openUrl`、`clearCash`/`clearCashe`、`getAccounts`/`logAccounts`、`deleteApplication`、`killMe`。
* **4 份本地落盘在野实样字节级特征对比**：
  * **`51f9c37c`（`Google Update` / `ayxzygxgagiqhdnjnfduerzbeh.hme.egybgkeziplb`）**：1 个未加壳 DEX（`1,267,508` 字节），APK 体积 `1,896,652` 字节，采用 40 字符随机乱码包名与泄露的 AOSP 测试证书（`android@android.com`）伪装系统更新；无障碍服务类名带标志性拼写错误 `AccesService` 且标签置空；Manifest 声明 25 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`），DEX 命中 `DexClassLoader` 动态加载并内嵌 15 份 HTML/JS 资产。
  * **`692e7b0f`（`HookAPP` / `com.nisarexubunajo.xaroca`）**：1 个未加壳 DEX（`1,997,300` 字节），Manifest 声明 35 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`）；无障碍 XML 同步声明 `android:isAccessibilityTool="true"` 与 `accessibilityDataSensitive="no"` 以对抗 Android 13/14 受限设置提示，并内建 12 个主流品牌 `activity-alias` 动态切换图标。
  * **`d2b5dd74`（`HookAPP` / `com.zejapizehiyuki.yijoro`）**：1 个未加壳 DEX（`1,992,880` 字节），Manifest 声明 35 项权限；冷启动直接拉起 `ACTION_ACCESSIBILITY_SETTINGS` 并压栈远端 Base64 HTML 引导遮罩，授权阶段自动点击确认开关，且 `android:description` 硬编码 `"If accessibility permission has been on, please turn off then turn on."` 诱导反复切换绑定。
  * **`d5ca7ba7`（`HookAPP` / `com.camavoyaxiwokocu.huvusuwi`）**：1 个未加壳 DEX（`1,997,880` 字节），Manifest 声明 35 项权限（`minSdk=27 -> targetSdk=29`），签名证书 `CN=mogo, O=zegu, US`；运行期由 `zebajima.G` / `mitivucobiza` Base64 解密出 `Chrome Update Service` 全屏 WebView，并包含 11 个 Launcher 入口及手势派发、USSD 呼叫转移、默认短信抢占（`role_sms_default`）、设备锁屏与录屏调用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ERMAC Malware Back In Action: New Threats And Attack Methods - Cyble](https://cyble.com/blog/ermac-back-in-action)
  * [ERMAC - another Cerberus reborn - Threat Fabric](https://www.threatfabric.com/blogs/ermac-another-cerberus-reborn)
* **真实下载样本**：
  * [MalwareBazaar 样本归档 (`51f9c37c`)](https://bazaar.abuse.ch/sample/51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40/) · SHA-256：`51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/ERMAC_51f9c37c3eec_51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/ERMAC_51f9c37c3eec0b6f.apk`
  * [MalwareBazaar 样本归档 (`692e7b0f`)](https://bazaar.abuse.ch/sample/692e7b0f657ac34635e0dcd633f9c73b37d0258457d161ec6dbee26820cb72dd/) · SHA-256：`692e7b0f657ac34635e0dcd633f9c73b37d0258457d161ec6dbee26820cb72dd` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_692e7b0f657ac346.apk`
  * [MalwareBazaar 样本归档 (`d2b5dd74`)](https://bazaar.abuse.ch/sample/d2b5dd74b5950953028cabf5d62c40366b14a2e803fb091500c6b6826f03f95e/) · SHA-256：`d2b5dd74b5950953028cabf5d62c40366b14a2e803fb091500c6b6826f03f95e` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_d2b5dd74b5950953.apk`
  * [MalwareBazaar 样本归档 (`d5ca7ba7`)](https://bazaar.abuse.ch/sample/d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9/) · SHA-256：`d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Ermac_d5ca7ba75cfb_d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ermac_d5ca7ba75cfb8fd7.apk`
