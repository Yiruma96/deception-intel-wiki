# [事件] HiddenMiner与FLocker设备管理员强迫与防卸载双极端演进：拒绝激活即冻结伪造系统更新与撤销时循环锁屏致硬件过热案

* **攻击类型**：Android 设备管理员（Device Administrator）权限强迫授权与防卸载对抗（门罗币 CPU 挖矿劫持及跨手机/智能电视勒索锁屏）
* **活跃时间与地区**：
  * `FLocker`（`ANDROIDOS_FLOCKER.A`）：2015 年 5 月首次现身，2016 年 4 月中旬达到单波逾 1,200 个变种高峰，截至 2016 年 6 月 13 日（6 月 22 日更新）已收集逾 **7,000 个变种** · 主动规避 9 个东欧/独联体国家（哈萨克斯坦、阿塞拜疆、保加利亚、格鲁吉亚、匈牙利、乌克兰、俄罗斯、亚美尼亚、白俄罗斯），影响其他地区 Android 智能手机与智能电视 · 勒索金额为 **200 美元** iTunes 礼品卡
  * `HiddenMiner`（`ANDROIDOS_HIDDENMINER`）：2018 年 3 月 28 日由 Trend Micro 披露 · 主要通过第三方应用市场侵害**印度与中国**用户 · 矿池数据显示其平均算力达 `14.29 KH/s`，操作者曾从关联钱包单次提现 **26 XMR**（2018 年 3 月 26 日约合 **5,360 美元**，累计已付 `26.8974582151 XMR`）
* **涉事软件与样本**：
  * **恶意家族**：`ANDROIDOS_HIDDENMINER`（关联同类机制提及 `Loapi`、`SLocker`、`DoubleHidden`、`Fobus`）；`ANDROIDOS_FLOCKER.A`（`Frantic Locker` / `FLocker`）
  * **伪装包名与载体**：`HiddenMiner` 冒充 Google Play 更新程序，使用包名 `com.google.android.provider`（配 Google Play 图标）及 `com.android.sesupdate`；`FLocker` 伪装 `"US Cyber Police"` 等执法部门，二阶段下载 `misspelled.apk` 与勒索 HTML 页
  * **滥用权限**：Android `Device Administrator`（涵盖 `Change the screen-unlock password` 与 `Lock the screen`）
  * **矿池与钱包地址（HiddenMiner）**：`pool[.]minergate[.]com`、`monero[.]hashvault[.]pro`、`supportxmr[.]com`；钱包 `49Bq2bFsvJFAe11SgAZQZjZRn6rE2CXHz4tkoomgx4pZhkJVSUmUHT4ixRWdGX8z2cgJeftiyTEK1U1DW7mEZS8E4dF5hkn`、`43QGgipcHvNLBX3nunZLwVQpF6VbobmGcQKzXzQ5xMfJgzfRBzfXcJHX1tUHcKPm9bcjubrzKqTm69JbQSL4B3f6E3mNCbU`、`486GAqHxZnCYNcN2V1SEASSoWmifzXZNrDVgZayZXytJFbr1hSaXGyCbLGzwyX1heyhcLaps2ZvWFGs1AJKSjEKJNvsTq9q`
  * **关联样本哈希**：
    * `HiddenMiner`（SHA-256）：`7FBF758FEAF4D992B16B26AC582A4BDCFC1A36B6F29B52FC713A2B8537F54202`、`E62C034516F28A01ABD1014D5D9CAA7E103AE42C4D38419C39BC9846538747FA`、`975A12756CA4F5E428704F7C553FD2B2CCC12F7965DD61C80BEC7BCBA08C1B37`、`FD30B04CE4A732FB830A03C1A0AC0FBB0972C87307E515646239B0834156FA0E`、`D21899BDAB5B1D786D8FC6C133385650A4CDA2B71A394B1F8DDC5C0EC39F1523`、`BF9C41EE9D4A718F6B6958EC2E935395E79882B0EBEE545E2C84277DBA70A657`、`B924A8EC7CFC1D5DDD9828467D7FC583FA6B35F441170D171C7A084FFD1799AD`、`B40E2EEF49EDB271BBA2E5AD15C773E6EBDF4BFE5822AD93DDFE20847B8F9D67`、`419629E1644B0179F0AE837FE3F8D80C6E490A59838E485EEDA048BF8DF176D2`、`3039B2FF2E1EDB522FFADAEAED8B0CEE1519CFA56FABE7CE6F0F6A50816D026D`、`1C24C3AD27027E79ADD11D124B1366AE577F9C92CD3302BD26869825C90BF377`、`0156051E50544F9F725B75E32E0ACE888E53FBC79CAC50835B9A9EB39F0FCA84`
    * `FLocker`（SHA-1）：`EC52052B4DC8C37708F9CD277A1EFAAABC4FE522`、`392E8B90431DFE55CA03E04A49FCE1514D61638E`、`73CFB54BD6830842553289D351A5C40EC821CE29`、`EB4764C55F092006FE68A533D337BDA21CFFCBE7`、`57236520EE6FCB12ACB43A5CACE00EBBB7B9E257`、`2A8381E2B2FAF165F03CCF8BE2CCB82AE2BC6022`、`1E43ED84DD1E3ED18E3C4DAADF163B9E25217E0C`、`BB7CF8958F3484AAD73D57A6995E483205367743`、`9C21A08BD4E329B5242B130765A420EB0DF6CF91`、`768720CCD207B37942477CCA7285CF1DFDF7C0C7`、`F926D140680E84C59B0DA62FF08A4ABC42D209D3`、`054ACD9B7D569FCC00591CECAA378578019C848F`、`130F2311A3D4A9095AB7EDBAE54C4985BB59F384`、`1B112B8CE74BA85175628C1139CE77C8F5B867EC`、`F230C9AFB23388F45127B09125E2EF34B5470F46`、`27D6595EA510D94D0E2EE3A9F9A878EB4B56195A`、`43E45499EA26406D8F3B8F661D58411A2D02073F`、`D35FD629DD2D02D919F6538C0B3DF896A2A6FC0D`、`7C975AB7C7017A298BBE149B7F60303A3066691B`、`2EDAAB6EDF0DFE789462BB2985F7E27E73C9DE43`、`3E309D1AC8C03DA8E63B5A8F5E82061C5448A2C9`、`5B45B906EB5BD2B45000D961541A2330A562A96F`、`6B544DF15355ABBEE271E5A426B03EFBE3B245B2`、`1A50CA69472ECF5B0CCF8B39FD94665C0E16AB09`、`C575D57CF8693EEB04C01110ADF8336BE2048C17`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方市场与短信侧载诱饵及地域/延时反沙箱

