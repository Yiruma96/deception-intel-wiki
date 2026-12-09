# [事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马

* **攻击类型**：Android 移动银行木马（Mobile Banking Trojan，ERMAC 家族演进分支）· 多品牌热点壳伪装、冷启动单空格透明页、系统级 `type=2006` 全屏 WebView 引导、`Android.onData` JS 桥跳转、无障碍服务名冒充系统能力词/数字后缀规避、不可聚焦设置页悬浮引导层、`PendingIntent` 2–3 秒拒权死循环、本地混淆 HTML 银行覆盖层注入与黑屏远程操控窃密。
* **活跃时间与地区**：2024 年真机 UTG 实测多组变体持续活跃至 `2025-01-10` 捕获 Hook v3 样本；通过西班牙银行 `BBVA`、系统更新器 `Chrome Update`、流媒体 `FlexTV`、成人主题 `tiktok+18` 及 `Googlecom` 等多主题外壳面向欧美及全球 Android 用户广泛投毒（原档案未披露具体感染规模与涉案总金额）。
* **涉事软件与样本**：
  * **恶意家族**：`Hook`（ERMAC 分支，`Hook v3` 及 2024 年多主题变体）
  * **关联实样与伪装载体全量枚举**：
    1. **`Chrome Update` 伪装样本（Hook v3）**：包名 `com.pxqqxxcnm.osmcneyig`，`minSdk=27 -> targetSdk=28`，证书 `CN=autotypicPapilionaceae, OU=AU, O=autotypicPapilionaceae, C=AU`，33 项权限，加壳隐藏 DEX 调用并在 `assets/` 内嵌 7 份随机命名 HTML/文本覆盖资产，首次捕获 `2025-01-10`，SHA-256 `bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b`（总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_bba4e2c4bcd1_bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_bba4e2c4bcd19f41.apk`）
    2. **`HOOK` 通用无障碍伪装样本**：包名 `com.yogadisodoxatuse.fapeze`（`1,144,704` 字节），无障碍服务名 `Accessibility`（类名 `com.vuraxafixihi.paferazo.suhuzulexoliro.cabobohadamino`），13 个禁用品牌图标别名，35 项权限，SHA-256 `d37a174544220e93a0425afce2b1e76b8b29c97ce18588037ae76b45c26d08b8`（总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_d37a174544220e93.apk`）
    3. **西班牙 `BBVA` 银行仿冒样本**：包名 `com.fisececitinoje.lalole`（`2,913,232` 字节），桌面名 `BBVA`，无障碍服务名 `BBVA4`（类名 `com.pucovilejedilizu.cerodu.gehaxepojilo.xobopabepuwi`），11 个品牌图标别名，35 项权限，SHA-256 `bc0b22a27dc2865e3194c23a0555fb791a17da00ed8935b7d0a118262c786f0b`（总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_bc0b22a27dc2865e.apk`）
    4. **`FlexTV` 影视壳样本**：包名 `com.gohaxacupumasa.kipo`（`2,934,135` 字节），桌面与无障碍服务名 `FlexTV`（类名 `com.pavotekehigo.ruwuga.johimusuwoyu.zawirepaza`），10 余个品牌图标别名，35 项权限，SHA-256 `ef9c1ee9c06e8f6f92e9388e445d268072a321a4bf77704054dfdfbc68bd8830`（总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_ef9c1ee9c06e8f6f.apk`）
    5. **`Googlecom` 仿冒样本**：包名 `com.sonirupiwebidoti.geyosego`（`1,143,084` 字节），桌面名 `Googlecom`，无障碍服务名 `Contacts`（类名 `com.repexetuzibi.zucu.cisehe.nalamoti`），11 个品牌图标别名，35 项权限，SHA-256 `c5c5a99fb79efb383586ed7f7e16419dbb2b02a829aa0f976eadce9581edba44`（本地实体：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__c5c5a99fb7.apk`）
    6. **`tiktok+18` 成人社工诱饵样本**：包名 `com.mugitepefaxade.ponowe`（`2,934,067` 字节），桌面与无障碍服务名 `tiktok+18`（类名 `com.cinuxexasuba.zidogi.zonizafi.xuvisapabovijovu`），10 余个品牌图标别名，35 项权限，SHA-256 `9f17fc20c5c725707168b93690063638cb6e5b3a7b77b3e826e8458a79eb36e2`（本地实体：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__9f17fc20c5.apk`）
  * **高危权限与三件套组件**：普遍声明 `BIND_ACCESSIBILITY_SERVICE`（`typeAllMask`、`canRetrieveWindowContent`、`canPerformGestures`、`flagRequestFilterKeyEvents`、`flagRetrieveInteractiveWindows`）、`BIND_DEVICE_ADMIN`、`NotificationListenerService`（通知监听）、`SYSTEM_ALERT_WINDOW`（`type=2006` / `TYPE_APPLICATION_OVERLAY`）、`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借系统更新、影视与银行热点壳分发，冷启动单空格透明空白页

* **行为序列与强迫交互**：
  1. 攻击者将木马广泛伪装为系统更新（`Chrome Update`）、流行短剧/影视应用（`FlexTV`）、成人社工诱饵（`tiktok+18`）、谷歌系工具（`Googlecom`）或欧洲银行应用（`BBVA`）诱导下载安装。
  2. 用户点击桌面图标启动后，主入口 Activity（如 `hazusovahivi`、`yamixesojotawe`、`saxixi`、`zopulalekutu`、`duxazociwudexa`）使用全透明无标题主题（`Theme.Translucent.NoTitleBar` / `@style/ACL`）配合 `noHistory` 与 `excludeFromRecents`，仅执行 `new TextView(this); textView.setText(" "); setContentView(textView)` 渲染一个单空格空白界面，不展示任何真实业务内容，静默检测无障碍状态后即进入强迫诱导流。
* **真实诱骗原话 / 界面文案**：

> **【各变体冷启动伪装载体名与空白占位实测】**
> * 桌面应用名称：`Chrome Update` / `BBVA` / `FlexTV` / `Googlecom` / `tiktok+18` / `HOOK`
> * 冷启动入口界面文本：`" "`（仅单个空格字符，无任何功能说明或取消按钮）

#### 阶段 2：全屏 `type=2006` WebView 悬浮引导与 `Android.onData` JS 桥跳转

* **行为序列与强迫交互**：
  1. 当检测到无障碍服务尚未启用时，部分变体（如 `BBVA`、`FlexTV`、`Googlecom`、`HOOK`）立即以系统级悬浮窗 `Window.setType(2006)` 弹出全屏 WebView 引导页（如 `vixabafi`、`yifakunuvaka`、`mugohofijagu`、`nazemidu`、`toyuvovihinipe`）。
  2. WebView 解码 DEX 内 Base64（或远端下发）的多语言 HTML 模板，替换 `<html lang>` 及 `%Enable_Accessibility_Service%` 占位符为当前伪装品牌名，并注入名为 `"Android"` 的 JS 桥（`WebAppInterface.onData`）。用户点击页面按钮即触发跳转系统设置；在 `BBVA` 变体中，获全基础权限后还会先构造 `ACTION_APPLICATION_DETAILS_SETTINGS` 打开本应用详情页，引导用户在 Android 13+ 右上角菜单放行“受限设置”。
* **真实诱骗原话 / 界面文案**：

> **【WebView 引导模板占位符与通知栏催促原文（真机 UTG 与 DEX 实测）】**
> * HTML 模板占位符（`FlexTV` 运行时替换）：`"%Enable_Accessibility_Service%"`（运行时替换为 `"FlexTV"`）
> * 真机实测常驻通知栏诱导提示：`HOOK` 显示 `"Enable Accessibility"`、`BBVA` 显示 `"Enable BBVA4"`、`FlexTV` 显示 `"Enable FlexTV"`、`Googlecom` 显示 `"Enable Contacts"`（启用对应服务）
> * *注：`BBVA`（`s227`/`s228`）、`FlexTV`、`Googlecom` 与 `tiktok+18` 实样中引导 HTML Base64 正文在本地包内已剥离或由远端动态填充。*

#### 阶段 3：伪装系统无障碍服务名、设置页叠加浮层与 2 秒 `PendingIntent` 死循环逼权

* **行为序列与强迫交互**：
  1. 应用随即拉起 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 跳转系统无障碍服务列表。为对抗“应用名与服务名不一致”检查与用户戒心，样本采取高度迷惑的命名策略：`HOOK` 直接将服务命名为系统通用词 `"Accessibility"`；`Googlecom` 将服务命名为系统应用词 `"Contacts"`；`BBVA` 则刻意添加数字后缀命名为 `"BBVA4"`。
  2. 在系统无障碍服务说明栏（`android:description`）中，各变体统一写入极具欺骗性的英文提示，引导用户误以为只是“重启故障开关”，完全隐瞒读屏、按键记录与手势操控能力。
  3. 跳转设置页的同时，恶意程序立即在系统设置页上方叠加不可聚焦（点击穿透）的 `TYPE_APPLICATION_OVERLAY` WebView 指引遮罩（如 `segipadewezise`、`kerafehocu`、`vifolulasomitayu`、`jaxafakawoke`、`maxiyayohoki`，小米且 SDK≥29 机型贴合底部 `gravity=80` 渲染）。若用户点击系统警告弹窗的 `Deny` 拒绝或试图返回逃离：
     - `BBVA` 通过 `onKeyDown` 直接拦截并吞掉 `HOME(3)` / `BACK(4)` / `MENU(82)` 物理与导航键，`onBackPressed()` 亦无条件重走 `work()`；
     - `tiktok+18` 在服务未开启/被关闭时弹出 Toast `"accessibility disconnected"` 并拉回前台；
     - 各变体均以 `Handler.postDelayed(..., 2000 / 3000)` 配合 `PendingIntent.getActivity(...).send()` 每 2–3 秒强制重拉自身或重跳无障碍设置页（真机 UTG 实测 `BBVA4` 点击 Deny 后 2 秒内即复现 `RELAUNCHED_A11Y_SETTINGS` 重拉）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装名称与“先关再开”欺骗说明原文（`strings.xml` 与真机 UTG 实测）】**
> * 系统列表服务名：`"Accessibility"`（`HOOK` 样本） / `"Contacts"`（`Googlecom` 样本） / `"BBVA4"`（`BBVA` 样本） / `"FlexTV"` / `"tiktok+18"`
> * 服务说明（`text_accessibility_service_description`）：`"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已经处于开启状态，请先关闭再重新打开。）
> * 服务关闭/拒权告警 Toast（`tiktok+18` 样本）：`"accessibility disconnected"`（无障碍连接已断开）
> * 设备管理器说明（`adm`）：`"Add application to admin"`（将应用添加到设备管理器）

