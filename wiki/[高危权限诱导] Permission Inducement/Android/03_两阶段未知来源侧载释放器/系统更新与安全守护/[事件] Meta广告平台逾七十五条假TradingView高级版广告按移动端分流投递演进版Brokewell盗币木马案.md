# [事件] Meta 广告平台逾七十五条假 TradingView 高级版广告按移动端分流投递演进版 Brokewell 盗币木马案

* **攻击类型**：高危权限诱导 · 社交平台恶意广告（Malvertising）+ 终端 User-Agent 分流掩护（Cloaking）+ 假更新遮罩诱导 Android 无障碍与锁屏 PIN 窃密（演进版 `Brokewell` 间谍软件 / RAT / 盗币银行木马）
* **活跃时间与地区**：针对 Android 移动端的恶意广告波次自 **2025-07-22** 起持续活跃（其关联母体战役早先已针对 Windows 桌面端运行数月）；截至 **2025-08-22**，仅在 **欧盟（EU）** 范围内即已触达 **数万名用户（tens of thousands of users）**；Bitdefender Labs 于 **2025-08-26** 发布研判报告（**2025-08-28** 更新）时该战役仍处于活跃状态 · 覆盖 **欧盟及全球多语种市场**（广告文案本地化涵盖英语、越南语、葡萄牙语、西班牙语、土耳其语、泰语、阿拉伯语、印尼语、繁体中文、法语、保加利亚语、罗马尼亚语等） · 追踪到 **至少 75 条** 针对 Android 的恶意 Facebook 广告；整个跨端战役仿冒近 **30 个知名品牌、加密平台与公众人物**
* **涉事软件与样本**：
  * **恶意家族与检出名称**：演进版 `Brokewell`（集间谍窃密、远控木马 RAT、覆盖劫持与盗币于一体）；Bitdefender 检出命名：Android Dropper 为 `Android.Trojan.Dropper.AVV`，释出主体木马为 `Android.Trojan.Banker.AVM`（关联同伙 Windows 桌面端载荷：`Generic.MSIL.WMITask`、`Generic.JS.WMITask`）
  * **伪装应用与仿冒品牌**：Android 波次集中仿冒 **`TradingView` / `TradingView Premium`**（恶意安装包 `tw-update.apk`）；整体跨平台战役还冒充 `Binance`、`Bitget`、`Bitso`、`Blackbull`、`Bybit`、`Chatbox`、`EToro`、`Exness`、`Grass`（`grass.io`）、`Facebook`、`Telegram`、`FTMO`、`HTX`、`Hyper`、`GMGN`、`LBank`、`Ledger`、`Lemon.me`、`Line`、`Metatrader`、`Monad`、`Monero`、`Nexo`、`Pi Network`、`OKX`、`Remitano`、`Revolut`、`Orbix` 及美国总统 `Donald Trump`（部分变体在端内叠加覆盖 `YouTube` 界面诱导下载 `Venmo`）
  * **克隆站点与下载域名**：克隆官网 `new-tw-view[.]online`；载荷下载地址 `tradiwiw[.]online/tw-update.apk`
  * **C2 通信机制**：Tor 洋葱网络（`doRUN_TOR_ONION` / `doREACH_TORC2`）与 WebSocket Secure（`WSS`，`setwsockC2addr` / `estabWSOCK_APK_SHELL`）双通道远控
  * **高危权限与劫持能力**：`Accessibility` 无障碍服务权限、未知来源安装（`doEnableUnknownSourceInstall`）、默认短信应用劫持（`do_SET_DEFSMS_APP`）、锁屏 PIN 诱骗读取（`readLOCKPIN` / `askC2_LOCKPIN`）、设备管理员（`doActivateAdminPermit`）、前后摄像头与麦克风、系统悬浮窗与 WebView 注入
  * **样本哈希**：
    * 初始 Dropper（`tw-update.apk`）：MD5 `788cb1965585f5d7b11a0ca35d3346cc`；SHA-256 `39669a3663829b380c7a776857021ac8a325cf6c0f709dd502f5f0a0945da953`、`6dd93a18b00db0f16042cd95ed45227aca0f850844e1cb9923e83df405757660`
    * 内部释放的主体加壳 APK（Dropped sample）：MD5 `58d6ff96c4ca734cd7dfacc235e105bd`；SHA-256 `78b3db9b68a4b62c6c4fffdcf0d0125aca464dbb4a6ef3526ac7c7ea1cfe88e4`、`66b5cf0fe3eb2506ce38701acabc242323e1cdbdb2b0a96909936477e03e0cf3`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（Meta 广告系统批量投放假 TradingView 免费专业版多语种广告）

