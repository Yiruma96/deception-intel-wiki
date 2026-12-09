# [事件] BlackRock安卓木马伪装谷歌系统更新利用强阻断弹窗迫使开启无障碍劫持三百款应用案

* **攻击类型**：Android 银行木马权限诱导与覆盖层钓鱼劫持（伪装 Google Update 强迫开启无障碍服务 + 自动静默自授权限 + 滥用 Android 工作资料 `PROVISION_MANAGED_PROFILE` 获取管理权 + 本地 WebView 凭证与信用卡双轨注入 + 杀软/设置强退防卸载）
* **活跃时间与地区**：2020 年 5 月首次被发现，2020 年 7 月 1 日 ThreatFabric 公开披露（代码源自 2019 年 5 月公开的 Xerxes 源码，隶属 2016 年底 LokiBot → 2018 年上半年 MysteryBot → 2018 年下半年 Parasite → 2019 年 5 月 Xerxes 演化谱系） · 全球多国波及（凭证窃取目标集中于欧洲、澳大利亚、美国、加拿大，兼及英国、德国、波兰、西班牙、土耳其、日本、新加坡、中国台湾、秘鲁、印度、马来西亚等；共针对 **337** 款独立应用，涵盖 **226** 款凭证钓鱼目标与 **111** 款信用卡窃取目标）
* **涉事软件与样本**：
  * **恶意家族与伪装名称**：`BlackRock`（衍生自 `Xerxes` / `LokiBot`），最常见伪装应用名为 `Google Update`
  * **在野样本包名与 SHA-256 哈希**：
    * `ayxzygxgagiqhdnjnfduerzbeh.hme.egybgkeziplb` — `51f9c37c3eec0b6f8325aa1c8fe64a0615ab920584042df557426473b1270b40`
    * `cmbmpqod.bfrtuduawoyhr.mlmrncmjbdecuc` — `6fa4baef8a811f429cee4b383d7a4776b7b363b62551c8d8e0f93bad33adefbd`
    * `fpjwhqsl.dzpycoeasyhs.cwnporwocambskrxcxiug` — `7d34aaf84754fb247507681bcd821f9533f24c6d78aa6779a11f4d789d4822ee`
    * `onpekpikylb.bcgdhxgzwd.dzlecjglpigjuc` — `81fda9ff99aec1b6f7b328652e330d304fb18ee74e0dbd0b759acb24e7523d8c`
    * `ezmjhdiumgiyhfjdp.bjucshsqxhkigwyqqma.gqncehdcknrtcekingi` — `fbaf785edfafa583ea61884d88f507a27154892a394e27d81102f79fe7eb5b8f`
  * **高危权限与系统能力**：Android 无障碍服务（Accessibility Service）、默认短信管理器劫持（`Change_SMS_Manager`）、设备管理员（`Admin`）与 Android 工作资料（`android.app.action.PROVISION_MANAGED_PROFILE` / `Admins.class`）、悬浮窗/本地 WebView 覆盖、隐藏应用抽屉图标

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装谷歌系统更新分发与启动隐身

* **行为序列与强迫交互**：
  1. 疫情期间用户高度依赖在线社交、沟通、交友与移动金融应用，攻击者将基于 Xerxes 源码重构的 `BlackRock` 银行木马伪装为 `"Google Update"` 在野传播，诱骗受害者下载并安装恶意 APK。
  2. 恶意软件在受害设备上首次启动后，立即从应用抽屉中隐藏自身图标（Suppress Application Icon），使用户无法在常规桌面或应用列表中找到并删除该程序。
* **真实诱骗原话 / 界面文案**：
  * 应用名称与伪装标签展示为 `"Google Update"`（“Google 更新”）。

#### 阶段 2：界面强引导开启无障碍服务与确认弹窗交互

