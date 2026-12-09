# [事件] FakeAV移动恐吓杀毒软件集群以全屏中毒警报诱导高价订阅扣费

* **攻击类型**：移动恐吓软件（Scareware） / 假冒杀毒软件（FakeAV）诱导高价增值短信订阅与预付费应用欺诈
* **活跃时间与地区**：2014 年 8 月至 2015 年 5 月（ESET 披露 Minecraft 假冒应用集群，基于设备地理位置动态切换语言，实测含斯洛伐克语及英语等界面）；2014 年前后（Kaspersky 披露俄罗斯卢布及美元计价的多平台 FakeAV 克隆应用集群，波及 Google Play 与 Windows Phone Store） · 全球范围（实证涉及斯洛伐克、波兰、俄罗斯等欧洲与全球 Android / Windows Phone 用户） · 定量指标：ESET 在 Google Play 发现 33 款假冒《Minecraft》攻略恐吓应用（由不同开发者账号上传，研判为同一作者制作），部分单款安装量达 `100,000–500,000` 次，全集群累计安装量介于 `660,000` 至 `2,800,000` 次之间（超 60 万用户受影响），高价短信订阅费率达 `4.80 EUR/周`（约每周最多扣费 3 条短信）；Kaspersky 披露同类预付费克隆应用定价从 `59` 卢布、`69` 卢布（约 `$2`）、`99` 卢布（约 `$2.80`）、`142` 卢布直至 `3,556` 卢布（约 `$100`）不等
* **涉事软件与样本**：
  * **伪装应用与开发者**：
    * Google Play 假冒游戏辅助集群（33 款）：代表应用 `Cheats For Minecraft`（开发者 `MCraft`，联系邮箱 `inzavenrapo@gmail.com`，2015 年 4 月 2 日更新，体积 `327k`，版本 `1`，系统要求 Android 2.1 及以上，Google Play 展示安装量 `100,000 - 500,000`，评分评论数 `1,022`）
    * 跨商店付费假杀软与克隆集群：Google Play 假冒应用 `Virus Shield`（69 卢布 / 约 `$2`）、`Kaspersky Anti-Virus 2014`（直接盗用官方 `Kaspersky Internet Security for Android` 商店截图）、高价空壳应用 `i am rich`（3,556 卢布 / 约 `$100`）；Windows Phone Store 假冒应用 `Kaspersky Mobile`、付费克隆浏览器 `Google Chrome`（99 卢布 / 约 `$2.80`）及 `Google Chrome Pro`（59 卢布）
  * **恶意家族**：`Android/FakeApp.AL`（ESET 检出名）；`Trojan-FakeAV.AndroidOS.Wkas.a`（Kaspersky 检出名）
  * **涉诈与仿冒域名**：`androidantivirus.mobi/skn2/scan.php?...`（中转恐吓页）、`www.ye.gdata2sk.scany.mobile-securit...` / `Mobile-security.co`（仿冒正规厂商 G Data Mobile Security 网页）
  * **高危权限与付费通道**：应用本身**未申请直接发送短信权限（`SEND_SMS`）**，而是通过社会工程诱导跳转系统默认短信客户端向付费短号 `7774`（支持 `Orange Slovakia`、`Slovak Telekom`、`Telefónica O2` 等运营商，服务商署名为 `Digital Alea Sp z oo (Warsaw, Królewska 16)`）发送激活短信，订阅 `€4.80 / week` 周期扣费服务

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商店投毒与知名游戏/安全品牌伪装上架

* **行为序列与强迫交互**：
  1. **路径 A（免费假游戏辅助引流，ESET 披露，2014 年 8 月—2015 年 5 月）**：攻击者使用多个不同开发者账号向 Google Play 上传 33 款高度同质化的应用，图标与热门游戏《Minecraft》高度相似，伪装成 `Cheats For Minecraft` 等游戏作弊/攻略工具，绕过早期 Google Bouncer 自动扫描上架，在差评和负面评论积累的同时累计获得 `660,000–2,800,000` 次下载。
  2. **路径 B（直接付费买断型 FakeAV 克隆上架，Kaspersky 披露，2014 年）**：在 `Virus Shield`（69 卢布）得手后，另一批欺诈者将多款直接付费的克隆应用上传至 Google Play 与 Windows Phone Store，包括并不存在的 `Kaspersky Mobile`、`Kaspersky Anti-Virus 2014`（直接搬运官方 `Kaspersky Internet Security for Android` 宣传截图），以及同开发者主页下定价 `3,556` 卢布（约 `$100`）的同名克隆应用 `i am rich`（仿照早年 iOS 同名应用，仅展示红宝石图片与文字）。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 应用商店伪装上架信息（路径 A 实景）】**
