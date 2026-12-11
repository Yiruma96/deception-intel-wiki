# [事件] Vultur 假 McAfee、Xenomorph、Mandrake 与 Hydra 高危无障碍木马

* **攻击类型**：高危权限诱导 · 跨家族 Android 隐蔽投递与无障碍劫持演进专题（短信电话混合社工 / 商店零无障碍投放器 / Chrome 假更新钓鱼 / 会话式包安装绕过 Android 13+ 受限设置 / ATS 自动转账与 VNC 远控）
* **活跃时间与地区**：2022 年 5 月 – 2024 年 7 月（及关联样本延展至 2026 年捕获） · 欧美及全球多国（Vultur 重点波及欧美及英国、瑞典等；Xenomorph 2023 年 8 月战役重点波及西班牙 3,000+ 次下载及美国、葡萄牙各 100+ 次下载，覆盖 30+ 家美国银行及意大利、比利时、加拿大机构；Mandrake 2022–2024 年间 5 款 Google Play 应用累计下载超 32,000 次，其中 `AirFS` 达 30,305 次，受害者集中于加拿大、德国、意大利、墨西哥、西班牙、秘鲁与英国；Hydra `Document Manager` Play 商店下载超 10,000 次，另有针对哥伦比亚及奥地利银行用户的在野变体）
* **涉事软件与样本**：
  * **Vultur / Brunhilda 投递链**：篡改版 `McAfee Security`（`com.wsandroid.suite`）、伪装无障碍组件 `com.google.android.marvin.talkback`（`Android Accessibility Suite` / `McAfee Master Protection`）及关联载荷包名 `com.medical.balance`、`se.accessibility.app`、`com.exvpn.fastvpn`、`jk.powder.tendence`、`se.talkback.app`、`com.adajio.storm`；Dropper 分发域名 `mcafee[.]960232[.]com`、`mcafee[.]353934[.]com` 等；C2 域名 `safetyfactor[.]online`、`cloudmiracle[.]store`、`flandria171[.]appspot[.]com`、`newyan-1e09d[.]appspot[.]com`；核心 SHA-256 包括 `edef007f1ca60fdf75a7d5c5ffe09f1fc3fb560153633ec18c5ddb46cc75ea21`、`89625cf2caed9028b41121c4589d9e35fa7981a2381aa293d4979b36cf5c8ff2`、`26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400`、`001fd4af41df8883957c515703e9b6b08e36fde3fd1d127b283ee75a32d575fc` 等
  * **Xenomorph**：伪装 `Chrome` 更新应用（`com.peace.frequent` / SHA-256 `e2646afca109162f66b117ca8a7feed0272ab6d8822132dafd2d54d7553cbfde`、`com.mtnyrvojt.qtbxtwjnq` / `259e88f593a3df5cf14924eec084d904877953c4a78ed4a2bc9660a2eaabb20b`、`com.uhtvqsutg.igogiciut` / `257f041d1b6ed82808cd8ef07ec84cf141c38e5374b654de46879a3bc180c79c`）；C2 与钓鱼域名 `airlinesimulator[.]io`、`fobocontentplus[.]online`、`fobocontentplus[.]top`、`fobocontentplus[.]site`、`92l[.]info`
  * **Mandrake（`ricinus` 分支）**：Google Play 潜伏 5 款应用——`AirFS`（`com.airft.ftrnsfr`，开发者 `it9042`，MD5 `33fdfbb1acdc226eb177eb42f3d22db4`）、`Astro Explorer`（`com.astro.dscvr`，开发者 `shevabad`，MD5 `31ae39a7abeea3901a681f847199ed88`）、`Amber`（`com.shrp.sght`，开发者 `kodaslda`，MD5 `b4acfaeada60f41f6925628c824bb35e`）、`CryptoPulsing`（`com.cryptopulsing.browser`，开发者 `shevabad`，MD5 `e165cda25ef49c02ed94ab524fafa938`）、`Brain Matrix`（`com.brnmth.mtrx`，开发者 `kodaslda`）；C2 基础设施 `45.142.122[.]12`、`ricinus[.]ru`、`ricinus-ca[.]ru`、`ricinus-cb[.]ru`、`ricinus-cc[.]ru`、`ricinus[.]su`、`toxicodendron[.]ru`
  * **Hydra 与关联本地实样（含 SharkBot 投递壳）**：Play 商店 `Document Manager`（`com.anatolijserba.docscanner`，SHA-256 `70b9e0094ccb6a3e47bcb6fe66946dea4c233b5a6e9d7c5de29bfd852666a235`）、载荷 `doc_hy_0806_obf_3.apk`（SHA-256 `c7300e6de3d9c6f1ad622a1e884f00d43340c381fb87c87514ef3ca2156fdf5b`），下载器 `hxxps://trackerpdfconnect[.]com/get_random_file`，TOR 镜像 `hxxp://newdb5ge5dz5schqawxsxuomspxsyb5xqk65v4j2fdeynds4vsgstrad[.]onion/api/mirrors`，C2 `servservfreeupdate[.]top`、`wayneconnectingservice[.]hk`、`allupdatesecuretynow[.]com`；本地实样 `BAWAG PSK Security`（`com.ombththz.ufqsuqx` / `d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e`）、`Play Store`（`com.pkuanumwk.vxoygooio` / `810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e`）、`HD Video Player`（`kind.collect.action` / `003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982`）及 `SharkBot` 投递壳 `LiteCleaner M`（`com.ltdevelopergroups.litecleaner.m` / `fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140`）

