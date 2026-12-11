# [事件] BankBot潜伏Google Play手电筒应用抄袭谷歌服务条款诱开无障碍并用假加载屏掩护连环自授四大高危权限案

* **攻击类型**：Google Play 潜伏金融银行木马（Banking Trojan）· 高危权限诱导（延时触发防沙箱 + 伪造「Google Service」无障碍服务并抄袭谷歌官方服务条款 + 全屏假更新遮罩掩护后台自动连环自授未知来源安装/设备管理员/默认短信/悬浮窗 + 银行/Google Play 覆盖层窃密与短信 2FA/mTAN 劫持）
* **活跃时间与地区**：2017 年 9 月至 2017 年 11 月（ESET 于 2017 年 9 月 25 日披露 `Jewels Star Classic` 变种，感染多达 `5,000` 名用户；Avast 联合 SfyLabs 与 ESET 于 2017 年 11 月 20 日披露两波手电筒、清理工具与纸牌游戏投放活动，持续活跃至 11 月 17 日并感染数千名用户） · 波及美国、澳大利亚、德国、荷兰、法国、波兰、西班牙、葡萄牙、土耳其、希腊、俄罗斯、多米尼加共和国、新加坡、菲律宾及捷克等美欧亚太地区（Avast 分析样本主动规避乌克兰、白俄罗斯与俄罗斯）
* **涉事软件与样本**：
  * 恶意家族：`BankBot`（ESET 检出名 `Android/Spy.Banker.LA`；Avast 报告指出第二波纸牌与清理应用亦投放 `Mazar` 与 `Red Alert`）
  * Google Play 伪装载体与开发者：
    * 游戏伪装：`Jewels Star Classic`（包名 `com.mygamejewelsclassic.app`，开发者名 `GameDevTony`，盗用正规开发商 ITREEGAMER 旗下热门游戏系列名；SHA-1 `B556FB1282578FFACDBF2126480A7C221E610F2F`）、`com.w8fjgwopjmv.ngfes.app`（SHA-1 `4D3E3E7A1747CF845D21EC5E9F20F399D491C724`）
    * 手电筒与工具/纸牌伪装：`Tornado FlashLight`（`com.andrtorn.app`）、`Lamp For DarkNess`、`Sea FlashLight`、智能手机清理应用及多款纸牌游戏（Solitaire）
  * 释放载荷与系统伪装标识：释放包名 `com.vdn.market.plugin.upd`，应用中伪装名称包括 `"Google Service"`（无障碍服务名）、`"Google service update"`（全屏假加载遮罩）、`"Google Update"`（应用管理器中可见恶意应用名）及 `"System update"`（设备管理器名称）
  * C2 与下载基础设施：`Google Firebase`（加密通信通道）、`hxxp://138.201.166.31/kjsdf.tmp`（二阶段载荷下载地址）
  * 关联本地归档实样（同赛道商业监控/权限链对照样本 `Hawkshaw` 家族）：
    * `AppleProtect`（`se.spitfire.appleprotect.it`）：SHA-256 `4e0bcfc83f8a2714acbf1725262827ec17f61c5826cd5cf0837d1642fdc5b25e`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_4e0bcfc83f8a2714.apk`）
    * `System Settings`（`me.hawkshaw`）：SHA-256 `1f5850b3a38df372cc40987b376cbf093ed5dd5d9e99e3ead61b24aa8cc82976`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_1f5850b3a38df372.apk`）
    * `SecurIt` / `System Settings`（`se.joscarsson.privify.spitfire`）：SHA-256 `3dc2f2a200630294fc0af904ddf611f9ecfe8a4c65899aff8d6b56aed53177f8`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_3dc2f2a200630294.apk`）
    * `Buzz`（重打包 Signal 包名 `org.thoughtcrime.securesms`）：SHA-256 `62078c7099dd3485b45ac8bec8fcecbc2662f6c21d3b309dc7a865df6a822794`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_62078c7099dd3485.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：携带真实功能上架 Google Play 并延时潜伏避检

* **行为序列与强迫交互**：
  1. 攻击者使用多个不同开发者账号（如 `GameDevTony`）将内嵌 BankBot 载荷或下载器的应用上传至 Google Play 商店，伪装为功能完全正常的日常工具与休闲游戏，包括 `Jewels Star Classic`（9 月 4 日由 ESET 发现，下架前安装量达 `5,000` 次）、`Tornado FlashLight`（`com.andrtorn.app`，10 月 13 日由 Avast 捕获）、`Lamp For DarkNess`、`Sea FlashLight`、手机清理应用及多款纸牌游戏（10 月底至 11 月 17 日持续活跃）。
  2. 这些应用在实际使用时能够正常运行照明、清理或游戏功能，以此降低受害者怀疑；同时部分变体还检测设备环境（反模拟器检查）并将恶意激活逻辑延后触发（ESET 披露游戏变体在首次运行 `20` 分钟后触发服务；Avast 披露手电筒/纸牌释放器先核对本机是否安装 160 个硬编码 SHA-1 列表中的目标银行应用，并在获取设备管理员权限 `2` 小时后才向 `hxxp://138.201.166.31/kjsdf.tmp` 请求下载核心木马 `com.vdn.market.plugin.upd`）。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 上架伪装应用信息】**