> * `"Cheats For Minecraft"` / 开发者 `"MCraft"` / 安装量标注 `"100,000 - 500,000"`（以热门沙盒游戏作弊工具名义诱导用户点击 `Install` 下载）
>
> **【商店付费克隆应用名称与定价诱饵（路径 B）】**
> * `"Virus Shield"`（69 卢布，约 `$2`）、`"Kaspersky Mobile"`、`"Kaspersky Anti-Virus 2014"`、`"Google Chrome"`（99 卢布）、`"Google Chrome Pro"`（59 卢布）、`"i am rich"`（3,556 卢布，约 `$100`，屏幕仅显示 `"I am rich"` 字样）

![阶段 1 实景（报告原图）：Google Play 商店中由 MCraft 发布的假冒应用 Cheats For Minecraft，展示 100,000 - 500,000 安装量](../../../assets/report_screenshots/p3_ff/www-eset-com-921bfd4169_b22ac493.png)

#### 阶段 2：启动即锁死功能与全屏本地化“中毒”恐吓弹窗

* **行为序列与强迫交互**：
  1. 在路径 A（`Android/FakeApp.AL`）中，受害者安装并打开伪装游戏应用后，发现应用内没有任何承诺的游戏攻略或作弊功能，整个屏幕被大量闪烁的广告横幅填满，仅在中间夹杂 `Start`、`Options`、`Exit` 三个无任何实际代码逻辑的装饰性按钮。
  2. 软件依据设备所在地理位置自动匹配界面语言（如面向斯洛伐克设备切换为斯洛伐克语）。一旦用户产生任何交互——无论是点击 `Start`、`Options`、`Exit`（即便试图点退出），还是误触屏幕上的任意广告横幅——应用立即全屏弹出带有 Android 机器人图案与红框警报的悬浮弹窗，宣称设备已感染病毒并提示“立即清除”。
  3. 在路径 B（Windows Phone Store `Kaspersky Mobile` 与 Google Play `Kaspersky Anti-Virus 2014`）中，前者伪造虚假的“文件扫描”与“启发式分析（heuristic analysis）”双进度条界面制造专业假象以逃避差评退款；后者则连扫描动画都未制作，仅在 Kaspersky Anti-Virus 标志背景上随机弹出类似“Magic 8-Ball”的随机提示语。
* **真实诱骗原话 / 界面文案**：

> **【路径 A 假冒应用主界面按钮与闪烁恐吓横幅（斯洛伐克语实景）】**
> * 界面功能按钮：`"Start"`（开始）、`"Options"`（选项）、`"Exit"`（退出）
> * 闪烁广告横幅及全屏弹窗文案：`"Bol nájdený vírus?"`（发现病毒了？） / `"Odstráňte ho teraz!"`（立即清除它！） / `"Loading Please Wait !"`（正在加载，请稍候！）
>
> **【路径 B 假杀软伪造扫描界面文案】**
> * `"scanning"`（正在扫描） / `"heuristic analysis"`（启发式分析）

![阶段 2 实景（报告原图）：FakeApp 主界面满屏病毒恐吓横幅与无效 Start/Options/Exit 按钮（左），以及点击后弹出的全屏中毒警报框（右）](../../../assets/report_screenshots/p3_ff/www-eset-com-921bfd4169_8503ed0d.png)

#### 阶段 3：点击清除跳转多级伪装安全厂商扫描网页

* **行为序列与强迫交互**：
  1. 受害者点击全屏弹窗中的 `"Odstráňte ho teraz!"`（立即清除）后，应用将用户跳转至浏览器中的多级外部恐吓网页，首先进入 `androidantivirus.mobi/skn2/scan.php?...` 页面，页面以带感叹号警告三角的 Android 图标与醒目红字恐吓“7 个病毒即将损坏 SIM 卡并抹除联系人、照片、数据和应用”，给出两步修复指引并诱导点击 `FIX` 按钮。
  2. 点击后进一步重定向至高仿正规杀毒软件厂商的钓鱼页（如 `www.ye.gdata2sk.scany.mobile-securit...`），盗用 `G Data Mobile Security` 的红白品牌标志、软件盒装效果图及骷髅头危险图标（`"SKONTROLUJTE NEBEZPEČENSTVO"`），宣称扫描已就绪（`"Scan prepared:"`），并将扣费服务条款（`€4.80/周`）以大段密密麻麻的英文小字折叠在页面底部，同时默认勾选 `"I have read the Terms of Service"` 复选框。
* **真实诱骗原话 / 界面文案**：