* **行为序列与强迫交互**：
  1. 自 2025 年 7 月 22 日起，黑产团伙在连续数月针对 Windows 桌面端开展加密货币恶意广告后，大规模向移动端扩张，在 Facebook（Meta 广告系统）集中投放 **至少 75 条** 恶意广告，在 1 个月内（截至 8 月 22 日）仅在欧盟地区即触达数万名目标用户。
  2. 面向 Android 用户的广告普遍使用 `TradingView` 官方品牌视觉标识，主打“免费领取 `TradingView Premium` 安卓专业版”诱饵；研究团队还观测到将 TradingView 品牌元素与热门潮玩 **Labubu** 形象组合的吸睛广告变体，以拉高移动信息流点击率。
  3. 同一更大规模的 Meta 恶意广告战役还使用全球多语种（繁体中文、越南语、葡萄牙语、西班牙语、土耳其语、泰语、阿拉伯语、印尼语等）结合区域热门平台（如拉美 `Lemon.me`、泰国 `Exness` 与 `Orbix`、亚太 `Blackbull`）投放 TradingView 限免与 Binance 桌面端赠金广告。
* **真实诱骗原话 / 界面文案**：

> **【Facebook 恶意广告文案（繁体中文 / 限时免费 TradingView 高级版诱饵）】**
> * `"免費高級 TradingView — 限時優惠！ 📉 原價 2,399.40 美元/年 – 今日 100% 優惠 🚀 專業版功能：即時數據、深度分析、提醒等"`（英文对照直译：Free Premium TradingView — Limited Time Offer! Regularly $2,399.40/year – 100% off today. Pro features: real-time data, in-depth analysis, alerts, and more）
>
> **【关联多语种恶意广告原话（同期同源 Meta 恶意广告战役的跨平台/桌面端分支）】**
> * 越南语：`"Tải ứng dụng chính thức Binance cho máy tính — phần thưởng 150 USDT sẽ được chuyển thẳng vào tài khoản của bạn, hoàn toàn tự động.⚡ Cài đặt dễ dàng. Không yêu cầu xác minh. Không cần nạp tiền.👉 Thưởng ngay sau khi đăng nhập!"`（下载官方电脑版 Binance 应用 — 150 USDT 奖励将完全自动直接转入您的账户。⚡安装简单。无需验证。无需充值。👉登录后立即领取奖励！）
> * 泰语：`"🚨 คุณได้รับการแจ้งเตือนโบนัสจาก Binance! รับ $150 และใช้งาน TradingView PRO ฟรี 1 ปี — ใช้ได้เฉพาะบนเดสก์ท็อปเท่านั้น"`（🚨 您收到一条来自 Binance 的奖金通知！领取 $150 并免费使用 TradingView PRO 1 年 — 仅限桌面端使用）
> * 印尼语：`"📉 Harga normal $2.399,40/tahun – Sekarang Diskon 100%🚀 Fitur Pro: Data real-time, analisis mendalam, peringatan, dan banyak lagi💻 Hanya tersedia di Windows"`（📉 原价 $2,399.40/年 – 现 100% 折扣🚀 专业版功能：实时数据、深度分析、提醒及更多💻 仅在 Windows 上提供）
> * 土耳其语：`"Dünya çapında 240 milyondan fazla kullanıcı tarafından güveniliyor Windows için Binance'i indirin ve anında 150 USDT kazanın - hiçbir şeye gerek yok"`（全球超过 2.4 亿用户信赖，下载 Windows 版 Binance 即刻赚取 150 USDT — 无需任何条件）
> * 阿拉伯语：`"جرّب Binance على جهاز الكمبيوتر واستفد من مزايا حصرية — منها اشتراك مجاني في TradingView لمدة عام كامل ."`（在电脑上试用 Binance 并享受专属福利 — 包括免费订阅 TradingView 一整年。）
> * 葡萄牙语：`"🖥 Plataforma de desktop avançada — sem complicação na instalação🔒 Rápido, privado e com controle total⏳ Acesso completo por tempo limitado"`（🖥 先进桌面平台 — 安装毫无繁琐🔒 快速、私密且完全掌控⏳ 限时完全访问）
> * 西班牙语：`"Alertas, indicadores, herramientas pro⚡ Rápido. Potente. Sin instalación⏳ Acceso completo — por tiempo limitado"`（提醒、指标、专业工具⚡ 快速。强大。无需安装⏳ 限时完全访问）
>
> **【原文转述话术（Android 定向广告）】**
> * Android 端专项恶意广告利用 TradingView 品牌及视觉素材（含搭配 Labubu 图像的变体），承诺向目标用户免费提供 Android 版 TradingView Premium 高级版应用。

