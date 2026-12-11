# [事件] 伪装WhatsApp增强版与系统监控工具展示图文教程诱导关闭Play防护扫描开关案

* **攻击类型**：高危权限诱导与防护拆解 · 侧载图文拆盾（关闭 Google Play Protect / 开启未知来源）、商业监控软件（Stalkerware）与仿冒增强版即时通讯木马（`Triada`）
* **活跃时间与地区**：2018–2025 年持续演变（卡巴斯基 2019 年 4 月披露商业监控软件拆盾手册，2022 年 10 月披露 `YoWhatsApp` / `WhatsApp Plus` 夹带 `Triada` 木马，Google 2025 年 5 月披露电诈通话期诱导关闭 Play Protect 新趋势） · 全球 Android 终端
  * 披露定量指标：2018 年全年卡巴斯基监测到 58,487 名用户设备装有商业监控软件（其中约 35,000 名用户在首次安全扫描前已被植入），累计捕获 26,619 个独立样本；十大热门监控家族中有 5 个发生数据泄露或存在严重安全漏洞
* **涉事软件与样本**：
  * **商业监控与拆盾工具（Securelist 2019）**：`Mobile Tracker Free`（MD5 `847c5f78de89ed4850e705a97a323a1a`，`hxxps://mobile-tracker-free[.]com/`）、`Reptilicus`（MD5 `9be7585e88c3697d1689fdd1456c2a52`，`hxxps://reptilicus[.]net/`）、`FreeAndroidSpy`（MD5 `1cb261cd82677124e6adac17a59707aa`，`hxxp://freeandroidspy[.]com/`），及同源白牌 `iSpyoo`（`Copy9` MD5 `8ac6209894fff56cf2a83f56408e177d`、`TheTruthSpy` MD5 `a20911f85741ed0f96cb4b075b7a32c1`）、`MobileTool`、`Talklog`、`Spy Phone App`、`Hoverwatch`、`Mobile Spy`、`FlexiSpy`、`MSpy`
  * **伪装 WhatsApp 增强版与分发宿主（Securelist 2022）**：`YoWhatsApp` v2.22.11.75 / `WhatsApp Plus`（内置加载模块 `Trojan.AndroidOS.Triada.eq` 与主载荷 `Trojan.AndroidOS.Triada.ef`）；经合法应用 `Snaptube`（MD5 `C3B2982854814E537CD25D27E295CEFE`）应用内广告及 `Vidmate`（MD5 `CBA56F43C1EF32C43F7FC5E2AC368CDC`）内置商店分发
  * **WhatsApp 改包 IOCs**：样本 MD5 `AC6C42D2F312FE8E5FB48FE91C83656B`、`CAA640824B0E216FAB86402B14447953`、`72645469B04AF2D89BC24ADDA2705B68`、`DEAAFDD4B289443261E18B244EAFB577`、`F67A1866C962F870571587B833ADD47B`、`47674B2ADA8586ACAF34065FF4CF788A`、`8EE2DF87E75CC8AB1B77C54288D7A2D9`；C2 `hxxps://wa.zcnewy[.]com`、`hxxp://av2wg.rt14v[.]com:13002`、`hxxps://g1790.rt14v[.]com:13001`
  * **核心滥用权限与防护拆解目标**：关闭 Google Play Protect 实时扫描与告警通知、开启“未知来源”及浏览器安装未知应用权限、短信读写权限、无障碍（Accessibility）权限及防卸载/隐藏图标权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（黑帽 SEO 落地页、正规应用内广告与陌生来电）

* **行为序列与强迫交互**：
  1. **系统监控工具路径**：因无法通过 Google Play 审核，监控软件运营商通过在线广告横幅及黑帽 SEO（Black Hat SEO）将独立下载落地页推至搜索引擎前列，以每日约 0.5 美元至每月 68 美元不等的商业订阅模式公开推广。
  2. **伪装 WhatsApp 增强版路径**：攻击者利用热门合法应用作为分发跳板——在官方 `Snaptube` 中投放 `YoWhatsApp` 广告诱导点击下载，并在 `Vidmate` 内置应用商店中直接上架名为 `WhatsApp Plus` 的同版本改包，以“界面自定义”“单聊加锁”等增强功能吸引用户侧载。
  3. **电话社工延伸路径（2025）**：诈骗分子在陌生来电通话过程中实时施压，结合屏幕共享或语音指令引导受害者下载非官方来源应用并篡改设备默认安全设置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体对话原话（搜索推广落地页及应用内广告页面以监控/增强功能为诱饵）。

![阶段 1 实景（报告原图）：卡巴斯基报告截取的 Google 搜索“spy app download”黑帽 SEO 与商业广告引流页面](../../../../assets/report_screenshots/p1_perm/securelist-com-3a93e262e0_4e02252e.png)

#### 阶段 2：分步图文拆盾（诱导开启未知来源并手动关闭 Google Play Protect）

* **行为序列与强迫交互**：
  1. 以 `Mobile Tracker Free` 官网分步图文安装手册为代表，页面在下载前后明确要求操作者进入 Android 系统设置勾选“未知来源（Unknown sources）”并确认系统警告，同时为移动浏览器放开安装未知应用的权限。
  2. 手册进一步以“防止应用被谷歌误判并自动卸载”为由，图文引导进入 Google Play 商店设置手动关闭 **Google Play Protect** 扫描开关及其全部安全通知，且刻意不提供安装后恢复开关的步骤，使设备长期处于无内置防护状态。
  3. 在电话社工场景中，攻击者同样在通话期间指挥受害者先行关闭 Play Protect，再从浏览器或即时通讯工具首次侧载恶意安装包。