> **【中转恐吓页 `androidantivirus.mobi` 界面原话】**
> * `"Your Android is infected with a dangerous virus!"`（您的 Android 设备已感染危险病毒！）
> * `"(7) virus SOON damage your SIM card and canceled your contacts, photos, data, applications, etc."`（（7）个病毒即将损坏您的 SIM 卡，并抹除您的联系人、照片、数据、应用等。）
> * `"How to fix the phone? : Step 1: Click the Repair button and verify your phone number. Step 2: Open the app to fix your Android."`（如何修复手机？：第 1 步：点击修复按钮并验证您的手机号。第 2 步：打开应用以修复您的 Android 设备。）
> * 行动按钮：`"FIX"`（修复）
>
> **【仿冒 G Data Mobile Security 网页界面原话】**
> * `"G DATA MOBILE-SECURITY APP SCAN"` / `"G Data Mobile Security"` / `"SKONTROLUJTE NEBEZPEČENSTVO"`（检查危险）
> * `"Scan prepared: Click Remove Viruses / Click Send SMS"`（扫描已就绪：点击清除病毒 / 点击发送短信）
> * 行动按钮：`"ODSTRÁŇTE VÍRUSY"`（清除病毒）
> * 预勾选确认框：`"I have read the Terms of Service"`（我已阅读服务条款）

#### 阶段 4：诱导手动触发系统默认短信应用完成高价订阅扣费

* **行为序列与强迫交互**：
  1. 由于这批 Google Play 恐吓应用并未申请直接发送短信的敏感权限，无法静默后台扣费。当受害者在仿冒的 `G Data Mobile Security` 页面点击 `"ODSTRÁŇTE VÍRUSY"`（清除病毒）后，网页调用系统默认短信客户端并自动预填一条看似“杀毒软件正版激活码”的短信内容及目标短号 `7774`。
  2. 受害者受前端“清理病毒/激活全功能版”话术误导手动点击发送后，即被正式开通由 `Digital Alea Sp z oo` 运营的周期性高价增值短信订阅服务，通过 `Orange Slovakia`、`Slovak Telekom`、`Telefónica O2` 等运营商话费账单每周自动扣除 `4.80 EUR`（每周最多发送 3 条计费短信，直至用户主动向 `7774` 发送 `STOP` 退订）。
* **真实诱骗原话 / 界面文案**：

> **【页面底部折叠扣费条款原话】**
> * `"SCAN service is a subscription service, which is based on cyclical sending text messages... access to download G Data AntiVirus Internet Security for Android, along with a registration key to activate the full version of the application for one year... This subscription costs € 4.80 / week. May be taken up to 3 text messages / week and SMS subscription after activation (until the abolition of services that can be done using a text message, SCAN sending STOP to the number 7774 - SMS is free)."`（SCAN 服务是一项基于周期性发送短信的订阅服务……可获取 G Data AntiVirus Internet Security for Android 下载权限及一年期全功能激活注册码……该订阅费用为每周 4.80 欧元，每周最多可能收取 3 条短信费用并在激活后持续扣费，直至向 7774 发送短信 STOP 退订。）

![阶段 3-4 实景（报告原图）：androidantivirus.mobi 恐吓修复页（左）、仿冒 G Data Mobile Security 扫描页（中）及底部折叠的每周 4.80 欧元短号 7774 扣费条款（右）](../../../assets/report_screenshots/p3_ff/www-eset-com-921bfd4169_4ffe0d71.png)

---

### 真实样本静态逆向与代码对抗特征
* **零核心功能空壳与全交互劫持（`Android/FakeApp.AL`）**：ESET 逆向确认全部 33 款假冒游戏辅助应用代码高度一致，仅替换名称与图标；界面上的 `Start`、`Options`、`Exit` 三个按钮在代码中**完全未实现任何业务或退出功能**，点击任意按钮或广告横幅均统一路由至相同的全屏恐吓警告弹窗。
* **地理位置本地化适配与零敏感权限绕过审核**：应用不申请 `SEND_SMS` 等易触发 Google Play Bouncer 告警的高危短信权限，而是先根据设备地理位置动态加载本地化恐吓广告，再借外链网页将付费短号激活指令移交系统默认短信应用，完全依赖社会工程驱动用户手动点击发送以规避商店静态/动态权限审计。
* **空壳克隆与无检测逻辑（`Trojan-FakeAV.AndroidOS.Wkas.a`）**：Kaspersky 分析显示，部分付费克隆版假杀软甚至省略了进度条模拟逻辑，仅在硬编码的品牌 Logo 背景上随机输出文本，无任何文件扫描、特征匹配或启发式检测代码；Windows Phone 版则仅通过同时渲染独立的“文件扫描”与“启发式分析”进度条来掩饰其无实质防护能力的事实。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Scareware: Fake Minecraft apps Scare Hundreds of Thousands on Google Play - ESET](https://www.eset.com/blog/en/scareware-fake-minecraft-apps-scare-hundreds-thousands-google-play)
  * [Fake antivirus – attack of the clones - Securelist (Kaspersky)](https://securelist.com/fake-antivirus-attack-of-the-clones/63770)