> * `"Jewels Star Classic"` — `GameDevTony`（Arcade，`PEGI 3`）
> * `"Tornado FlashLight"` / `"Lamp For DarkNess"` / `"Sea FlashLight"`

![阶段 1 实景（报告原图）：潜伏 BankBot 的伪装游戏 Jewels Star Classic 在 Google Play 的上架页面](../../../../assets/report_screenshots/p1_perm/www-eset-com-f79823dc06_6f56f735.png)

#### 阶段 2：延时弹出「Google Service」弹窗并抄袭谷歌服务条款诱开无障碍

* **行为序列与强迫交互**：
  1. 在 `Jewels Star Classic` 变体中，恶意服务在首次启动 `20` 分钟后脱离游戏当前场景独立弹出系统级提示框，要求用户启用名为 `"Google Service"` 的服务；由于已延时 20 分钟且界面完全脱离游戏，受害者极难将其与刚下载的游戏关联，且点击 `"OK"` 是消除该弹窗的唯一方式。
  2. 点击 `"OK"` 后，页面跳转至 Android 系统无障碍服务列表，列表中出现由木马创建的 `"Google Service"` 选项；受害者点入详情页时，看到的说明文字竟直接抄袭自 **Google 官方服务条款（Terms of Service）**，进一步消除了用户戒心。
  3. 当用户打开该无障碍开关时，系统列出其索要的五项高危控制能力：`Observe your actions`、`Retrieve window content`、`Turn on Explore by Touch`、`Turn on enhanced web accessibility` 与 `Perform gestures`，用户点击 `"OK"` 即完成无障碍授权。
* **真实诱骗原话 / 界面文案**：

> **【无障碍诱导服务名与原文转述话术（ESET & Avast 报告披露）】**
> * 弹窗及服务列表伪装名称：`"Google Service"`
> * 唯一消除弹窗按钮：`"OK"`
> * **原文转述话术**：在系统无障碍服务详情页，木马直接照搬 Google 官方原版《服务条款（Terms of Service）》文本作为服务描述，令用户误以为这是谷歌系统自带的核心服务；在 Avast 分析的后期下载器变体中，释放的安装包则采用类似 Google Play 图标与包名 `com.vdn.market.plugin.upd` 伪装为 Google Play 或系统更新，诱导用户授予设备管理员权限及放行未知来源安装。

#### 阶段 3：投射全屏假「Google service update」加载屏掩护底层连环自授四大权限

* **行为序列与强迫交互**：
  1. 受害者一旦点击同意开启 `"Google Service"` 无障碍服务，木马立即在前台投射全屏虚假加载遮罩 `"Google service update"`，暂时剥夺用户对屏幕的操作与视线。
  2. 趁受害者盯看虚假更新进度等待加载完成之际，木马在底层驱动无障碍自动点击引擎高速操作 Android 系统设置，一口气连环完成以下高危提权与载荷落地动作：
     * 自动开启「允许安装未知来源应用」；
     * 从应用 `assets` 资源中释放安装真正的 BankBot 核心载荷（在应用管理器中显示为 `"Google Update"`）并立即启动；
     * 为 BankBot 自动激活名为 `"System update"` 的设备管理员（Device Administrator）权限以防止卸载；
     * 将 BankBot 自动设为系统默认短信应用（Default SMS messaging app）；
     * 自动获取在其他应用上层绘制（悬浮窗）的权限。
* **真实诱骗原话 / 界面文案**：

> **【全屏遮罩与伪装系统组件名称】**
> * 全屏遮罩文案：`"Google service update"`（虚假谷歌服务更新加载界面）
> * 持久化伪装名：`"Google Update"`（应用管理列表显示名）、`"System update"`（设备管理器显示名）

