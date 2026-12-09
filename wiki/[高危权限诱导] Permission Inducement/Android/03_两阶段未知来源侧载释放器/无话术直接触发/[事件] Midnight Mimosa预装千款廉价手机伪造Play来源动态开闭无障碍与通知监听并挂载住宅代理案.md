# [事件] Midnight Mimosa预装千款廉价手机伪造Play来源动态开闭无障碍与通知监听并挂载住宅代理案

* **攻击类型**：出厂固件供应链预置木马与高危权限隐蔽滥用（持有平台级系统签名的预装使能组件伪造 Google Play 安装来源、静默装包前短暂停用 Play Store 规避 Play Protect、后台自动周期性启停无障碍与通知监听权限，并与官方商店同源应用协同运行隐藏窗口广告点击欺诈与商业住宅代理僵尸网络）
* **活跃时间与地区**：在约 **2 年** 观测窗口内活跃（原生构建标签 `20240425`，运营商基础设施线索关联 `2021` 年 `Android.Joker` 与 `2025` 年 `Android.Phantom.5` 团伙；Bitdefender Labs 于 `2026-10-08` 披露、`2026-10-09` 更新，Privacy Guides 于 `2026-10-20` 跟进） · 覆盖全球 **150 余个国家**（墨西哥、法国、意大利占比前三，随后为美国、德国、巴西、西班牙，另有非洲、东南亚及中东长尾分布） · 感染 **数千台** 联发科（MediaTek）平台廉价与山寨旗舰安卓手机；单个被深入测绘的系统使能组件在实网设备群上静默安装了至少 **32 款** 轮换伪装应用（`com.mobile.applock.en` 199 台、`com.mobile.applock.wt` 199 台、`picturetranslate.extractor.text.lite` 182 台、`appicon.diy.tools.prop` 139 台、`com.dl.guard.lock` 120 台、`com.dmstudio.weather` 97 台等），同时在 Google Play 发现 **13 款** 同源在架应用（其中 `CoolWeather` 达 `100K+` 下载量），报告附录共披露 **120 枚** 相关样本 MD5 哈希
* **涉事软件与样本**：
  * **恶意家族与预装使能组件（Enablers）**：`Midnight Mimosa`；系统预装核心包括 `com.android.system.lite`（`versionCode=900000`，应用标签 `"System"`）、`com.android.sys.prot`（`versionCode=900014`，原生库重命名为 `libunionprt.so`）、`com.android.sys.gmsprot`（`versionCode=100000`）、`com.android.sys.bcprot`、`com.android.sys.dts`、`com.android.weiapps`、`com.android.weapps`、`com.android.non.szcz` 等（集群中另有 `com.android.browser`、`com.android.deskclock`、`com.android.gallery3d`、`com.android.settings` 伪装包）
  * **固件签名与供应链标识**：部分固件使用归属 `Shenzhen Zediel Co., Ltd.` 的平台签名证书（指纹前缀 `0105bc4c…`，DN：`CN=ZED, O=ZED, L=ShenZhen, C=CN, ZED@Zediel.com`，IEEE MAC OUI：`A0:53:94`；另有大量未采用 Zediel 证书的其他固件同样预装同一木马）；遥测设备型号覆盖区域编码白牌固件（`J10_EEA`、`A9_EEA`、`T13_EEA`、`Q6_EEA`、`k62v1_64_bsp` MT6762）、山寨旗舰字符（`S24 Ultra`、`S25 Ultra`、`S26 Ultra`、`SM-S938B`、`Note 18 Ultra`、`i17 Pro Max`、`i16_Pro_Max`、`17_Pro_Max`、`iPadAirPro`、`Magic 15 MAX`）及三防品牌机型（Doogee `S200 X`、Cubot `KINGKONG X`）
  * **内部加载链与插件体系**：原生库 `libeasy.so`（MD5 `a8847b68428fde206b6dff8001051f92`）释放框架 `cn.kw.lib.hex`（215 个类）；二阶段宿主 `kwlib.jar`（`cn.kw.lib.dx.DxFactory` v100007）；三阶段插件 `com.wz.sdk.DxFactory`（v20311，进程内广告点击欺诈）、`com.earnsdk.lib.DxFactory`（v5，PPI 静默安装并捆绑 `com.mobile.applock.en` `EnLoaderLib v1.0.6` 住宅代理木马）、`com.gogo.third.lib.DxFactory`（v10014，WebView 静默安装器并捆绑 `com.mobile.applock.wt` `com.ctr.cbd` 广告欺诈+RCE 释放器）
  * **Play 在架同源应用（13 款，分属 `fivedev` 与 `CPS Developer` 等开发者及 13 张独立签名证书）**：`com.audify.editor.wavrge`、`appicon.diy.tools.prop`、`com.audify.editor.pro`、`com.prorestore.qr`、`com.message.recovery.prorestore`、`com.go.weather.mot`、`com.cool.weather.yl`、`com.dmstudio.weather`、`com.dl.guard.lock`、`picturetranslate.extractor.text.lite`、`com.notemaster.record.mark`、`com.arabmusic.tap.aghani_tamerhosny`、`org.life.goal.tools`（静默投递掩护包还含 `com.solide.filemanager.lte`、`com.mobile.applock.tg`/`.wg`/`.xk1`、`com.mb.applock.a02`/`.ea` 等）
  * **C2 与基础设施**：控制与遥测域 `api.weatherlive[.]world`（`/br_upgrade/upgradeV2/getConfigs` 与 `/odborwer_dot/cm`）、模块 CDN `oss.showtimetool[.]com`（以 `.png` 形式下发载荷）、框架日志端点 `39.96.8.180:9008/ssc/rprt/bug` 与 `120.78.215.151:80/api/bugLog`、住宅代理控制域 `*.apple.{0aa0cf0637d66c0d[.]com, aa86a52a98162b7d[.]com, 442fe7151fb1e9b5[.]com, v46wd6uramzkmeeo[.]in}:6000`（解析至观察 IP `85.17.70.38:6000`），历史关联域 `cgb.jingongbuxiao[.]com`、`5.ahd187[.]com/thirdsdk/flowcashpack/`、`zhuifengzhe[.]top`、`fyapi.freeflightbird[.]com`、`newsadapi.zhuifengzhe[.]top`
  * **核心高危权限**：`android.permission.INSTALL_PACKAGES`、`android.permission.DELETE_PACKAGES`、`android.permission.GRANT_RUNTIME_PERMISSIONS`、`android.permission.WRITE_SECURE_SETTINGS`、`android.permission.MOUNT_UNMOUNT_FILESYSTEMS`、`AccessibilityService`（`MonitorAccessibility`）、`Notification Access`（通知访问）、短信读写权限
  * **披露样本 MD5 哈希全集（共 120 枚，按包名归并；原文未附 SHA-256，无本地样本）**：
    * 系统使能与系统伪装簇（37 枚）：`com.android.system.lite`（`60bc23d3d453f258e2c4ca421cd086a9`、`b862681953e945439167a736ba4cd41b`）、`com.android.sys.prot`（`2b7f1a7d5f5515c05d0c8e3857155ae2`、`3d3358b1057b1bfbd7e60577d8a31e0c`、`7400c34f7c6f866499029f5e759f58bd`、`d4ceb05682ecd60f4ebb4e76e02fcf7d`）、`com.android.sys.gmsprot`（`2b784622422f4280e0b3e38b30dd87bc`）、`com.android.sys.bcprot`（`d5d88214170875386ab855172f881e51`、`dce5b0dc0e7d7059b5ab8384a7c24ec4`）、`com.android.sys.dts`（`61aac6a98abd6dcff0dc41bb88159786`）、`com.android.weapps`（`ed1a6bed83899952b464c27aef9752cc`）、`com.android.weiapps`（`0903d7fd3e1d4a599a7eb3c5d356779b`）、`com.android.non.szcz`（`250205ee4b8de59e60c745856f439608`）、`com.android.settings`（`be22c91b4578ac2357a16133615df335`）、`com.android.browser`（`05ae89e761a890fa24f80f4be7263651`、`1da42505f1c83959c7f901f5139a158e`、`a147cd8f72aadfcf78f7723db6813e86`、`f456f0c6b89bd3d5124699d43971d094`）、`com.android.deskclock`（`2c77653b889dfccd649b82446f8c0d1b`、`5d29e9b24708c3ec36d1d59036124838`、`998e9010e5dfc4e4645f5572cbbe5b53`、`b3a4405d1b8d43545d07b10581008d32`）、`com.android.gallery3d`（`0377ca97ac0ca35f9134052fede67a81`、`0b0d8e995e6ff24d4e9d00417446c25e`、`1414d4ef2d1191080abc59a407dcb6c5`、`345057421c7d9ac2b671c47449f35030`、`36deebfcda4012d18706cd170c1edf1f`、`37f18a20b9cf32e6f07450e903eaad7c`、`4507363415e7dc6d2cab14eeed137f6c`、`512a6db4a22244272826f39da020fb44`、`5b3a49938f455d1197736971c4c07228`、`6aca76699ec0bb8e51372d5c68c8359b`、`815b910f1efc95f38ba0c5b12c4f2129`、`c75ec7f3bcbc879aae9a21ad544d3232`、`d9fc6b2cd5eaa3929207f1029663d947`、`e51c11442a529dcd06dc7c8e45974ec2`、`e9b91e1d94bb3ff9a1c00b1c13eb7960`）
    * 无图标 Dropper 簇（31 枚）：`com.mb.applock.a02`（`a57a1ba15364dfb35d334f644d7049e8`、`ee70ec99121f4d7c8b5a883e5ab3a858`）、`com.mb.applock.ea`（`cde0490e11db8ad54737c1df59ec658b`）、`com.mobile.applock.en`（`08d231c6a5303e543eb60d4181f6a4ea`、`7f7747575980098bdc98e7b7aa362697`、`d3faec4f013c4a1e84a1d681448312c0`）、`com.mobile.applock.tg`（`e75e183027bf897eda6447366c7acd01`）、`com.mobile.applock.wg`（`20108557cacd24263e7e611afc327801`、`aac942aaf6ec0773cbac87fde4a6b284`、`cf20de9d9ddc952bb2265002d26a916f`、`f602230f54507cbddf5ef3014737d768`）、`com.mobile.applock.wt`（`079298a7a506b376def4f4ff9a250672`、`20cefb2c667f945d482daded7e698eea`、`254bc5f6f81de1f3c47534e6febaf023`、`31b3280f1c0836c39c470932cf6c3e6f`、`3b35d3c5667136134b20a8411803c97d`、`3bc159537c909fa86bcc55eda127b5aa`、`42a9f64e75911c167ec7a163e8b24920`、`4a171f62d1bab01827b06ae73d4caafa`、`66c6512b9a73425aba40c8bfa95d23a0`、`6df909898f5f1394e78508d1152fab38`、`6ee2be3e5558085b532dacc8db61f3e9`、`6eea0568d5cc776ae03e09149cec3cd8`、`765d3ce85a6393d05973c4cfa7738116`、`90e0d27d808105167fdaa3a22b918217`、`9e7b34e63d8d38e37667f88a945ae69a`、`a02f28387527abe90d73d2879f671972`、`abe12db77a62ecb99d6ab5dc4fff18c7`、`de66cac88f156c3227749e03bdf7cf54`、`e6650dc6721aaa27f8a289ff92e613ff`、`e7c56b4f580da53cd0e4f11d1a11e402`）、`com.mobile.applock.xk1`（`2de346602433cdd1668f36b2e9db0be1`）
    * 掩护与 Play 同源应用簇（52+ 枚）：`appicon.diy.tools.prop`（`3b20edff1125e146aa3d5153708b58f4`、`ac8957a474f8aa812c7b233aafde4723`、`af16072864ae0f9d755f8cf00fded359`、`e974cf4cc5d55cddc04f026dd3ea72b8`）、`com.arabmusic.tap.aghani_tamerhosny`（`838dc8fcde1b28171e404ece1cfcde44`、`af7f1eef22bf5ee3d0a394f53ba7e1b8`）、`com.awht.zfip.zfyg`（`7322d8a65a56a7ab09f4d526cb343e3d`）、`com.cool.weather.yl`（`0b8d3cd264c191f4884a25d0cc5318b5`、`33b2d3ec9a35cfb0b5a5d7b24ce4140e`、`3bb270d4927e2a8385793d9084a92fd3`、`4e46549122c0236307c5eef8891466f5`、`642d84ed5660407b972f1df642acb192`、`9a3d04aa36654b5c4b21edd22e46f92d`、`b7d0d5ae09b0d2d2f999c1087c450456`、`cdfcc848e16660d607aba6ecf24567f4`、`f0b7b1c940ebcee97eb68f528682fc50`）、`com.dl.guard.lock`（`1150da1af88729e54a34b8da5a2741c7`、`36f9e8cf47a28f9803fba427cf02a25c`、`6739fe083cfa8dec9b4f989ccba0e99e`、`c8ea2a7c1f52c4c2474475c28373ee27`、`ca7e2d265fc35aede432c4636a2cf4cb`、`fcb9f38cc687fc8a4637e0acdf91ab66`）、`com.energy.appstore`（`c55c9d7e12cc273b812ceffca8f62d4b`）、`com.fb.w.weather`（`9a46098de785ae732e5fced55a2f3063`、`d145b14b9cc15799485f2592b2c16d9a`）、`com.fe2bu1.wh`（`0a26a9d5f7ab91cb5eed852cf83ef078`、`294ab3f586d76772ae89add417cf6324`、`a13af0174bc211709e8b73bf60492a17`、`b974ef4106af6b932df352563a9b8b3c`、`e9ec6d7b50c1e54cd523283b9de55e10`）、`com.message.recovery.prorestore`（`5400ffac371c5e5c9b7f3705ce9faca5`、`92f2fd8bcccc8ec4ffa64c7f6b3b9b8d`、`ab8d6be686ca9413e27a11e85f9cef1a`）、`com.notemaster.record.mark`（`879168159c155758dbfd7a76e8f21548`、`b6c5f7dfaf9d47cd67380a48df5e1731`、`cb19dbf279a3488aec76c17e8e122c14`、`d6ba4044f9d57f7e86d83187982ed593`、`fc812444baa071f5141ddad812d673de`）、`com.tst.blank`（`4f7d3c5859100d65ff02449884841b9c`、`50e9cdc3ed145bbc688356eda07f8eb3`、`9f1e2249003ab22cf8a38048e0ff6f6c`）、`com.yun.wth.er`（`e39bddf592016ad6d0784770df3e2ffe`）、`org.life.goal.tools`（`7469c9c06e5f324ca608e0140156bbad`、`da67e37be01c20566990152ecfb14ed1`）、`picturetranslate.extractor.text.lite`（`4521a5bbe0f33a15da86bd80ff5d6d9c`、`836739fe7196437d8e998245b6f2b3b4`、`8ec360829f4f7ae8dcae47c02b996762`、`d56158a2cc8d13778df850907733b2c4`、`e250e5966c119a9098f7818fc6c080e5`）、`com.audify.editor.wavrge`（`fac6548a4a7a88156468b809c4f877f5`）、`com.audify.editor.pro`（`145b806282d247441751bb4957b71606`、`cf4f24fdd283f80313565b08fea9d06d`）、`com.prorestore.qr`（`3c098465af131141996ff840bd34e791`）、`com.go.weather.mot`（`387f7af167530486adcf3d8546063462`）、`com.dmstudio.weather`（`542ab80429ec42e8643dc645f58b716c`、`ee4e778e53ce4d4339d7c7888d06384d`）、`com.solide.filemanager.lte`（`92390cacdd20d2ee5405093669e7302c`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：出厂固件供应链预置与 Google Play 双轨触达

