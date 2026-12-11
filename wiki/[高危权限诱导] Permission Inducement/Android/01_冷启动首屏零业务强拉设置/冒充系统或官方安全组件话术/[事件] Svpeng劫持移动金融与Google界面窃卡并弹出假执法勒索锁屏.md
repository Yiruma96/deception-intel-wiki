# [事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏

* **攻击类型**：密码框诱导 / 移动银行木马与勒索锁屏（恶意广告分片投毒、假 Flash/应用侧载、无障碍服务权限劫持与击键/截屏窃密、Google 与网银 WebView 覆盖层窃卡、设备管理器锁机防卸载及早期勒索锁屏）
* **活跃时间与地区**：2013年起活跃（2016年11月卡巴斯基披露 `Svpeng.q` 通过 Google AdSense 感染 **318,000** 名 Android 用户；2017年7月中旬发现 `Svpeng.ae` 变种，一周内波及 **23 个国家**：俄罗斯 29%、德国 27%、土耳其 15%、波兰 6%、法国 3% 等；2019年在野变种持续伪装俄语分类平台与 Flash 播放器投放）
* **涉事软件与样本**：
  * **恶意家族**：`Svpeng`（`Trojan-Banker.AndroidOS.Svpeng.ae` / `Trojan.Banker.Androidos.Svpeng.Q`）
  * **伪装载体与文件名**：`Adobe Flash Player`、`Android_update_6.apk`、`Instagram.apk`、`Авито` / `Avito`（俄罗斯分类信息平台）；无障碍服务列表项冒名为 `Google Play` 或塞入 Google 服务条款全文
  * **受攻击目标应用**：Google 应用（窃取信用卡信息）、PayPal、eBay、非金融奖励应用 Speedway，以及多国移动网银应用（C2 配置覆盖英国 14 款、德国 10 款、土耳其 9 款、澳大利亚 9 款、法国 8 款、波兰 7 款、新加坡 6 款）；同时屏蔽多款主流移动端杀毒软件进程
  * **报告披露哈希**：MD5 `F536BC5B79C16E9A84546C2049E810E1`（`Svpeng.ae`）
  * **本地已核验在野样本**：
    * `Adobe Flash Player` / 包名 `yzl.nctvmzbwcbmjrzxpfibmjvptielpyasykfpprzz.rhiefdziwmvbmueyvbfcbbmehxbtzcutjjgmb` / SHA-256 `74cd5726209dee35f7284f27d08aa6265a54e7b338996db26f30140f92156494` / 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_74cd5726209dee35.apk`
    * `Авито` / 包名 `com.seoadvice.swentoday` / SHA-256 `0c4ec6b4a8e9674bf7af120b767477fdc460753eda860a73b270d08ff9b0c841` / 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_0c4ec6b4a8e9674b.apk`
    * `Avito` / 包名 `com.ufotosoft.justshot` / SHA-256 `4b48e4268b0befdfa3ce11c258d2fdd54096256312b3e31cc217994c30b8d123` / 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_4b48e4268b0befdf.apk`
    * `Авито`（劫持游戏包名 `com.nanohead.fort.last.world.war.bestActionGame`） / SHA-256 `3317fae9ed06922a5508689237f44fe3dfb56150b6f8c015fba5deb8525b5fab` / 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_3317fae9ed06922a.apk`
  * **高危权限与系统能力**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、默认短信应用接管、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`WRITE_SETTINGS`、`MediaProjection`、`PACKAGE_USAGE_STATS`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意广告分片投毒与假应用侧载

