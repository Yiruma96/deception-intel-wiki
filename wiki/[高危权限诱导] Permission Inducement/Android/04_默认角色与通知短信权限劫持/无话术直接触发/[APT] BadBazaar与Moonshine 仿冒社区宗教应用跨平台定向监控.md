# [APT] BadBazaar与Moonshine 仿冒社区宗教应用跨平台定向监控

* **攻击类型**：APT 定向移动端间谍软件分发与高危权限诱导（借社区、宗教、户外导航及加密通讯正版应用二次打包/仿冒，通过官方商店与社群/网盘渠道诱骗安装并获取位置、录音、相机、通讯录、短信及文件等敏感权限）
* **活跃时间与地区**：2019 年（Citizen Lab 首次披露 Moonshine 针对涉藏群体活动）至 2025 年 4 月 9 日（英国 NCSC 联合澳大利亚 ACSC、加拿大 CCCS、德国 BND 与 BfV、新西兰 NCSC、美国 FBI 与 NSA 发布联合安全公告，附录列举近两年观测样本） · 全球范围波及中国境内及海外特定群体（公告指出主要针对与台湾地区议题、涉藏议题、新疆维吾尔族穆斯林及其他少数民族、香港民主倡议及法轮功相关联的非政府组织、记者、企业与个人，且因线上公开传播存在波及非目标普通用户的扩散风险） · 公告未披露具体量化感染总人数或涉案金额，附录完整列出近两年观测到的 **82 个**仿冒或木马化应用条目（覆盖 Android 与 iOS 双平台）
* **涉事软件与样本**：
  * **恶意家族**：`BADBAZAAR`（具备 Android 与 iOS 双平台变体，如 iOS 版 `TibetOne` 与 Android 版木马化 `AlpineQuest`、`Telegram` 等）与 `MOONSHINE`（Android 间谍软件；NCSC 与 Trend Micro 报告指出其利用套件与登录面板 HTML 标题含 `'UPSEC'`，Intelligence Online 称其指向 `'Sichuan Dianke Network Security Technology Co. Ltd'`，联合公告声明发布机构未核实该归属表述）
  * **涉诈站点、社媒马甲与分发渠道**：Apple App Store 曾上架 iOS 应用 `TibetOne`（2021 年 12 月上架，后已下架）、Google Play Store、仿冒官网 `tibetone[.]org`、冒充评论邮箱 `choekyi.wangmo@ignitetibet.net`、社媒/评论马甲账号 `TenzinNima` 与 `KimeOmar`、Telegram 频道 `tibetanphone` 与 `Tibetanmaptalk`、Mega 网盘链接、WhatsApp 分享链接及 Reddit 论坛帖子
  * **核心披露诱饵样本名称**：`ئاۋازلىق قۇرئان.apk`（译为 `Audio Quran.apk`）、`TibetOne`（iOS）、`AlpineQuest`（Android）、`SCOTCH A MIN`（Moonshine 安装后关联标识）
  * **NCSC 联合公告附录近两年观测的 82 个仿冒/木马化应用及包名**：
    * **宗教、社区文化与语言类**：`99 Names of ALLAH` (`com.Apptriple.Namesofallah.Asmaulhusna`)、`Badam维语输入法` (`com.ziipin.softkeyboard`)、`Buddhist Songs (1)` (`com.bigkidsapps.buddhistsongs1`)、`EN-UG Dictionary Free` (`ru.vddevelopment.ref.enugen.free`)、`Ewlad` (`ewlat.com.ewlatuyghur`)、`Hefz Quran` (`com.golap.hefzquran`)、`Hijri Calendar` (`com.ibrahim.hijricalendar`)、`Nur.cn` (`com.nur.reader`)、`Nur输入法` (`com.nur.ime`)、`Prayer Book` (`com.arashpayan.prayerbook`)、`Quran` (`com.tos.quranuighore`)、`QuranKerim` (`com.ewlat.qurankerim`)、`Singing Bowl Sounds HD` (`com.soundjabber.tibetansingingbowls.candletibet.bowlschakrasound`)、`Tarteel` (`com.mmmoussa.iqra`)、`Tibetan Divination System MO` (`net.rhombapp.mo`)、`Tibetan Prayer` (`com.chorig.tibetanprayer`)、`Translator AR-TR` (`free_translator.artr`)、`Uyghur Keyboard` (`com.mykeyboard.myphotokeyboard.uyghurkeyboard`)、`Uyghurche Kirguzguch` (`com.ziipin.softkeyboard`)、`Vmuslim` (`com.alhiwar`)、`iQuran Lite` (`com.guidedways.iQuran`)、`ئاۋازلىق ئەسەرلەر` (`com.ewlat.eserler`)、`ئاۋازلىق قۇرئان` (`com.c9.utilim`)、`ئىزچى` (`com.yelken.izchi`)、`ئۇيغۇرچە APK ئىزدىگۈچى` (`com.uygur.apkstore`)、`ئۇيغۇرچە قۇرئان` (`com.c9.uyghurquran`)、`القرآن الكريم` (`com.maher4web.quran`)、`زىكىرلەر` (`com.my.newproject5`)、`قۇرئان كەرىم` (`ru.omdevelopment.ref.quranuyghur.free`)、`كۇھىقاپ لۇغىتى` (`com.kuhiqap.lughitim`)、`نۇر كىرگۈزگۈچ` (`com.nur.ime`)、`《心灵法门》念佛机` (`com.guanyincitta.chant`)、`汉藏英辞典` (`com.dacd.dictionary`)、`藏历基本数据` (`com.example.astronomicalcalendarapp`)、`阳光藏汉翻译` (`com.tibetan.translate`)
    * **社交通讯与隐私工具类**：`FMWhatsApp` (`com.fmwhatsapp`)、`FlyGram` / `Flygram` (`org.telegram.FlyGram`)、`GBWhatsApp` (`com.gbwhatsapp`)、`OGWhatsApp` (`com.gbwhatsapp3`)、`Plus` (`org.telegram.pluspro`)、`Signal` (`org.thoughtcrime.securesms`)、`Signal Plus` / `SignalPlus` (`org.thoughtcrime.securesmsplus`)、`Skype` (`com.skype.raider`)、`Telegram` (`org.zhifeijihj.messenger`、`org.telegramfbo.messenger`)、`Telegram X` (`org.thunderdog.challegram`)、`Ultrasurf` (`us.ultrasurf.mobile.ultrasurf`)、`WhatsApp` (`com.whatsapp`、`com.WhatsApp3Plus`、`com.WhatsApp2Plus`)、`YoWhatsApp` (`com.yowhatsapp`)、`Zom` (`im.zom.messenger`)、`QuarkVPN` (`com.speedy.vpn`)、`Malloc` (`com.mallocprivacy.antistalkerfree`)、`Truecaller` (`com.truecaller`)、`Whoscall` (`gogolook.callgogolook2`)、`Voxer` (`com.rebelvox.voxer`)
    * **实用工具、导航、影音与办公类**：`APKPure` (`com.apkpure.aegon`)、`Adobe Acrobat` (`com.adobe.reader`)、`Alpine( پښتو)` (`psyberia.pa.full`)、`AlpineQuest Off-Road Explorer` (`psyberia.alpinequest.full`)、`AlpineQuest Off-Road Explorer (Lite)` (`psyberia.alpinequest.free`)、`AppLock` (`com.alpha.applock`)、`Arabic Keyboard` (`com.arabic.keyboard.arabic.language.keyboard.app`)、`Audio Video Cutter` (`bsoft.com.mp3.cutter.ringtone.video.maker.trimmer`)、`Calculator` (`com.android2.calculator3`)、`Compass 360 Pro` (`com.pro.app.compass`)、`FAST` (`com.netflix.Speedtest`)、`File Manager +` (`com.alphainventor.filemanager`)、`Free WiFi Pass` (`com.cl.wifipassword.share`)、`InShot` (`com.camerasideas.instashot`)、`KMPlayer` (`com.kmplayer`)、`KineMaster` (`com.nexstreaming.app.kinemasterfree`)、`MP3 Cutter & Ringtone Maker` (`ringtone.maker.mp3.cutter.audio`)、`Maps Distance Calculator` (`com.routemap.mapdownload.gpsrouteplanner`)、`Media Recovery` (`com.aaa.media.recovery.androidapp`)、`PDF Extra` (`com.mobisystems.mobiscanner`)、`PDF Reader` (`pdf.pdfreader.pdfviewer.pdfeditor`、`com.gappstudios.autowifi3gdataswitch.san.basicpdfviewer`)、`Photo Editor` (`com.iudesk.android.photo.editor`)、`Photo Recovery` (`recover.restore.undelete.photo.video.file`)、`Photo Studio` (`com.kvadgroup.photostudio`)、`Restore Deleted Pics` (`com.restore.deleted.pictures.video`)、`Snaptube` (`com.snaptube.premium`)、`Snaptube Plus` (`com.snaptube.gold`)、`SwiftKey Keyboard` (`com.touchtype.swiftkey`)、`TubePlus` (`com.techshop.videocraft`)、`Video Converter` (`com.inverseai.video_converter`)、`Video Cutter` (`com.naing.cutter`)、`Video Downloader` (`downloader.video.download.free`)、`Video Maker` (`com.bstech.slideshow.videomaker`)、`Video Player for Android` (`com.zgz.supervideo`)、`Vieka` (`com.prime.story.android`)、`VivaVideo Lite` (`com.quvideo.vivavideo.lite`)、`VivaVideo PRO` (`com.quvideo.xiaoying.pro`)、`Voice Recorder` (`com.media.bestrecorder.audiorecorder`)、`Weather Forecast` (`com.graph.weather.forecast.channel`)、`WiFi Password Master_v1.4` (`com.example.dat.a8andoserverx`)、`Windy` (`com.windyty.android`)、`Wise` (`com.transferwise.android`)、`YouTube Downloader` (`dentex.youtube.downloader`)
  * **本地归档在野实测样本（BadBazaar / APT15 木马化 Telegram）**：
    * 原文件名 / 显示名 / 包名：`Messenger.org.apk` / `Telegram` / `nhbujt.ekapci.vfsctg`（首次观测 `2024-02-26`）
    * 伪造自签证书：`CN=zhzc, OU=hx1693612945712, O=in1693612945712, L=Mountain View, ST=California, C=US`（签发于 `2023-09-02`，50 年有效期；SHA-256 指纹前缀 `AB:F4:B7:54...`）
    * 实测高危权限：`ACCESS_BACKGROUND_LOCATION`、`ACCESS_FINE_LOCATION`、`READ_CALL_LOG`、`READ_CONTACTS`、`WRITE_CONTACTS`、`CALL_PHONE`、`MANAGE_OWN_CALLS`、`RECORD_AUDIO`、`CAMERA`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`
    * SHA-256：`9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d`
    * 本地样本路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a88f276ccd1d7e7\9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.apk`（加密归档包：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：靶向文化定制与社群伪装建信

