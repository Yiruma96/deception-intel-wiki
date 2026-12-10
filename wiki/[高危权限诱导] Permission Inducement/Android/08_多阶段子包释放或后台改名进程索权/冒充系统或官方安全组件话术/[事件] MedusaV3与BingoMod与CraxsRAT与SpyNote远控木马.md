# [事件] Medusa V3、BingoMod、CraxsRAT 与 SpyNote 远控木马

* **攻击类型**：高危权限诱导 · 短信钓鱼/仿冒应用侧载 + 假杀毒/假安全更新/本地品牌伪装诱导无障碍（`AccessibilityService`）及设备管理器 + 实时 VNC 控屏设备端欺诈（ODF）与自毁擦机
* **活跃时间与地区**：2023-07 至 2026-11（其中 Cleafy 于 2024-06/07 披露 Medusa Reborn 与 BingoMod，Group-IB 于 2024-07 披露马来西亚 CraxsRAT 战役，CYFIRMA 于 2024-11 披露 SpyNote 仿 Avast 战役，本地实样持续捕获至 2026-11） · 波及土耳其、意大利、法国、西班牙、英国、加拿大、美国、马来西亚、新加坡及亚太与全球范围 · 定量指标：
  * `CraxsRAT` 马来西亚专项调查发现逾 190 个同构变体样本（受害者集中于吉隆坡 70.1%、八打灵再也 10.3%、赛城 4.3%、莎阿南 3.4% 等；欺诈端设备主要位于吉隆坡 70.2%、八打灵再也 6.1%、赛城 4.4%、马六甲 4.4%，少量位于新加坡 0.9%）；典型案件中受害者**下载 5 分钟后凭据即被窃取，安装 20 分钟内银行资金遭未授权转出**
  * `BingoMod` 单笔即时/SEPA 欺诈转账金额最高达 **15,000 欧元**
  * `SpyNote` 家族自 2020 年起累计已发现超 **10,000 个样本**（2022 年底 CypherRat 源码泄露后感染量激增）
