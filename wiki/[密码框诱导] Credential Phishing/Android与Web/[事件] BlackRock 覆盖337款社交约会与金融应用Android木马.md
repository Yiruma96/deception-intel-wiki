# [事件] BlackRock 覆盖337款社交约会与金融应用Android木马

* **攻击类型**：Android 银行木马（Banking Trojan） / 无障碍服务权限诱导、工作资料提权与跨应用 WebView 覆盖层凭证及银行卡窃取
* **活跃时间与地区**：2020 年 5 月首次被 ThreatFabric 捕获（基于 2019 年 5 月作者公开泄露的 Xerxes / LokiBot 源码演化），2020 年 7 月 1 日正式披露；在野变种（含同系演进样本）活跃跨越 2019–2024 年 · 波及欧美、澳大利亚、加拿大、德国、波兰、西班牙、英国、土耳其、俄罗斯及全球多国；目标清单覆盖 **337 款** 唯一应用（包含 **226 款** 金融/电商/邮件凭证窃取目标与 **111 款** 社交/通信/约会类信用卡窃取目标）。
* **涉事软件与样本**：
  * **伪装应用与无障碍服务名**：主推活动多伪装为 `Google Update`；在野实样亦见伪装为 `Install`、`Flash Player`，同系前代 Anubis 样本伪装 `Uber App` 并将无障碍服务名微调为 `Google Start Protect`。
  * **ThreatFabric 披露样本（包名 / SHA-256）**：
    * `ayxzygxgagiqhdnjnfduerzbeh.hme.egybgkeziplb`（`Google Update`）：`51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40`
    * `cmbmpqod.bfrtuduawoyhr.mlmrncmjbdecuc`（`Google Update`）：`6fa4baef8a811f429cee4b383d7a4776b7b363b62551c8d8e0f93bad33adefbd`
    * `fpjwhqsl.dzpycoeasyhs.cwnporwocambskrxcxiug`（`Google Update`）：`7d34aaf84754fb247507681bcd821f9533f24c6d78aa6779a11f4d789d4822ee`
    * `onpekpikylb.bcgdhxgzwd.dzlecjglpigjuc`（`Google Update`）：`81fda9ff99aec1b6f7b328652e330d304fb18ee74e0dbd0b759acb24e7523d8c`
    * `ezmjhdiumgiyhfjdp.bjucshsqxhkigwyqqma.gqncehdcknrtcekingi`（`Google Update`）：`fbaf785edfafa583ea61884d88f507a27154892a394e27d81102f79fe7eb5b8f`
  * **关联本地核验样本与签名**：
    * `BlackRock`（`onpekpikylb.bcgdhxgzwd.dzlecjglpigjuc` / `Google Update`）：`81fda9ff99aec1b6f7b328652e330d304fb18ee74e0dbd0b759acb24e7523d8c` ｜ 总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BlackRock_81fda9ff99aec1b6.apk`
    * `BlackRock`（`leg.tilt.rocket` / `Install`，签名：`CN=Android, OU=Android, O=Android, email=android@android.com`）：`cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051` ｜ 总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BlackRock_cb3bc74583a9_cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BlackRock_cb3bc74583a9db08.apk`
    * `BlackRock`（`artwork.differ.kitchen` / `Flash Player`）：`a25bf4bdb2ed9872456af0057eb21ce31fd03d680d63a9da469519060b4814bc` ｜ 总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BlackRock_a25bf4bdb2ed9872.apk`
    * 同系参照 `Anubis`（`cihomy.iatfxismdobcaqqg.yikltdmmxgizz` / `Uber App` / 无障碍名 `Google Start Protect`，签名：`CN=ryrl, O=lbfvx, C=US`）：`88eb93c07cfbf33ae0535f4500c43fa0ec58375ba7b6329283c71e47ecc555b3` ｜ 总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Anubis_88eb93c07cfbf33a.apk`
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`（`canRetrieveWindowContent=true`）、`BIND_DEVICE_ADMIN`（及 `PROVISION_MANAGED_PROFILE` 工作资料提权）、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`PACKAGE_USAGE_STATS`、`MediaProjection`（Anubis 对比样）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒系统更新/常用应用分发与桌面图标隐匿

* **行为序列与强迫交互**：
  1. 攻击者借新冠疫情期间在线社交激增的背景，通过第三方网站将恶意 APK 伪装为 `Google Update`（亦有变种伪装为 `Install` 或 `Flash Player`）诱导用户侧载安装。
  2. 恶意应用首次启动后立即从应用抽屉隐藏自身桌面图标，消除显性入口，随后直接跳转至 Android 系统无障碍设置页（`ACTION_ACCESSIBILITY_SETTINGS`）。
* **真实诱骗原话 / 界面文案**：原文未披露分发落地页具体广告文案；应用名与无障碍条目直接冒用 `"Google Update"`（或 `"Flash Player"` / `"Install"`），同系 Anubis 样本将无障碍条目名微调一词伪装为 `"Google Start Protect"`。

#### 阶段 2：空白描述无障碍诱权、自授权限与防卸载闭环

* **行为序列与强迫交互**：
  1. 在系统无障碍列表页中，样本以居中 Toast 提示诱导受害者点击开启名为 `Google Update` 的无障碍服务；由于服务配置刻意省略 `android:description`，详情页仅显示 `No description provided.`（不披露任何权限用途）。同系 Anubis 样本则采用每 700ms 强制重跳机制锁死无障碍设置页面。
  2. 一旦用户开启无障碍服务，木马立即自动为自身授予其余高危权限（含读取/收发短信、联系人等），并通过 `Admin` 组件或调用 `PROVISION_MANAGED_PROFILE` 创建 Android 受管工作资料（Work Profile）以获取设备管理权限、阻止卸载。
  3. 当受害者尝试打开 Avast、AVG、BitDefender、ESET、Symantec、TrendMicro、Kaspersky、McAfee、Avira 等杀毒软件或 TotalCommander、SD Maid、Superb Cleaner 等清理工具时，木马通过无障碍事件识别并立即将设备强制跳转回桌面（HOME）。
* **真实诱骗原话 / 界面文案**：

> **【无障碍设置页引导 Toast 原话】**
> * `"Enable Google Update"`（直译：「启用 Google Update」）

![阶段 2 实景（报告原图）：ThreatFabric 披露的 BlackRock 仿冒 Google Update 在无障碍列表页弹出 Enable Google Update 提示及缺少用途说明的权限确认弹窗](../../assets/report_screenshots/p2_cred/www-threatfabric-com-cea215751b_0f85b6e1.png)

![阶段 2 实景（本机实拍）：BlackRock 样本（81fda9ff99ae）在真机无障碍列表呈现的 Google Update 条目](../../assets/samples/android/81fda9ff99ae_raw_frame.png)

![阶段 2 实景（本机实拍）：BlackRock 样本（cb3bc74583a9）在真机无障碍列表呈现的 Install 条目](../../assets/samples/android/cb3bc74583a9_emu_step1.png)

![阶段 2 实景（本机实拍）：BlackRock 样本（a25bf4bdb2ed）在真机无障碍列表呈现的 Flash Player 条目](../../assets/samples/android/a25bf4bdb2ed_raw_frame.png)

![阶段 2 实景（本机实拍）：同系 Anubis 样本（88eb93c07cfb）将 Play 替换为 Start 的仿冒 Google Start Protect 条目](../../assets/samples/android/88eb93c07cfb_emu_step1.png)

#### 阶段 3：跨 337 款金融与社交约会应用瞬时 WebView 覆盖诱骗

* **行为序列与强迫交互**：
  1. `AccesService` 以极短超时（本地实样 `81fda9ff` 为 `notificationTimeout=50ms`）持续监听 `typeWindowStateChanged` / `typeWindowContentChanged` 前台窗口切换。
  2. 与传统仅盯网银的木马不同，BlackRock 内置 **226 款凭证窃取目标**（覆盖欧洲、澳大利亚、美加等多国银行、PayPal、TransferWise、加密货币钱包及德国汽车交易、波兰电商、主流邮箱客户端）及 **111 款信用卡窃取目标**（涵盖 WhatsApp、Telegram、Facebook、Instagram、Twitter、TikTok、Snapchat、Tinder、Grindr、Badoo 等社交、即时通信与约会应用）。
  3. 当目标应用切至前台时，木马立即拉起设置了 `excludeFromRecents=true`、`launchMode=singleTask` 且 `android:label=""` 的隐藏容器 Activity（`Inject` 或 `InjectCC`），加载按包名下载或本地预置的 `file:///.../index.html` 全屏 WebView 覆盖层：面向网银/电商展示高仿登录框骗取账号密码，面向社交/约会应用弹出通用信用卡收集框（以及 `Verified by Visa` 3DS 验证密码框）诱导绑卡验证。
