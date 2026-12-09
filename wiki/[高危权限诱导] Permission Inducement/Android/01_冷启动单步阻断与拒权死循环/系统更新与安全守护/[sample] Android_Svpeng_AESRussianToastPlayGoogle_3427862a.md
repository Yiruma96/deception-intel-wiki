# [sample] Android_Svpeng_AESRussianToastPlayGoogle_3427862a（Svpeng 假冒 Avito 与 Play Google 的 AES 加密俄语 Toast 死循环逼权网银木马实样剖析）

* **攻击类型**：密码框诱导 · Android 俄语区银行木马（AES 加密引导 Toast 文本 + `startActivityForResult` 拒权死循环逼取无障碍、设备管理员与默认短信权限，并注入高仿俄语网银登录覆盖层）
* **活跃时间与地区**：2019 年样本（`MalRadar` 样本池收录，原始研究关联 Zimperium 威胁分析报告） · 面向俄语区移动电商及网银用户 · 单包实样体积 `272,652` 字节（1 个未加壳 DEX，体积 `535,448` 字节）
* **涉事软件与样本**：
  * **伪装标识与包名**：桌面显示名 `Avito`（借用俄罗斯电商品牌名，`@string/fsnxjilc`），系统无障碍列表服务名倒序伪装为 `Play Google`（`@string/nqcuynih`） · 主包名借用游戏商 `com.ketchapp.sky` · `targetSdk=19`
  * **所属恶意家族**：`Svpeng`
  * **内部混杂包名与关键类**：`com.edujoy.Word_Search.nb58j73fo6q`（无障碍服务）、`com.edujoy.Word_Search.nrde1lkns23`（广播接收器）、`com.IntellectPA.unstcek.covtg2yqbnl`（后台拉起服务）、`com.ketchapp.sky.ft1oqa6yj5e`（静默引导 Activity）、`com.aardman.cityrush.pij6n8cwyt1`（AES 解密类）、`com.dubaduba.picsCollage.editor.photo.collage.grid.maker.effect.ldwab3cmnpl`（获权后假配置页 Activity）、`com.hotheadgames.google.free.valor`
  * **签名证书 Subject**：`Common Name: Sueann Selden, Organizational Unit: Sueann Selden, Organization: Sueann Selden, Locality: Ub, State/Province: Ub, Country: MD`
  * **权限与能力配置**：Manifest 声明 `16`–`19` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；无障碍服务 `nb58j73fo6q` 声明 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`（全局通配监听）
  * **样本哈希**：SHA-256 `3427862a88b3feb9a64bbfff087e519bcd9eca87f04fb4f70f715b12080c71b5`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_3427862a88b3feb9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：后台/开机广播静默拉起与基础权限审阅

* **行为序列与强迫交互**：
  1. 样本桌面名伪装为俄罗斯电商平台 `Avito`，主引导 Activity `com.ketchapp.sky.ft1oqa6yj5e` 无 launcher 图标，且配置 `noHistory=true` 与 `excludeFromRecents` 隐藏界面踪迹。
  2. 木马通过后台服务 `com.IntellectPA.unstcek.covtg2yqbnl$1#run` 以及 `BOOT_COMPLETED`、`USER_PRESENT`、`SMS_RECEIVED` 广播接收器 `nrde1lkns23` 触发拉起，进入 `ft1oqa6yj5e#dnxnvogy` 权限判定链；因 `targetSdk=19`，在高版本 Android 运行时先触发系统权限审阅页列出 `SMS`、`Contacts`、`Phone` 权限，随后依次检查无障碍、默认短信应用、设备管理员与悬浮窗权限。
* **真实诱骗原话 / 界面文案**：本阶段应用自身未弹出自绘诱骗话术，仅在系统权限页呈现伪装应用名 `"Avito"`。