* **行为序列与强迫交互**：
  1. **固件预置轨道**：在经由跨国电商平台销售的低价联发科（MediaTek）白牌手机与山寨旗舰手机（冒充 `S25 Ultra`、`i17 Pro Max` 等型号）出厂 ROM 分区中，预置持有平台级系统签名（`android.uid.system`、`coreApp=true`、`persistent=true`）的使能组件（如 `com.android.system.lite`），显示名称伪装为 `"System"` 并隐藏桌面图标，消费用户首次开机即已被控且无法常规卸载。
  2. **官方商店协同轨道**：幕后运营者同时通过 `fivedev` 与 `CPS Developer` 等账户使用 13 张独立证书在 Google Play 上架 13 款带真实表面功能的天气、锁屏、录音剪辑与扫码工具应用（如 `CoolWeather` 达 `100K+` 下载），将同一套广告欺诈基础设施接入主动下载用户群体。
* **真实诱骗原话 / 界面文案**：

> **【预装系统组件与静默投递应用伪装显示名称】**
> * 固件预装使能组件统一把应用标签显示为 `"System"`（系统），采用 `com.android.system.lite`、`com.android.sys.prot`、`com.android.sys.gmsprot`、`com.android.sys.bcprot` 等近似 OS 组件的轮换包名并隐藏桌面图标；无图标应用锁释放器对外显示名称为 `"Locket"`。

