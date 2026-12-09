# [事件] RewaFake、Vapor与IconAds隐藏图标全屏广告及订阅陷阱

* **攻击类型**：金融欺诈 / 移动恶意广告（Adware）、隐身图标上下文外全屏弹窗欺诈（Out-of-Context Ad Fraud）、恐吓软件广告（Scareware Ads）、流氓清理接力链与隐藏周期扣费订阅陷阱
* **活跃时间与地区**：2021 年 4 月（国内清理软件连环诱骗曝光）— 2026 年 11 月（IconAds 自 2023 年起演进至 2025 年 7 月；Vapor 活跃于 2024 年至 2025 年 3 月；Konfety 新变种 2025 年 7 月；AdLens 覆盖 2023 年至 2026 年 4 月欧洲经济区广告库；RewaFake 披露于 2026 年 10 月；工信部第 60 批通报发布于 2026 年 11 月 23 日） · 全球范围（Google Play 与第三方渠道，主要波及印度、俄罗斯、美国、巴西、墨西哥、英国、德国、法国、澳大利亚、日本、欧盟及中国大陆） · **定量规模**：
  * **Android/RewaFake**：1,900+ 款独立应用，波及 190+ 个国家/地区 **超 500,000 台设备**，日均上架约 20–25 款新品（冒充儿童游戏/服务类 37 款下载超 8.6 万次，假 Zelle 单款超 10 万次）
  * **Vapor**：IAS 最初发现 180+ 款（5,600 万+下载），Bitdefender 最终确认 Google Play 存在 **331 款**恶意应用，累计下载量 **超 6,000 万次**
  * **IconAds**：**352 款**应用，峰值达 **12 亿次竞价请求/天（1.2 billion bid requests/day）**
  * **AdLens（Google ATC 实测）**：在 188,834 个广告素材中检出 **238 个**独立 Scareware 广告 ID（欧洲展示超 1,600 万次）、**3,346 个**虚假声明广告 ID（展示 8,990 万次）、**258 个**误导性界面设计广告 ID；关联 147 款商店应用，其中 20.4% 安装量达 100 万+、19 款达 1,000 万+、1 款超 1 亿+
  * **国内清理软件与弹窗违规**：`手机管家Pro` **8.75 秒内**读取应用列表 **890 次**、IMSI **1,300 多次**、IMEI **900 多次**；工信部 2026 年第 7 批（总第 60 批）通报 **23 款**存在「信息窗口乱跳转」「信息窗口无法关闭」问题的 App 及 SDK