#### 阶段 2：诱导进入与下载（设备指纹分流躲避桌面审核并重定向克隆官网侧载）

* **行为序列与强迫交互**：
  1. 恶意广告后端落地页实施严格的**终端设备分流（Cloaking）**：当非目标受众的桌面端（Desktop）用户或安全审查人员点击针对 Android 的恶意广告时，站点仅返回随机、无害的良性网页内容以规避人工与自动化排查。（同理，该战役针对 Windows 载荷的域名在被 iOS 访问时会提示系统不支持，被 Android 或 macOS 访问时则仅返回随机无关内容。）
  2. 唯独真实 **Android 移动设备**点击广告后，才会被重定向至仿冒 TradingView 官方站点外观的克隆网页 **`new-tw-view[.]online`**。
  3. 克隆官网诱导用户下载并侧载安装名为 **`tw-update.apk`** 的初始 Dropper 安装包（下载地址 `tradiwiw[.]online/tw-update.apk`，MD5: `788cb1965585f5d7b11a0ca35d3346cc`）。
* **真实诱骗原话 / 界面文案**：原文未披露克隆站点 `new-tw-view[.]online` 的逐字页面文本，仅载明其高度仿冒 TradingView 官方网站并引导下载 `tw-update.apk`。

#### 阶段 3：端内强迫交互（假更新遮罩掩护无障碍自授全权、卸载释放器与诱骗锁屏 PIN）

* **行为序列与强迫交互**：
  1. 初始 Dropper 应用安装并打开后，从自身资源中解密释出内嵌的加壳主体木马 APK（MD5: `58d6ff96c4ca734cd7dfacc235e105bd`），由于该主体木马**没有桌面启动器图标（launcher）**，需由初始应用拉起并立即要求受害者为其授予 **无障碍服务（Accessibility Access）** 权限。
  2. 为适配全球受害者，木马内部预置解密后的多语言权限引导文本（支持英语、西班牙语、葡萄牙语、德语、法语、意大利语、土耳其语、芬兰语等），同时在交互表层以 **“伪造更新提示（fake update prompts）”** 进行掩护。
  3. 一旦受害者授予无障碍权限，木马立即用全屏假更新画面遮盖屏幕，在后台借助无障碍自动化能力**自行点击放行所需全部高危权限**，并**静默卸载初始 Dropper 应用**以清除感染来源痕迹。
  4. 随后，应用进一步弹出仿冒验证界面诱骗受害者交出手机**锁屏 PIN 码**（对应 `readLOCKPIN` / `askC2_LOCKPIN` 及自动解锁指令 `doPINAutoUnlockScreen`）。
  5. 此外，木马还会针对部分已安装应用实施叠加诱导，例如在用户使用 `YouTube` 时上方弹出 WebView 覆盖层与 Toast 提示，诱导受害者下载 `Venmo` 等金融应用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 初始释放器在拉起无桌面图标的主体木马后，以多语种伪造更新提示框（fake update prompt）掩护，请求开启无障碍服务权限；并在后续交互中弹出诱导界面骗取受害者锁屏 PIN 码，以及在 YouTube 等应用上层叠加 WebView 与 Toast 消息提示用户下载 Venmo 应用。

#### 阶段 4：窃密、盗刷与收割（演进版 Brokewell 接管 2FA/短信并扫描盗取加密钱包）