#### 阶段 2：停用 Play Store 盲化检测、静默安装与伪造 Play 来源

* **行为序列与强迫交互**：
  1. 预置使能组件加载原生库 `libeasy.so`，解密落地内部隐藏特权框架 `cn.kw.lib.hex`；该框架连接伪装为天气接口的 C2（`api.weatherlive[.]world/br_upgrade/upgradeV2/getConfigs`）上报设备指纹，随后按云端版本配置从 CDN `oss.showtimetool[.]com` 拉取伪装成 `.png` 的二阶段宿主（`kwlib.jar`）与三阶段功能插件。
  2. 执行下发安装前，插件凭借系统 UID 权限停用 `com.android.vending`（Google Play Store，即 Play Protect 扫描宿主），随后调用 `PackageInstaller.Session` 从自身 `assets/mediaapp-release.apk` 静默写入并提交安装伙伴载荷，跳过全部人工确认框；安装回调无论成功或失败均重新启用 `com.android.vending`，并内置用户亮屏操作时的恢复兜底机制防止生疑。
  3. 插件在 `PackageInstaller.SessionParams` 中直接将记录的安装来源字段伪造为 `com.android.vending`（伪装由 Google Play 安装），但包体内不具备 Google 服务器侧加签的 `frosting` 验证块，藉此干扰事后溯源审计。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面对机主弹窗话术（安装过程因持有 `INSTALL_PACKAGES` 系统特权而完全静默，无任何端侧交互界面展示）。