* **涉事软件与样本**：
  * **Android/RewaFake（McAfee 披露，共 24 个 IOC 主包名与 SHA-256）**：
    * 金融冒牌：`Zelle® Easy Secure Payments`（`com.premkumar.zelleapp5`，100,000+ 下载，`8a943f50417c53fd9d8f522fdb69d76c96ca386c2416a43d20f9181350282bd1`）、`Zelle® Faster Payments`（`com.premkumar.zelleapp2`，50,000+，`84fac9f350cd9d627392125cd3b06bac62321a2a36954605bd4680383ee86ae2`）、`Zelle® – Faster Payments`（`com.zelleapp.devnexus2`，10,000+，`99122b355ba17d6fa55625414f9a48f8755f4a438374ce85c73c751e9f4fe6b6`）、`Zelle® – Online Payments`（`com.mhd.zelleapp2`，`0022360894f15199c5f2fda5b5d8be3d26045d12ad50d80d02a23741601345af`）、`PayPal – Fast Payments`（`com.paypal.wallawalled11`，10,000+，`601639168ac739e08fd267e86ba7eae440116e5b295fe01c00098bc2d9845405`）、`Apple Pay`（`com.godwin.applepay3`，`aa6883d64438a4374a5f44b5180d8ff12ca3d0c9423946df092420291007fdaf`），以及假冒 Mir Pay、Binance 变体
    * 常见平台/工具/游戏冒牌：`Roblox`（`com.sitaram.robloxgame1`，50,000+，`4f7b36963518e701276c77c1cad88d16fe64e8025c5223141c9af0eeb954ea63`；`com.sitaram.robloxgame3`，10,000+，`c56d49a2f323ca0333778964fd58a7399aa60c8136a6a178adc1f222747b353f`）、`Netflix Game Controller`（`netflixgamecontroller.uzair1`，10,000+，`2bdbd5c78a9d08b69983b965ae466210329b09eb26e5b491acdae9b822c729ab`）、`Netflix Game Controller: Play`（`netflixgamecontroller.uzair2`，10,000+，`8cf714e0dab975c12cb5ac16837d7d2748a7f1672a3210a0e8e247dc405f8c68`）、`Xbox Game Pass: Play Games`（`xboxgame.abdul2`，5,000+，`37539a20f07bd29e9285e7266ab29015c5467241bea43eee48f77769c42bbc7e`）、`Fall Guys for Mobile`（`com.react.fallguysgame1`，1,000+，`d9ae6d844bf9269bee7d1f67f2f3d9e1d932974733068639c7204c2c92c391b1`）、`Capkut – Video Editor`（`com.flintos.capcut2`，50,000+，`ba7a00fd597c04b7aa2efb59da853b1fcf34ba3bb63e7fbef2b9d9ef1a497641`）、`Capcut Video Editor 2026`（`com.capcut.capvideoeditorapp58`，10,000+，`9b9e08b176d12c5e388b33c3e1fcdf2ba52b94cc6b310b56e3596eb783c26569`）、`Siri Voice Assistant Android`（`com.shahdi.siri2`，10,000+，`b015de54db5073758909e5f3eaa90e73d7ff6f923195569d22395808b99a5557`）、`Siri for Android`（`com.shahdi.siri1`，5,000+，`9a0881a67a7c35592216e0896e184d1ed960ef5c2280a6dafcfcbc0dcb29c099`；`com.keli.siriapp1`，1,000+，`30a9f7461a0c11061b9349004f3dcd39ec763ec8bf1520ce655653fca67e183e`）、`iMessage for Android`（`com.keli.imessage3`，100+，`ac46add9b7bb09779ab0a51924601e649431153c40d95c2ecc995e614ff2b89d`）、`iMessage Android App`（`com.shahdi.imessage2`，100+，`83a95ceb22e24d5486f997d3ab7a8fa336cbf52c6489bfd20b285ccb16237f8e`）、`Apple Health for Android`（`com.godwin.applehealth2`，1+，`5d2c823acf6e719553688626a113e79842d186de7d3203c011b032eb2f87adca`）、`Huawei Health`（`huwaei.health1`，10,000+，`695eca22217b60b6218fbef51bcf660e569f7ce36c1d73a4646494d5489ae352`）、`Casino Plus PH`（`casinoplus.pindo3`，10,000+，`3a50fa0ee7be36cbb1052254fbfdc0602abd7f52d69d7dc32d5c9ea6148ed16c`）、`Aviator Game`（`com.aviator.aviatorgamejamantech2`，1,000+，`18af2b9a1e9db5f85c789252dbb0048a244e0a181f88b31c0969e6789b9657b8`）、`GTA VI`（`com.react.gta6game1`，`78a098470a7926dc0bd36c625032fd421587aea88200fdbb877dbc655110c5f5`）、`AppStore: App Downloader`；远端配置服务器 `hxxps://rewadevelopments[.]online/data/.json`（字段 `qureka_url`）
  * **IconAds（HUMAN Satori 披露）**：示例包名 `com.works.amazing.colour`（目标 Activity `com.exw.poeja`）、`com.color.wallpaper.library.hd.beauty`（加密 DEX `assets/wallpaper_list.dat` → `BBA86F92CBFF64B9AA644E57A5B976AE.dat`，入口类 `com.sharp.vdx.VdxAction`）、`com.photofiledetect.comp`、`enden.finder.mange.file.ine`；原生混淆库 `lib98e3orv.so`（O-MVLL 混淆）、`StringFog`、`PairIP`；C2 域名 `beye[.]poshoverwatch[.]com`、`wag[.]hiddenfinders[.]com`、`airway[.]hiddenfinders[.]com`、`windmill[.]photofiledetect[.]com`
  * **Vapor（IAS & Bitdefender 披露）**：331 款工具/健康/生活方式类应用，滥用 Android TV Launcher、隐藏桌面图标与设置项入口并回连专属 C2
  * **Konfety（Zimperium 披露）**：双生应用（Evil Twin，与 Google Play 合法诱饵应用共用包名）、样本哈希 `4d81aeb12c20131f7581ed9c00f1fdd8edb4e82ffe762959e0e32832ddf9ab7c`（取证截图可见）、滥用 `CaramelAds SDK`、跳转域名 `hxxp://push.razkondronging.com/register?uid=XXXXXX`
  * **AdLens 关联广告主与恶意落地域名**：广告主 `WELLRESION LIMITED`、`FEMOB TECHNOLOGY LIMITED`、`Tripsoft Global Ltd.`、`GeoZilla Inc`、`Family Locator, LLC`、`APPLYFT LTD`、`ZODIAC TECHNOLOGIES DMCC`、`Antelaria Limited`、`Mobitrans FZ LLC`；恐吓应用 `Clean Sweep Plus`；落地页 `govulo.com`、`megastore-online.co`、PDNS 标记恶意域（如 `pdfscraper.com`、`gopdfmanuals.com`、`eu.yourfavouritedocs.com`、`pyproxy.com`、`dropland.net`、`pl.getniy.shop` 等）
  * **国内涉事清理软件及工信部第 60 批通报应用**：`内存优化大师`、`超强清理大师`、`智能清理大师`、`手机管家Pro`；工信部通报「信息窗口乱跳转」应用含 `YY`（8.68.1）、`快看漫画`（8.26.0）、`追书神器`（4.85.98）、`全球购骑士特权`（2.46.1）、`黄油相机`（10.36.0.10）、`虎扑`（8.2.67.10281）、`懂球帝`（8.7.6）等 21 款，以及存在「信息窗口无法关闭」的 `WiFi万能钥匙直连`（1.6.1.0）与 `国广东方SDK（Android）`（1.0.0）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恐吓广告、品牌空缺词截流与低信息 CTA 引流