* **行为序列与强迫交互**：
  1. 演进版 `Brokewell` 木马（`Android.Trojan.Banker.AVM`）同时连接 **Tor 洋葱网络** 与 **WSS（WebSocket Secure）** 服务器建立隐蔽 C2 控制与日志回传通道。
  2. **加密资产与银行账户收割**：自动扫描设备内存储或剪贴板/界面中的 **BTC、ETH、USDT（TRC20）加密钱包地址及 IBAN 银行账号**，并通过专属指令读写、替换或篡改收款地址。
  3. **2FA 双因素认证绕过与通信劫持**：直接抓取和导出 **`Google Authenticator`** 内的动态验证码（支持常规抓取及基于屏幕坐标自动化导出 `export_bycoord_GOOGLE_AUTHENTICATOR`）；通过 `do_SET_DEFSMS_APP` 强行接管默认短信应用以拦截银行与 2FA 短信验证码，同时抓取 `Gmail`、`Yahoo`、`Outlook` 邮箱收件箱及谷歌账户密码（`steal_GMS_PASSWD`）。
  4. **假登录覆盖与全维度端侧监控**：读取内置 JSON 配置对目标金融与交易应用注入定制 WebView 假登录覆盖界面实现账户接管（ATO）；激活实时录屏/VNC 投屏（`start_VNC_smallshot` / `doStartProjection`）、键盘记录（`doDUMPKEYLOGTXT`）、Cookie 导出（`doDUMPCOOKIESTXT`）、前后摄像头静默拍照与推流（`doStreamCamFront` / `doStreamCamBack`）、环境录音（`doRecordAudio`）及实时 GPS 定位（`DO_live_loc_routine`）；还可远程开启 `SOCKS5` 代理、`SSH` 端口转发、执行抗卸载保护（`doFlipANTI_UNINSTALL`）、卸载杀软（`do_run_uninstallAVseq`）或触发自毁（`doSelfDestroy`）。
* **真实诱骗原话 / 界面文案**：原文未披露覆盖登录页的逐字文本。

---

### 真实样本静态逆向与代码对抗特征

* **双层释放与 Native 反射加载架构**：
  * 初始释放器（`Android.Trojan.Dropper.AVV`）解密释放内部加壳主体 APK（`Android.Trojan.Banker.AVM`，无独立 Launcher 入口），待主体获得无障碍权限后自动卸载自身。
  * 主体木马经过代码混淆，借助 **两个原生库（Native Libraries）** 动态解析待执行的方法名与调用参数；同时内置正则表达式检索方法识别 `BTC`、`ETH`、`USDT` 与 `IBAN` 格式钱包/账户信息，并解密类内存储的多语言权限诱骗字符串（覆盖英、西、葡、德、法、意、土、芬兰语等）。
* **双原始资源文件（`res/raw`）隐蔽机制**：
  1. **JSON 覆盖目标配置文件**：在运行时加载为 JSON，指定针对设备上已安装应用所投送的伪造覆盖网页列表；
  2. **加密 `.dex` 载荷资源**：将包含核心恶意逻辑的 `.dex` 文件作为 raw 资源文件存放，运行时从原生库中取出密钥进行解密，再通过 Java **反射（Reflection）** 动态加载其中的恶意类。