* **行为序列与强迫交互**：
  1. 攻击者围绕特定目标人群的母语、宗教信仰与地区属性定制或木马化应用，例如以维吾尔语命名宗教音频应用 `ئاۋازلىق قۇرئان.apk`（`Audio Quran.apk`），或制作面向涉藏群体的 iOS 阅读应用 `TibetOne`，以及面向特定社区的输入法、词典与加密即时通讯克隆客户端。
  2. 为增加可信度，攻击者在 `BADBAZAAR` 行动中专门搭建配套官网 `tibetone[.]org`，并在网站文章评论区使用邮箱 `choekyi.wangmo@ignitetibet.net` 发表评论，冒充“西藏人权与民主中心”名单中的涉藏抗议者“Choekyi Wangmo”，刻意营造该应用真正支持相关群体主张的假象。
  3. 同时，攻击者在 `tibetone[.]org` 评论区与 Reddit 论坛交叉使用多个由其控制的社交媒体马甲账号（包括 `TenzinNima` 与 `KimeOmar`），通过多账号互动增强社群推荐帖子的真实感。
* **真实诱骗原话 / 界面文案**：

> **【仿冒官网宣传文案（tibetone[.]org 首页）】**
> * `"bring[ing] rich and high-quality works to people who love Tibetan culture and make reading a new way of life"`（中文直译：“为热爱藏族文化的人们带来丰富且高质量的作品，让阅读成为一种新的生活方式”）
>
> **【定向文化诱饵应用命名与伪装身份】**
> * 维吾尔语宗教 APK 文件名：`ئاۋازلىق قۇرئان.apk`（中文直译：“有声古兰经.apk”）
> * 评论区冒名身份邮箱：`choekyi.wangmo@ignitetibet.net`（冒充“Choekyi Wangmo”发表支持评论）