* **行为序列与强迫交互**：
  1. **恶意广告（Malvertising）投毒（`Svpeng.q`，2016年）**：攻击者向 Google AdSense 广告网络投放恶意横幅广告；页面内置混淆脚本仅针对带触摸屏且使用 Chrome 浏览器的 Android 手机与平板触发，利用浏览器分片下载特性静默下载安装包以绕过 Chrome 对危险 APK 的安全下载警告（Google 在卡巴斯基通报后已修补该漏洞），并诱导用户点击安装。
  2. **假 Flash / 仿生活平台网站分发（`Svpeng.ae` 及 2019 变种）**：通过恶意网站将木马伪装为 `Adobe Flash Player`、`Android_update_6.apk`、`Instagram.apk` 或俄罗斯分类信息平台 `Авито`（`Avito`）诱骗侧载。
  3. **语言环境规避与旧版权限打包**：`Svpeng.ae` 启动后先检查系统语言（若为俄语则不执行恶意载荷以规避本土执法追踪）；本地实样则先以兼容旧版系统权限页（`ReviewPermissionsActivity`）一次性索要短信、联系人、通话记录、电话与存储权限，随后立即调用 `setComponentEnabledSetting` 隐藏桌面图标。
* **真实诱骗原话 / 界面文案**：

> **【本地实样系统旧版兼容与打包索权界面文本】**
> * 打包索权页标题（`74cd5726` 实样）：`"Choose what to allow Adobe Flash Player to access"`（“选择允许 Adobe Flash Player 访问的内容”）——列出 `Call logs`、`Contacts`、`Files and media`、`Phone`、`SMS`，诱导点击 `"Continue"`（“继续”）。
> * 打包索权页标题（`0c4ec6b4` / `4b48e426` 实样）：`"Choose what to allow Авито to access"` / `"Choose what to allow Avito to access"`，列出 `SMS`、`Contacts`、`Phone`。

![阶段 1 实景（本机实拍）：Adobe Flash Player 伪装样本启动后通过旧版权限页一次性打包索要通话记录、联系人、文件、电话与短信权限](../../../../assets/samples/android/74cd5726209d_raw_frame.png)

#### 阶段 2：端内强迫重跳无障碍设置与文本洪水/冒名诱导

* **行为序列与强迫交互**：
  1. **路径 A（2017 `Svpeng.ae` / `74cd5726` 实样 · Google 服务条款全文洪水挤出 + 200ms 暴力重跳）**：应用全程不自建引导页，隐藏图标后后台启动 `200ms` 节拍定时器，反复调用 `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` 将用户强行拉入系统无障碍列表；同时将长达 **2,200 余字符** 的 Google 服务条款英文全文塞入无障碍服务的 `android:label` 与 `android:description`，在「已下载的应用」列表中借 Google 官方条款淹没真实应用身份并将安全警告挤出视野；真机实测按 Back 拒绝后，`200ms` 定时器在 `+2.0s` 内立即再次重拉起无障碍设置页（`RELAUNCHED_A11Y_SETTINGS`）。
  2. **路径 B（2019 `Авито` 系列实样 · 冒名 `Google Play` + 10 秒俄语安全承诺 Toast 死循环）**：系统无障碍列表中的恶意服务直接硬编码显示名为 `Google Play` 且留空 `android:description`；入口权限门弹出长达 10 秒的俄语 Toast 气泡，谎称应用已安全通过检查、必须开启 `Google Play` 服务方可运行，并在 `onActivityResult` 检测未授权时无限重拉起无障碍设置页形成死循环。
* **真实诱骗原话 / 界面文案**：

> **【实测样本 `74cd5726` 盗用 Google 服务条款全文洪水原话（截取首段）】**
> * `"The Services are provided by Google Inc. (“Google”), located at 1600 Amphitheatre Parkway, Mountain View, CA 94043, United States. By using our Services, you are agreeing to these terms: Our Services are very diverse, so sometimes additional terms or product requirements (including age requirements) may apply... Don’t misuse our Services... Using our Services does not give you ownership of any intellectual property rights in our Services..."`（横跨 8 个自然段逾 2,200 字符，同时占据系统无障碍列表标题与详情描述）
>
> **【实测样本 `0c4ec6b4` / `4b48e426` / `3317fae9` 俄语 Toast 诱导原话】**
> * `"Для работы приложения требуется включенный: Google Play — найдите его в этом меню и включите!"`（“应用运行需要开启：Google Play — 请在此菜单中找到它并启用！”）
> * `"Приложение проверено и является полностью безопасным! Выполнить запуск?"`（“该应用已通过检查，完全安全！是否执行启动？”）

