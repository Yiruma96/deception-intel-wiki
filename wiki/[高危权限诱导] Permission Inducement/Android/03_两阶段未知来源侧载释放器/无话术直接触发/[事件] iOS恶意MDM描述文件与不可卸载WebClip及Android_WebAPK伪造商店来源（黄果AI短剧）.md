# [事件] iOS恶意MDM描述文件与不可卸载WebClip及Android_WebAPK伪造商店来源（黄果AI短剧）

* **攻击类型**：高危权限诱导 / iOS 恶意 MDM 与不可卸载 WebClip 封装、Android WebAPK/Session 侧载伪装及无障碍远控盗转（银行木马复合生态）
* **活跃时间与地区**：2024 年 2 月—2026 年 11 月 · 中国大陆、中国台湾、泰国、越南、印尼等亚太地区；定量指标：Group-IB 监测 GoldFactory 行动发现 27 款遭代码注入的正版银行应用（波及 30 家金融机构）、逾 300 个改版银行样本（印尼约 2,200 台感染）及 3,000+ 关联恶意样本（累计超 11,000 台感染）；Gertech（2026-11）在 VirusTotal 检出 277 个「黄果 AI 短剧」多态构建（263 个随机包名）与至少 9 个以短剧名义散播的 Android 恶意样本（含 5 个假冒「红果短劇」远控），同期台湾银行同业非公开通报称至少 7 家银行出现疑似非本人操作盗转，公开媒体披露华南（2 笔共 10 万元）、台北富邦（2 笔各 1 万元）、玉山（15 笔约 15 万元）个案（成因仍待受害手机 APK 证实）
* **涉事软件与样本**：
  * **iOS 免审与描述文件载体**：受管桌面书签 `com.apple.webClip.managed`（仿冒短剧盘「黄果AI短剧」等）、`GoldFactory` 恶意 MDM 配置描述文件 `.mobileconfig`（前缀 `4571f8c8...`）
  * **Android WebAPK 与短剧仿冒远控**：伪造 Chrome 商店来源的 `Android/Spy.Banker.CIC`（`WebAPK`）；假冒「红果短剧」远控家族 `SpyNote`（`org.womtdrif.nvzvgb` / `1K.HGDJ.apk`，SHA-256: `98d3e4576f97fcbece0d30a588c004a578a942738a0bed51183878645a2b5555`）、`SpyMax`（`b68np.paguc.vhbwq`，SHA-256: `16fefe806f86490b8326063827b96187a6fbfe7997f7a760deb5c6643fe0f9ee`；`hgdj.apk`，SHA-256: `ed6825ea00e014e39dd21ff72c5c5d086183ad008399046b8dff0c37ff98debc`）、`BTMOB`（`ydn.rhrpx.thrdadln.qoykiozvd` / `hongguo.apk`，SHA-256: `fe2241554dc80dd1c606f795ad41e5d182eaba164f09872933093a4e8923d537`）；「黄果AI短剧」灰产两套多态流水线（`aksm Flutter` 固定类 `com.org.aksm.MainActivity` 及 `Jiagu dark.*`）与导航盒子「AI 工具箱」（`com.newbox.navbox`）；同期台湾提交伪 Google 更新 `BTMOB` 投递器（`Coogle.apk`、`Google A.apk`）及脱壳 Telegram Bot 远控（`com.developer.mk.google`）
  * **GoldFactory 银行木马家族与核心 IOC**：初始加载器 `Gigabud`（`4b6211de6a9b8b780537f4d0dcac7f5ba29af597b4b416d7ad40dbd5e6d3e360`）、`Remo`（`d3752e85216f46b76aaf3bc3f219b6bf7745fe0195076e991cf29dcc65f09723`）、`MMRat`、`Gigaflower`（`d75ca4b69e3ad9a6f2f4168f5713a049c310fee62ee0bba037ba4c24174d25c4`）；二次载荷改版银行木马 `FriHook`、`SkyHook`（如 `0de69fad50b9e0800ba0120fe2b2f7ebb414e1ae335149a77dae3544b0a46139`）、`PineHook`（`d47246c9bd4961f692cef6e3d8cdc5aa5f64e16946104cc9c194eb47077fd897`）；关键分发与 C2 域名含 `ykkadm[.]icu`、`dgpyynxzb[.]com`、`ececce[.]com`、`orapuii[.]cn`、`d20fn8cp81ulmu.cloudfront[.]net`、`dhpv58[.]com`、`envcom[.]org`、`27[.]124[.]44[.]29:5000`
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`（无障碍服务）、`mediaProjection`（屏幕录制/投影）、`RECEIVE_SMS` / `READ_SMS`、设备管理员、悬窗覆盖、未知应用安装权限及全流量本地 VPN

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：热门短剧/政务诱饵引流与跨端分流

* **行为序列与强迫交互**：
  1. **短剧与灰产分流链（中国大陆/台湾）**：攻击者借「红果短剧」（2026-10-19 登顶台湾双平台免费榜）热度及「黄果 AI 短剧」「金鱼短剧」等名义，通过短视频广告、色情/追剧网页、下载站（`ececce[.]com` → CloudFront）、导航盒子「AI 工具箱」及台湾论坛（冰枫论坛、apk.tw）与 Telegram 群组定向散播非官方安装包或 iOS 描述文件。
  2. **GoldFactory 政务冒充链（越南/印尼/泰国）**：团伙结合短信钓鱼、电话诱导（Vishing）与 Zalo 聊天，分别冒充越南电力公司（EVN）员工、卫生部门检查员（附伪造公章文件）或印尼人口与民事登记局（Disdukcapil）官员，以停电威胁、食安督查或强制升级「Digital KTP（数字身份证）」为由施压。对受限的 iOS 用户，GoldFactory 近期已转为直接要求其向亲属借用 Android 手机继续操作。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充越南 EVN 员工致电称电费逾期，要求添加 Zalo 并安装应用绑定账户，否则将立即停电；冒充卫生部门人员发送伪造红头公文称将上门核查食品安全，催促访问指定网站下载应用提交资料。
> * 冒充印尼 Disdukcapil 官员致电强调所有公民必须立即将实体身份证升级为“Digital KTP”以避免行政处罚，诱导下载名为“IKD Kependudukan”的仿冒官方登记应用。
> * 针对无法直接侧载的 iPhone 用户与开启商店校验的 Android 用户，网页推送“官方轻量版 / iOS 专属安全描述文件”下载入口；GoldFactory 话务员则直接指导 iOS 受害者借用家人的 Android 手机完成流程。

#### 阶段 2：免商店封装下载与系统来源伪装（WebClip / WebAPK / Session 侧载）

* **行为序列与强迫交互**：
  1. **iOS 描述文件支线**：Safari 页面诱导下载恶意 `.mobileconfig` 描述文件（受管 WebClip 或恶意 MDM），分步图文引导受害者进入「设置 → 已下载描述文件 → 安装」并输入锁屏密码完成配置安装。
  2. **Android WebAPK 与多态/Session 侧载支线**：
     * **WebAPK 伪造来源**：诱导受害者在 Chrome 浏览器点击「安装应用」，借由正版 Chrome 合法编译安装 `WebAPK` 桌面壳，使系统包管理记录呈现合法浏览器安装源，规避常规未知来源警告。
     * **仿冒商店页与多态投递**：GoldFactory 展示高仿 Google Play 网页，借口商店“不兼容”将用户导向外链侧载 APK；「黄果」灰产系以每次下载即换随机包名与自签证书的多态 APK 投递，并内建切片下载器推装其他 APK；伪 Google 更新 `BTMOB` 投递器则采用 `PackageInstaller` session 方式释放内层远控载荷以绕过 Android 13+ 受限设置校验，同时启动 `VpnKillService` 切断 Play Protect 联网扫描而保留 WhatsApp/Telegram/通话畅通以配合话务指导。
* **真实诱骗原话 / 界面文案**：

> **【黄果系应用内安装失败与客服引导文案（Gertech 逆向提取）】**
> * 「您拒絕了安裝未知應用權限」
> * 「若無法安裝成功或失敗請聯繫 APP 客服」
> * 「若進不去點我重新安裝」

#### 阶段 3：受限设置拆盾、高危权限授权与强迫驻留

* **行为序列与强迫交互**：
  1. **iOS 全屏伪装与防卸载锁死**：恶意 `com.apple.webClip.managed` 配置启用 `FullScreen=true`（隐藏地址栏仿冒原生 App）与 `IsRemovable=false`（剥夺主屏长按删除按钮），强迫驻留桌面；恶意 MDM 进一步控制代理流量或短信过滤能力。
  2. **Android 假冒红果短剧受限设置拆盾与无障碍诱导**：`SpyMax`（`lclient` 模板）启动后弹出内置的分步引导界面，以防杀毒软件误报和“通过国家相关部门认证”背书，手把手教受害者开启 Android 13+「允许受限制的设置」，再进入「无障碍 → 已下载服务/应用」启用远控服务，并借口“不能正常使用”诱骗熄屏输入锁屏密码。
  3. **GoldFactory 二次替换正版网银**：初始木马（`Gigabud`/`Remo`/`MMRat`）取得无障碍与远控权限后，投递经运行时注入改写的正版银行应用（`FriHook`/`SkyHook`/`PineHook`）或下发 `Gigaflower` 伪造更新/PIN/指纹/人脸验证弹窗采集凭据与证件。
* **真实诱骗原话 / 界面文案**：

> **【假冒红果短剧 SpyMax 内置受限设置与无障碍引导模板（Gertech 逆向提取，含简/繁原版）】**
> * 「红果短剧APP提醒您」
> * 「为了避免被杀毒软件误报影响正常体验」
> * 「找到(红果短剧)允许受限制的设置」
> * 「允許受限制的設置 我們高度重視您的隱私和數據安全」
> * 「也不會對設備安全造成影響」
> * 「确定-找到已下载服务/应用-使用红果短剧-打开允许」
> * 「选择已下载服务/应用 - 使用红果短剧-允许」
> * 「该应用红果短剧已通过国家相关部门认证」
> * 「如果不能正常使用请熄屏输入锁屏密码即可使用已下载服务/应用」

#### 阶段 4：黑屏遮罩、凭据侧录与已绑定设备静默盗转

* **行为序列与强迫交互**：
  1. **全屏钓鱼与高仿输入收割**：iOS 不可卸载 `WebClip` 与 Android `WebAPK` 全屏套壳无缝加载高仿银行登录/密码框、短剧充值页或活体人脸采集页窃取资金与身份资料；`Gigaflower` 则结合 WebRTC 实时投屏与内置越南身份证 OCR/二维码识别自动化提取身份信息。
  2. **无障碍自动化与黑屏盗转**：假冒短剧远控（`SpyNote`/`SpyMax`/`BTMOB`）激活 `RecordPayPassWord`、`LiveKeysStrok`、`CloseBlackAlarmUtils`（黑屏遮罩）与 `MuteUninstall`（防卸载）等组件，利用此前骗取的锁屏密码在受害者已绑定设备上解锁并拦截短信 OTP，直接代为操作正版网银完成“验证全数通过”的非本人转账。
  3. **银行端风控盲区绕过**：GoldFactory 的 `SkyHook`/`PineHook` 改版银行应用直接在正版网银进程内隐藏无障碍列表、伪造原版签名与安装来源并拦截投屏检测，绕过客户端风控校验。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **iOS 受管 WebClip 与 MDM 封装对抗**：利用系统级 `.mobileconfig` 中 `com.apple.webClip.managed` 载荷的 `FullScreen=true` 与 `IsRemovable=false` 属性，将恶意钓鱼站点封装为无浏览器 UI 且禁止桌面长按删除的伪原生图标，绕过 App Store 审核。
* **Android 远控组件与反分析特征（假冒红果/黄果生态）**：
  * **关键恶意类与权限边界**：正版「红果短剧」（台版 `com.phoenix.read.oversea.gp`、陆版 `com.phoenix.read`）及「黄果」多态灰产本体（`com.org.aksm.MainActivity`、`Jiagu dark.*`）均未在 Manifest 声明无障碍或录屏服务，但非商店灰产包具备 `installApk` / 切片下载与多图标伪装（`activity-alias`）能力，构成二次投递面；假冒红果远控（`SpyNote`/`SpyMax`/`BTMOB`）则显式声明 `BIND_ACCESSIBILITY_SERVICE` 与 `mediaProjection`，内置 `RecordPayPassWord`、`LiveKeysStrok`、`CloseBlackAlarmUtils`、`MuteUninstall`、`WireframeService`（无障碍节点线框回传，不受 `FLAG_SECURE` 限制）等模块。
  * **投递器绕过与反逆向**：伪 Google 更新 `BTMOB` 投递器采用多层加密载荷与 `PackageInstaller` session 安装机制绕过 Android 13+ 受限设置；通过 `VpnKillService` 劫持全流量路由使 Play Protect 离线同时放行主流聊天与通话应用；并结合伪造 ZIP 加密标志、膨胀权限声明与畸形 DEX/资源表干扰静态反编译工具。
* **GoldFactory 正版网银注入机制**：`FriHook`、`SkyHook` 与 `PineHook` 分别借助公开 Hook 框架（Frida、Dobby、Pine），通过 ELF 依赖注入或篡改 `AndroidManifest.xml` 中 `AppComponentFactory` / `Application` 初始化入口，在原版网银启动前接管签名校验、文件路径重定向及系统查询接口，实现隐藏无障碍状态、伪造签名与安装源及旁路完整性校验，并可通过 Binder/AIDL 跨进程接口与主控木马（`Gigabud`）协同。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: Be careful what you PWish for — Phishing in PWA and WebAPK applications (2024)](https://www.eset.com/blog/en/research/be-careful-what-you-pwish-for-phishing-in-pwa-applications)
  * [Group-IB: GoldFactory iOS MDM & Mobileconfig Banking Trojan Campaign Analysis (2024/2025)](https://www.group-ib.com/blog/turning-apps-into-gold)
  * [Gertech 資安研究：假冒红果/黄果短剧之 Android 与 iOS 免签封装木马剖析 (2025/2026)](https://gertech.com.tw/insights/bankapp-spy-short-drama-android-hongguo)