#### 阶段 3：脉冲式自授无障碍/通知监听与特权“权限洗白”

* **行为序列与强迫交互**：
  1. **后台周期性自动开关高危权限**：系统使能组件除安装权限外，还申报了 `AccessibilityService`（`MonitorAccessibility`）、`Notification Access` 与短信读写权限。实网行为监测证实，木马无须任何诱导弹窗即可在后台自动开启自身的无障碍与通知读取权限，并在极短时间窗口后自动撤销，随后再次重复“开启—撤销”脉冲循环，以最小化持续暴露窗口维持随时可被云端远程加载唤醒的屏幕阅读、触控接管、通知截获与短信控制能力。
  2. **跨包特权“洗白”（Permission Laundering）**：框架通过反射调用系统特权接口，为自己静默投放的掩护应用（如 `com.dmstudio.weather`）授予常规商店安装无法获得的系统级开发权限（如 `WRITE_SECURE_SETTINGS`），使其可在端侧读写 `Settings.Global`；相比之下，Google Play 同名在架版本并不具备该权限。
  3. **高频换包轮转**：使能组件在同一设备内反复静默安装与卸载多款掩护应用与释放器，以压缩单包在已装列表中的滞留时间、轮换样本哈希并按需切换变现模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（权限获取与脉冲启停均于后台由系统 UID 自动执行）。