* **真实诱骗原话 / 界面文案**：

> **【本地实样内嵌银行卡与网银覆盖模板文案】**
> * 实样 `cb3bc745` 内置俄语储蓄银行模板：`"СБЕРБАНК"` / `"Сформировано в Сбербанк Онлайн"`（直译：「俄罗斯联邦储蓄银行」/「于 Sberbank Online 生成」）
> * 实样 `81fda9ff` 内置 `assets/android/index.html` 与 `js/cards.i18n.js` 多语种信用卡及 `"Verified by Visa"` 3DS 密码采集表单（要求填写卡号、有效期、CVC、持卡人姓名、生日、地址、邮编、手机号及 3DS 验证密码）。

![阶段 3 实景（本机实拍）：BlackRock 样本（cb3bc74583a9）包内提取的高仿 СБЕРБАНК 银行 HTML 覆盖资产](../../assets/samples/android/cb3bc74583a9_apk_webview_overlay.png)

#### 阶段 4：SMS 劫持、键盘记录、通知屏蔽与 C2 远控收割

* **行为序列与强迫交互**：
  1. 借助无障碍键盘记录（`StartKeyLogs`）持续记录目标应用屏幕文本，并通过 `StartPush` / `Start_clean_Push` 窃取同时直接消除系统通知栏消息，隐藏银行动账或风控提醒。
  2. 通过 `Change_SMS_Manager`（每 30 秒轮询直至成功）将木马设为默认短信管理器，配合 `Download_SMS`、`Send_SMS`、`Flood_SMS`、`Spam_on_contacts` 拦截银行 OTP 短信验证码并群发扩散。
  3. 配合 `Hide_Screen_Lock`（将屏幕锁定在 HOME 界面）与设备管理/调零屏幕亮度能力（本地实样 `cb3bc745` 检出 `screen_brightness_zero` 与 `device_admin_reset_pwd`）实施静默黑屏操作与持久化控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **工作资料提权与本地 WebView 覆盖机制（ThreatFabric 逆向代码核心结构）**：
  * **Work Profile 提权（`createProfile`）**：通过 `Intent("android.app.action.PROVISION_MANAGED_PROFILE")` 携带 `PROVISIONING_DEVICE_ADMIN_COMPONENT_NAME`（指向 `Admins.class`）创建受管企业资料以获取管理员权限。
  * **本地 HTML 覆盖注入（`Inject`）**：在 `onStart()` 中标记 `SharedPreferences("injActive", true)`，通过 `WebView` 启用 JavaScript 并注册 `"Android"` JS 桥接接口（`addJavascriptInterface(new JSInterface(this, packageName), "Android")`），加载私有目录下的 `file:///<filesDir>/<packageName>/index.html`。