![阶段 3a 实景（本机实拍）：HOOK 样本（d37a17454422）真机 7 帧 UTG 流转，展示将无障碍服务直命名为 Accessibility（鱼钩图标）、"If accessibility permission has been on, please turn off then turn on." 描述及系统全控制确认框](../../assets/samples/android/d37a17454422_utg_storyboard.png)

![阶段 3b 实景（本机实拍）：HOOK 样本（d37a17454422）在系统无障碍列表页伪装为系统词 Accessibility（Off）高清单帧](../../assets/samples/android/d37a17454422_raw_frame.png)

![阶段 3c 实景（本机实拍）：西班牙 BBVA 样本（bc0b22a27dc2）真机 6 帧 UTG 流转，展示服务名数字后缀 BBVA4 伪装、先关再开描述以及点击 Deny 后 2 秒重拉无障碍设置（RELAUNCHED_A11Y_SETTINGS）](../../assets/samples/android/bc0b22a27dc2_utg_storyboard.png)

![阶段 3d 实景（本机实拍）：BBVA 样本（bc0b22a27dc2）通知栏催促 "Enable BBVA4" 与列表项 BBVA4 高清单帧](../../assets/samples/android/bc0b22a27dc2_raw_frame.png)

![阶段 3e 实景（本机实拍）：Googlecom 样本（c5c5a99fb79e）真机 7 帧 UTG 流转，展示将无障碍服务冒充系统通讯录 Contacts 并持续推送 "Enable Contacts" 通知](../../assets/samples/android/c5c5a99fb79e_utg_storyboard.png)