* **涉事软件与样本**：
  * **Medusa V3（轻量化新变体）**：5 个活跃僵尸网络（Cluster 1：`AFETZEDE`、`ANAKONDA`、`PEMBE`、`TONY`；Cluster 2：`UNKN`）；伪装应用 `4K Sports`、`5G`、`Purolator`、`Actualizacion de Chrome`、`Google Chrome`、`Chrome Güncelleme`、`Aidat İadesi`、`Cimer Aidat İadesi`、`Youtube Premium`、`Avast Premium`、`Android 14 Guncellemesi`、`İnat TV PRO` / `Video Oynatici`、`Dilan Polat Resimleri`；Dropper 包名如 `appcodetest.stufioa.sporrrtv`、`sportvv.iptvon.tvlock` 等 10 个；C2 域名 `a2a2a2a[.]life`、`a4a4a4a[.]life`、`cincincintopcin[.]info`、`pembe1303sock[.]top`、`tony1303sock[.]top`、`pemmbebebebebebe[.]info`、`baahhhs21[.]info`、`unkunknunkkkkk[.]info` 等，通过 Telegram（`t[.]me/...`）、ICQ（`icq[.]im/...`）与 Twitter（`twitter[.]com/doplghas`）公开资料动态拉取 C2 地址
  * **BingoMod**：伪装安全/更新应用 `APP Protection`（`com.djokovic.chromeupdate`）、`Antivirus Cleanup`、`Chrome Update`、`InfoWeb`（`com.coffeestainstudios.goatsimulator`）、`SicurezzaWeb`（`com.ccandroid.suite`）、`WebSecurity`、`WebsInfo`（`com.bimiboo.coloring`）、`WebInfo`（`com.tocaboca.tocahairsalon4`）、`APKAPPSCUDO`（`com.danza.perfectarcher`）等（MD5 如 `8b173081ea73ee0ed223d5703bb5fcd1`、`516ab57114f204eb24e690f56b9699c1`）；C2 服务器 `101.99.92[.]10`、`103.155.92[.]11`；本地归档实样 `Sicurezza Dispositivo`（`p50f9cd20.pe806e63b.pe1a3069b`，SHA-256 `1faeeec49012ef73fbe7fabcb325b0b849f64a967c9d0d777c80da9870a34b70`）
  * **CraxsRAT**：马来西亚战役 190 余个样本（如 `com.vdd.weddebum900k` SHA-256 `775f7b2ce1861a3ef59f002ccaff76f5e864e2a7125d935281847e5fbf6b5c0b`、`com.app.vmccc200ks` SHA-256 `cf4e485ae895d0d65d2d4f051fb8cd577c7be162e53e178e1413e5682fd31a5f`、`com.app.mtdelivverz900`、`com.app.hilldeliveryd900`、`com.app.offcialhgdurian500k`、`com.song.durian700k` 等，C2 `103.74.105[.]194:7002`/`7003`）；本地归档实样 `Safe Russia`（`com.veloxapp.speedcore`，`targetSdk=35`，SHA-256 `fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c`）
  * **SpyNote（归因于 `EVLF` / `CypherRat`）**：伪装应用 `Avast`（`Avastavv.apk`，`38.63 MB`，包名 `produces.amber.ultra`，`minSdk=21` / `targetSdk=29`，MD5 `214aad6338d607df7ec75a2c48af09d5`，SHA-256 `94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1`）；14 个仿冒 Avast 钓鱼下载域名：`avastop[.]com`（`https://avastop[.]com/Avastavv.apk`）、`avastxo[.]com`、`avastbk[.]com`、`avastpx[.]com`、`avastcsw[.]com`、`avastsf[.]com`、`avastsp[.]com`、`avastpy[.]com`、`avastwp[.]com`、`avastkb[.]com`、`avastxv[.]com`、`avastga[.]com`、`avastsgp[.]com`、`avastpst[.]com`；C2 `45.94.31[.]96:7544`
  * **关联本地已下载远控实样（含样本总库归档）**：
    * `AhMyth` / `Google Play Service`（`ahmyth.mine.king.ahmyth`，SHA-256 `881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861`，C2 `http://23.95.31.196:13467?model=`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_881668984b39_881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.zip`、`payloads/AhMyth_881668984b395f28.apk`）
    * `SpyNote` / 仿冒微信包名 `com.tencent.mm`（99 项权限 + `ClassGen12` 无障碍加壳实样，SHA-256 `2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote-WeChat-PackedAPK_2138f6e7b164_2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.zip`、`payloads/SpyNote-WeChat-PackedAPK_2138f6e7b1641392.apk`）
    * `AndroRAT` / `My Gallery`（`com.newapps.gallery.galleryapp`，SHA-256 `d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT_d62705186c48_d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792.zip`、`payloads/AndroRAT_d62705186c488bb2.apk`）
    * `AndroRAT` / `Google Service Framework`（`com.example.reverseshell2`，SHA-256 `e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT_e5d144f829df_e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10.zip`、`payloads/AndroRAT_e5d144f829df4216.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（短信钓鱼、仿冒官网与本地商业品牌诱饵）

* **行为序列与强迫交互**：
  1. **Medusa V3**：Cluster 1 通过传统短信钓鱼（Smishing）投递伪装为 `İnat TV PRO`、`Chrome Güncelleme`、`Avast Premium`、`Android 14 Guncellemesi` 等的应用；Cluster 2（欧洲方向）转向通过仿冒更新流程的 Dropper 投递 `4K Sports`、`Purolator`、`Chrome` 等应用。
  2. **BingoMod**：以短信钓鱼（Smishing）形式发送伪装成安全防护或查杀工具（如 `APP Protection`、`Antivirus Cleanup`、`SicurezzaWeb`、`Sicurezza Dispositivo`、`Chrome Update`）的下载链接。
  3. **CraxsRAT（马来西亚战役）**：攻击者搭建高仿本地合法餐饮、家政、宠物及物流品牌的钓鱼网站（如榴莲零售、配送等商家页面），诱骗受害者访问并提示下载“专用购物 App”完成下单购买。
  4. **SpyNote（仿 Avast 跨平台战役）**：通过 `avastop[.]com` 等 14 个仿冒 Avast 杀毒软件官网的钓鱼域名分发载荷——点击“Download for Android”下载恶意包 `Avastavv.apk`，而点击 iOS 或 Windows/Mac 下载按钮则被重定向至正规远控软件 `AnyDesk` 的下载页（App Store 或桌面安装包），形成跨平台远控引流。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（CraxsRAT / SpyNote / BingoMod）】**