* **行为序列与强迫交互**：
  1. **恐吓广告与虚假能力广告引流（AdLens）**：攻击者在 Google Ads 等生态投放视频/图文恐吓广告（Scareware Ads），假借浏览器受损、设备感染大量病毒、存储耗尽、账号将被封停或数据泄露制造恐慌；同时投放虚假软件能力广告（如号称可恢复多年前已删除照片或仅凭手机号定位他人），以及隐去广告主身份、仅保留单一交互按钮的误导性设计广告（如仅显示绿色盾牌与 `"Continuer"` 跳转 `govulo.com`，或显示无法解码的二维码与 `"Start now"` 跳转 `megastore-online.co`）。
  2. **官网应用商店“无解词”品牌截流（RewaFake）**：运营方以每日 20–25 款的速度在 Google Play 批量上架空壳应用，专门抢注 **Android 平台本无官方独立端** 的热门品牌词（如 `Zelle` 仅内置于银行应用内，`Apple Pay`、`App Store`、`Siri`、`iMessage`、`FaceTime` 无 Android 版本），或高仿儿童青少年品牌（`Roblox`、`Xbox Game Pass`、`Netflix Game Controller`、`Fall Guys` 等）并全部标注为 `"Everyone"`（全年龄段）分级。用户检索到熟悉的图标与名称后直接从官方商店安装，全程无需任何漏洞利用或高危权限弹窗。
  3. **国内资讯/阅读场景清理弹窗引流（央视 3·15 曝光案例）**：70 多岁的李奶奶在手机阅读新闻或小说时，页面持续弹出伪装成系统级安全警报的清理广告，或以红包、金币、走路挣钱等利益诱饵吸引点击，诱导下载首款清理类 App。
* **真实诱骗原话 / 界面文案**：

> **【恐吓与虚假能力广告原话（AdLens 检出样本）】**
> * `"Last warning: Your account will be suspended or restricted."`（最后警告：您的账户将被暂停或限制。）
> * `"Your phone is infected with viruses."`（您的手机已感染病毒。）
> * `"Warning: 13 viruses have been detected on your device. Clean now."`（警告：您的设备上检测到 13 个病毒，请立即清理。）
> * `"Your device storage is full."`（您的设备存储空间已满。）
> * `"Your phone is running slow because of junk files."`（由于垃圾文件过多，您的手机运行缓慢。）
> * 波兰语高曝光恐吓广告（110 万次展示）：`"Your Android phone was hacked after browsing adult websites. 178 viruses were found on your Android phone."`（您在浏览成人网站后安卓手机已被黑客入侵，检测到 178 个病毒。）
> * 法语 Clean Sweep Plus 广告：`"your browser is 70% damaged, [...] while browsing adult websites"`（您在浏览成人网站时浏览器已受损 70%。）
> * 虚假能力诱饵：`"You deleted 100 photos 3 years ago. Recover them."`（您 3 年前删除了 100 张照片，立即恢复。） / `"Track anyone’s location by entering their phone number."`（输入任意手机号码即可追踪其位置。） / `"Install this app to find out who secretly hates you."`（安装此应用查看谁在暗中讨厌你。）
> * 低信息 CTA 误导设计：`"Access Now"`、`"Continue"`、`"Click here"`、`"Continuer"`（法语：继续）、`"Start now"`（荷兰语广告：立即开始）
>
> **【国内清理软件与网赚弹窗话术】**
> * 「内存不足」「病毒文件」「垃圾清理」「清理手机缓存」
> * 「红包领钱」「金币赚钱」「走路挣钱」