* **行为序列与强迫交互**：
  1. `HiddenMiner`：通过第三方应用商店散布，伪装为 `com.google.android.provider` 并盗用 Google Play 图标（部分变种包名为 `com.android.sesupdate`）；安装初期即将应用标签置空并采用透明图标，同时调用 GitHub 开源 Android 模拟器检测逻辑规避动态沙箱分析。
  2. `FLocker`：借垃圾短信（spam SMS）与恶意链接在 Android 智能手机与智能电视端诱导侧载；启动后首先检查设备是否位于哈萨克斯坦、俄罗斯等 9 个东欧国家（命中则自行停用），随后**静默潜伏 30 分钟**以绕过常规动态沙箱监控。
* **真实诱骗原话 / 界面文案**：原文未披露安装分发链接与短信诱骗的逐字原文。

#### 阶段 2：弹窗围堵与「拒绝即冻结假系统更新」强迫激活设备管理员

* **行为序列与强迫交互**：
  1. `HiddenMiner`：持续弹出冒充 Google Play 更新的“激活设备管理器”授权框，索要修改锁屏密码及控制屏幕锁定权限；若受害者未点击激活，弹窗将不断重复出现直至用户就范。
  2. `FLocker`：30 分钟等待结束后立即启动后台服务请求设备管理员权限；**一旦受害者拒绝授权，木马随即冻结全屏并伪造“系统更新”假象**，剥夺用户操作能力以强迫授权。
* **真实诱骗原话 / 界面文案**：

> **【HiddenMiner 伪装 Google Play 索要设备管理员界面（报告截图实拍）】**
> * `"Activate device administrator?"`（要激活设备管理器吗？）
> * `"com.google.android.pr.."`（配 Google Play 图标）
> * `"Activating this administrator will allow the app to perform the following operations: Change the screen-unlock password / Lock the screen"`（激活此管理器将允许该应用执行以下操作：更改屏幕解锁密码 / 锁定屏幕）
> * `"Cancel"` / `"Activate"`（取消 / 激活）
>
> **【FLocker 原文转述话术】**
> * 拒绝授予设备管理员后渲染假系统更新画面冻结屏幕（freeze the screen faking a system update）；勒索阶段则冒充美国网络警察（`"US Cyber Police"`）等执法机构指控受害者犯罪并勒索 200 美元 iTunes 礼品卡。