> * `CraxsRAT`：仿冒马来西亚本地餐饮零售网站提示受害者须下载指定商家 App 方可下单付款。
> * `SpyNote`：钓鱼下载页高仿 Avast 官网提供 `"Download for Android"` 按钮分发 `Avastavv.apk`。

#### 阶段 2：诱导侧载安装与低 SDK / 极简清单绕过

* **行为序列与强迫交互**：
  1. 受害者放行浏览器「安装未知来源应用」完成侧载安装。`Medusa V3` 刻意精简 `AndroidManifest.xml` 权限声明，仅保留无障碍服务、广播短信、联网、前台服务与查询/卸载应用 5 类核心权限，隐藏其余敏感能力；`SpyNote`（`Avastavv.apk`）将 `targetSdkVersion` 压低至 `29` 并混淆 Manifest 与资源表阻碍逆向工具解析，同时携带模拟器检测（识别 `vbox86p`、SDK x86 等环境即弹窗提示不支持并退出）。
  2. 本地归档的同类远控实样中，`AhMyth`（`88166898`）与 `AndroRAT`（`e5d144f8`）均将 `targetSdk` 压低至 `22` 并伪装成 `Google Play Service` / `Google Service Framework`，使系统在运行期一次性展示全选权限复核列表（`Choose what to allow ... to access`）而非逐项弹窗；`SpyNote` 仿微信变体（`2138f6e7`）则直接盗用官方包名 `com.tencent.mm` 且压低至 `targetSdk=28` 豁免受限设置。
* **真实诱骗原话 / 界面文案**：

> **【本地实样系统低版本权限复核界面文案（`AhMyth` `88166898` / `AndroRAT` `d6270518`, `e5d144f8`）】**
> * `"Choose what to allow Google Play Service to access"`（选择允许 Google Play Service 访问的内容）
> * `"Choose what to allow My Gallery to access"`（选择允许 My Gallery 访问的内容）
> * `"Choose what to allow Google Service Framework to access"`（选择允许 Google Service Framework 访问的内容）

![阶段 2 实景（本机实拍 · `AhMyth` `88166898`）：伪装 Google Play Service 的低版本 `targetSdk=22` 样本在系统复核页一次性默认勾选 8 项敏感权限诱导点击 Continue](../../../../assets/samples/android/881668984b39_emu_step1.png)

![阶段 2 实景（本机实拍 · `AndroRAT` `d6270518`）：伪装私密相册 My Gallery 的样本在复核页越界申请短信、通话记录、定位、录音与相机全量权限](../../../../assets/samples/android/d62705186c48_emu_step1.png)

![阶段 2 实景（本机实拍 · `AndroRAT` `e5d144f8`）：伪装 Google Service Framework 的样本在复核页一次性默认开启 7 组敏感权限](../../../../assets/samples/android/e5d144f829df_emu_step1.png)

#### 阶段 3：端内强迫交互、无障碍引导与自点击扩权

* **行为序列与强迫交互**：
  1. **SpyNote（`Avastavv.apk` / `94a3b1fc`）**：安装后桌面伪装为 `Avast` 橙色图标；冷启动即打开 `activity_req_access.xml` 教程页诱导开启无障碍服务。一旦用户授权，木马立即弹出遮罩式加载/处理等待窗口，在后台通过 `AccessibilityService.dispatchGesture()` 模拟点击手势静默批准其余运行时权限、关闭“自动重置权限（Auto-Reset Permissions）”开关、将自身加入电池优化白名单，并借助 `RequestAdmin` 自动激活设备管理器（`DevicePolicyManager`）。
  2. **BingoMod（含本地实样 `1faeeec4`）**：冷启动直接渲染本地单按钮 HTML 页面（`assets/index1.html`），以“正确启用应用必须允许全部权限”为由阻断用户操作并强制跳转至系统无障碍设置；真机拒权探针实测显示按返回键后 10 秒内仍被锁死在同一诱导页无法使用。获权后木马解包载荷并自动模拟用户操作批准 Media Projection 投屏请求。
  3. **CraxsRAT（含本地实样 `fc996091`）**：引导受害者授予无障碍服务、通知使用权（`Notification Reader`）、所有文件访问权（`All files access`）及屏幕共享权限；2026 实样 `Safe Russia` 还包含借助无障碍自动化开启开发者选项无线调试并捕获 6 位 ADB 配对码（`Enter a 6-digit number`）的逻辑。