![阶段 3f 实景（本机实拍）：FlexTV 样本（ef9c1ee9c06e）真机 7 帧 UTG 流转，展示 "Enable FlexTV" 通知及服务详情页 "If accessibility permission has been on, please turn off then turn on." 话术](../../assets/samples/android/ef9c1ee9c06e_utg_storyboard.png)

![阶段 3g 实景（本机实拍）：FlexTV 样本（ef9c1ee9c06e）系统无障碍列表项高清单帧](../../assets/samples/android/ef9c1ee9c06e_raw_frame.png)

#### 阶段 4：动态图标变脸隐匿、拉起真银行 App、HTML 覆盖层注入与黑屏劫持

* **行为序列与强迫交互**：
  1. **多品牌图标别名动态换脸**：各 2024 年变体在 `AndroidManifest.xml` 中均预置 10–13 个默认禁用（`enabled=false`）的 `activity-alias`（涵盖 `Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`YouTube`、`Chrome`、`Instagram`、`TikTok`、`Telegram` 等）。获权后，木马根据受害者机上已安装应用清单通过 `setComponentEnabledSetting`（`enableIcon`/`disableAll`）切换为对应大厂图标与名称藏匿自身。
  2. **拉起真银行并注入本地/远端 WebView 覆盖层**：`BBVA` 样本获权后自动调用 `successWork()` 按内置目标包名清单拉起真实银行或社交应用；`Chrome Update`（Hook v3）虽对主 DEX 加壳，但在 `assets/` 内直接内嵌 7 份随机命名的 HTML/文本覆盖模板（如 `assets/eixrdjnj.html`、`assets/yrvbfrhb/ugiyvybx.html`、`assets/quunypxx/qfrqxwtc.html`），当检测到目标银行与加密钱包应用切至前台时瞬时注入高仿登录/PIN/助记词覆盖窗窃密。
  3. **黑屏遮罩与远控/防撤权自保**：无障碍服务类（如 `zawirepaza`、`cabobohadamino`、`xuvisapabovijovu`）内嵌 `BTC/ETH` 钱包地址正则匹配，具备 `openFake`、`injectView`、`permissionClick`、`keylogger`、`readPush`、`getClipboard`、`addBlackView`（黑屏遮罩）、`addWaitView`、`blockDeleteBots` 与 `exitSettings`（278 指令）等功能，结合 `BIND_DEVICE_ADMIN` 与 `onDestroy` 自重启防止用户撤权或卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 `Chrome Update` 随机命名 HTML 资产内部展示给用户的具体银行覆盖层表单正文。

---

### 真实样本静态逆向与代码对抗特征

1. **冷启动单空格透明入口与 2–3 秒 `PendingIntent` 强迫重拉**：
   * 主 Launcher Activity 配置 `Theme.Translucent.NoTitleBar`、`noHistory=true`、`excludeFromRecents=true`，并以单空格占位替代业务 UI；拒权循环通过 `Handler.postDelayed`（2000ms / 3000ms）调用 `PendingIntent.getActivity(...).send()` 强行重建任务栈，同时 `onKeyDown` 拦截按键：
     ```java
     // 单空格透明入口（Hook_AccessibilityLabel13Alias / BBVA / FlexTV 共用范式）
     TextView textView = new TextView(this);
     textView.setText(" ");
     setContentView(textView);

     // 2~3 秒 PendingIntent 死循环重拉自身（e1.e.run / u2.h.a）
     PendingIntent.getActivity(activity, 0,
         new Intent(activity, activity.getClass()).setFlags(603979776), 67108864).send();
     ```
2. **双层悬浮 WebView 覆盖与小米机型专项适配**：
   * 引导阶段 `Window.setType(2006)` 全屏 WebView 注入 `addJavascriptInterface(new WebAppInterface(this), "Android")` 经 `Android.onData` 回调触发 `ACCESSIBILITY_SETTINGS` 跳转；跳转设置页后立即以 `TYPE_APPLICATION_OVERLAY`（`FLAG_NOT_FOCUSABLE`、小米且 `SDK_INT >= 29` 时设为 `gravity=80` 底部条状并追加 `CLEAR_TOP | SINGLE_TOP`）压栈于系统无障碍列表之上。
3. **10–13 组 `activity-alias` 多品牌变脸与 `targetSdk=28` 降级加壳（Hook v3）**：
   * 2024 年未加壳变体将全部业务包/类随机拼音化（如 `com.yogadisodoxatuse.fapeze`、`com.vuraxafixihi.paferazo.suhuzulexoliro.cabobohadamino`）并预设最多 13 个 `enabled=false` 的主流应用别名。
   * 2025 年 Hook v3（`Chrome Update` `bba4e2c4`）进一步将 `targetSdk` 刻意压低至 `28`（Android 9）以规避 Android 13+ 受限设置与后台启动收紧，主 DEX 经加壳隐藏全部敏感 API 调用，同时在 `assets/` 目录下保留 7 份随机命名的离线 HTML 覆盖层资产，并叠加无障碍 + 设备管理器 + 通知监听三组件权限底座。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报道 URL（本档案依据既有事件档案及 6 例关联本地在野 APK 样本真机 UTG 实测与逆向取证整理）。
* **真实下载样本**：
  * **实样 1：`Hook v3`（`Chrome Update` / `com.pxqqxxcnm.osmcneyig`）**（来源池：`live_malwarebazaar`，首次捕获 `2025-01-10`）
    * 完整 SHA-256：`bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hook_bba4e2c4bcd1_bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_bba4e2c4bcd19f41.apk`
  * **实样 2：`Hook`（`HOOK` / 无障碍名 `Accessibility` / `com.yogadisodoxatuse.fapeze`）**（`2024`）
    * 完整 SHA-256：`d37a174544220e93a0425afce2b1e76b8b29c97ce18588037ae76b45c26d08b8`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_d37a174544220e93.apk`
  * **实样 3：`Hook`（`BBVA` / 无障碍名 `BBVA4` / `com.fisececitinoje.lalole`）**（`2024`）
    * 完整 SHA-256：`bc0b22a27dc2865e3194c23a0555fb791a17da00ed8935b7d0a118262c786f0b`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_bc0b22a27dc2865e.apk`
  * **实样 4：`Hook`（`FlexTV` / `com.gohaxacupumasa.kipo`）**（`2024`）
    * 完整 SHA-256：`ef9c1ee9c06e8f6f92e9388e445d268072a321a4bf77704054dfdfbc68bd8830`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hook_ef9c1ee9c06e8f6f.apk`
  * **实样 5：`Hook`（`Googlecom` / 无障碍名 `Contacts` / `com.sonirupiwebidoti.geyosego`）**（`2024`）
    * 完整 SHA-256：`c5c5a99fb79efb383586ed7f7e16419dbb2b02a829aa0f976eadce9581edba44`
    * 本地实验库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__c5c5a99fb7.apk`
  * **实样 6：`Hook`（`tiktok+18` / `com.mugitepefaxade.ponowe`）**（`2024`）
    * 完整 SHA-256：`9f17fc20c5c725707168b93690063638cb6e5b3a7b77b3e826e8458a79eb36e2`
    * 本地实验库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hook__9f17fc20c5.apk`