#### 阶段 2：多渠道分发与官方商店/社群侧载诱导

* **行为序列与强迫交互**：
  1. **官方应用商店渗透**：攻击者尝试将木马化应用或自研间谍软件上传至 Google Play Store 与 Apple App Store，利用官方商店的审核背书消除受害者戒心；例如 `BADBAZAAR` 旗下的 iOS 应用 `TibetOne` 即于 2021 年 12 月成功上架 Apple App Store（后已被移除）。
  2. **社群群聊与第三方网盘定向投放**：攻击者潜伏在目标人群活跃的 Telegram 频道、WhatsApp 群聊与 Reddit 板块中，直接发送独立 Android APK 文件或第三方网盘下载链接。例如在 Telegram 频道 `tibetanphone` 推广 `TibetOne`；由账号 `TenzinNima` 在 Reddit 发帖宣传 Telegram 频道 `Tibetanmaptalk`，并在其中附上托管于第三方网盘 **Mega** 的木马化 Android 导航应用 `AlpineQuest` 下载链接；另一马甲账号 `KimeOmar` 亦在其余 Reddit 子版块持续投放恶意应用。
  3. **高度仿冒正版即时通讯客户端**：在本地归档的 `BadBazaar` 在野样本（`Messenger.org.apk`，包名 `nhbujt.ekapci.vfsctg`）中，应用完整保留了正版 `Telegram` 的蓝色纸飞机图标、欢迎引导页及全部 6 套可切换桌面图标，使受害者从社群或第三方渠道下载安装时完全无法从外观上分辨真伪。
