# [事件] RedAlert 2.0 伪装聊天与更新应用覆盖六十余款银行社交界面

* **攻击类型**：Android 移动银行木马 / 高仿登录覆盖层诱导（Overlay Phishing）+ 短信劫持与银行风控来电拦截
* **活跃时间与地区**：2017 年 9 月（ThreatFabric 于 2017 年 9 月 1 日首次公开披露，Twitter DGA 样例覆盖至 2017 年 9 月 18 日） · 欧洲（法国、波兰、德国、西班牙、土耳其、意大利、爱尔兰）、澳大利亚、美国、印度等全球多地 · 公开披露指标：针对 **60 余款**银行与社交应用部署 HTML 登录覆盖层（报告公开列举 **59 个**目标包名及 **18 个**在野样本 SHA-256）
* **涉事软件与样本**：
  * **恶意家族**：`Red Alert 2.0`（客户端与 C2 后台均从零原创编写，非基于过往泄露银行木马源码改写）
  * **伪装应用名称与包名**：
    * `Update Flash Player`（包名 `com.patixof.dxtrix`、`com.acronic`、`com.glsoftwre.fmc`、`com.aox.exsoft`、`com.excellentsft.xss`、`com.kmc.prod`）
    * `Viber`、`WhatsApp`、`Update WhatsApp`、`Update Google Market`、`Android Update`（包名 `com.aox.exsoft`、`com.kmc.prod`）
    * `ebookreader`（包名 `com.clx.rms`）
  * **ThreatFabric 披露样本 SHA-256（共 18 个）**：`a7c9cfa4ad14b0b9f907db0a1bef626327e1348515a4ae61a20387d6ec8fea78`、`bb0c8992c9eb052934c7f341a6b7992f8bb01c078865c4e562fd9b84637c1e1b`、`79424db82573e1d7e60f94489c5ca1992f8d65422dbb8805d65f418d20bbd03a`、`4d74b31907745ba0715d356e7854389830e519f5051878485c4be8779bb55736`、`2dc19f81352e84a45bd7f916afa3353d7f710338494d44802f271e1f3d972aed`、`307f1b6eae57b6475b4436568774f0b23aa370a1a48f3b991af9c9b336733630`、`359341b5b4306ef36343b2ed5625bbbb8c051f2957d268b57be9c84424affd29`、`9eaa3bb33c36626cd13fc94f9de88b0f390ac5219cc04a08ee5961d59bf4946b`、`dc11d9eb2b09c2bf74136b313e752075afb05c2f82d1f5fdd2379e46089eb776`、`58391ca1e3001311efe9fba1c05c15a2b1a7e5026e0f7b642a929a8fed25b187`、`36cbe3344f027c2960f7ac0d661ddbefff631af2da90b5122a65c407d0182b69`、`a5db9e4deadb2f7e075ba8a3beb6d927502b76237afaf0e2c28d00bb01570fae`、`0d0490d2844726314b7569827013d0555af242dd32b7e36ff5e28da3982a4f88`、`3e47f075b9d0b2eb840b8bbd49017ffb743f9973c274ec04b4db209af73300d6`、`05ea7239e4df91e7ffd57fba8cc81751836d03fa7c2c4aa1913739f023b046f0`、`9446a9a13848906ca3040e399fd84bfebf21c40825f7d52a63c7ccccec4659b7`、`3a5ddb598e20ca7dfa79a9682751322a869695c500bdfb0c91c8e2ffb02cd6da`、`b83bd8c755cb7546ef28bac157e51f04257686a045bbf9d64bec7eeb9116fd8a`
  * **本地归档关联实样（Android 透明授权与底层广告 SDK 边界对照样本）**：`Xavier-AdSDK-Boundary` / `Lollipop Launcher`（包名 `com.minfivezz.launcher`，SHA-256 `eed48f54be3778b408f77c5416b3aad2bd3f715c72b574847e57690f847af021`，证书主体 `Minfivez Team, FI`；本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Xavier-AdSDK-Boundary_eed48f54be3778b4.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒热门通讯软件与系统更新潜入非官方分发渠道