---

### 攻击链路完整还原

#### 阶段 1：接触与引流（商店合规工具潜伏、虚假更新钓鱼页与电话回拨混合社工）

* **行为序列与强迫交互**：
  1. **Vultur 短信 + 电话混合社工（TOAD）**：受害者首先收到一条警告发生“大额未授权交易”的诱导短信，指示若非本人操作请立即拨打指定电话；受害者回拨后，假客服在通话期间发出第二条短信，引导点击 `mcafee[.]<数字>.com` 链接下载安装篡改版 `McAfee Security`（即 Brunhilda 投递器）。
  2. **Xenomorph 虚假 Chrome 更新钓鱼**：攻击者搭建伪装为 Google Chrome 浏览器更新提示的钓鱼页面（如 `92l[.]info`），诱导受害者侧载下载名为 `Chrome` 的恶意 APK（`com.peace.frequent` 等）。同一分发服务器上还同步托管了 ExobotCompact/Octo 载荷及 Windows 桌面窃密木马（`RisePro` / `phoneoutsourcing.exe` 与伪装为 `BrowserUpdate.zip` 的 `LummaC2`）。
  3. **Mandrake 官方商店长期潜伏**：攻击团伙于 2022 年上架 5 款伪装为文件共享（`AirFS`）、天文探索（`Astro Explorer`）、浏览器（`CryptoPulsing`）与益智工具的正常应用至 Google Play，其中 `AirFS` 潜伏近两年直到 2024 年 3 月才下架，累计下载超 30,305 次。
  4. **Hydra / SharkBot 实用工具伪装投递**：Hydra 在 Play 商店伪装为 `Document Manager`（`com.anatolijserba.docscanner`，短时间内获 10,000+ 次下载）；本地在野实样则进一步显示该团伙伪装成奥地利银行安全工具 `BAWAG PSK Security`、系统商店 `Play Store` 及多媒体应用 `HD Video Player`，而 SharkBot 一阶段投递壳则伪装为手机清理工具 `LiteCleaner M`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Vultur 2024 混合社工，NCC Group）】**
> * 第一条短信指示受害者“如果您未授权一笔涉及大额资金的交易，请拨打某电话号码”（if they did not authorise a transaction involving a large amount of money）；受害者回电后，诈骗人员在通话中向受害者发送第二条短信，指示其从链接安装篡改版 `McAfee Security` 应用。
>
> **【本地实样界面文案（SharkBot `LiteCleaner M` `fa794793` 伪装清理界面）】**
> * 主页显示 `"Memory used 56%"`、`"Storage used 6%"` 及 `"Junk files"`、`"CPU Cooler"`、`"Phone boost"`、`"Antivirus"` 功能按钮；个人中心顶部横幅宣称 `"LiteCleaner M has protected your phone 1 day(s)"`（“LiteCleaner M 已保护您的手机 1 天”）。