* **演进版 Brokewell 全量远控指令集（原文披露）**：
  * **短信、通话与收件箱窃取**：`do_SET_DEFSMS_APP`、`revert_DEF_SMS_APP`、`only_hide_DEF_SMS_APP`、`doSendSMS`、`doPhoneCall`、`doGetCallHistory`、`do_ADD_CONTACT`、`scrape_GMAIL_last_inbox`、`scrape_YAHOO_last_inbox`、`scrape_OUTLOOK_last_inbox`、`DumpTelephonyInfo`、`DUMP_telephony_2ndsim`
  * **2FA、锁屏 PIN 与凭据窃取**：`readLOCKPIN`、`askC2_LOCKPIN`、`doPINAutoUnlockScreen`、`doPATTERNAutoUnlockScreen`、`doPASSWDAutoUnlockScreen`、`scrape_GOOGLE_AUTHENTICATOR`、`export_GOOGLE_AUTHENTICATOR`、`export_bycoord_GOOGLE_AUTHENTICATOR`、`steal_GMS_PASSWD`、`doGETCLIPBOARDVAL`、`doDUMPCOOKIESTXT`、`doDUMPKEYLOGTXT`、`doDUMPPUSHNOTIFTXT`
  * **加密货币与银行账号控制**：`doSet_IBAN_NUM`、`doGet_IBAN_NUM`、`doClear_IBAN_NUM`、`doSet_USDT_TRC20`、`doGet_USDT_TRC20`、`doClear_USDT_TRC20`、`doSet_BTC_ADDR`、`doGet_BTC_ADDR`、`doClear_BTC_ADDR`、`doSet_ETH_ADDR`、`doGet_ETH_ADDR`、`doClear_ETH_ADDR`
  * **覆盖层、WebView 与 Toast 诱导**：`showOVLAY`、`doCustomShowOVLAY`、`doClearOVLAY`、`openWebvwC2Inject`、`doRUN_JS_WEBVW`、`setInjectList`、`GetJSONInjectList`、`ClearInjectList`、`ClearInjectBypassList`、`doSHOWTOAST`、`showNotif`
  * **无障碍自动化与全局手势模拟**：`AcsDumpCurrentNode`、`doClickElem`、`doClickXY`、`doSwipeXY`、`doDrawXY`、`doTypingElem`、`doScrollElem`、`doSetAggressiveACSMASK`、`doSetAssertiveACSMASK`、`doStopAcsSrvc`、`DoGlobalActionHome`、`DoGlobalActionBack`、`DoGlobalActionRecents`、`DoGlobalActionNotifications`、`DoGlobalActionPWRdialog`、`DoGlobalActionLockScreen`、`DoGlobalActionTakeScreenshot`、`DoGlobalActionDpadCenter`、`DoGlobalActionDpadDown`、`DoGlobalActionDpadLeft`、`DoGlobalActionDpadRight`、`DoGlobalActionDpadUp`、`DoGlobalActionSplitScreen`、`DoSwipeUp`、`DoSwipeBottom`、`DoSwipeRight`、`DoSwipeLeft`
  * **VNC 投屏、音视频监听与设备控制**：`start_VNC_smallshot`、`stop_VNC_smallshot`、`doStartProjection`、`doStopProjection`、`doScreenshot`、`doCSTSHOT`、`doOneShotCamFront`、`doStreamCamFront`、`doOneShotCamBack`、`doStreamCamBack`、`doStopCamServices`、`doRecordAudio`、`doGetGeoloc`、`DO_live_loc_routine`、`DO_stop_liveloc_routine`、`doWakeScreen`、`doCheckKeyguardState`、`simulateVIBRATE`、`zeroVOLUME`、`zeroBRIGHTNESS`
  * **提权、抗卸载与安装包操纵**：`askC2_PERMIT`、`checkPERMIT`、`doEnableUnknownSourceInstall`、`doActivateAdminPermit`、`doOpenNotifSettings`、`turnon_DEVMODE_feature`、`turnon_byelem_DEVMODE_feature`、`openDeveloperOptions`、`do_run_uninstallAVseq`、`doFlipANTI_UNINSTALL`、`doSelfDestroy`、`doHideIcon`、`doHideFKLCRIcon`、`doUnHideIcon`、`doUnHideFKLCRIcon`、`DO_download_URL_to_fname`、`DO_install_apk_file`、`doUninstallPKG`、`openCertainAPK`、`ToggleNotifCertainAPK`、`getInstalledPackages`、`doGetPKGINFO`
  * **Tor / WSS / 代理隧道与系统运维**：`doRUN_TOR_ONION`、`doGET_TOR_INFO`、`doGET_TOR_RC`、`doCHECK_TOR`、`doREACH_TORC2`、`setC2addr`、`setwsockC2addr`、`estabWSOCK_APK_SHELL`、`doEnabAggressiveReconnect`、`doDisabAggressiveReconnect`、`do_SOCKS5_start_server`、`do_SOCKS5_stop_server`、`do_SSH_PORT_FWD`、`runSHELL`、`doPING`、`doINIT`、`checkIPexit`、`getBattery`、`doGetRAMconsumed`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malvertising Campaign on Meta Pushes Fake TradingView Premium APK Dropping Evolved Brokewell Malware - Bitdefender Labs](https://www.bitdefender.com/en-us/blog/labs/malvertising-campaign-on-meta-expands-to-android-pushing-advanced-crypto-stealing-malware-to-users-worldwide)