* **行为序列与强迫交互**：
  1. 隐藏图标后，木马随即引导并迫使受害者前往 Android 系统的「Accessibility（无障碍）」设置页面开启权限。
  2. 在系统无障碍服务列表中，木马以 `"Google Update"` 名称出现（状态显示 `Off`，详情页顶部提示 `"No description provided."`），并在列表界面中央浮现灰色提示气泡 `"Enable Google Update"`，诱导受害者点击进入开关页面。
  3. 受害者点击开启开关后，Android 系统弹出标准授权确认框 `"Use Google Update?"`，列明该服务需要 `"Observe your actions"` 与 `"Retrieve window content"`，诱使受害者点击 `"OK"` 完成无障碍服务授予。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务引导气泡与系统授权确认框文案】**
> * `"Enable Google Update"`（悬浮引导提示：开启 Google Update）
> * `"Google Update"` / `"Use Google Update?"`（伪装系统更新组件名称：是否使用 Google Update？）
> * `"Google Update needs to: Observe your actions - Receive notifications when you're interacting with an app. Retrieve window content - Inspect the content of a window you're interacting with."`（系统权限确认弹窗告知项：观察您的操作与检索窗口内容）

![阶段 2 实景（报告原图）：BlackRock 伪装 Google Update 引导开启无障碍服务与系统确认弹窗](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-cea215751b_0f85b6e1.png)

#### 阶段 3：静默自授底层权限、滥用工作资料提权与防卸载拦截

* **行为序列与强迫交互**：
  1. 一旦受害者授予无障碍服务权限，BlackRock 立刻利用无障碍能力自动为自身授予其余全部所需运行时权限，从此无需再与用户发生任何授权交互即可接入 C2 并接收指令。
  2. 木马可通过 C2 下发的 `Admin` 指令请求设备管理员权限，并具备独有的提权机制（`Profile` 指令）：滥用企业移动设备管理（DPC）使用的 Android Work Profiles（工作资料）机制，为自身创建并分配带有管理员权限的托管工作资料，在无需全盘最高权限的情况下获取对设备策略的强控制权。
  3. 为阻止受害者事后自救或卸载，木马内置反杀软与防卸载守护机制：一旦无障碍服务监测到用户试图启动 Avast、AVG、BitDefender、Eset、Symantec、TrendMicro、Kaspersky、McAfee、Avira 等杀毒软件，或 TotalCommander、SD Maid、Superb Cleaner 等系统清理/管理工具，立即强制将屏幕重定向回设备桌面 HOME 页；C2 还可通过 `Hide_Screen_Lock` 指令将设备持续锁死在主屏幕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：本地 WebView 双轨覆盖钓鱼、短信劫持与全量窃密

* **行为序列与强迫交互**：
  1. 与传统 Xerxes 一次性下载全量覆盖包不同，BlackRock 仅针对设备上实际已安装的目标应用，从 C2 逐一拉取对应目标的覆盖层归档并解压到应用私有文件目录。
  2. 无障碍服务持续监控前台运行的应用包名，一旦检测到目标应用启动，即拉起嵌入 `WebView` 的覆盖 Activity，加载本地路径 `file:///<filesDir>/<packageName>/index.html` 劫持真实界面：
     - **凭证窃取覆盖层（226 款目标应用）**：覆盖全球多国银行（如 Barclays、HSBC、Chase、Wells Fargo、Bank of America、Santander、ING、Deutsche Bank、Commerzbank、N26、BNP Paribas、Société Générale、Ziraat、Akbank 等）、加密货币钱包与交易所（Binance、Coinbase、Blockchain Wallet、Bitfinex、BitPay 等）、支付与电商邮箱（PayPal、TransferWise、Skrill、Amazon、eBay、Netflix、Uber、Gmail、Outlook、Yahoo Mail）。
     - **通用信用卡窃取覆盖层（111 款非金融应用）**：突破传统银行木马边界，覆盖社交、即时通讯、直播与约会类应用（包括 WhatsApp、Telegram、Facebook/Messenger、Instagram、Snapchat、Twitter、TikTok、WeChat、Viber、Skype、Tinder、Badoo、Grindr、Blued、Hornet、Play Store、YouTube、Google Pay 等），在用户社交聊天或娱乐时直接弹出通用信用卡采集页骗取卡密。
  3. 同步执行外围收割：通过 `StartKeyLogs` 对目标列表内的应用界面文本实施按键/内容记录；通过 `StartPush` 窃取全部通知栏消息并可配合 `Start_clean_Push` 静默清除通知消除提示；通过每 30 秒重复触发 `Change_SMS_Manager` 强迫将木马设为默认短信应用，并利用 `Download_SMS`、`Send_SMS`、`Flood_SMS` 与 `Spam_on_contacts` 窃取双因素短信验证码或向联系人批量群发钓鱼短信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **滥用 Android 工作资料（Work Profile）获取管理员特权代码（`createProfile()`）**：