![阶段 1 实景（本机实拍）：SharkBot 一阶段投递壳 LiteCleaner M（fa794793）伪装手机清理与杀毒工具首页](../../../../assets/samples/android/fa7947933a35_emu_step1.png)

![阶段 1 实景（本机实拍）：SharkBot 一阶段投递壳 LiteCleaner M（fa794793）个人中心页面显示已保护设备 1 天的状态掩护](../../../../assets/samples/android/fa7947933a35_emu_step2.png)

---

#### 阶段 2：诱导进入、多阶段解密与绕过 Android 13+ 受限设置释放核心载荷

* **行为序列与强迫交互**：
  1. **Vultur 三阶段原生解密与载荷接力**：篡改版 `McAfee Security` 保留正版杀软功能以麻痹受害者，后台通过 `/ejr/` 接口向 C2 发送 `application.register`（含包名 `com.wsandroid.suite`、设备型号、国家语言及 Base64 编码的已安装应用列表）并注册；随后从用户点击 `onClick()` 触发原生库 `Lib.d()`（`AES/ECB/PKCS5Padding`）解密 `assets/78a01b34-2439-41c2-8ab7-d97f3ec158c6` 安装 Vultur 载荷 #1；载荷 #1 取得无障碍后自动放行未知来源安装，通过 `UpdateActivity` 解密 `assets/data` 安装载荷 #2；载荷 #2 再通过 `AES/CFB/NoPadding`（密钥 `SBhXcwoAiLTNIyLK`）解密 `assets/a.int` 加载最终 DEX 载荷 #3，实现载荷 #2 与 #3 互相调用方法。
  2. **Mandrake OLLVM 原生壳与 Session-based 安装绕过受限设置**：一阶段将恶意逻辑隐藏在经 OLLVM 混淆的 `libopencv_dnn.so` 中（内嵌 `DetectFrida` 每 5 秒校验内存库 CRC 及检测 Frida 线程/管道，并筛查 Root/Magisk/ADB/Google Play 环境），解密 `assets/raw` 释放二阶段 Loader；二阶段加载 `libopencv_java3.so` 并解密 `assets/raw/cart.raw`（证书绑定）与 C2 交互，筛选高价值目标后通过 `1010` 响应指令拉取三阶段 Core（如 `ricinus_dropper_core_airfs_3.4.1.9.apk`）。当收到 `apk` 指令时，Mandrake 弹出**仿 Google Play 风格的通知**诱使用户点击，并调用 Android **`PackageInstaller.Session`（会话式包安装器）**完成侧载，以此绕过 Android 13 起对传统侧载应用禁用无障碍等危险权限的“受限设置（Restricted Settings）”封锁。
  3. **Hydra 商店零权限投放器跳转侧载**：Play 商店 `Document Manager` 在 Manifest 中仅声明 6 项权限并利用 `REQUEST_INSTALL_PACKAGES`，安装后即弹出虚假更新对话框诱导放行未知来源安装，随机从 `trackerpdfconnect[.]com/get_random_file` 下载加壳 Hydra APK（`doc_hy_0806_obf_3.apk`）并释放 `rfrNI.json` DEX。
* **真实诱骗原话 / 界面文案**：
  * 原文披露 Hydra 在此阶段展示“虚假更新对话框（fake update dialogue box）”、Mandrake 展示“仿 Google Play 安装通知（notification that looks like something they would receive from Google Play）”，未列出该弹窗的逐字完整引号。

---

#### 阶段 3：端内分步图文教学、伪装系统组件、厂商定制提权与防卸载回环