* **行为序列与强迫交互**：
  1. 攻击者将 `Red Alert 2.0` 恶意 APK 伪装成高频刚需应用——包括 `WhatsApp`、`Update WhatsApp`、`Viber` 等即时通讯工具，以及 `Update Flash Player`、`Android Update`、`Update Google Market`、`ebookreader` 等系统更新或阅读软件，投放至第三方应用分发渠道诱导用户下载安装。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用上架显示名称（第三方商店诱导安装载体）】**
> * `"Update Flash Player"` / `"Android Update"` / `"Update Google Market"` / `"Update WhatsApp"` / `"WhatsApp"` / `"Viber"` / `"ebookreader"`（更新 Flash 播放器 / Android 系统更新 / 更新 Google 市场 / 更新 WhatsApp / WhatsApp / Viber / 电子书阅读器）

*(注：ThreatFabric 原报告未摘录落地下载页的逐字广告宣传语。)*

#### 阶段 2：安装激活、权限获取与基于 Twitter 的弹性 C2 寻址

* **行为序列与强迫交互**：
  1. 恶意软件运行后，借助 C2 控制指令体系中的 `setAdmin`、`setDefaultSms` 等动作获取设备管理器权限与默认短信应用接管权，同时掌握窗口覆盖、读取短信列表、读取通话记录及读取通讯录等高危能力。
  2. 为防止硬编码主控服务器下线导致僵尸网络失联（首次出现在 Android 银行木马中），当连接硬编码 C2 失败时，木马读取 `strings.xml` 中预置的盐值（salt）与当前系统日期拼接并计算 MD5 哈希，截取前 16 位字符作为特定 Twitter 账号名（例如 2017 年 9 月 18 日对应 `@d8585cf920cb893a`），访问该 Twitter 页面并解析页面内容获取最新 C2 服务器地址。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的具体话术。

#### 阶段 3：监测前台目标应用并注入 60 余款银行/社交高仿登录覆盖层

* **行为序列与强迫交互**：
  1. 与将目标清单硬编码在本地的同类木马不同，Red Alert 2.0 将目标应用列表保存在 C2 服务器端以增加分析难度；在 Android 5.0 及以上版本设备上，木马改用 **Android toolbox**（区别于 Mazar、Exobot、Bankbot 的实现方式）定期查询当前位于前台最顶层的应用包名。
  2. 当受害者打开受监控的 60 余款银行或社交应用之一时（涵盖美国 Chase、Bank of America、Wells Fargo、Capital One、SunTrust；澳大利亚 NAB、CommBank、ANZ、Westpac、Bankwest；德国 Commerzbank、Postbank、Comdirect；法国 Crédit Agricole、BNP Paribas、LCL、La Poste；波兰 mBank、PKO、Pekao；西班牙 CaixaBank、BBVA；土耳其 Akbank、Garanti、Ziraat、VakifBank；印度 SBI、HDFC、ICICI；以及社交平台 Instagram `com.instagram.android` 等），木马立即在原界面上方弹出从 C2 下发的高仿 HTML 登录覆盖层。
  3. 受害者在假登录框输入账号与密码并点击登录后，覆盖层会故意弹出一个错误提示页面以掩饰异常（让受害者误以为输入错误或网络波动），同时后台将窃取的登录凭据直接回传至 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 HTML 覆盖层与假报错页的逐字界面文案。

#### 阶段 4：短信拦截、USSD 交易与屏蔽银行反欺诈核实来电

* **行为序列与强迫交互**：
  1. 获取目标银行登录凭据后，攻击者向受损终端下发 `startSmsInterception`、`setDefaultSms`、`getSmsList` 与 `sendSms` 指令，静默拦截银行发来的短信一次性验证码（OTP），或调用 `sendUssd` 发起非授权 USSD 资金操作，并可通过 `getContactList`、`notify`、`launchApp` 辅助扩展欺诈触达。
  2. 当银行反欺诈风控部门监测到异常登录或可疑转账并致电受害者手机核实交易时，攻击者利用 Red Alert 2.0 新增的**来电屏蔽与记录功能**（指令 `block` 与 `getCallList`）直接拦截并记录来自银行的核实电话，阻断银行与受害者之间的核验通道，从而完成资金盗刷收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Red Alert 2.0 C2 远控指令集（ThreatFabric 逆向披露）**：
  ```java
  a.a = new a("START_SMS_INTERCEPTION", 0, "startSmsInterception");
  a.b = new a("STOP_SMS_INTERCEPTION", 1, "stopSmsInterception");
  a.c = new a("SEND_SMS", 2, "sendSms");
  a.d = new a("SET_DEFAULT_SMS", 3, "setDefaultSms");
  a.e = new a("RESET_DEFAULT_SMS", 4, "resetDefaultSms");
  a.f = new a("GET_SMS_LIST", 5, "getSmsList");
  a.g = new a("GET_CALL_LIST", 6, "getCallList");
  a.h = new a("GET_CONTACT_LIST", 7, "getContactList");
  a.i = new a("SET_ADMIN", 8, "setAdmin");
  a.j = new a("LAUNCH_APP", 9, "launchApp");
  a.k = new a("BLOCK", 10, "block");
  a.l = new a("SEND_USSD", 11, "sendUssd");
  a.m = new a("NOTIFY", 12, "notify");
  a.o = new a[]{a.a, a.b, a.c, a.d, a.e, a.f, a.g, a.h, a.i, a.j, a.k, a.l, a.m};
  ```