![阶段 2 实景（报告原图）：HiddenMiner 冒充 Google Play（com.google.android.pr..）强索设备管理员权限弹窗](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-7a72e7b46b_266eb722.png)

#### 阶段 3：图标抹除、「撤销即锁屏」阻断卸载与前置偷拍威慑

* **行为序列与强迫交互**：
  1. `HiddenMiner`：获取设备管理员后立即调用 `setComponentEnableSetting()` 从应用启动器中彻底隐藏自身入口（并跨至下次重启持续后台驻留）。当受害者进入设置尝试取消其管理员资格时，木马利用 Android 7.0（Nougat）以前版本的系统机制缺陷，在用户触及撤销动作时强行锁定屏幕，导致无法完成撤权与卸载。
  2. `FLocker`：连接 C2 下载二阶段 `misspelled.apk` 及启用 JavaScript 接口的勒索 HTML 页面（同时适配手机与智能电视屏幕），可拉起安装并用 JS 接口调用摄像头偷拍受害者面部，将照片直接嵌入勒索页增强威慑；同步将设备信息、手机号、通讯录与实时定位经硬编码 AES 加密及 Base64 编码后回传 C2。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面文案（`FLocker` 勒索页通过展示偷拍受害者照片与假执法指控实施恐吓）。

![阶段 3 实景（报告原图）：HiddenMiner 隐身对比——安装后空名称透明图标（左）与激活设备管理员后从启动器彻底消失（右）](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-7a72e7b46b_94c18d69.png)

#### 阶段 4：跨端锁屏敲诈或无上限满载挖矿致硬件物理损毁

* **行为序列与强迫交互**：
  1. `FLocker`：锁死受害者手机或 Android 智能电视界面，逼迫提交 200 美元等值 iTunes 礼品卡以换取解锁。
  2. `HiddenMiner`：在后台隐身持续调用设备 CPU 挖取门罗币；因其代码未设任何开关、算力限制器或温控优化器，设备将被无上限榨干资源直至严重过热，甚至引发电池鼓包或硬件损坏（与 `Loapi` 特征相近）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗原话。

![阶段 4 实景（报告原图）：HiddenMiner 关联门罗币矿池钱包运行监控画面（平均算力 14.29 KH/s，累计已支付 26.8974582151 XMR）](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-7a72e7b46b_6a287e2f.png)

---

### 真实样本静态逆向与代码对抗特征

* **HiddenMiner 隐匿、反沙箱与防撤权机制**：先以空白应用名和透明图标掩护，获授设备管理员后调用 `setComponentEnableSetting()` 彻底注销桌面图标；内嵌开源模拟器检测模块逃避分析；利用 Android 7.0 之前设备管理员框架允许在 `onDisableRequested()` 回调期锁屏的设计缺陷封死撤权路径（Google 已自 Nougat 起回收该回调期的锁屏权限）。
* **FLocker 资产混淆、地理围栏与 WebView 桥接**：将核心载荷加密隐藏在 `assets/form.html` 数据文件中使 `classes.dex` 保持简单正常表象，借此规避静态查杀并于运行时解密执行；启动时核验 9 个东欧国家实施回避并延时 30 分钟反制动态沙箱；通过开启 JS 接口的勒索 HTML 页实现跨手机/电视适配、触发 `misspelled.apk` 安装及偷拍取证，窃密回传采用硬编码 AES 与 Base64 编码。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [HiddenMiner Android Malware Prevents Removal of Device Administrator Privileges via Screen-Lock Trick - Trend Micro](https://www.trendmicro.com/en/research/18/c/monero-mining-hiddenminer-android-malware-can-potentially-cause-device-failure.html)
  * [FLocker Mobile & Smart TV Ransomware Freezes Screen Faking System Update When Device Admin Denied - Trend Micro](https://www.trendmicro.com/ru_ru/research/16/f/flocker-ransomware-crosses-smart-tv.html)