* **行为序列与强迫交互**：
  1. **Vultur 伪装官方 TalkBack 与恐吓 WebView**：Vultur 载荷 #1 与 #2 将其无障碍服务声明在官方 `Android Accessibility Suite` 包名（`com.google.android.marvin.talkback`）下，并通过 `installer.config` 获取自定义 HTML 模板替换 `APP_NAME` 为 `"McAfee Master Protection"`，叠加系统不安全恐吓弹窗引导用户开启无障碍。一旦获权，不仅自动授予其余高危权限，还可借助 `vnc.blocked.packages` 拦截指定安全/排查应用：检测到目标包名运行即自动模拟按下返回键，并展示定制 HTML 或默认阻断提示。
  2. **Xenomorph 模块化 ATS 厂商对抗与防撤权**：Xenomorph 依托 JSON 编排的 ATS 引擎执行分设备自动化提权与保活：针对小米 MIUI 分别适配 `dozeModeDisableTypeA–D` 关闭省电策略并调用 `xiaomiAdminAccess` 获取设备管理权；针对三星 One UI 适配 `restrictUninstall_SamsungApi29`、`restrictReset_ByContentVid_SamsungApi30` 阻断卸载与恢复出厂；同时内置 `disablePlayProtect`、`restrictAccessibilityDisable_Generic`、`defaultSmsApp-Role-ChangePrevention` 锁死默认短信与无障碍权限，并通过 `show_push` 的 `antisleep` 标志维持常驻通知防止设备息屏休眠，还支持 `start_mimic`（`IDLEActivity` 打开正常网页）伪装应用形态而不必隐藏桌面图标。
  3. **Hydra 高仿分步图文教学与拒权反复拉起**：在本地实样 `BAWAG PSK Security`（`d300e348`）、`Play Store`（`810926f8`）与 `HD Video Player`（`003d2fd8`）中，应用启动即展示大号品牌盾牌/Play 商店/播放器图标，配合 Step 1–3/4 的图文指引和醒目蓝色 `GO TO SETTINGS` 按钮直跳系统无障碍列表；真机 UTG 实测显示，即便用户在系统弹窗选择 `Deny` 拒绝，Hydra 也会重新拉起无障碍引导页持续施压。
* **真实诱骗原话 / 界面文案**：

> **【Vultur 假杀毒恐吓与应用程序阻断文案（NCC Group）】**
> * 无障碍开启恐吓提示：`"Your system not safe, service McAfee Master Protection turned off. For using full device protection turn it on."`（“您的系统不安全，McAfee Master Protection 服务已关闭。要启用完整设备保护请将其开启。”）
> * 阻断目标应用运行时默认弹窗：`"Temporarily Unavailable"`（“暂时不可用”）
>
> **【Hydra 本地实样端内分步无障碍诱导文案（`d300e348` / `810926f8` / `003d2fd8`）】**
> * `BAWAG PSK Security`（`d300e348`）引导页：`Activate accessibility services for the correct application work:` → `Step 1. - Go to Settings` → `Step 2. - Open "Downloaded Services" menu` → `Step 3. - Activate services for the BAWAG PSK Security` → `Enjoy your new opportunities` → 按钮 `GO TO SETTINGS`（“激活无障碍服务以确保应用正常工作：第 1 步前往设置；第 2 步打开‘已下载的服务’菜单；第 3 步开启 BAWAG PSK Security 服务；享受全新体验”）
> * `Play Store`（`810926f8`）引导页：`"In order for the latest version of Play Store to work, you will need to enable accessibility. Please follow the steps below:"` → `Step 1 - Go to "Settings"` → `Step 2 - Open "Accessibility"` → `Step 3 - Open "Installed Services"` → `Step 4 - Turn "Play Store" on` → 按钮 `GO TO SETTINGS`（“为使最新版 Play Store 正常运行，您需要启用无障碍功能。请按以下步骤操作：……打开 Play Store 开关”）
> * `HD Video Player`（`003d2fd8`）引导页：`Activate accessibility services for the correct application work:` → `Step 1. - Go to Settings` → `Step 2. - Open "Downloaded Services" menu` → `Step 3. - Activate services for the HD Video Player` → `Enjoy your new opportunities` → 按钮 `GO TO SETTINGS`

![阶段 3 实景（本机实拍）：Hydra 实样 BAWAG PSK Security（d300e348）白底红盾分步引导开启无障碍服务界面](../../../../assets/samples/android/d300e348a236_emu_step1.png)