#### 阶段 2：过审热更卸磨杀驴、双生包伪装与连环接力下载

* **行为序列与强迫交互**：
  1. **先合规过审后移除功能（Vapor）**：Vapor 团伙先将功能正常的工具、健康或生活实用类应用提交 Google Play 过审并积累海量自然下载（超 6,000 万次），随后通过应用更新彻底删除原有全部正常功能，仅保留全屏广告与钓鱼劫持逻辑。
  2. **双生应用包名冒用与地理围栏（Konfety）**：攻击者借助畸形 ZIP 打包绕过分析工具并在第三方渠道分发恶意 APK，其包名与 Google Play 上合法的诱饵应用完全一致（Evil Twin），启动时弹出 `User Agreement` 弹窗；用户同意后打开浏览器访问 `hxxp://push.razkondronging.com/register?uid=XXXXXX`，若检测到欧盟移动设备 User-Agent 则经多跳转定向至恶意站诱导侧载安装或订阅垃圾推送，否则跳往 `google.com`。
  3. **后台高频窃密人为制造卡顿诱导接力下载（国内清理大师闭环）**：在小说阅读软件内点击清理广告安装「内存优化大师」后，应用在自动清理界面持续弹出「清理手机缓存」诱导下载「超强清理大师」，随后以同样路径接力装入「智能清理大师」和「手机管家Pro」。中国电子技术标准化研究院实测显示，「手机管家Pro」在 **8.75 秒**内读取 **890 次**应用列表、**1,300 多次** IMSI 与 **900 多次** IMEI，通过高频读写与上传使 CPU 满负荷卡顿，迫使老年人信以为真并继续点击下载，同时将其打上「容易被误导和诱导」的用户画像标签。
* **真实诱骗原话 / 界面文案**：原文未披露 Vapor 商店更新日志或 Konfety `User Agreement` 弹窗的逐字正文；国内清理连环诱骗界面反复弹出「清理手机缓存」提示诱导接力安装下一款应用。

#### 阶段 3：隐藏桌面图标反卸载与上下文外全屏弹窗轰炸

* **行为序列与强迫交互**：
  1. **动态隐藏图标与系统应用伪装（IconAds & Vapor & Konfety）**：
     * **IconAds**：安装初期展示正常图标与名称，首次运行即调用 `PackageManager.setComponentEnabledSetting` 禁用默认入口并启用 Manifest 中声明的恶意 `activity-alias`，将图标替换为透明矩形/空白圆圈、将名称设为空字符串（`android:label=""`），用户点击空白处触发 `com.exw.poeja.onTouchEvent` 后立即 `finish()` 无任何响应；新变种进一步伪装为 `Google Play Store` 或 `Google Home` 的名称与图标，点击后跳转至官方应用掩护自身后台运行，并通过 `PairIP` 校验 Play 商店加密签名及第三方 `DeepLinking` 归因流决定是否激活恶意广告行为。
     * **Vapor**：除隐藏应用抽屉图标与全部可见 UI 控件外，部分变体滥用 Android TV Launcher 无限制启停图标，甚至将自身从系统「设置」应用列表中隐藏以阻断用户卸载。
  2. **脱离上下文的全屏弹窗、乱跳转与无法关闭（Vapor / RewaFake / 工信部通报）**：
     * **Vapor & IconAds**：无需用户启动应用，后台直接抢占其他前台软件屏幕，持续轰炸全屏插屏视频广告，使设备几乎无法正常操作（IconAds 日均触发高达 12 亿次竞价请求）。
     * **RewaFake**：应用自身不含任何真实产品代码（自身广告位仅填了 Google 公开测试 ID，不直接产生广告收益），每次启动时固定回连 `hxxps://rewadevelopments[.]online/data/.json` 读取 `qureka_url` 字段，并在 **隐藏地址栏的 Chrome Custom Tab** 内置浏览器中全屏加载博彩风格问答漏斗页，从而绕过商店二审随时远程切换目标页面。
     * **工信部 2026 年第 60 批专项通报**：抽查确认 `YY`（8.68.1）、`虎扑`（8.2.67.10281）、`懂球帝`（8.7.6）、`黄油相机`（10.36.0.10）、`快看漫画`（8.26.0）等 21 款 App 存在「信息窗口乱跳转」，`WiFi万能钥匙直连`（1.6.1.0）与 `国广东方SDK（Android）`（1.0.0）存在「信息窗口无法关闭」。