#### 阶段 4：毫秒级覆盖层窃取银行卡密与 Google Play 支付凭据并拦截短信 2FA

* **行为序列与强迫交互**：
  1. 在 ESET 剖析的 `Jewels Star Classic` 变体中，木马并非只针对特定银行列表，而是直接盯防所有 Android 设备预装的 **Google Play 商店**；每当受害者打开 Google Play，BankBot 立即在其上方叠加高仿表单诱导输入信用卡详细信息。
  2. 在 Avast 联合追踪的全球银行攻击变体中，木马一旦检测到受害者打开硬编码 160 个目标列表中的银行应用（涵盖美国 Wells Fargo、Chase、Citibank，德国 DiBa、Commerzbank，法国 Credit Agricole，西班牙 Santander 及捷克 Airbank 等 132 个已识别银行包名），即在毫秒级内拉起高仿登录覆盖层窃取网银账号与密码。
  3. 凭借先前设为默认短信应用获得的短信控制权，BankBot 静默拦截银行下发的短信双因素认证码（2FA / 欧洲银行常用的移动交易认证号 mTAN），协助攻击者绕过最后一道交易风控完成资金盗刷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（ESET & Avast 报告披露）】**
> * 当用户打开 Google Play 或目标银行应用时，木马在毫秒级内于正上方叠加伪造的信用卡录入表单或高仿银行登录界面，诱使受害者主动键入卡号、网银账号与密码，并在后台静默截获短信 mTAN / 2FA 验证码。

---


![阶段 2 关联实景（本机实拍）：2026 年 BankBot 同源样本 Fotoğraf 弹窗提示“点击继续以查看照片”](../../../../assets/samples/android/cadcce6d4088_emu_step1.png)

![阶段 2 关联实景（本机实拍）：Fotoğraf 跳转至系统“安装未知应用”授权页诱导开启允许未知来源](../../../../assets/samples/android/cadcce6d4088_emu_step2.png)

### 真实样本静态逆向与代码对抗特征

* **BankBot 核心 IOC 与技术特征（ESET & Avast 联合披露）**：
  * **双阶段延时规避机制**：`Jewels Star Classic`（`com.mygamejewelsclassic.app`，SHA-1 `B556FB1282578FFACDBF2126480A7C221E610F2F`）在 `assets` 中藏匿载荷并在冷启动后延时 `20` 分钟弹出无障碍请求；手电筒与纸牌变体（如 `Tornado FlashLight` / `com.andrtorn.app`）将目标银行包名以预计算 SHA-1 列表（共 `160` 项，可识别 `132` 项）硬编码于代码内，通过 Google Firebase 隐蔽通信并在获授设备管理员权限 `2` 小时后从 `hxxp://138.201.166.31/kjsdf.tmp` 拉取 `com.vdn.market.plugin.upd`。
  * **平台防线迭代后的策略分化**：2017 年秋季 Google 限制非盲人辅助类应用使用无障碍自动开启「未知来源安装」后，Avast 观察到后期新版 BankBot 无法继续静默点击该开关，遂改用高仿 Google Play 更新图标与包名引导用户通过系统标准弹窗手动确认安装外部 APK 并授予设备管理员权限。
* **关联本地归档 `Hawkshaw` 实样对照（同一权限诱导/伪装系统设置链式赋权范式）**：
  * **`AppleProtect`（`se.spitfire.appleprotect.it` / `4e0bcfc83f8a`）**：`targetSdk=21`，体积 `6,181,995` bytes，含 2 个未加壳 DEX（`10,259,592` bytes），使用 `CN=Android Debug` 签名；包内同时存在 `se.joscarsson.privify` 与 `me.hawkshaw` 代码，无障碍服务名冒用 `AppleProtect`（描述 `"Accessibility helps us to secure your device"`），通过 `setCancelable(false)` 原生弹窗与 `onActivityResult` 死循环逼开 `me.hawkshaw.tasks.Accessibility`，串联索取通知监听、电池白名单、`MediaProjection` 录屏、`BIND_DEVICE_ADMIN`、`REQUEST_INSTALL_PACKAGES` 等高危权限。
  * **`System Settings`（`me.hawkshaw` / `1f5850b3a38d`）**：`targetSdk=21`，体积 `3,303,970` bytes，单未加壳 DEX；同时使用 `System Settings` 与 `Hawkshaw` 双应用名别名，无障碍服务描述同样伪称保障设备安全，`IntermediateActivity` 以空白视图过渡，多轮权限弹窗即使点击取消仍继续推进下一项授权并命中 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`，授权完成后禁用桌面图标隐藏自身。
  * **`SecurIt`（`se.joscarsson.privify.spitfire` / `3dc2f2a20063`）**：`targetSdk=22`，体积 `6,120,378` bytes，含 2 个未加壳 DEX，采用 AOSP 测试密钥（`android@android.com`）签名；桌面显示名 `SecurIt` 而无障碍服务直呼 `System Settings`（真实服务类 `me.hawkshaw.tasks.Accessibility`），命中 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`createVirtualDisplay`、`READ_SMS`/`SEND_SMS`，获权后利用 `GLOBAL_ACTION_BACK` 自动退回并引导解除受限设置（本地静态层未见独立银行覆盖层布局文件）。
  * **`Buzz`（盗用 Signal 包名 `org.thoughtcrime.securesms` / `62078c7099dd`）**：`targetSdk=28`，体积 `57,565,464` bytes，含 3 个未加壳 DEX 及 Signal 原生库（`libringrtc`、`libsqlcipher`、`libargon2`），签名使用 `CN=Android Debug`；恶意逻辑植入 `me.hawkshaw.*`，命中 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`/`WRITE_SETTINGS`，诱导启用同名 `Buzz` 无障碍服务记录击键与界面交互。