* **本地在野 APK 静态与动态核验指纹**：
  * **共享家族基因（`AccesService` 拼写特征）**：`cb3bc745`（`leg.tilt.rocket`）与 `81fda9ff`（`onpekpikylb.bcgdhxgzwd.dzlecjglpigjuc`）均保留 `LokiBot / Xerxes / ERMAC` 演化谱系标志性的无障碍类名拼写 `AccesService`（如 `north.snap.AccesService`）。
  * **隐身覆盖层清单配置**：`81fda9ff` 与 `a25bf4bd` 均将 `Inject`、`InjectCC`、`Permission`、`Admin`、`Systems` 的 `android:label` 置为空字符串 `""`，叠加 `excludeFromRecents="true"` 与 `singleTask` 防止在最近任务列表暴露钓鱼窗口；`accessibility_service_config.xml` 刻意省略 `android:description`。
  * **载荷与证书特征**：`cb3bc745` 使用泄露的 AOSP 测试公钥（`CN=Android, OU=Android, O=Android`），声明 28 项权限、含 15 份内嵌 HTML/JS 资产，DEX 明文检出 `device_admin_reset_pwd` 与 `screen_brightness_zero`；`81fda9ff` 将 `assets/android/index.html`、`settings.xml` 与 `js/cards.i18n.js` 离线固化于包内并设置 `android:debuggable=true`；`a25bf4bd` 声明 29 项权限并内嵌 15 份 HTML/JS 资产（含俄语银行模板）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BlackRock: The Trojan That Wanted to Get Them All - ThreatFabric](https://www.threatfabric.com/blogs/blackrock_the_trojan_that_wanted_to_get_them_all)
* **真实下载样本**：
  * BlackRock（`Google Update`）：SHA-256 `81fda9ff99aec1b6f7b328652e330d304fb18ee74e0dbd0b759acb24e7523d8c` ｜ 本地总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BlackRock_81fda9ff99aec1b6.apk`
  * BlackRock（`Install`）：SHA-256 `cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051` ｜ 本地总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/BlackRock_cb3bc74583a9_cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BlackRock_cb3bc74583a9db08.apk`
  * BlackRock（`Flash Player`）：SHA-256 `a25bf4bdb2ed9872456af0057eb21ce31fd03d680d63a9da469519060b4814bc` ｜ 本地总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BlackRock_a25bf4bdb2ed9872.apk`
  * Anubis（`Google Start Protect` 同系参照）：SHA-256 `88eb93c07cfbf33ae0535f4500c43fa0ec58375ba7b6329283c71e47ecc555b3` ｜ 本地总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Anubis_88eb93c07cfbf33a.apk`