* **真实诱骗原话 / 界面文案**：

> **【RewaFake 应用内隐藏地址栏强跳博彩问答页文案】**
> * `"Win Mega Jackpot"`（赢取超级头奖）
> * `"50,000 COINS DAILY"`（每日 50,000 金币）
> * `"PLAY FOOTBALL QUIZ"`（玩足球知识问答）
> * `"Play Now"`（立即游玩）

![阶段 3 实景（报告原图）：工信部通报存在信息窗口乱跳转与无法关闭问题的 23 款 App（SDK）名单](../../../assets/report_screenshots/p3_ff/t-cj-sina-cn-177ff8e589_bd96e224.png)

#### 阶段 4：诱导点击跳转、恶意订阅扣费与凭据银行卡收割

* **行为序列与强迫交互**：
  1. **程序化广告位导向高额周期订阅陷阱（RewaFake & AdLens）**：受害者在 RewaFake 打开的隐藏地址栏网页或 AdLens 检出的误导性设计落地页中点击高额返奖广告/伪造按钮后，被程序化广告交易链路导流至第三方订阅欺诈表单，要求输入银行卡/信用卡信息开通所谓“免费试用（Free trial）”，实则绑定高达 **$49.99/月**（AdLens 关联应用用户评论亦报告在不知情或卸载后被扣款 **$29.99**）的隐蔽周期扣费。
  2. **自定义弹窗钓鱼窃密与推送轰炸（Vapor & Konfety & 国内违规链）**：Vapor 可通过专属 C2 下发自定义前端提示，诱导用户输入账号凭据及信用卡数据实施钓鱼窃密；Konfety 最终落地页诱骗受害者批准浏览器通知权限后持续推送垃圾/欺诈弹窗；国内清理软件则向已标记易受诱导的老年群体持续精准推送低俗、欺诈广告，并存在将收集到的个人敏感信息打包转卖电信诈骗团伙的风险。
* **真实诱骗原话 / 界面文案**：原文提及 RewaFake 跳转页面以 `"free" trial`（免费试用）名义索取信用卡号绑定高额月租订阅，AdLens 用户投诉涉诈应用评论中提及 `"charged $29.99 from debit card without authorization"`（未经授权从借记卡扣款 29.99 美元），未摘录扣费落地页完整表单文本。

---

### 真实样本静态逆向与代码对抗特征

* **IconAds 图标隐藏与多层次混淆对抗（HUMAN Satori 分析）**：
  * **清单与代码隐藏图标机制**：在 `AndroidManifest.xml` 中定义目标为无实际功能的 `com.exw.poeja`（`onTouchEvent` 中直接调用 `finish()`）且 `android:label=""`、图标为透明矩形的 `MAIN/LAUNCHER` `activity-alias`。应用运行后调用 `PackageManager.setComponentEnabledSetting(ComponentName, state, flags)`，传入 `1` 启用恶意 `activity-alias`、传入 `2` 禁用初始桌面入口，从而在重启后仍保持图标隐身。
  * **三层静态与动态混淆**：① Java 方法名采用全 `0` 与 `O` 组合；② 字符串采用 `StringFog`（Base64/字节多字节异或）及加密字节数组，由经 `O-MVLL` 混淆的原生库 `lib98e3orv.so` 在运行时解密（还原出如 `beye[.]poshoverwatch[.]com` 等 C2）；③ 部分变体（如 `com.color.wallpaper.library.hd.beauty`）将广告与换图标逻辑加密藏于 `assets/wallpaper_list.dat`，运行时解密为 DEX（`BBA86F92CBFF64B9AA644E57A5B976AE.dat`）并从 `com.sharp.vdx.VdxAction` 动态加载。
  * **动态沙箱与渠道避检**：集成 Google `PairIP` 校验应用加密签名是否为 Google Play 官方分发（非商店安装则直接退出不连 C2），并借助第三方 `DeepLinking` 归因转换请求判断是否触发恶意逻辑；每款 App 分配独立的三段式子域名（含 `-test` 后缀）且以随机英文单词作 JSON 键名上送设备信息。