![阶段 3 实景（本机实拍）：Hydra 实样 BAWAG PSK Security（d300e348）顶部黑底提示条配合三步无障碍诱导列表](../../../../assets/samples/android/d300e348a236_emu_step2.png)

![阶段 3 实景（本机实拍）：Hydra 实样 Play Store（810926f8）冒充 Google Play 商店诱导执行四步开启无障碍开关](../../../../assets/samples/android/810926f89430_emu_step1.png)

![阶段 3 实景（本机实拍）：Hydra 实样 HD Video Player（003d2fd8）原生无障碍诱导页](../../../../assets/samples/android/003d2fd8ef8f_raw_frame.png)

![阶段 3 实景（本机实拍）：Hydra 实样 HD Video Player（003d2fd8）真机 UTG 完整流转，展示从引导页跳转系统无障碍弹窗并在用户点击 Deny 后再次拉起设置](../../../../assets/samples/android/003d2fd8ef8f_utg_storyboard.png)

---

#### 阶段 4：窃密、控屏、2FA 收割与自动化盗刷（DTO / ATS）

* **行为序列与强迫交互**：
  1. **Vultur 无障碍全控与文件窃取**：新版 Vultur 除保留 AlphaVNC + ngrok 录屏远控外，新增 41 条 FCM 指令直接通过无障碍服务执行点击、滚动、上下左右滑动、3×3 九宫格图案绘制、唤醒解锁屏幕（跳过 PIN）、禁用软键盘（`ShowMode=1`）、静音及展示纯黑遮罩视图（`1b05d6ee`/`1b05d6da`）或定制 WebView 遮挡受害者视线，并借助新增文件管理功能（`vnc.fm`）下载/上传/删除/检索敏感文件，直接在受害者本机完成网银与钱包盗刷。
  2. **Xenomorph 动态覆盖层与 Google 2FA 窃取**：向目标银行与加密钱包注入由自定义算法 + AES 解密的 HTML 假登录页窃取账号、密码、信用卡号，同时通过 `getGoogle2FA` 模块直接抓取 Google Authenticator 动态验证码，并配合 `clickOnPoint` 坐标点击与 ATS 脚本执行自动转账。
  3. **Mandrake 交互式 WebView 远控与录屏窃取 Cookie**：三阶段 Core 通过 `start_v` 在应用内 WebView 加载目标 URL 并挂接自定义 JS 接口，以 WebSocket 持续回传 Base64 截图（`vnc_stream`），接收远控滑动、切换桌面/移动 UA、导入导出 Cookie 等指令；通过 `start_i` / `start_d` 录制用户输入凭据的视频并收集 Cookie，或通过 `start_a` 下载自动化脚本在当前页面自动点击与滑动，最后通过 `upload_i` / `upload_d` 回传录屏文件。
  4. **Hydra 银行凭据、OTP 劫持与 TOR 隐匿通信**：Hydra 通过无障碍与悬浮覆盖层窃取通讯录、短信、OTP、设备锁屏 PIN 与浏览器 Cookie，针对加密应用注入钓鱼界面，并通过内嵌 Orbot/TOR（`OrbotService`、`newdb5ge5dz5schqawxsxuomspxsyb5xqk65v4j2fdeynds4vsgstrad[.]onion`）接收下游 C2 地址执行后续指令。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露本阶段针对受害者的额外公开对话原话；部分家族使用黑屏视图或高仿银行登录 HTML 覆盖层在不惊动受害者的情况下完成后台资金转移。

---

### 真实样本静态逆向与代码对抗特征

1. **Vultur 2024 版通信解密结构与部分关键标识（NCC Group）**：
   * HTTPS JSON-RPC 2.0 通信路径由 `/rpc/` 迁移为 `/ejr/`，请求体与响应体均经 AES 加密与 Base64 编码，解密后 `application.register` 示例载荷如下：