* **真实诱骗原话 / 界面文案**：

> **【`SpyNote`（`Avastavv.apk` / `94a3b1fc`）无障碍教程页实采原话】**
> * `"This App Request Accessibility Service: • Click on Enable • Go to Downloaded Service • Enable [Avast]"`（本应用请求无障碍服务：• 点击启用 • 前往已下载的服务 • 启用 [Avast]）
>
> **【`BingoMod`（`Sicurezza Dispositivo` / `1faeeec4`）冷启动强迫页实采原话】**
> * `"Per abilitare correttamente l'app è necessario consentire tutti i permessi. Clicca sul pulsante \"Prosegui\" in basso per continuare."`（为了正确启用本应用，必须允许全部权限。请点击下方的「继续（Prosegui）」按钮以继续。）
> * 页面顶部泄露调试字样：`AnroidRAA`

![阶段 3 实景（本机实拍 · `SpyNote` `94a3b1fc`）：伪装 Avast 杀毒应用在冷启动时弹出带手势指引的无障碍分步授权教程页，诱导点击 Enable 前往开启](../../../../assets/samples/android/94a3b1fc8303_emu_step1.png)

![阶段 3 实景（本机实拍 · `BingoMod` `1faeeec4`）：冷启动单按钮意大利语强迫页（要求允许全部权限并点击 Prosegui），右侧为真机 9 步 UTG 拒权回退锁死实录](../../../../assets/samples/android/1faeeec49012_raw_frame.png)

![阶段 3 实景（本机实拍 · `BingoMod` `1faeeec4` UTG 流转）：点击 Prosegui 跳转系统 Accessibility 开启 Sicurezza Dispositivo，拒绝后 2 秒内强制重弹回同一诱导页](../../../../assets/samples/android/1faeeec49012_utg_storyboard.png)

![阶段 3 实景（本机实拍 · `CraxsRAT` `fc996091`）：伪装 Safe Russia 引导跳转系统 All files access 特殊权限开关页面](../../../../assets/samples/android/fc9960917291_emu_step1.png)

#### 阶段 4：设备端欺诈（ODF）、黑屏遮罩盗转与防卸载/擦机毁证

* **行为序列与强迫交互**：
  1. **黑屏遮罩与实时 VNC 控屏盗转**：`Medusa V3` 通过新增指令 `setoverlay` 在前台覆盖黑屏遮罩掩护后台操作并利用 `take_scr` 截屏与 WebSocket VNC 实施手动或自动转账；`BingoMod` 通过 Socket 指令通道 + HTTP 图像回传通道（`MediaProjection`）实时监控屏幕，并借助 `<LAUNCH>`、`<MOVEAT>`、`<CLICKAT>`、`<SETTEXT>` 远控操作网银 App 完成最高 15,000 欧元的即时/SEPA 转账，同时支持操作员主动触发覆盖层钓鱼（`<OV>`）与假通知（`<FAKESMS>` / `<NOTIFY>`）；`CraxsRAT` 在马来西亚案例中于安装 20 分钟内即通过实时画面与击键窃取完成银行盗转。
  2. **多目标凭据与加密货币钱包窃取**：`SpyNote` 通过 `AccessService` 监控目标浏览器（Chrome、Firefox、Samsung Browser、Brave、Opera、DuckDuckGo）及加密货币钱包（`Trust Wallet`、`Binance Wallet` 的 BTC/ETH/USDT 余额与 WebView 注入），记录锁屏密码与按键至 `/Config/sys/apps/loge/`（`pwdss.text`、`pwdsz.text`、`pwd.text`、`pwdtype.text`）并在窃取后调用 `clearUnLockPwd()` 删除痕迹。
  3. **持续虚假更新通知与防卸载/防撤权**：`SpyNote` 持续推送静默虚假系统更新通知，点击后却跳转至木马自身的通知设置页；当用户试图打开应用详情、强制停止、卸载或进入无障碍设置时，`Uninstall` 类拦截窗口事件并反复调用 `performGlobalAction(1)`（`SendHome`）强退回桌面，或通过 `PackageManager` 隐藏桌面图标。`BingoMod` 亦具备屏蔽应用（`<BLOCKAPP>`）、卸载安全软件（`<UNINSTALL>`）能力。
  4. **远程擦除毁证**：`BingoMod` 在成功完成银行转账后下发 `<WIPE>` 指令，借设备管理员权限擦除外部存储，并可通过远程无障碍操控系统设置触发恢复出厂设置以销毁本地取证痕迹。