* **真实诱骗原话 / 界面文案**：

> **【木马化 Telegram 启动欢迎页文案（本地实测样本 `nhbujt.ekapci.vfsctg`）】**
> * 主标题：`"Telegram"`
> * 宣传语：`"The world's fastest messaging app. It is free and secure."`（中文直译：“世界上最快的即时通讯应用。免费且安全。”）
> * 底部主按钮：`"Start Messaging"`（中文直译：“开始聊天”）
>
> **【原文转述话术】**
> * NCSC 联合公告指出，攻击者在涉藏 Telegram 频道（如 `tibetanphone`、`Tibetanmaptalk`）、WhatsApp 链接与 Reddit 论坛发帖分享定制工具与导航应用，并伪装成官方正版应用名称、包名与图标（spoof well-known brands）诱导下载。

![阶段 2 实景（本机实拍）：BadBazaar 木马化 Telegram 客户端（nhbujt.ekapci.vfsctg）启动欢迎页，完全克隆官方纸飞机图标与宣传文案](../../../../assets/samples/android/9a88f276ccd1_emu_step1.png)

#### 阶段 3：正常功能掩护下的高危权限诱导与登录绑定

* **行为序列与强迫交互**：
  1. 这些木马均将恶意监控模块隐藏在可正常使用的功能外衣之下（如正常的古兰经阅读、藏文阅读、地图导航或完整可用的即时通讯注册聊天界面）。
  2. 以本地实测的 `BadBazaar` 木马化 `Telegram` 样本（`nhbujt.ekapci.vfsctg`）为例，用户点击 `"Start Messaging"` 后进入高拟真的手机号注册登录页，输入国家/地区与手机号码完成账密绑定后即可正常使用通讯功能；而在日常使用语音通话、位置共享、发送媒体或文件管理时，应用顺理成章地向用户请求授予 **位置信息（含后台精准定位）、麦克风、相机、通讯录、短信、通话记录、外部存储及安装包安装权限**。
  3. 在部分受害设备上，恶意应用除依赖用户手动授权外，还会直接利用设备系统漏洞在未经授权的情况下执行特权监控操作。
* **真实诱骗原话 / 界面文案**：

> **【木马化 Telegram 手机号登录页文案（本地实测样本 `nhbujt.ekapci.vfsctg`）】**
> * 页面标题：`"Your phone number"`（中文直译：“您的手机号码”）
> * 引导提示：`"Please confirm your country code and enter your phone number."`（中文直译：“请确认您的国家/地区代码并输入您的手机号码。”）
> * 输入字段：`Country`、`Phone number`（`+`）

![阶段 3 实景（本机实拍）：BadBazaar 木马化 Telegram 客户端（nhbujt.ekapci.vfsctg）手机号登录页，复刻正版登录流程以掩护后续权限申请](../../../../assets/samples/android/9a88f276ccd1_emu_step2.png)

#### 阶段 4：后台静默监控、多维隐私窃取与远控面板收割