![阶段 1 实景（本机实拍）：Svpeng（Avito）启动时系统运行时权限审阅页（画面实景：白底界面顶部显示应用图标与标题“Choose what to allow Avito to access”，下方列出 SMS、Contacts、Phone 三个已默认开启的开关项，右下角提供 Cancel 与 Continue 按钮）](../../../../assets/samples/android/3427862a88b3_emu_step1.png)

#### 阶段 2：AES 加密俄语 Toast 诱导与拒权死循环跳转无障碍

* **行为序列与强迫交互**：
  1. 当 `gncwa0e18sk.alneosvb()` 判定无障碍未开启时，立即调用 `ft1oqa6yj5e#qufopikswv()`，通过 AES/CBC/NoPadding 解密内置俄语提示串并拼装无障碍服务名 `"Play Google"`，利用 `Toast.makeText` 配合 `CountDownTimer`（`10000ms` / `1000ms`）在屏幕底部持续弹出 10 秒引导 Toast（无任何取消或跳过按钮）。
  2. 弹出 Toast 同时，调用 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 125)` 强制跳转系统无障碍服务列表，列表内服务条目名倒序伪装为 `"Play Google"`（借用 Google Play 品牌，且缺失 `android:description`）。
  3. 若用户未授权即按返回键退出设置页，`ft1oqa6yj5e#xcbwjntk`（`onActivityResult`）捕获 `requestCode=125` 且检测到无障碍仍未开启，立即再次调用 `qufopikswv()` 弹 Toast 并重跳系统无障碍页，形成毫无次数上限与退避的“返回即重跳”死循环；同一重试机制亦应用于设备管理员（`requestCode=124`）、默认短信应用（`126`）与悬浮窗（`123`）。
* **真实诱骗原话 / 界面文案**：

> **【AES 静态解密还原的 Toast 引导与重跳催促文案】**
> * `"Для приложения требуется включить его в этом меню и включить [Play Google] найдите его в этом меню и включите!"`（需要在本菜单中为应用开启并启用 [Play Google]，请在此菜单中找到它并开启！）
> * `"найдите его в этом меню и включите!"`（在此菜单中找到它并开启它！——拒权返回重跳时重复提示）
> * `"Play Google"`（系统无障碍服务列表条目显示名）

#### 阶段 3：假安全背书索取设备管理员与“配置中勿断网”驻留

* **行为序列与强迫交互**：
  1. 受害者在系统列表开启 `Play Google` 服务后，系统回调 `com.edujoy.Word_Search.nb58j73fo6q#onServiceConnected()`，配置 `typeAllMask`、`flagReportViewIds` 与 `canRetrieveWindowContent=true` 获取全局窗口读取能力。
  2. 随后引导链在 `ft1oqa6yj5e#gubvamqc` 发起设备管理员请求（`android.app.action.ADD_DEVICE_ADMIN`，`requestCode=124`），在系统激活页注入伪造“完全安全”背书的 `ADD_EXPLANATION` 文案，并继续索取默认短信应用权限（`126`）。
  3. 与此同时，界面切入假“配置进度”页面（`com.dubaduba.picsCollage...ldwab3cmnpl#ticgqjawzx`）展示进度条与“应用正在配置 / 请勿断开网络”提示，稳住受害者保持联网并阻断退出现场。
* **真实诱骗原话 / 界面文案**：

> **【设备管理员伪造安全背书与假配置等待页面文案（AES 静态解密）】**
> * `"Приложение проверено и является полностью безопасным! Выполнить запуск?"`（应用已通过检查，完全安全！是否执行启动？——作为 `ADD_DEVICE_ADMIN` 的 `ADD_EXPLANATION` 说明）
> * `"Идет настройка приложения"`（应用正在配置）
> * `"НЕ ОТКЛЮЧАЙТЕ ИНТЕРНЕТ"`（请勿断开网络）
> * `"Для завершения, включите интернет"`（为完成配置，请开启网络）

#### 阶段 4：俄语网银 WebView 覆盖层凭据窃取与短信拦截