* **真实诱骗原话 / 界面文案**：

> **【`SpyNote`（`Avastavv.apk`）常驻静默虚假系统更新通知原话】**
> * `"New system software is available, Tap to learn more"`（有新系统软件可用，点击了解更多）

---

### 真实样本静态逆向与代码对抗特征

* **Medusa V3 权限收敛与指令重构**：
  * 从早期的相机/麦克风/GPS/电话/读写短信/通讯录等全量权限收敛至极简 5 项核心权限（无障碍、广播短信、网络、前台服务、查询/删除应用），同时源码中仍保留 `sendsms`、`getcontacts` 等原有功能函数（缺少权限时由系统阻断执行）。
  * 较 Medusa V2 移除 17 条指令，新增 `destroyo`（卸载指定应用）、`permdrawover`（请求悬浮窗权限）、`setoverlay`（黑屏覆盖层）、`take_scr`（截屏）与 `update_sec`（更新密钥）。
* **BingoMod 控制流平坦化与通信架构**：
  * 1.4.3b 等新版样本在 DEX 中使用控制流平坦化（`switch` 分发）与运行时字符串解密（如 `pabd43f57$pcfbb0ac7$p7c2dd2fd.a(long)`），显著降低杀软静态检出率；早期版本遗留罗马尼亚语代码注释且包含英文/意大利语/罗马尼亚语切换逻辑。
  * 本地 `1faeeec4` 样本内嵌 `assets/index1.html`、`assets/indexloading.html` 与 `assets/loadingscreen.html` 三份本地 HTML 资产，核心包含约 40 个远控指令（含 `<STARTVNC>`、`<SUPRESSMS>`、`<GETADMIN>`、`<WIPE>` 等）。
* **SpyNote（`produces.amber.ultra` / `94a3b1fc` 与 `com.tencent.mm` / `2138f6e7`）清单与代码特征**：
  * **AndroidManifest 混淆与禁用保护**：`Avastavv.apk` 故意破坏静态解析结构并声明 `oppo.permission.OPPO_COMPONENT_SAFE`、`oplus.permission.OPLUS_COMPONENT_SAFE` 等厂商组件权限，通过 `<meta-data>` 关闭 Google 钓鱼检测，并利用 `<queries>` 批量挂载 Oculus/Meta VR、Instagram、WhatsApp（拦截 OTP 与支付设置）等正常包名以及 `https://messenger[.]com` 深度链接进行掩护；本地 `2138f6e7` 变体则声明 99 项权限、`ClassGen12`（`BIND_ACCESSIBILITY_SERVICE`）及 `priority="1000"` 广播接收器，并采用全壳化无明文 DEX 容器（`dex=[]`, `certs=[]`）。
  * **核心类与方法签名**：`AccessService`（继承 `AccessibilityService`，含 `clickthis()`、`clickAtPosition()`、`ExecGestureInterface`、`checkPassword()`、`readAllTextOnScreen()`、`getSupportedBrowsers()`）、`RequestScreenCap.startCapture()`（`MediaProjection`）、`CraxsBrowser`（WebView 凭证抓取）、`FirewallServices`（`VpnService`）、`KeyboardService`（`InputMethodService`）、`NotificationUtils`（虚假更新通知）与 `Uninstall`（`performGlobalAction(1)` 阻断卸载，存在空指针异常缺陷）。