![阶段 2 实景（本机实拍）：74cd5726 样本在系统无障碍列表混入 2200 余字 Google 服务条款全文并触发拒权后重拉设置页](../../../../assets/samples/android/74cd5726209d_utg_storyboard.png)

![阶段 2 实景（本机实拍）：0c4ec6b4 样本伪装 Авито 索取基础权限后，在无障碍设置页冒名 Google Play 请求完全控制设备并拒权死循环重跳](../../../../assets/samples/android/0c4ec6b4a8e9_utg_storyboard.png)

#### 阶段 3：静默扩权、击键截屏窃密与 Google/网银覆盖层窃卡

* **行为序列与强迫交互**：
  1. **无障碍自动点权接管**：一旦受害者开启无障碍服务，`Svpeng.ae` 无需用户交互即自动点击系统确认弹窗，为自身授予 **设备管理器（Device Administrator）** 权限、悬浮窗绘制权限（Draw over other apps）、**默认短信应用（Default SMS app）** 资格，以及收发短信、拨打电话、读取联系人等动态权限。
  2. **击键 UI 读取与全键盘截屏**：借助无障碍服务实时读取其他应用的界面控件名与用户输入文本，支持标准 Android 键盘与多款第三方键盘，在用户每次按键时截取屏幕快照并上传至 C2 服务器。
  3. **银行与 Google 应用 HTML 覆盖层窃密**：针对禁止截屏的银行应用，木马利用无障碍服务监测当前前台包名，触发后立即从 C2 解密配置文件加载钓鱼 URL，在目标应用上方叠加高仿 WebView 钓鱼窗口；既覆盖 Google 应用以窃取信用卡号与卡片详情，也针对 PayPal、eBay、Speedway 奖励应用及英国、德国、土耳其、澳大利亚、法国、波兰、新加坡等国数十款银行应用弹出对应登录/卡密覆盖层。
* **真实诱骗原话 / 界面文案**：原文与本地实样均未披露具体某家目标银行覆盖层或 Google 绑卡钓鱼页的逐字文本（卡巴斯基报告指明其配置包含 Google 应用窃卡页以及 PayPal、eBay、Speedway 与 7 个国家共计 63 款银行应用的钓鱼 URL）。

#### 阶段 4：防卸载锁死、杀毒软件阻断与勒索锁屏收割

* **行为序列与强迫交互**：
  1. **杀毒拦截与短信劫持**：木马主动终止多款流行安全软件进程，并按 C2 指令批量收集联系人、已安装应用列表、通话记录及全部短信，拦截后续银行回访或一次性验证码短信（支持发送短信、打开指定 URL）。
  2. **防撤权与防卸载对抗**：依托无障碍服务与设备管理器权限，木马实时拦截用户撤销设备管理器权限的一切操作（甚至一并阻断其他任意应用添加或移除设备管理器的操作），彻底封堵普通卸载渠道。
  3. **假执法勒索锁屏（早期 Svpeng 家族核心能力）**：卡巴斯基报告指出，Svpeng 家族自 2013 年起即首创结合覆盖层窃密与锁屏勒索——部分变种会弹出全屏锁屏界面封锁设备操作并索要赎金，直至受害者付款。
* **真实诱骗原话 / 界面文案**：原始报告未提供假执法勒索锁屏界面的逐字原文或截图。

---

### 真实样本静态逆向与代码对抗特征