* **行为序列与强迫交互**：
  1. 取得无障碍全局读屏、设备管理员及短信接管权限后，木马（`nb58j73fo6q#adnfplhr` 等模块）监测目标俄语银行应用活动，并在前台压栈高仿俄语移动网银 WebView 登录与银行卡核验覆盖层，诱骗受害者录入网银账密与银行卡信息，同时截取短信一次性验证码完成盗刷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原实样归档关联俄语区银行木马覆盖序列：在目标网银切入前台时注入高仿俄语网银登录覆盖页，诱导受害者点击登录或注册账户以访问银行卡及账户功能，进而窃取网银凭据与短信验证码。

![阶段 4 实景（同序列参考）：俄语网银 WebView 顶层登录凭据覆盖层参照（画面实景：WebView 呈现“Сбербанк Онлайн”绿色徽标、手机打勾插图、俄文提示“Для доступа к счетам и картам зарегистрируйте свой телефон.”以及“ВОЙТИ В СБЕРБАНК ОНЛАЙН”和“ЗАРЕГИСТРИРОВАТЬСЯ”绿色按钮）](../../../../assets/samples/android/9d767c415993_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 与多包名混淆结构**：实样含 1 个未加壳 DEX（体积 `535,448` 字节，无商用加壳特征），类名与方法名高度随机化（`ft1oqa6yj5e`、`qufopikswv`、`nb58j73fo6q`、`xcbwjntk`、`dnxnvogy`），并大量借用第三方合法应用包名前缀（`com.ketchapp.sky`、`com.edujoy.Word_Search`、`com.hotheadgames.google.free.valor`、`com.IntellectPA.unstcek`、`com.aardman.cityrush`、`com.dubaduba.picsCollage...`）混杂静态分析视线。
* **AES/CBC 密文字符串还原细节**：全包俄语诱导与假状态文本均以 AES/CBC/NoPadding + Base64 加密存储于 DEX，并在运行期调用 `com.aardman.cityrush.pij6n8cwyt1#kaqlmsc` 解密（例如首次 Toast 引导句采用 `key=273a86da16b073e91e2f49f5d8bcc405`、`iv=ed5a2376cf81940b`，重跳催促句采用 `key=c49325adb066a182577fedcbf081439e`、`iv=163d97f0e5a48c2b`），以此规避明文关键词静态扫描；包内另配随机花指令与无意义 Log/Pattern 混淆。
* **无障碍配置与逼权关键锚点**：
  * `res/xml/rdzkiyhx.xml` 声明 `typeAllMask` + `flagReportViewIds` + `canRetrieveWindowContent="true"`，缺失 `android:description`，且 `settingsActivity` 残留批量模板路径 `com.example.root.myapplication.MainActivity`。
  * `res/values/strings.xml` 中 `fsnxjilc="Avito"` 与 `nqcuynih="Play Google"` 形成桌面名与无障碍服务名错配（词序反转伪装）。
  * `ft1oqa6yj5e#qufopikswv` 与 `ft1oqa6yj5e#xcbwjntk` 构成 `startActivityForResult(..., 125)` 拒权死循环；包内 `tnsajcwdo()`（`SYSTEM_ALERT_WINDOW` 对应方法）为空实现，引导过程完全依赖底部 Toast 与系统设置跳转。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zimperium Blog: How Zimperium's z9 Detected Unknown Mobile Malware Overlooked by the AV Industry](https://blog.zimperium.com/how-zimperiums-z9-detected-unknown-mobile-malware-overlooked-by-the-av-industry/)（本地静态分析关联原始出处；关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密.md`）
* **真实下载样本**：
  * 来源池：`MalRadar`（2019 年在野恶意样本）
  * 完整 SHA-256：`3427862a88b3feb9a64bbfff087e519bcd9eca87f04fb4f70f715b12080c71b5`
  * 本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_3427862a88b3feb9.apk`
