# [事件] 逾六万款伪装免费VPN与破解软件的安卓无启动器木马借安装完成打开按钮弹出区域不可用假卸载框潜伏案

* **攻击类型**：第三方侧载诱骗与系统界面机制滥用 · 无桌面启动器（Launcherless）规避 Android API 30 图标限制、假冒区域不可用卸载弹窗欺骗及自动化隐蔽广告木马（可切换至银行木马/勒索载荷）
* **活跃时间与地区**：至少自 2022 年 10 月起隐蔽活跃逾 6 个月，2023 年 6 月 6 日由 Bitdefender Labs 披露 · 全球范围（共检出 60,000 个独立变种样本，呈全自动化批量生成特征）
* **涉事软件与样本**：
  * **恶意家族**：`Android.Riskware.HiddenAds.LL`
  * **伪装主题**：免费 VPN、游戏破解/全功能解锁版、假视频、Netflix、假教程、YouTube/TikTok 去广告版、破解实用工具（天气、PDF 阅读器等）、假安全软件及仿冒 Play Store 热门应用
  * **典型跳转下载链**：`hXXp://modsofapk[.]com/appcoins-wallet-mod-apk/download1/` → `hXXp://1yesterdayx[.]com/worjt1e6a5efdf4388a30895ddce35539e28e199d821e?q=appcoins%20wallet%20mod%20apk%20v2.9.0.0%20(free%20purchased/premium%20cracked)`
  * **部分披露关联广告加载域名**：`Konkfan[.]com`、`beahor[.]com`、`gogomeza[.]com`、`kenudo.net`、`ehojam[.]com` 及多个第三方广告 SDK 域名（如 `adcolony[.]com`、`unityads.unity3d[.]com`、`adtilt[.]com` 等）
  * **代表性样本包名与 MD5 哈希（原文节选 21 组）**：`com.contec.aflwallpapers4k` (`53f3fbd3a816f556330d7a17bf27cd0d`)、`com.deadsimpleapps.all` (`a8b18a67256618cf9dcd433a04448a5b` / `1313fa114436229856797384230a0a73`)、`com.devindie.appfacil` (`53406cc4b3ced24152860a7984d96dbf`)、`book.com.ram.app` (`c1d312818d07cddb76d2bece7ad43908` / `8fcc39166b1a8c29fba3f87307967718`)、`com.alamincarectg.app` (`4df8c05d0e323c5aeeb18c61e3c782c6` / `84aed79a10dd21e0996e08ba0c206965` / `60bae94bfa0c79c19fcc19bc5a9fb8e6`)、`stickers.russia2018` (`d6e33f7b6ff314e2b61f54434a77e8f0`)、`net.playtouch.connectanimalsok` (`8ec0432424da16eb8053453f0ce0731a`)、`com.advfn.Android.ihubmobile` (`db9f921ccecdef6cd8fb7f5cb0a779d2`)、`edu.cpcc.go` (`3050f562374b275f843f6eb892d2f298`)、`com.ik.class3pdf` (`400568ea7406f4d3704fb4c02682313a`)、`ir.amin.rostami` (`7a1efcc701f10d2eef08a4f4bcf16fc2`)、`com.fhuchudev.apyarcardownload` (`4376ecd8add3622c2793239f658aa5e6`)、`com.kacyano.megasena` (`b7fb1fa1738c5048cecbe73086823843`)、`com.ikeyboard.theme.tiedye.neon.weed` (`fd37ff8ded80e9fe07004e201422a129`)、`studio.harpreet.autorefreshanywebsite` (`ef83a9b6ffe20b3abdba08a6517b08f0`)、`com.mdpabhel.autowebpagereloader2022` (`319421d550ff761aa4ac2639b3985377`)、`uz.pdp.ussds11` (`7e3fa8b054346c013a8148d76be81a48`)

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：破解/免费应用搜索引流与广告跳转投毒