* **Konfety 畸形 ZIP 逃逸与动态 DEX 加载对抗（Zimperium zLabs 分析）**：
  * **ZIP 中央目录头（Central Directory Header）篡改对抗**：① 置位 `General Purpose bit Flags` 第 `00` 位，诱使 macOS Archive Utility 等解压工具误判 APK 为加密压缩包并弹出密码输入框；② 在 `AndroidManifest.xml` 条目声明系统不支持的 BZIP 压缩方式（`0x000C`），但实际未按 BZIP 压缩，导致 `APKTool`、`JADX` 等静态分析工具解析崩溃或仅部分解压，而 Android 系统在遇到未知压缩标记时会自动静默回退为未压缩存储模式（Stored）正常安装运行。
  * **资产加密与动态载荷**：加密的二级 DEX 藏于 APK `assets` 中，主 APK 代码不包含 `AndroidManifest.xml` 中声明的部分 Activity/Service/Receiver，运行时解密加载后激活 `CaramelAds SDK` 服务及 `@injseq` 正则检测逻辑。

![静态对抗原理（报告原图）：ZIP 中央目录头（Central Directory）结构与标志位篡改点](../../../assets/report_screenshots/p3_ff/zimperium-com-01153ce82a_bd48a281.png)

![静态对抗实景（报告原图）：置位 ZIP General Purpose Bit 00 后触发解压工具密码弹窗（样本 4d81aeb12c20131f7581ed9c00f1fdd8edb4e82ffe762959e0e32832ddf9ab7c）](../../../assets/report_screenshots/p3_ff/zimperium-com-01153ce82a_dc8184b1.png)

![静态对抗原理（报告原图）：Konfety 从 APK Assets 读取加密文件并用密钥在运行时解密加载二级 DEX 的架构图](../../../assets/report_screenshots/p3_ff/zimperium-com-01153ce82a_24f7152c.png)

* **RewaFake “零技术特征”架构对抗（McAfee Labs 分析）**：
  * **无高危代码特征逃避静态查杀**：全套 1,900+ 款应用均不包含漏洞利用、提权、Root、动态代码加载、加密载荷或危险权限申请，甚至应用内置广告位均填写 Google 公共测试 ID（不通过内置 SDK 盈利），仅保留一个启动后请求远端 JSON 并以隐藏地址栏 Chrome Custom Tab 打开 `qureka_url` 的极简跳转器，将全部欺诈广告与信用卡订阅表单完全剥离至远端网页侧动态控制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [McAfee Labs: Android/RewaFake — Uncovering a Large-Scale Fake Apps Adware Campaign on Google Play (2026-10-07)](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/malicious-apps-google-play-store-adware-campaign)
  * [HUMAN Security Satori: IconAds Conceals Source of Ad Fraud from Users (2025-07-02)](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-alert-iconads)
  * [SecurityWeek（IAS Threat Lab & Bitdefender）：300 Malicious 'Vapor' Apps Had 60 Million Downloads (2025-03-20)](https://www.securityweek.com/300-malicious-vapor-apps-hosted-on-google-play-had-60-million-downloads)
  * [Zimperium zLabs: Konfety Returns — Malformed ZIP Evasion Techniques (2025-07-15)](https://zimperium.com/blog/konfety-returns-classic-mobile-threat-with-new-evasion-techniques)
  * [ACM CCS '26: AdLens — Efficient Detection of Deceptive Software Ads (2026-11)](https://gunesacar.net/papers/adlens-deceptive-sw-ads-ccs-26.pdf)
  * [新浪财经：弹窗乱跳转、关不掉！工信部点名 23 款 App（总第 60 批）(2026-11-23)](https://t.cj.sina.cn/articles/view/2381872931/8df87f2301901mojy)
  * [人民日报海外版：央视 3·15 曝光 4 款手机清理类 App 连环诱骗剖析](http://paper.people.com.cn/rmrbhwb/html/2021-04/14/content_3043522.htm)