#### 阶段 4：隐蔽窗口合成点击欺诈与商业住宅代理僵尸网络

* **行为序列与强迫交互**：
  1. **广告网格合成欺诈（`com.wz.sdk`）**：预装组件本身不内嵌广告 SDK，而是由静默安装的天气、应用锁、笔记与 OCR 等正常形态掩护应用加载合法广告 SDK 并导出绑定服务 `MyDataService`（`com.media.am.intent.action.BIND_SERVICE`）组成端侧广告网格。在屏幕唤醒或设备空闲时，`com.wz.sdk` 拉起全屏隐藏 Activity 或跨应用覆盖层渲染广告（主动设置防截屏安全标志阻碍取证），依据云端 `RemoteConfig` 参数触发程序化点击及坐标偏置，并在广告展示 `60` 秒后向 `api.weatherlive[.]world/odborwer_dot/cm` 上报 `silent=true` 的虚假转化。
  2. **住宅代理与远控变现（`com.mobile.applock.en` / `.wt`）**：无图标假应用锁 `com.mobile.applock.en` 内置 `EnLoaderLib v1.0.6`，仅申请基础联网权限即向通配域名 `{productId}.apple.<domain>:6000` 发起原始 TCP 注册，依据控制端下发的 `host,port` 列表开启全双工流量泵转发第三方流量，将机主家用或移动网络出租为商业住宅代理节点（具备渗透局域网及配合 DDoS 风险）；另一同壳载荷 `com.mobile.applock.wt` 则借助 `com.ctr.cbd` 反射加载远程广告欺诈 DEX。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（虚假广告页面以全屏隐蔽及防截屏状态呈现，未向机主展示正常交互引导）。

---


![阶段 1 实景（报告原图）：电商平台售卖的山寨低价安卓机型 S25 Ultra 商品页面截图](../../../../assets/report_screenshots/p1_perm/thehackernews-com-585594f86c_6546823d.png)

### 真实样本静态逆向与代码对抗特征