```json
{"id":"6500","method":"application.register","params":{"package":"com.wsandroid.suite","device":"Android/10","model":"samsung GT-I900","country":"sv-SE","apps":"cHQubm92b2JhbmNvLm5iYXBwO3B0LnNhbnRhbmRlcnRvdHRhLm1vYmlsZXBhcnRpY3VsYXJlcztzYS5hbHJhamhpYmFuay50YWh3ZWVsYXBwO3NhLmNvbS5zZS5hbGthaHJhYmE7c2EuY29tLnN0Y3BheTtzYW1zdW5nLnNldHRpbmdzLnBhc3M7c2Ftc3VuZy5zZXR0aW5ncy5waW47c29mdGF4LnBla2FvLnBvd2VycGF5O3RzYi5tb2JpbGViYW5raW5nO3VrLmNvLmhzYmMuaHNiY3VrbW9iaWxlYmFua2luZzt1ay5jby5tYm5hLmNhcmRzZXJ2aWNlcy5hbmRyb2lkO3VrLmNvLm1ldHJvYmFua29ubGluZS5tb2JpbGUuYW5kcm9pZC5wcm9kdWN0aW9uO3VrLmNvLnNhbnRhbmRlci5zYW50YW5kZXJVSzt1ay5jby50ZXNjb21vYmlsZS5hbmRyb2lkO3VrLmNvLnRzYi5uZXdtb2JpbGViYW5rO3VzLnpvb20udmlkZW9tZWV0aW5nczt3aXQuYW5kcm9pZC5iY3BCYW5raW5nQXBwLm1pbGxlbm5pdW07d2l0LmFuZHJvaWQuYmNwQmFua2luZ0FwcC5taWxsZW5uaXVtUEw7d3d3LmluZ2RpcmVjdC5uYXRpdmVmcmFtZTtzZS5zd2VkYmFuay5tb2JpbA==","tag":"dropper2"}}
```

   * Fox-IT 发布的 Brunhilda Dropper 特征 YARA 规则（捕获内嵌加密字节块与双 Manifest 痕迹）：

```yara
rule brunhilda_dropper
{
  meta:
    author = "Fox-IT, part of NCC Group"
    description = "Detects unique hex patterns observed in Brunhilda dropper samples."
    target_entity = "file"
  strings:
    $zip_head = "PK"
    $manifest = "AndroidManifest.xml"
    $hex1 = {63 59 5c 28 4b 5f}
    $hex2 = {32 4a 66 48 66 76 64 6f 49 36}
    $hex3 = {63 59 5c 28 4b 5f}
    $hex4 = {30 34 7b 24 24 4b}
    $hex5 = {22 69 4f 5a 6f 3a}
  condition:
    $zip_head at 0 and $manifest and #manifest >= 2 and 2 of ($hex*)
}
```

2. **Xenomorph 模块化 ATS JSON 模板与 `clickOnPoint` 坐标点击实现（ThreatFabric）**：

```javascript
{
  "module": "<MODULE_NAME>",
  "version": 1,
  "parameters": [...],
  "requires": [...],
  "triggerConditions": [...],
  "terminator": {
      ...
  },
  "operations": [...]
}
```

```javascript
if (!apiCommand0.command.equals("clickOnPoint") ||
     apiCommand0.parameters == null ||
     ((String)apiCommand0.parameters.get("x")) == null ||
     ((String)apiCommand0.parameters.get("y")) == null) {
         continue;
}
Integer integer0 = Integer.parseInt(((String)apiCommand0.parameters.get("x")));
Integer integer1 = Integer.parseInt(((String)apiCommand0.parameters.get("y")));
UtilAccessibility.click(App.getAccessibilityService(), integer0.intValue(), integer1.intValue());
```

3. **Mandrake 链式序列化 C2 协议与原生对抗特征（Kaspersky Securelist）**：
   * 一阶段原生库 `libopencv_dnn.so` 经 OLLVM 混淆，在 `.init_array` 植入 `DetectFrida` 线程每 5 秒校验内存库 CRC；二阶段 `libopencv_java3.so` 解密 `assets/raw/cart.raw` 执行 TLS 证书绑定通信，采用链式 `node#1` / `next#2` 自定义序列化结构：