* **CraxsRAT / AhMyth / AndroRAT 本地低门槛与新型演化对照**：
  * `CraxsRAT`（`fc996091` / `Safe Russia`）在 `targetSdk=35` 下同时注册 `AccessibilityService` 与 `NotificationListenerService`（`Notification Reader`），`strings.xml` 中将无障碍短描述设为 `"___________"` 占位符规避规则扫描，并集成无线调试端口/6 位配对码捕获与 `screenBrightness` 零亮度黑屏能力。
  * `AhMyth`（`88166898`）与 `AndroRAT`（`d6270518` / `e5d144f8`）均未在 Manifest 声明无障碍服务，而是通过压低 `targetSdk=22` 或搭配 `BIND_NOTIFICATION_LISTENER_SERVICE`、`MediaProjection` 与 `createVirtualDisplay` 实施跨界面录屏与 OTP 窃取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cleafy: Medusa Reborn — A New Compact Variant Discovered (2024)](https://www.cleafy.com/cleafy-labs/medusa-reborn-a-new-compact-variant-discovered)
  * [Cleafy: BingoMod — The New Android RAT That Steals Money and Wipes Data (2024)](https://www.cleafy.com/cleafy-labs/bingomod-the-new-android-rat-that-steals-money-and-wipes-data)
  * [Group-IB: CraxsRAT Targeting Users in Malaysia (2024)](https://www.group-ib.com/blog/craxs-rat-malaysia)
  * [CYFIRMA: SpyNote — Unmasking a Sophisticated Android Malware (2024)](https://www.cyfirma.com/research/spynote-unmasking-a-sophisticated-android-malware)
* **真实下载样本**：
  * `SpyNote`（`Avastavv.apk` / `produces.amber.ultra`）SHA-256：`94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1` | [MalwareBazaar 档案](https://bazaar.abuse.ch/sample/94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1/) | 本地解包：`corpus/samples/unpacked/94a3b1fc83032323/94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1.apk`（及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_94a3b1fc83032323.apk`）
  * `BingoMod`（`Sicurezza Dispositivo` / `p50f9cd20.pe806e63b.pe1a3069b`）SHA-256：`1faeeec49012ef73fbe7fabcb325b0b849f64a967c9d0d777c80da9870a34b70` | 本地样品：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BingoMod_1faeeec49012ef73.apk`
  * `CraxsRAT`（`Safe Russia` / `com.veloxapp.speedcore`）SHA-256：`fc99609172910a8fad9522b374f8bae21e5805abdf052a49029edb53620a8e8c` | 本地样品：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/CraxsRAT_fc99609172910a8f.apk`
  * `AhMyth`（`Google Play Service` / `ahmyth.mine.king.ahmyth`）SHA-256：`881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861` | [MalwareBazaar 档案](https://bazaar.abuse.ch/sample/881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861/) | 本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AhMyth_881668984b39_881668984b395f281f0b00de22789a13c2b47555721bc0032a68af0665b72861.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AhMyth_881668984b395f28.apk`
  * `SpyNote`（仿冒微信 `com.tencent.mm` 加壳样本）SHA-256：`2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934` | 本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote-WeChat-PackedAPK_2138f6e7b164_2138f6e7b16413924b92c8292022cccdf738a239a8929f38717d7a86586ca934.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote-WeChat-PackedAPK_2138f6e7b1641392.apk`
  * `AndroRAT`（`My Gallery` / `com.newapps.gallery.galleryapp`）SHA-256：`d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792` | [MalwareBazaar 档案](https://bazaar.abuse.ch/sample/d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792/) | 本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT_d62705186c48_d62705186c488bb26fccdb1404931223a887004fd6704ac1483e599a15e92792.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AndroRAT_d62705186c488bb2.apk`
  * `AndroRAT`（`Google Service Framework` / `com.example.reverseshell2`）SHA-256：`e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10` | [MalwareBazaar 档案](https://bazaar.abuse.ch/sample/e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10/) | 本地总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AndroRAT_e5d144f829df_e5d144f829df421644c8d22f1ccac20e1ff15dd5c7e21b4f2627f2306594ed10.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AndroRAT_e5d144f829df4216.apk`