* **真实诱骗原话 / 界面文案**：

> **【官方安装向导 · 放开未知来源安装】**
> * `"Check the box 'Unknown sources'. Accept the warning by clicking 'OK'."`（勾选“未知来源”复选框，点击“确定”接受警告。）
>
> **【官方安装向导 · 诱导关闭 Google Play Protect 扫描与通知】**
> * `"Google has added a security system for apps that are not downloaded from Google Play called 'Play Protect'. It is possible that the Mobile Tracker Free application is detected as potentially dangerous. To prevent the app from being uninstalled, you must disable Google Play Protect and disable notifications related to Google Play Protect."`（谷歌针对非 Google Play 下载的应用新增了名为“Play Protect”的安全系统。Mobile Tracker Free 应用可能会被识别为潜在危险程序。为防止应用被卸载，你必须关闭 Google Play Protect 并禁用与 Google Play Protect 相关的通知。）

#### 阶段 3：端内强迫交互、反杀软胁迫与隐蔽伪装

* **行为序列与强迫交互**：
  1. **反安全软件胁迫提示**：如 `Reptilicus` 在首次启动时扫描已安装应用列表，一旦匹配到内置杀毒软件清单，即弹出警告迫使用户卸载杀毒软件或将其加入白名单。
  2. **高危权限获取**：伪装 WhatsApp 增强版（`YoWhatsApp` / `WhatsApp Plus`）借正常聊天外壳申请与原版相同的短信等敏感权限，令内嵌 `Triada` 模块直接继承上述授权；电诈侧载木马则在通话引导下诱导开启无障碍（Accessibility）权限以接管设备操作。
  3. **隐藏图标与清除痕迹**：监控类载荷在完成许可证配置后自动隐藏桌面图标或在应用列表中伪装为系统服务；部分样本（如 `FreeAndroidSpy`）还会删除本地安装包并清理涉及下载域名的浏览器历史记录；部分厂商（如 `Reptilicus`）甚至面向操作受阻的买家直接寄送预装监控程序的手机。
* **真实诱骗原话 / 界面文案**：

> **【端内反杀软胁迫弹窗 · Reptilicus】**
> * `"Conflict applications found, remove it or put application to exclusion list. If you do not do this, our application may work intermittently. Found conflicting applications:"`（检测到冲突应用，请将其卸载或将本应用加入排除列表。如果不执行此操作，我们的应用可能间歇性失效。发现的冲突应用：）
>
> **【官网预装手机推销文案 · Reptilicus】**
> * `"According to statistics from 100% of our users, only 60% can independently configure the device to work properly. If you have any difficulties, or you just have no time to do this, we will do everything ourselves and send you a phone with the installed program."`（据统计，仅有 60% 的用户能独立完成设备配置使其正常运行。如遇困难或无暇处理，我们将代为完成全部操作并向您寄送预装程序的手机。）

#### 阶段 4：隐私窃取、账号密钥劫持与暗扣收割

* **行为序列与强迫交互**：
  1. **WhatsApp 账号劫持与付费暗扣**：`YoWhatsApp` / `WhatsApp Plus` 中的 `Trojan.AndroidOS.Triada.eq` 模块解密加载主载荷 `Trojan.AndroidOS.Triada.ef`，窃取正常使用 WhatsApp 账号所需的核心密钥并回传至 C2 服务器，攻击者可借助开源客户端工具（如 `yowsup`）脱离受害者手机直接接管账号群发垃圾或恶意消息，同时滥用短信权限静默开通高额付费订阅。
  2. **全维度端侧监控与二次泄露**：商业监控载荷在后台持续回传定位、短信、社交聊天记录、通话录音、联系人、浏览器历史及摄像头/麦克风实时流；同时由于大量监控厂商 C2 服务器防护薄弱，受害者敏感数据面临遭第三方黑客拖库并用于金融敲诈或身份盗窃的二次风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双阶段内嵌木马解密机制（`YoWhatsApp` / `Triada`）**：恶意改包保留完整 WhatsApp 功能以掩盖异常，内部植入 `Trojan.AndroidOS.Triada.eq` 加载器动态解密运行 `Trojan.AndroidOS.Triada.ef` 主载荷，专门读取并外传 WhatsApp 账号认证密钥。
* **同源白牌复用与硬编码反杀软检测**：多款监控软件实为同一套代码框架与相同证书签发者/主体换壳分发（如 `iSpyoo` 旗下的 `Copy9` 与 `TheTruthSpy` 仅更换 C2 地址与前端品牌）；`Reptilicus` 内置数十款移动端安全软件黑名单用于启动自检并弹窗诱导卸载。
* **端侧反取证清理与系统伪装**：除隐藏启动器图标与伪装系统服务名称外，`FreeAndroidSpy` 等样本在安装完成后主动删除下载的 APK 文件，并按特定下载域名列表过滤清除本地浏览器访问记录以掩盖来源。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Beware of stalkerware | Securelist](https://securelist.com/beware-of-stalkerware/90264)
  * [Malicious WhatsApp mod distributed through legitimate apps - Securelist](https://securelist.com/malicious-whatsapp-mod-distributed-through-legitimate-apps/107690)
  * [What's New in Android Security and Privacy in 2025 - Google Security Blog](https://security.googleblog.com/2025/05/whats-new-in-android-security-privacy-2025.html)