* **行为序列与强迫交互**：
  1. 恶意应用均不通过官方应用商店分发，而是精准伪装为官方商店无法获取的高需求资源（免费 VPN、去广告版 YouTube/TikTok、游戏破解、Netflix 及工具破解包），依托搜索引擎自然流量触达用户。
  2. 当用户在 Google 搜索修改版（Modded）APK 并访问第三方聚合站时，页面在 1 秒内自动将其劫持至随机广告落地页，伪装成目标破解包的真实下载入口。
  3. **原文实录案例**：09:43:31 用户访问 `modsofapk[.]com` 下载页面，紧接着 09:43:32 被重定向至 `1yesterdayx[.]com` 携带 `appcoins wallet mod apk v2.9.0.0 (free purchased/premium cracked)` 查询参数的恶意 APK 分发页并诱骗侧载。
* **真实诱骗原话 / 界面文案**：

> **【下载页面诱导伪装标签】**
> * `"appcoins wallet mod apk v2.9.0.0 (free purchased/premium cracked)"`（直译：AppCoins 钱包修改版 APK v2.9.0.0（免费内购/高级破解版））

#### 阶段 2：无启动器侧载并借用系统安装器「Open」按钮触发首次运行

* **行为序列与强迫交互**：
  1. Android 自 API 30 起禁止已注册桌面启动器（Launcher）的应用动态隐藏图标；攻击者改采完全不声明任何桌面启动器的策略绕过该限制。
  2. 用户完成第三方 APK 侧载后，系统安装器末屏默认展示「Open（打开）」按钮；恶意程序即借此一次性交互诱导用户完成首次拉起与驻留初始化。
* **真实诱骗原话 / 界面文案**：

> **【系统原生安装末屏借用入口】**
> * `"Open"`（直译：打开）

#### 阶段 3：伪造「区域不可用」卸载弹窗欺骗与列表沉底潜伏

* **行为序列与强迫交互**：
  1. 用户点击「Open」首次启动后，应用立即弹出伪造的错误提示框，宣称当前服务区域不可用并要求点击「OK」完成卸载。
  2. 用户点击确认后窗口关闭且桌面不留任何图标，误以为应用未安装或已自动清除；实际上恶意程序并未卸载，而是凭借无图标特性及应用名称（Label）中的特殊 UTF-8 字符始终沉底排布在系统「已安装应用」列表最末端，极难被用户察觉。
* **真实诱骗原话 / 界面文案**：

> **【首次启动伪造卸载确认弹窗】**
> * `"Application is unavailable in your region from where the app serves. Tap OK to uninstall"`（直译：此应用在您所在的服务区域不可用。点击确定（OK）以卸载）

#### 阶段 4：延迟休眠、事件触发与全屏广告/恶意跳转收割

* **行为序列与强迫交互**：
  1. 隐蔽驻留后，恶意程序先静默休眠 2 小时，同时注册开机启动与用户解锁交互两类触发动作（后者在安装后头几天保持禁用状态以规避排查）。
  2. 此后每隔 2 小时通过定时闹钟唤醒、向远端服务器请求指令并重新注册下一次定时任务，由服务端按不确定时间间隔激活恶意变现阶段。
  3. 激活后，每当用户解锁手机，应用从服务器拉取广告或恶意 URL 并调用系统浏览器打开，或通过内嵌广告库弹出全屏 WebView 广告、视频、通知栏推送及新浏览器标签页；攻击者亦可随时将重定向目标切换为银行木马（窃取凭据与金融信息）或勒索软件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **API 30 图标隐藏规避机制**：APK 在清单中省略桌面启动器注册，结合高码位 UTF-8 字符标签实现桌面无踪与设置列表置底，仅依赖安装完成页单次点击激活后台生命周期。
* **SQLCipher 加密壳与动态载荷释放**：样本内嵌基于 `SQLCipher` 的加密壳，将恶意 DEX 文件拆分存储于 `assets` 目录下的加密数据库中，并以应用签名证书哈希值（certificate hashcode）作为解密密钥；运行时查询数据库游标，逐条将字节流还原并动态加载执行。
* **低频心跳与指令驱动调度**：采用「2 小时定时闹钟循环 + 延迟激活解锁监听」双轨持久化机制，由远端指令统一控制推送链接、弹窗通知、全屏视频与浏览器劫持行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Tens of Thousands of Compromised Free VPN & Modded Android Apps Hiding via Launcherless Fake Uninstall Prompts - Bitdefender Labs](https://www.bitdefender.com/en-us/blog/labs/tens-of-thousands-of-compromised-android-apps-found-by-bitdefender-anomaly-detection-technology)