```java
private void createProfile() {
    try {
        Intent intent = new Intent("android.app.action.PROVISION_MANAGED_PROFILE");
        if(Build.VERSION.SDK_INT < 23) {
            intent.putExtra("android.app.extra.", this.getApplicationContext().getPackageName());
        }
        else {
            intent.putExtra("android.app.extra.PROVISIONING_DEVICE_ADMIN_COMPONENT_NAME",
                new ComponentName(this, Admins.class.getName()));
        }
        if(intent.resolveActivity(this.getPackageManager()) != null) {
            this.startActivityForResult(intent, 101);
            return;
        }
    }
    catch(Exception e) {
        e.printStackTrace();
        return;
    }
}
```

* **本地 WebView 动态覆盖层加载与 JS 桥接代码（`onStart()`）**：
```java
protected void onStart() {
    super.onStart();
    SharedPreferences.Editor editor = PreferenceManager.getDefaultSharedPreferences(this).edit();
    editor.putBoolean("injActive", true);
    editor.commit();
    String packageName = this.getIntent().getStringExtra("str");
    String injURL = this.getFilesDir().getAbsolutePath() + File.separator;
    try {
        this.webView = new WebView(this);
        this.webView.getSettings().setJavaScriptEnabled(true);
        this.webView.setScrollBarStyle(0);
        this.webView.setWebChromeClient(new WebChromeClient());
        this.webView.addJavascriptInterface(new JSInterface(this, packageName), "Android");
        this.webView.setWebViewClient(new Inject.a(this));
        this.webView.loadUrl("file:///" + injURL + packageName + "/index.html");
        this.setContentView(this.webView);
        this.webView.setWebViewClient(new Inject.b(this, packageName));
    }
    catch(Exception e) {
        e.printStackTrace();
    }
}
```

* **BlackRock C2 支持的 16 项控制指令**：
  * 短信控制：`Send_SMS`（发送单条短信）、`Flood_SMS`（每 5 秒向指定号码轰炸发信）、`Download_SMS`（上传全部短信副本至 C2）、`Spam_on_contacts`（向通信录全部联系人发送短信）、`Change_SMS_Manager`（每 30 秒重试直至将木马设为默认短信应用）
  * 界面与输入监听：`Run_App`（拉起指定应用）、`StartKeyLogs` / `StopKeyLogs`（开启/停止记录目标应用屏幕上显示的文本内容）
  * 通知与锁屏操控：`StartPush` / `StopPush`（窃取/停止窃取所有推送通知）、`Start_clean_Push` / `Stop_clean_Push`（静默消除/停止消除全部推送通知）、`Hide_Screen_Lock` / `Unlock_Hide_Screen`（将设备锁死/解锁于 HOME 主屏幕）
  * 提权控制：`Admin`（请求设备管理员权限）、`Profile`（创建并分配托管工作资料管理员权限）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BlackRock - the Trojan that wanted to get them all - Threat Fabric](https://www.threatfabric.com/blogs/blackrock_the_trojan_that_wanted_to_get_them_all)