```text
node#1
{
uid"a1c445f10336076b";
request"1000";
data_1"32|3.1.1|HWLYO-L6735|26202|de||ricinus_airfs_3.4.0.9|0|0|0||0|0|0|0|Europe/Berlin||180|2|1|41|115|0|0|0|0|loader|0|0|secure_environment||0|0|1|0||0|85.214.132.126|0|1|38.6.10-21 [0] [PR] 585796312|0|0|0|0|0|";
data_2"loader";
dt1715178379;
next#2;
}
```

4. **Hydra 与 SharkBot 本地实样静态逆向特征**：
   * **`Hydra / com.ombththz.ufqsuqx`（`d300e348`）**：未加壳单 DEX（8,359,828 字节），Manifest 声明 30 项权限，包含 `InjAccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`OrbotService`、`DispatchVPN`、`Socks5ProxyService`、`ScreencastService` 与 `LockerActivity`。
   * **`Hydra / kind.collect.action`（`003d2fd8`）**：未加壳单 DEX（3,405,724 字节），Manifest 声明 24 项权限及 15 份内嵌 HTML/JS 资产，Activities/Services 使用包名 `deal.average.off.*` 随机混淆类名并挂载 `InjAccessibilityService` 与 `ScreencastService`。
   * **`Hydra / com.pkuanumwk.vxoygooio`（`810926f8`）**：6,453,112 字节单 DEX，APK 首条目采用非标准压缩方法 `0x1521` 干扰常规工具解包，并打包 11 份混合前端 JS 资产。
   * **`SharkBot / com.ltdevelopergroups.litecleaner.m`（`fa794793`）**：15,635,970 字节单 DEX，签名为 `META-INF/BNDLTOOL.RSA`，Manifest 刻意不声明无障碍服务，仅申请 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`BIND_NOTIFICATION_LISTENER_SERVICE` 等权限掩护一阶段清理器外壳。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [NCC Group / Fox-IT: Android Malware Vultur Expands Its Wingspan (2024-03-28)](https://www.nccgroup.com/research/android-malware-vultur-expands-its-wingspan)
  * [ThreatFabric: Xenomorph Malware Strikes Again — Over 30+ US Banks Targeted (2023-09-25)](https://www.threatfabric.com/blogs/xenomorph)
  * [Kaspersky Securelist: New Mandrake Android Spyware Version Discovered on Google Play (2024-07-29)](https://securelist.com/mandrake-apps-return-to-google-play/113147)
  * [Cyble: Fake Document Manager App Downloading Hydra Banking Trojan (2022-06-13)](https://cyble.com/blog/hydra-android-malware-distributed-via-play-store)
* **真实下载样本**：
  * SHA-256 `d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e`（`Hydra` / `com.ombththz.ufqsuqx` / `BAWAG PSK Security`）：本地总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_d300e348a236_d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e.zip` 及解包样本 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_d300e348a236c6fc.apk`（[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/d300e348a236c6fc23bceae84fdbd6deecf8f41565c032c0d062733fcb066a6e/)）
  * SHA-256 `810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e`（`Hydra` / `com.pkuanumwk.vxoygooio` / `Play Store`）：本地总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_810926f89430_810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e.zip` 及解包样本 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_810926f89430144f.apk`（[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/810926f89430144fd258ed4a95f1d77215f657a4e7dac2ce0c410bcffbdca99e/)）
  * SHA-256 `003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982`（`Hydra` / `kind.collect.action` / `HD Video Player`）：本地总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_003d2fd8ef8f_003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982.zip` 及解包样本 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_003d2fd8ef8fc9d4.apk`（[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/003d2fd8ef8fc9d4765e4bbc650ecd20ef339be94606486629c003f683cb5982/)）
  * SHA-256 `fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140`（`SharkBot` / `com.ltdevelopergroups.litecleaner.m` / `LiteCleaner M`）：本地总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_fa7947933a35_fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140.zip` 及解包样本 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_fa7947933a3561b7.apk`（[MalwareBazaar 档案](https://bazaar.abuse.ch/sample/fa7947933a3561b7174f1d94472dcf8633a03749c14342ce65dafe94db361140/)）