* **基于日期加盐 MD5 的 Twitter 备用 C2 机制**：
  * 从 `strings.xml` 读取盐值并与当日日期拼接计算 MD5，取前 16 个字符作为攻击者预先注册的 Twitter 账号名（如 `9/18/2017` 生成 `d8585cf920cb893a`），抓取该页面解析新 C2 地址。
* **覆盖层目标应用清单（ThreatFabric 披露 59 个代表包名）**：
  * 欧美及澳印银行与社交代表包名：`com.chase.sig.android`、`com.infonow.bofa`、`com.wf.wellsfargomobile`、`com.konylabs.capitalone`、`com.suntrust.mobilebanking`、`com.commbank.netbank`、`au.com.nab.mobile`、`com.anz.android.gomoney`、`org.stgeorge.bankorg.westpac.bank`、`de.commerzbanking.mobil`、`de.postbank.finanzassistent`、`de.comdirect.android`、`fr.creditagricole.androidapp`、`net.bnpparibas.mescomptes`、`fr.banquepopulaire.cyberplus`、`pl.mbank`、`pl.ipko.mobile`、`eu.eleader.mobilebanking.pekao`、`es.lacaixa.mobile.android.newwapicon`、`com.bbva.bbvacontigo`、`com.akbank.android.apps.akbank_direkt`、`com.garanti.cepsubesi`、`com.ziraat.ziraatmobil`、`com.vakifbank.mobile`、`com.sbi.SBIFreedomPlus`、`com.snapwork.hdfc`、`com.csam.icici.bank.imobile`、`aib.ibank.android`、`com.bankofireland.mobilebanking`、`com.instagram.android` 等。
* **关联挂载本地 Android 实样对照（`Xavier-AdSDK-Boundary` / `Lollipop Launcher`）**：
  * **样本标识**：包名 `com.minfivezz.launcher`（显示名 `Lollipop Launcher`），SHA-256 `eed48f54be3778b408f77c5416b3aad2bd3f715c72b574847e57690f847af021`，签名主体 `Minfivez Team, FI`，未加壳单 DEX（6,871,452 字节），Manifest 声明 35 项权限，命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 及 `dynamic_dex_loader` / `webview_js_interface`（内嵌 4 份 HTML/JS 资产）。
  * **实测交互边界**：真机运行流转显示该样本虽内嵌 `Xavier` 广告 SDK 与动态加载能力，但其权限请求与设置引导（`ReviewPermissionsAct`、`LauncherSetting`、`CommonPrefActivity`）仅提供透明功能开关与常规允许/取消按钮，不存在伪造品牌遮罩或拒权死循环。

![关联实样实景（本机实拍）：关联挂载本地样本 Lollipop Launcher（eed48f54be37）透明权限授权与设置界面 8 步实测流转图](../../assets/samples/android/eed48f54be37_utg_storyboard.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Android trojan targeting over 60 banks and social apps - ThreatFabric](https://www.threatfabric.com/blogs/new_android_trojan_targeting_over_60_banks_and_social_apps)
* **真实下载样本**：
  * 关联挂载本地实样（`Xavier-AdSDK-Boundary` / `Lollipop Launcher`）：SHA-256 `eed48f54be3778b408f77c5416b3aad2bd3f715c72b574847e57690f847af021` | 本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Xavier-AdSDK-Boundary_eed48f54be3778b4.apk`