![阶段 3 实景（本机实拍，关联 Hawkshaw 对照实样）：冒充 System Settings 的多权限连环诱导请求页面（1f5850b3a38d）](../../../../assets/samples/android/1f5850b3a38d_emu_step1.png)

![阶段 3 实景（本机实拍，关联 Hawkshaw 对照实样）：盗用 Signal 包名的 Buzz 引导授权对话框（62078c7099dd）](../../../../assets/samples/android/62078c7099dd_emu_step2.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BankBot Trojan Returns to Google Play Hiding Behind Fake Loading Screen & Google Terms - ESET](https://www.eset.com/blog/en/home-topics/device-protection/banking-trojan-returns-google-play)
  * [Mobile Banking Trojan BankBot Sneaks into Google Play Flashlight Apps - Avast Blog](https://blog.avast.com/mobile-banking-trojan-sneaks-into-google-play-targeting-wells-fargo-chase-and-citibank-customers)
* **真实下载样本**：
  * **样本 1（Hawkshaw / `se.spitfire.appleprotect.it`）**：SHA-256 `4e0bcfc83f8a2714acbf1725262827ec17f61c5826cd5cf0837d1642fdc5b25e` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_4e0bcfc83f8a2714.apk`
  * **样本 2（Hawkshaw / `me.hawkshaw`）**：SHA-256 `1f5850b3a38df372cc40987b376cbf093ed5dd5d9e99e3ead61b24aa8cc82976` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_1f5850b3a38df372.apk`
  * **样本 3（Hawkshaw / `se.joscarsson.privify.spitfire`）**：SHA-256 `3dc2f2a200630294fc0af904ddf611f9ecfe8a4c65899aff8d6b56aed53177f8` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_3dc2f2a200630294.apk`
  * **样本 4（Hawkshaw / `org.thoughtcrime.securesms`）**：SHA-256 `62078c7099dd3485b45ac8bec8fcecbc2662f6c21d3b309dc7a865df6a822794` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_62078c7099dd3485.apk`
* 同案合并归档补充哈希（源自合并前同实例条目 `[事件] Tornado手电筒与纸牌游戏上架Google Play潜伏两小时定时弹窗诱导侧载安装BankBot银行木马案.md`）：`129e8d59f2e3a6f0ac4c98bfd12f9fb5d38176164ff5cf715e7e082ab33fffb6`、`138e3199d53dbbaa01db40742153775d54934433e999b9c7fcfa2fea2474ce8d`、`3a3c5328347fa52383406b6d6ca31337442659ae8fafdff0972703cb49d97ac2`、`3f71c21975d51e920f47f6ec6d183c1c4c875fac93ce4eacc5921ba4f01e39d3`、`89f537cb4495a50b082758b34e54bd1024463176d7d2f4a445cf859f5a33e38f`
* [New Campaigns Spread BankBot Banking Malware Through Google Play Timer Droppers](https://www.welivesecurity.com/2017/11/21/new-campaigns-spread-banking-malware-google-play)
* SHA-256：`cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15`（2026 年 3 月关联 BankBot `Fotoğraf` 土耳其语投放器实样）
* 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BankBot_cadcce6d4088_cadcce6d4088c72fd0779d59d00f5753eaab585a263e3c92374df29ae767ac15.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BankBot_cadcce6d4088c72f.apk`
