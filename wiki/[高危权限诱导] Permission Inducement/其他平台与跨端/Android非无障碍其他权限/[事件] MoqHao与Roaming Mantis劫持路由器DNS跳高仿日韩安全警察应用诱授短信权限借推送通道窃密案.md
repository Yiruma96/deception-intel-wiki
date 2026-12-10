# [事件] MoqHao与Roaming Mantis劫持路由器DNS跳高仿日韩安全警察应用诱授短信权限借推送通道窃密案

* **攻击类型**：高危权限诱导（电话状态/短信读取及自动化通话权限滥用） · 路由器 DNS 劫持、官方商店/第三方投递伪装安全与警务应用及云推送隐蔽 C2 窃密
* **活跃时间与地区**：2018 年 Q2 至 2019 年 8 月（2018 年 4—6 月披露路由器 DNS 劫持；2018 年 7 月泄露数据库记录号已超 4,800 条；2018 年 9 月 Securelist 披露扩展至支持 27 种语言，受害设备语言前三为 `en-us` 39%、`ko-kr` 与 `ru`；2019 年 8 月 7 日 McAfee 披露针对日韩的 Google Play 与假警察新变种，波及日韩并延伸至亚洲、欧洲及中东多国）
* **涉事软件与样本**：恶意家族 `MoqHao` / `XLoader` / `Roaming Mantis`（卡巴斯基检出为 `Trojan-Banker.AndroidOS.Wroba.al` / `HEUR:Trojan-Banker.AndroidOS.Wroba`；McAfee 检出为 `Android/SpyAgent`），共用投递生态关联 `FAKESPY`；Google Play 伪装日本安全应用包名 `com.jshop.test`、`com.jptest.tools2019`；伪装韩国警察应用 `cyber.apk`（包名含 `kpo`，关联 `com.kpo.scan` 与 `com.kpo.help`）；其余伪装载体包括 `facebook.apk`、`chrome.apk`、`sagawa.apk`（仿冒日本快递通知并检测替装 `Au Wallet` 预付卡应用）及 `prezi.com` 诱导页面；关联恶意主机 `59.105.6[.]230`、`sagawa-otqwt[.]com`、`sagawa-polsw[.]com`；通信借用腾讯云推送服务（Tencent Push Notification Service）；高危行为涉及 IMEI/手机号采集、SMS/MMS 窃取、自动拨号类 `KAutoService` 及禁用韩国防骚扰应用 `whowho`（`com.ktcs.whowho`）；MD5 哈希见下方逆向特征节

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：路由器 DNS 劫持与多渠道钓鱼分流

* **行为序列与强迫交互**：
  1. 攻击者使用默认凭据登录暴露在公网的弱口令家用路由器管理后台，篡改合法 DNS 配置为恶意 DNS，将移动端请求劫持至钓鱼落地页（支持 27 种语言）。
  2. 针对不同终端与地区实施差异化分流：早期面向 Android 诱导安装仿冒 Chrome/Facebook 应用，随后针对日本环境过滤降速并借由 `sagawa.apk` 快递短信（Smishing）投递生态与 `prezi.com` 免费盗版内容页扩展传播；在 McAfee 披露的活跃链条中，托管仿冒 Chrome 的钓鱼脚本在特定浏览器条件下将用户导流至 Google Play 上的日本假冒安全应用（`com.jptest.tools2019`）。
  3. 同步对 iOS 访客测试切换：在仿冒 Apple 登录钓鱼页与浏览器后台高占满 CPU（90%）的网页加密挖矿脚本之间灵活切换变现。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼网页与短信分别以“伪造 Chrome 更新”“日本快递公司配送通知”“免费盗版成人视频/游戏/漫画/音乐（`prezi.com`）”“日本安全防护工具”及“韩国警察反间谍工具（使用韩国警察官方图标）”为幌子诱导点击跳转或下载安装。

#### 阶段 2：极简功能绕过商店审核与侧载打包分发

* **行为序列与强迫交互**：
  1. 日本方向的伪装安全应用（`com.jshop.test`、`com.jptest.tools2019`）在应用内仅保留极简窃密指令集，藉此规避 Google Play 初始安全审查上架（意图后续通过更新扩充功能，发现后已被 Google Android Security 团队迅速下架）。
  2. 韩国方向的伪装警务应用 `cyber.apk` 托管于曾关联仿冒日本企业钓鱼域名的台湾主机供侧载安装，并使用腾讯加壳（Tencent packer）混淆以隐藏内部间谍载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱授设备信息、短信读取与窗口自动化权限