* **系统签名预装 Manifest 架构（`com.android.system.lite`）**：
  ```xml
  package: com.android.system.lite   versionCode=900000   label="System"
  <manifest ... sharedUserId="android.uid.system"  coreApp=true>
    <application android:persistent="true" ...>
    uses-permission: android.permission.INSTALL_PACKAGES
    uses-permission: android.permission.DELETE_PACKAGES
    uses-permission: android.permission.GRANT_RUNTIME_PERMISSIONS
    uses-permission: android.permission.WRITE_SECURE_SETTINGS
    uses-permission: android.permission.MOUNT_UNMOUNT_FILESYSTEMS
  ```
  同家族 `com.android.sys.prot`、`com.android.sys.gmsprot` 均共享 `versionCode 900000+`（或 `100000`）与上述高危系统权限结构，宿主 DEX（`com.gogo.bb.sdk` / `Monitor*`）仅为薄壳。
* **原生跳板解密与多层加密配置**：
  * **原生库加载**：`libeasy.so`（在 `com.android.sys.prot` 中改名为 `libunionprt.so`）通过 `JNI_OnLoad` 向 `org/b/c/lib/MainLib` 注册 `nativeInit` 并经分支跳板进入初始化，组装构建标记 `"rz.init.done." + "20240425"`，抽取内嵌载荷末尾 16 字节作 RC4 密钥释放 `142 KB` 的隐藏框架 `cn.kw.lib.hex`（含 215 个类）。
  * **字符串加密参数**：全系列采用 `AES-128-CFB`（IV `0102030405060708`），其中 `cn.kw.lib.hex` 密钥为 `MD5("aGV4QCFRQFcjRQ==")`（`"hex@!Q@W#E"`），使能宿主密钥为 `MD5("dHhAZXhAc2Vy")`，三阶段插件密钥为 `MD5("ZHhAIVFAVyNF")`（`"dx@!Q@W#E"`）。
  * **伪装插件存储与协议校验**：插件缓存于 `files/plg/<md5-id>/magic.o`（实为 `PK\x03\x04` 头部的 JAR 包）及 `magic.o[.]info` 描述文件；`api.weatherlive[.]world/br_upgrade/upgradeV2/getConfigs` 请求附带 `App-Id: 20240425` 与 `HmacMD5` 签名，上下行分别以 `AES/ECB/PKCS5` 与 `AES/CBC/PKCS5` 加密；广告欺诈节流参数由 `com.ads.cal.core.RemoteConfig`（含 `silentPercent`、`notClickPercent`、`notClickInterval`、`notClickTopRate`/`BottomRate`/`LeftRate`/`RightRate`）调控。
* **核心鉴伪与对抗绕过机制**：
  * **Play 来源伪造鉴别**：实样 `com.android.weiapps`（`0903d7fd3e1d4a599a7eb3c5d356779b`）、`com.android.sys.dts`（`61aac6a98abd6dcff0dc41bb88159786`）与 `com.android.non.szcz`（`250205ee4b8de59e60c745856f439608`）虽将安装器记录为 `com.android.vending`，但 APK 签名块均缺乏 Google Play 官方服务端生成的 `frosting` 块。
  * **历史运营脉络**：底层域名与 `Android.Phantom.5` / `Android.Click.429.origin`（2025）及 `Android.Joker.310/242.origin`（2021）存在基础设施重叠，表明同一团伙从早期高端短信订阅欺诈、JavaScript WebView 点击欺诈演化至固件预装结合住宅代理的立体变现架构。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Phone Was Compromised Before the User Turned It On: The Rise of Midnight Mimosa - Bitdefender Labs](https://www.bitdefender.com/en-us/blog/labs/midnight-mimosa-malware)
  * [Thousands of Low-Cost Android Phones Shipped with Platform-Signed Midnight Mimosa Proxy & Ad Fraud Malware - Privacy Guides](https://www.privacyguides.org/news/2026/10/20/thousand-of-android-phones-shipped-with-malware)
* [The phone was compromised before the user turned it on: the rise of Midnight Mimosa - Bitdefender Labs](https://www.bitdefender.com/en-gb/blog/labs/midnight-mimosa-malware)
* [Low-Cost Android Phones Ship With Preinstalled Midnight Mimosa Silently Installing 32+ Disguised Apps & Self-Granting Accessibility/Notifications - The Hacker News](https://thehackernews.com/2026/10/low-cost-android-phones-ship-with.html)