* **行为序列与强迫交互**：
  1. 权限获取或提权成功后，`MOONSHINE` 与 `BADBAZAAR` 在后台长期驻留，持续采集受害者的实时精准地理位置、短信内容、通话记录、通讯录、照片及设备存储的各类文档文件。
  2. `MOONSHINE` 进一步支持静默开启麦克风进行实时音频采集（live audio capture）、静默调用相机拍照（photo capture）、远程下载设备本地文件以及在受害者设备上播放音频；攻击者登录后可通过包含 `'UPSEC'` 标题的管理后台面板实时查看每台受控设备的访问权限级别、短信、通话记录、位置轨迹与设备基本信息。
  3. 结合本地实测样本 `nhbujt.ekapci.vfsctg` 的能力剖析，该变体还集成了屏幕捕获（`MediaProjection`）与动态加载/应用静默推送（`DexClassLoader` / `PackageInstaller$Session`）能力，可将聊天数据库与隐私数据持续回传并下发二阶段监控组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的端内诱骗文案（后台管理面板仅面向攻击者展示 `'UPSEC'` 登录框及受控设备权限列表）。

---

### 真实样本静态逆向与代码对抗特征

* **NCSC 联合公告技术特征**：
  * **品牌全要素仿冒（Brand Spoofing）**：公告附录明确指出，82 个样本中的大量恶意应用同时仿冒知名正版应用的**应用标题（App title）、包名（Package name）与桌面图标（App icon）**（例如直接复用 `com.whatsapp`、`org.thoughtcrime.securesms`、`com.adobe.reader`、`psyberia.alpinequest.full` 等包名），因此不能仅凭包名或名称判定安全性。
  * **MOONSHINE 控制端特征**：利用套件与登录面板的 HTML `<title>` 中包含 `'UPSEC'` 字样，面板可展示受感染设备的访问层级（level of access to device）、短信、通话记录、定位数据与设备信息。
* **本地在野实测 APK 逆向实证（`9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d`）**：
  * **真开源客户端重打包架构**：安装包体积 75.6 MB，内部包含 8,034 个归档条目、5 个 DEX 文件、`libtmessages` 与 `liblanguage_id_jni` 原生库以及 `assets/youtube_embed.html`，属于在完整正版 Telegram 客户端工程基础上植入恶意代码编译的木马化应用。
  * **身份与伪造签名破绽**：显示名为 `Telegram`，真实包名为随机三段字符 **`nhbujt.ekapci.vfsctg`**，但同时完整克隆了正版 Telegram 的 6 套桌面图标别名（`org.telegram.messenger.DefaultIcon`、`VintageIcon`、`AquaIcon`、`PremiumIcon`、`TurboIcon`、`NoxIcon`）；签名采用自签证书 `CN=zhzc, OU=hx1693612945712, O=in1693612945712, L=Mountain View, ST=California, C=US`（`1693612945712` 为 `2023-09-02` 毫秒时间戳，50 年有效期，SHA-256 指纹 `AB:F4:B7:54...`）。
  * **高危权限与 DEX 关键 API**：清单声明 `ACCESS_BACKGROUND_LOCATION`、`ACCESS_FINE_LOCATION`、`READ_CALL_LOG`、`READ_CONTACTS`、`WRITE_CONTACTS`、`CALL_PHONE`、`MANAGE_OWN_CALLS`、`RECORD_AUDIO`、`CAMERA`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 等敏感权限（经本地字节核验未在 `AndroidManifest.xml` 中声明 `BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService`）；DEX 中实际引用了 `DexClassLoader`、`PackageInstaller$Session`、`createScreenCaptureIntent`（`MediaProjection`）、`createVirtualDisplay`、`KeyguardManager`、`findAccessibilityNodeInfosByText` 与 `WebView.addJavascriptInterface`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [NCSC / FBI IC3 Joint Advisory (2025): BadBazaar and Moonshine](https://www.ic3.gov/CSA/2025/250409.pdf)
* **真实下载样本**：
  * 样本来源：`MalwareBazaar / Lookout / FBI IC3`（`BadBazaar (APT15)` 木马化 `Telegram`，包名 `nhbujt.ekapci.vfsctg`）
  * 完整 SHA-256：`9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d`
  * 本地落盘路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a88f276ccd1d7e7\9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.apk`（原始加密归档：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.zip`）