* **行为序列与强迫交互**：
  1. 伪装安全或警务应用引导受害者授予读取设备识别信息（IMEI、本机手机号）与收发/读取 SMS/MMS 短信权限，以“安全扫描/反间谍检测”掩盖权限意图。
  2. 韩国假警察变种同时启用窗口状态检测与自动化点击能力（`KAutoService` 类监测当前活动窗口并自动点击默认通话应用的发起呼叫按钮），并针对性禁用本地防骚扰来电拦截应用 `whowho`（`com.ktcs.whowho`），防止后续欺诈来电触发未知号码风险提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：借云推送通道透传 C2 指令并全量窃密变现

* **行为序列与强迫交互**：
  1. 区别于早期硬编码 C2 或借 Twitter 账号获取控制端地址的模式，日韩新变种改用合法第三方腾讯云推送服务（Tencent Push Notification Service）向受感染设备静默下发 C2 指令，隐藏远控流量特征。
  2. 接收指令后窃取设备 IMEI、手机号、双向 SMS/MMS 短信及个人敏感凭据（Securelist 发现的 Type A 泄露数据含手机号、IP、语言、邮箱/账号、密码、姓名、出生日期、住址、含 CVV 的信用卡信息、银行信息及简体中文表头的密保问答）；若检测到日本预付卡应用 `Au Wallet` 已安装，Type B 还会进一步下载安装假冒更新包实施替换。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双型载荷解密与本地结构对比（Securelist 对 `sagawa.apk` 分析）**：
  * **Type A（`MoqHao` / `XLoader`，427KB，APK MD5 `956f32a28d0057805c7234d6a13aa99b`）**：主加载器为 `\classes.dex`（MD5 `3562f9de6dbe70c2e19a20d8683330ce`），加密载荷位于 `\assets\a`，采用 `zlib` 解压与 `Base64` 解码还原出二阶段 DEX（MD5 `01fa0039b62c5db8d91dfc6b75b246f8`），支持多语言环境。
  * **Type B（`FAKESPY`，2.3MB，APK MD5 `a19f4cb93274c949e66efe13173c95e6`）**：主加载器由 `\classes.dex`（MD5 `5e913208ecc69427efb6bbf9e6505624`）与多架构原生库 `\lib\<abi>\libkao.so`（`arm64-v8a`: `67bc2e8beb14b259a5c60fe7a31e6795`；`armeabi-v7a`: `f120f5f78c7ef762996314cf10f343af`；`x86_64`: `efe54c22e2b28a44f723d3479487620c`；`x86`: `e723c6aec4433f3c6e5d3d24fe810e05`）组成；硬编码密钥存于原生库中，对 `\assets\code.so` 执行 AES 解密释放 JAR（MD5 `daeccda295de93cf767fd39a86a44355`，内含 `classes.dex` MD5 `581b08b277a8504ed222a71c19cea5f9`），仅含日语硬编码界面字符串并专项探测 `Au Wallet`。
* **加壳对抗、推送信道与归因关联（McAfee 分析）**：
  * 假冒韩国警察样本采用腾讯加壳（Tencent packer）混淆；日韩两类应用共享相同云服务崩溃报告密钥（crash report key）与远控指令结构，并统一滥用 `Tencent Push Notification Service` 接收指令，由 `KAutoService` 执行自动点击拨号与抑制 `com.ktcs.whowho` 告警，规避常规通信阻断与社工来电提醒。
* **关联战术归纳**：涉及初始访问分发（DNS 劫持与移动应用商店/短信投递）、防御规避（加壳混淆与商业推送通道隐藏 C2）及凭证与数据窃取（短信、隐私与金融凭据采集）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MoqHao Related Android Spyware Targeting Japan and Korea Found on Google Play - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/moqhao-related-android-spyware-targeting-japan-and-korea-found-on-google-play)
  * [Roaming Mantis Part III: DNS Hijacking and Multilingual Mobile Phishing - Securelist](https://securelist.com/roaming-mantis-part-3/88071)