* **报告披露核心机制（Kaspersky Securelist）**：
  * `Svpeng.ae`（MD5：`F536BC5B79C16E9A84546C2049E810E1`）通过无障碍服务同时实现：① 静默自动点击授权设备管理器与默认短信应用；② 每次按键触发截屏回传与 UI 文本抓取；③ 检测前台包名并由解密后的 C2 配置文件拉取对应钓鱼 URL 渲染覆盖层；④ 屏蔽设备管理器管理界面以反卸载。
* **本地实样深度逆向特征（全未加壳单 DEX，明文可读）**：
  * **超长法务条款洪水与系统框伪装（`74cd5726209dee35...`）**：
    * 81 字符随机包名 `yzl.nctvmzbwcbmjrzxpfibmjvptielpyasykfpprzz.rhiefdziwmvbmueyvbfcbbmehxbtzcutjjgmb`，`sharedUserId="android.uid.guest"`，`targetSdk=22`。
    * `android:label` 与 `android:description` 共用 `@string/accessibility_service_description`（2,200+ 字符 Google 服务条款英文全文）。
    * Activity 标题伪装 Android 框架内部类名：`android.app.ServiceProvider`、`android.app.DialogWindow`、`android.app.DialogActivityX`，设 `excludeFromRecents + noHistory`；冷启动调用 `setComponentEnabledSetting` 隐藏桌面图标后以 **200ms 定时器** 循环调用 `startActivity(ACTION_ACCESSIBILITY_SETTINGS)`。
  * **冒名 `Google Play` 与 `onActivityResult` 死循环（`0c4ec6b4` / `4b48e426` / `3317fae9`）**：
    * 桌面显示 `Авито` / `Avito`，无障碍服务分别注册为 `com.idoing.linefirefree.cqnj67u8hc1`（`0c4ec6b4`）或 `com.dubocf.skyrusher.vbutkamd9xn`（`3317fae9`），显示名均硬编码为 `Google Play` 且缺失 `android:description`；`4b48e426` 与 `3317fae9` 的 `accessibility-service` 配置残留模板值 `settingsActivity="com.example.root.myapplication.MainActivity"`。
    * `0c4ec6b4` 字符串资源锚点：`res/values/strings.xml` 含 `yvndrmuf=Google Play`、`zscgtqby=Авито`；核心类路径锚点包括 `bubbleshooter.orig.jlncg46bksq.gizjsbfmvx / esanfvgp / oadkzhln` 与 `com.seoadvice.swentoday.n0m2ouh1fnl.hgyetujraz`。
    * 三款样本均无自建引导页，冷启动仅抛 10 秒俄语 Toast 后直跳无障碍设置，并在 `onActivityResult` 检测未授权时无限重跳（真机实测均录得 `RELAUNCHED_A11Y_SETTINGS`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [A new era in mobile banking Trojans - Kaspersky Securelist](https://securelist.com/a-new-era-in-mobile-banking-trojans/79198)
  * [Svpeng.q Trojan infects Android devices from Google AdSense - Kaspersky](https://www.kaspersky.com/blog/advertising-svpeng/13423)
* **真实下载样本**：
  * `Svpeng`（`Adobe Flash Player` / `74cd5726`）：SHA-256: `74cd5726209dee35f7284f27d08aa6265a54e7b338996db26f30140f92156494` ｜ 本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_74cd5726209dee35.apk`
  * `Svpeng`（`Авито` / `0c4ec6b4`）：SHA-256: `0c4ec6b4a8e9674bf7af120b767477fdc460753eda860a73b270d08ff9b0c841` ｜ 本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_0c4ec6b4a8e9674b.apk`
  * `Svpeng`（`Avito` / `4b48e426`）：SHA-256: `4b48e4268b0befdfa3ce11c258d2fdd54096256312b3e31cc217994c30b8d123` ｜ 本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_4b48e4268b0befdf.apk`
  * `Svpeng`（`Авито` / `3317fae9`）：SHA-256: `3317fae9ed06922a5508689237f44fe3dfb56150b6f8c015fba5deb8525b5fab` ｜ 本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_3317fae9ed06922a.apk`
